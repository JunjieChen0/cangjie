"""JSS 转投 G2：逐轮边际收益与逐轮成本曲线（C1），按 docs/jss_audit/cost_analysis_protocol.md 实现（只读，不调用 API）。

- 每个完整运行：P_k（k 轮内累计通过率，含第 0 轮；空 history 记为失败；分母为数据集题数）、
  Δ_k = P_k − P_{k−1}、G_k = (P_k − P_0)/(P_K − P_0)、H_k = (P_k − P_{k−1})/(1 − P_{k−1})。
  三段收益占比：前 3 轮 G_3、第 4–5 轮 G_5 − G_3、第 6 轮至上限 1 − G_5（只对上限 > 5 的运行）。
- C1 逐轮成本：第 k 轮的累计修复成本 = 已停止题的精确成本 + 未停止题按调用前缀长度折算的成本，
  并给出未停止题按 0 与按 100% 计的上下界。前缀长度见协议 §十一 修订 1。
- 7 类配置切片（协议 §七），按重复给均值 ± SD；不把 5 次与 10/15 次上限的独立运行拼成一条轨迹。
- Agent 效率（主比较 3 个模型的 raw15 / rag15 / agent15）：每 100 次调用、每 100 次代码提交、
  每 1 万 tokens、每 1 美元解出的题数（第 0 轮之后新增的通过题）。

用法：python src/marginal_gain_analysis.py   # → results/stats/marginal_gain_stats.{json,md}
"""
from __future__ import annotations

import json
import os
import statistics as st
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cost_replay_analysis as C  # noqa: E402
import oracle_audit as O  # noqa: E402
from run_matrix import N_TASKS  # noqa: E402

OUT_JSON = os.path.join(O.OUT, "marginal_gain_stats.json")
OUT_MD = os.path.join(O.OUT, "marginal_gain_stats.md")
MODELS9 = ("doubao_mini", "ds_v41f", "kimik31p", "glm53f", "doubao21l", "u2f", "mm31f", "haiku55", "gpt6l")


def curve(recs: list[dict], n_tasks: int, cap: int) -> list[float]:
    """P_0 … P_cap（%）。"""
    stops = [r["rounds_used"] for r in recs if r["history"] and r["passed"]]
    return [round(100 * sum(s <= k for s in stops) / n_tasks, 4) for k in range(cap + 1)]


def gains(p: list[float]) -> dict:
    total = p[-1] - p[0]
    delta = [round(p[k] - p[k - 1], 4) for k in range(1, len(p))]
    g = [None if total == 0 else round((p[k] - p[0]) / total, 4) for k in range(len(p))]
    h = [None if p[k - 1] >= 100 else round((p[k] - p[k - 1]) / (100 - p[k - 1]), 4) for k in range(1, len(p))]
    seg = None
    if total:
        g3, g5 = g[min(3, len(p) - 1)], g[min(5, len(p) - 1)]
        seg = {"first3": g3, "r4_5": round(g5 - g3, 4)}
        if len(p) - 1 > 5:
            seg["r6_cap"] = round(1 - g5, 4)
    return {"delta": delta, "G": g, "H": h, "segments": seg}


def prefix_lengths(history: list[dict]) -> list[int]:
    """第 t 次修复调用（t = 1..R）发送的对话前缀长度：此前各轮代码、反馈、查询与检索片段标题的累计字符数。"""
    out, acc = [], 0
    for x in history[:-1]:
        acc += len(x.get("code", "")) + len(x.get("feedback", "")) + len(x.get("query", ""))
        acc += sum(len(t) for t in x.get("retrieved", []) or [])
        out.append(acc)
    return out


