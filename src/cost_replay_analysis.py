"""JSS 转投 G2：等成本回放（C2），按 docs/jss_audit/cost_analysis_protocol.md 实现（只读结果文件，不调用 API）。

本文件分两步，按协议顺序执行：
  grid      只用 Repair-only 成本分布（不读任何通过标签）生成预算网格 → results/stats/derived_v15/cost_grid.json
            网格随协议一起冻结；之后不得重生成或改动。
  analyze   （协议冻结后实现）计算 P_a(B)、配对差值 Bootstrap 区间与截尾占比。

比较单元（协议第一、四节）：
  main  revision 目录，ClassEval direct，doubao21l / ds_v41f / gpt6l 的 raw15 / rag15 / agent15。
  five  review 目录各格的五次上限组（blind/raw/hint/rag/rag2/agent），复用第 0 轮的模型（REUSE_R0）
        在 review 中缺的组取自 stage3 / original30（与 review_stats.load_all 的取数规则一致）；
        排除 R0_SPLIT 与 compile-only（*_co）组。

用法：python src/cost_replay_analysis.py grid
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import math
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oracle_audit as O  # noqa: E402
from pricing import usd_cost  # noqa: E402

GRID = os.path.join(O.OUT, "derived_v15", "cost_grid.json")
MAIN_MODELS = ("doubao21l", "ds_v41f", "gpt6l")
MAIN_ARMS = ("raw15", "rag15", "agent15")
FIVE_ARMS = ("blind", "raw", "hint", "rag", "rag2", "agent")
REUSE_R0 = ("ds_v41f", "doubao_mini")              # 同 review_stats.REUSE_R0
DECILES = tuple(q / 10 for q in range(1, 10))
LOG_LO, LOG_HI, N_LOG = 0.05, 0.95, 9


def cell_model(cell: str) -> str:
    return cell.rsplit("_", 2)[0]


def unit_files(results: str = O.RESULTS) -> dict[str, list[tuple[str, int, str]]]:
    """比较单元 → [(组, 重复, 路径)]。单元名为 'main:<cell>' 或 'five:<cell>'。
    R0_SPLIT 只涉及 agent15，不在 FIVE_ARMS 中，因此五次单元自然不含它。"""
    units = defaultdict(list)
    in_revision = set()
    for stage in ("revision", "review"):                # agent15 在 revision 中缺时取 review（与族 B 一致）
        for path in sorted(glob.glob(os.path.join(results, stage, "runs", "*.jsonl"))):
            cell, arm, rep = O.parse_name(path)
            if not (cell_model(cell) in MAIN_MODELS and cell.endswith("_ce_direct") and arm in MAIN_ARMS):
                continue
            if stage == "revision":
                in_revision.add((cell, arm))
            elif (cell, arm) in in_revision or arm != "agent15":
                continue
            units[f"main:{cell}"].append((arm, rep, path))
    in_review = set()
    for stage in ("review", "stage3", "original30"):
        for path in sorted(glob.glob(os.path.join(results, stage, "runs", "*.jsonl"))):
            cell, arm, rep = O.parse_name(path)
            if arm not in FIVE_ARMS:
                continue
            if stage == "review":
                in_review.add((cell, arm))
            elif cell_model(cell) not in REUSE_R0 or (cell, arm) in in_review:
                continue
            units[f"five:{cell}"].append((arm, rep, path))
    return dict(units)


def repair_costs(rec: dict) -> tuple[int, float] | None:
    """(tokens, USD) 的 Repair-only 成本；未进入修复（rounds_used = 0）或空 history 时返回 None。"""
    if not rec["history"] or rec["rounds_used"] < 1:
        return None
    u = rec.get("usage") or {}
    p, c = u.get("prompt_tokens", 0), u.get("completion_tokens", 0)
    return p + c, usd_cost(rec["model"], p, c)


def quantile(xs: list[float], q: float) -> float:
    """线性插值分位数（R type 7）。"""
    s = sorted(xs)
    pos = (len(s) - 1) * q
    lo = math.floor(pos)
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (pos - lo)


def grid_points(costs: list[float], digits: int) -> dict:
    """十分位 9 点 ∪ 5%–95% 分位间对数等距 9 点；B* 为 50% 分位。"""
    pts = {round(quantile(costs, q), digits) for q in DECILES}
    lo, hi = quantile(costs, LOG_LO), quantile(costs, LOG_HI)
    if lo > 0 and hi > lo:
        step = (math.log(hi) - math.log(lo)) / (N_LOG - 1)
        pts |= {round(math.exp(math.log(lo) + i * step), digits) for i in range(N_LOG)}
    return {"points": sorted(pts), "b_star": round(quantile(costs, 0.5), digits), "n": len(costs)}


def build_grid(results: str = O.RESULTS) -> dict:
    out = {}
    for unit, files in sorted(unit_files(results).items()):
        tok, usd = [], []
        for _, _, path in files:
            for rec in O.read_jsonl(path):
                c = repair_costs(rec)
                if c and c[0] > 0:
                    tok.append(c[0])
                    usd.append(c[1])
        if not tok:
            continue
        stages = {a: sorted({os.path.normpath(p).split(os.sep)[-3] for b, _, p in files if b == a})
                  for a in {a for a, _, _ in files}}
        out[unit] = {"arms": sorted(stages), "arm_stages": stages, "runs": len(files),
                     "tokens": grid_points(tok, 0), "usd": grid_points(usd, 6)}
    return out


def cmd_grid() -> None:
    if os.path.exists(GRID):
        sys.exit(f"{GRID} 已存在：网格已冻结，不得重生成")
    grid = build_grid()
    os.makedirs(os.path.dirname(GRID), exist_ok=True)
    with open(GRID, "w", encoding="utf-8", newline="\n") as f:
        json.dump(grid, f, ensure_ascii=False, indent=1, sort_keys=True)
    with open(GRID, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"{len(grid)} 个单元；SHA-256 {digest}")


# ---------------------------------------------------------------- analyze（协议冻结后实现，提交 bc74c9e 之后）

MAIN_PAIRS = (("agent15", "raw15"), ("agent15", "rag15"), ("rag15", "raw15"))
FIVE_PAIRS = (("hint", "raw"), ("rag", "raw"), ("rag", "hint"), ("raw", "blind"), ("agent", "rag"), ("rag2", "rag"))
N_BOOT, SEED = 10_000, 0
OUT_JSON = os.path.join(O.OUT, "cost_replay_stats.json")
OUT_MD = os.path.join(O.OUT, "cost_replay_stats.md")


def cap_of(arm: str) -> int:
    return 15 if arm.endswith("15") else 5


def load_rows(files: list[tuple[str, int, str]]) -> dict[str, dict[int, dict[str, dict]]]:
    """组 → 重复 → 题 → {passed, rounds, tokens, usd, missing, rewrite_usd}。空 history 记为失败、成本缺失。"""
    out = defaultdict(dict)
    for arm, rep, path in files:
        rows = {}
        rewrite_model = None
        summ = path[: -len(".jsonl")] + ".summary.json"
        if os.path.exists(summ):
            with open(summ, encoding="utf-8") as f:
                rewrite_model = json.load(f).get("rewrite_model")
        for rec in O.read_jsonl(path):
            missing = not rec["history"]
            c = repair_costs(rec) if not missing else None
            ru = rec.get("rewrite_usage") or {}
            rw = usd_cost(rewrite_model, ru.get("prompt_tokens", 0), ru.get("completion_tokens", 0)) \
                if rewrite_model and ru else 0.0
            rows[str(rec["id"])] = {"passed": bool(rec["passed"]) and not missing, "rounds": rec.get("rounds_used", 0),
                                    "tokens": c[0] if c else 0, "usd": c[1] if c else 0.0,
                                    "missing": missing, "rewrite_usd": rw}
        out[arm][rep] = rows
    return out


def y_matrix(reps: dict[int, dict[str, dict]], ids: list[str], points: list[float], dim: str):
    """(预算点, 题) 的 Σ_r Y_{i,r}(B)（整数，0..重复数）。"""
    import numpy as np
    y = np.zeros((len(points), len(ids)), dtype=np.int64)
    pts = np.asarray(points, dtype=float)
    for rows in reps.values():
        cost = np.asarray([rows[i][dim] if rows[i]["passed"] else np.nan for i in ids], dtype=float)  # NaN ≤ B 恒为假
        y += (cost[None, :] <= pts[:, None]).astype(np.int64)
    return y


def censored_share(reps: dict[int, dict[str, dict]], ids: list[str], points: list[float], dim: str,
                   cap: int, missing_as: str) -> list[float]:
    """用满上限、最终失败且累计成本 < B 的题占比（%）。缺失成本按 0 或按同组最大成本代入。"""
    vals = [r[dim] for rows in reps.values() for r in rows.values() if not r["missing"]]
    fill = 0.0 if missing_as == "zero" else max(vals or [0.0])
    out = []
    for b in points:
        n = k = 0
        for rows in reps.values():
            for i in ids:
                r = rows[i]
                n += 1
                cost = fill if r["missing"] else r[dim]
                k += (not r["passed"]) and (r["missing"] or r["rounds"] >= cap) and cost < b
        out.append(round(100 * k / n, 2))
    return out


def paired_curves(a: dict, b: dict, points: list[float], dim: str) -> dict:
    """组 a 减组 b 的 P(B) 差值（百分点）与按题 Bootstrap 95% 区间（与 extra_stats.bootstrap_ci 同法：
    10,000 次、取第 250 与第 9,750 个排序值；随机下标用 numpy PCG64(seed 0)，整数求和以保证跨平台一致）。"""
    import numpy as np
    ids = sorted(set.intersection(*(set(r) for r in a.values()), *(set(r) for r in b.values())), key=int)
    ra, rb = len(a), len(b)
    ya, yb = y_matrix(a, ids, points, dim), y_matrix(b, ids, points, dim)
    d = ya * rb - yb * ra                                   # 每题差值 × ra·rb，为整数
    scale = 100.0 / (ra * rb * len(ids))
    idx = np.random.Generator(np.random.PCG64(SEED)).integers(0, len(ids), size=(N_BOOT, len(ids)))
    boots = np.sort(d[:, idx].sum(axis=2), axis=1)          # (预算点, N_BOOT)
    lo, hi = boots[:, int(0.025 * N_BOOT)], boots[:, min(int(0.975 * N_BOOT), N_BOOT - 1)]
    return {"n_tasks": len(ids),
            "diff": [round(float(x) * scale, 2) for x in d.sum(axis=1)],
            "ci_lo": [round(float(x) * scale, 2) for x in lo],
            "ci_hi": [round(float(x) * scale, 2) for x in hi],
            "p_a": [round(100 * float(x) / (ra * len(ids)), 2) for x in ya.sum(axis=1)],
            "p_b": [round(100 * float(x) / (rb * len(ids)), 2) for x in yb.sum(axis=1)]}


def full_pipeline(reps: dict[int, dict[str, dict]], r0_usd: dict[str, float]) -> dict:
    """终点处每解一题的全流程 USD（修复 + 该题第 0 轮 + 查询改写），按重复取均值与 SD。"""
    vals = []
    for rows in reps.values():
        solved = sum(r["passed"] for r in rows.values())
        total = sum(r["usd"] + r["rewrite_usd"] + r0_usd.get(i, 0.0) for i, r in rows.items())
        if solved:
            vals.append(total / solved)
    if not vals:
        return {}
    mean = sum(vals) / len(vals)
    sd = (sum((v - mean) ** 2 for v in vals) / (len(vals) - 1)) ** 0.5 if len(vals) > 1 else 0.0
    return {"usd_per_solved_mean": round(mean, 6), "usd_per_solved_sd": round(sd, 6), "reps": len(vals)}


def r0_costs(cell: str, results: str = O.RESULTS) -> dict[str, float]:
    """该格第 0 轮每题的 USD（取数顺序同 review_stats.load_all：review 优先，其次 stage3、original30）。"""
    for stage in ("review", "stage3", "original30"):
        p = os.path.join(results, stage, "r0", f"{cell}_r0.jsonl")
        if os.path.exists(p):
            out = {}
            for rec in O.read_jsonl(p):
                u = rec.get("usage") or {}
                out[str(rec["id"])] = usd_cost(rec.get("model") or "", u.get("prompt_tokens", 0),
                                               u.get("completion_tokens", 0)) if rec.get("model") else 0.0
            return out
    return {}


def analyze_unit(unit: str, files: list, g: dict, results: str = O.RESULTS) -> dict:
    data = load_rows(files)
    pairs = MAIN_PAIRS if unit.startswith("main:") else FIVE_PAIRS
    cell = unit.split(":", 1)[1]
    r0 = r0_costs(cell, results)
    out = {"arm_stages": g["arm_stages"], "full_pipeline": {a: full_pipeline(data[a], r0) for a in sorted(data)},
           "missing": {a: sum(r["missing"] for rows in data[a].values() for r in rows.values()) for a in sorted(data)},
           "pairs": {}}
    for a, b in pairs:
        if a not in data or b not in data:
            continue
        key = f"{a}-{b}"
        out["pairs"][key] = {"cross_stage": g["arm_stages"][a] != g["arm_stages"][b]}
        for dim in ("tokens", "usd"):
            pts = g[dim]["points"]
            cur = paired_curves(data[a], data[b], pts, dim)
            bstar = pts.index(g[dim]["b_star"]) if g[dim]["b_star"] in pts else None
            cens = {arm: {m: censored_share(data[arm], sorted(data[arm][next(iter(data[arm]))], key=int), pts, dim,
                                            cap_of(arm), m) for m in ("zero", "max")} for arm in (a, b)}
            out["pairs"][key][dim] = {"points": pts, **cur, "censored": cens,
                                      "b_star_index": bstar}
    return out


def run_analysis(results: str = O.RESULTS) -> dict:
    with open(GRID, encoding="utf-8") as f:
        grid = json.load(f)
    units = unit_files(results)
    return {u: analyze_unit(u, units[u], grid[u], results) for u in sorted(grid)}


def _censored_cell(c: dict, i: int) -> str:
    """缺失成本按 0 代入的截尾占比；按同组最大成本代入时不同则写成「0 代入 / 最大值代入」。"""
    z, m = c["zero"][i], c["max"][i]
    return f"{z:.2f}" if z == m else f"{z:.2f} / {m:.2f}"


def _bstar_row(unit: str, key: str, dim: str, r: dict) -> str:
    i = r["b_star_index"]
    if i is None:
        return ""
    a, b = key.split("-")
    return (f"| {unit} | {key} | {dim} | {r['points'][i]} | {r['p_a'][i]:.2f} | {r['p_b'][i]:.2f} | "
            f"{r['diff'][i]:+.2f} [{r['ci_lo'][i]:+.2f}, {r['ci_hi'][i]:+.2f}] | "
            f"{_censored_cell(r['censored'][a], i)} | {_censored_cell(r['censored'][b], i)} |")


def write_markdown(res: dict, path: str = OUT_MD) -> None:
    L = ["# 等成本回放（C2，探索性、描述性）", "",
         "按 `docs/jss_audit/cost_analysis_protocol.md`（已冻结，提交 bc74c9e）。区间为按题 Bootstrap 95% 百分位区间，"
         "未做多重校正；不作显著性判定。", "",
         "## 预设读数点 B*（各单元成本中位数）", "",
         "截尾 a / 截尾 b：该组题次中用满调用上限、最终失败且累计成本 < B* 的占比（%，分母为该组全部题次 × 重复）。"
         "缺失成本按 0 代入；按同组最大成本代入结果不同时写成「0 代入 / 最大值代入」。", "",
         "| 单元 | 比较 | 维度 | B* | P_a | P_b | 差值 [95% CI] | 截尾 a | 截尾 b |",
         "|---|---|---|---|---|---|---|---|---|"]
    for unit in sorted(res):
        for key, pr in res[unit]["pairs"].items():
            for dim in ("tokens", "usd"):
                row = _bstar_row(unit + (" †" if pr["cross_stage"] else ""), key, dim, pr[dim])
                if row:
                    L.append(row)
    L += ["", "† 两组来自不同结果目录（可能跨操作系统，见审计报告 §八）。", "",
          "## 终点处每解一题的全流程 USD（补充）", "", "| 单元 | 组 | 均值 | SD |", "|---|---|---|---|"]
    for unit in sorted(res):
        for arm, v in res[unit]["full_pipeline"].items():
            if v:
                L.append(f"| {unit} | {arm} | {v['usd_per_solved_mean']:.4f} | {v['usd_per_solved_sd']:.4f} |")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")


def cmd_analyze() -> None:
    res = run_analysis()
    with open(OUT_JSON, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, ensure_ascii=False, indent=1, sort_keys=True)
    write_markdown(res)
    print(f"{len(res)} 个单元 → {OUT_JSON}")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("grid")
    sub.add_parser("analyze")
    a = ap.parse_args()
    if a.cmd == "grid":
        cmd_grid()
    else:
        cmd_analyze()


if __name__ == "__main__":
    main()