def cost_curve(recs: list[dict], cap: int, cost_of) -> dict:
    """C1：每轮累计修复成本（点估计 + 上下界）。cost_of(rec) 返回该题修复成本。"""
    est, lo, hi = [0.0] * (cap + 1), [0.0] * (cap + 1), [0.0] * (cap + 1)
    for r in recs:
        if not r["history"]:
            continue
        total, rounds = cost_of(r), r["rounds_used"]
        lens = prefix_lengths(r["history"])
        denom = sum(lens)
        for k in range(cap + 1):
            if k >= rounds:
                est[k] += total
                lo[k] += total
                hi[k] += total
            else:
                share = sum(lens[:k]) / denom if denom else k / rounds
                est[k] += share * total
                hi[k] += total
    return {"est": [round(v, 6) for v in est], "lo": [round(v, 6) for v in lo], "hi": [round(v, 6) for v in hi]}


def run_metrics(path: str, cap: int) -> dict:
    cell, arm, rep = O.parse_name(path)
    ds = cell.split("_")[-2]
    recs = O.read_jsonl(path)
    p = curve(recs, N_TASKS[ds], cap)
    tok = cost_curve(recs, cap, lambda r: (C.repair_costs(r) or (0, 0.0))[0])
    usd = cost_curve(recs, cap, lambda r: (C.repair_costs(r) or (0, 0.0))[1])
    solved_after_r0 = sum(1 for r in recs if r["history"] and r["passed"] and r["rounds_used"] >= 1)
    calls = sum(r["rounds_used"] for r in recs if r["history"])
    submits = sum(1 for r in recs if r["history"] for x in r["history"][1:] if x.get("action", "test") == "test")
    return {"cell": cell, "arm": arm, "rep": rep, "cap": cap, "P": p, **gains(p),
            "cost_tokens": tok, "cost_usd": usd,
            "efficiency": {"solved_after_r0": solved_after_r0, "calls": calls, "submissions": submits,
                           "tokens": tok["est"][-1], "usd": usd["est"][-1]}}


def slices(results: str = O.RESULTS) -> dict[str, list[str]]:
    """协议 §七 的 7 类配置切片 → 运行文件列表。"""
    units = C.unit_files(results)
    out = defaultdict(list)

    def pick(unit: str, arm: str) -> list[str]:
        return [p for a, _, p in units.get(unit, []) if a == arm]

    for m in MODELS9:
        for prompt in ("direct", "syntax"):
            out[f"1_ce_raw5:{m}_{prompt}"] += pick(f"five:{m}_ce_{prompt}", "raw")
    for m in C.MAIN_MODELS:
        out[f"2-4_raw15:{m}"] += pick(f"main:{m}_ce_direct", "raw15")
        out[f"5_rag15:{m}"] += pick(f"main:{m}_ce_direct", "rag15")
        out[f"6_agent15:{m}"] += pick(f"main:{m}_ce_direct", "agent15")
    for stage, path in O.run_files(results):
        if stage == "rounds10":
            out[f"7_he_rounds10:{O.parse_name(path)[1]}"].append(path)
    return {k: sorted(v) for k, v in out.items() if v}


def mean_sd(xs: list) -> dict:
    xs = [x for x in xs if x is not None]
    if not xs:
        return {"mean": None, "sd": None, "n": 0}
    return {"mean": round(st.mean(xs), 4), "sd": round(st.stdev(xs), 4) if len(xs) > 1 else 0.0, "n": len(xs)}


def summarize(runs: list[dict]) -> dict:
    cap = runs[0]["cap"]
    seg_keys = ("first3", "r4_5", "r6_cap") if cap > 5 else ("first3", "r4_5")
    out = {"cap": cap, "runs": len(runs),
           "P_endpoints": {k: mean_sd([r["P"][k] for r in runs]) for k in sorted({0, 5, cap})},
           "segments": {s: mean_sd([(r["segments"] or {}).get(s) for r in runs]) for s in seg_keys}}
    if cap > 5:
        out["truncated_at_5"] = {"P5": mean_sd([r["P"][5] for r in runs]),
                                 "usd_est": mean_sd([r["cost_usd"]["est"][5] for r in runs]),
                                 "usd_lo": mean_sd([r["cost_usd"]["lo"][5] for r in runs]),
                                 "usd_hi": mean_sd([r["cost_usd"]["hi"][5] for r in runs])}
    return out


def efficiency(runs: list[dict]) -> dict:
    def per(num: str, den: str, scale: float) -> dict:
        return mean_sd([scale * r["efficiency"][num] / r["efficiency"][den] if r["efficiency"][den] else None
                        for r in runs])
    return {"per_100_calls": per("solved_after_r0", "calls", 100),
            "per_100_submissions": per("solved_after_r0", "submissions", 100),
            "per_10k_tokens": per("solved_after_r0", "tokens", 1e4),
            "per_usd": per("solved_after_r0", "usd", 1)}


def run(results: str = O.RESULTS) -> dict:
    res = {"slices": {}, "runs": {}, "agent_efficiency": {}}
    for name, paths in slices(results).items():
        cap = 10 if name.startswith("7_") else C.cap_of(O.parse_name(paths[0])[1])
        runs = [run_metrics(p, cap) for p in paths]
        res["runs"][name] = runs
        res["slices"][name] = summarize(runs)
        if name.startswith(("2-4_", "5_", "6_")):
            res["agent_efficiency"][name] = efficiency(runs)
    return res


def _fmt(d: dict, pct: bool = True, digits: int = 1) -> str:
    if d["mean"] is None:
        return "N/A"
    f = 100 if pct else 1
    return f"{d['mean'] * f:.{digits}f} ± {d['sd'] * f:.{digits}f}"


def write_markdown(res: dict, path: str = OUT_MD) -> None:
    L = ["# 逐轮边际收益（C1，探索性、描述性）", "",
         "按 `docs/jss_audit/cost_analysis_protocol.md`（已冻结）。收益占比 = 该段增量 ÷ (P_上限 − P_0)，按重复取均值 ± SD（%）。", "",
         "| 切片 | 上限 | P_0 | P_5 | P_上限 | 前 3 轮 | 第 4–5 轮 | 第 6 轮至上限 |", "|---|---|---|---|---|---|---|---|"]
    for name, s in sorted(res["slices"].items()):
        pe, seg = s["P_endpoints"], s["segments"]
        L.append(f"| {name} | {s['cap']} | {_fmt(pe[0], False)} | {_fmt(pe[5], False)} | {_fmt(pe[s['cap']], False)} | "
                 f"{_fmt(seg['first3'])} | {_fmt(seg['r4_5'])} | {_fmt(seg['r6_cap']) if 'r6_cap' in seg else '—'} |")
    L += ["", "## 15 次运行截断到第 5 次调用（修复 USD 为折算值与上下界，按重复取均值）", "",
          "| 切片 | P_5 | 修复 USD（估计） | 下界 | 上界 |", "|---|---|---|---|---|"]
    for name, s in sorted(res["slices"].items()):
        t = s.get("truncated_at_5")
        if t and not name.startswith("7_"):
            L.append(f"| {name} | {_fmt(t['P5'], False)} | {t['usd_est']['mean']:.4f} | {t['usd_lo']['mean']:.4f} | "
                     f"{t['usd_hi']['mean']:.4f} |")
    L += ["", "## Agent 效率（第 0 轮之后新解出的题数）", "",
          "“每 100 次提交”一列为描述性：提交次数受策略选择影响，存在选择偏差，不作因果解读。", "",
          "| 切片 | 每 100 次调用 | 每 100 次提交 | 每 1 万 tokens | 每 1 美元 |", "|---|---|---|---|---|"]
    for name, e in sorted(res["agent_efficiency"].items()):
        L.append(f"| {name} | {_fmt(e['per_100_calls'], False)} | {_fmt(e['per_100_submissions'], False)} | "
                 f"{_fmt(e['per_10k_tokens'], False, 4)} | {_fmt(e['per_usd'], False)} |")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")


def main() -> None:
    res = run()
    with open(OUT_JSON, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, ensure_ascii=False, indent=1, sort_keys=True)
    write_markdown(res)
    with open(OUT_MD, encoding="utf-8") as f:
        print(f.read())


if __name__ == "__main__":
    main()
