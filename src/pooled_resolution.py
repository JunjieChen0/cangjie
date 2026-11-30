"""置换检验分辨率对合并 Holm 的影响（事后敏感性分析，看过主结果之后补做，不改变主分析的判定）。

主分析的符号翻转检验用 10,000 次蒙特卡罗置换，p 值只能取 (b + 1) / 10,001，最小约 1.0e-4、次小约 2.0e-4。
合并 Holm（G / A / R 346 项、加族 B 358 项、六族 385 项）的阈值 α / m 落在这两个格点之间，
因此合并校正实际上只看 b 是否为 0。这里对同一批比较用三种 p 值重算各族内与合并 Holm：
  mc10k：主分析（10,000 次，复算并与已存结果核对）
  mc100k：100,000 次（robustness_checks 的 PCG64 实现）
  exact：精确枚举全部 2^n 种符号组合（差值放大为整数后做卷积，不抽样）

只读结果文件，不调用 API（须先运行 review_stats.py、revision_stats.py）：
  python src/pooled_resolution.py     # → results/stats/pooled_resolution.{md,json}
"""
from __future__ import annotations

import contextlib
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_stats as R  # noqa: E402
import revision_stats as V  # noqa: E402
import robustness_checks as RC  # noqa: E402
import stage3_stats as S  # noqa: E402
from extra_stats import fmt_p, holm  # noqa: E402
from stage3_stats import load_groups  # noqa: E402

ALPHA = 0.05
OUT = os.path.join(R.RESULTS, "stats")
METHODS = ("mc10k", "mc100k", "exact")
SCOPES = ("within", "gar", "garb", "all")
SCOPE_FAMILIES = {"gar": ("G", "A", "R"), "garb": ("G", "A", "R", "B"),
                  "all": ("G", "A", "R", "B", "I", "I-explore")}
SCOPE_LABEL = {"within": "族内", "gar": "G/A/R 合并", "garb": "G/A/R/B 合并", "all": "六族合并"}


def exact_sign_flip_p(diffs: list[float]) -> float:
    """双侧符号翻转检验的精确 p 值：P(|Σ s_i d_i| ≥ |Σ d_i|)，s_i 独立等概率取 ±1。"""
    scaled = [round(d * RC.SCALE) for d in diffs]
    if any(abs(d * RC.SCALE - s) > 1e-6 for d, s in zip(diffs, scaled)):
        raise ValueError("差值不是 1/60 的整数倍，不能精确放大")
    v = [abs(s) for s in scaled if s != 0]
    obs = abs(sum(s for s in scaled if s != 0))
    if obs == 0:
        return 1.0
    total = sum(v)
    dist = np.zeros(2 * total + 1)
    dist[total] = 1.0
    for x in v:
        dist = 0.5 * (np.roll(dist, x) + np.roll(dist, -x))
    sums = np.arange(-total, total + 1)
    return float(min(1.0, dist[np.abs(sums) >= obs].sum()))


@contextlib.contextmanager
def permutation_test(fn):
    """在 review_stats、stage3_stats 与 revision_stats 中临时换用指定的检验函数。"""
    old = S.sign_flip_p, R.sign_flip_p, V.sign_flip_p
    S.sign_flip_p = R.sign_flip_p = V.sign_flip_p = fn
    try:
        yield
    finally:
        S.sign_flip_p, R.sign_flip_p, V.sign_flip_p = old


def _key(r: dict) -> tuple:
    return (r["family"], r["model"], r.get("ds", V.CELL[0]), r.get("prompt", V.CELL[1]),
            r.get("a", r.get("id", "interaction")), r.get("b", ""))


def collect(groups: dict, g_b: dict) -> list[dict]:
    """G / A / R 比较、两个交互族与族 B 的全部检验，各带原始 p。"""
    rows = [{"key": _key(r), "family": r["family"], "n": r["n"], "diff": r["diff"], "p": r["p"]}
            for r in R.run_families(groups)]
    rows += [{"key": _key(r), "family": r["family"], "n": r["n"], "diff": r["interaction"], "p": r["p"]}
             for r in R.interaction(groups)]
    rows += [{"key": _key({**r, "family": "B"}), "family": "B", "n": r["n"], "diff": r["diff"], "p": r["p"]}
             for r in V.b_compare(g_b)]
    return rows


def adjust(rows: list[dict]) -> dict[str, list[float]]:
    """各族内 Holm 与三种合并 Holm；不在某合并范围内的检验记为 None。"""
    out = {s: [None] * len(rows) for s in SCOPES}
    for fam in {r["family"] for r in rows}:
        idx = [i for i, r in enumerate(rows) if r["family"] == fam]
        for i, ph in zip(idx, holm([rows[i]["p"] for i in idx])):
            out["within"][i] = ph
    for scope, fams in SCOPE_FAMILIES.items():
        idx = [i for i, r in enumerate(rows) if r["family"] in fams]
        for i, ph in zip(idx, holm([rows[i]["p"] for i in idx])):
            out[scope][i] = ph
    return out


def check_against_stored(rows: list[dict]) -> None:
    """复算的 10,000 次 p 值必须与 review_stats.json、revision_stats.json 中已存的主分析一致。"""
    with open(os.path.join(OUT, "review_stats.json"), encoding="utf-8") as f:
        rs = json.load(f)
    with open(os.path.join(OUT, "revision_stats.json"), encoding="utf-8") as f:
        vs = json.load(f)
    stored = [r["p"] for r in rs["comparisons"]] + [r["p"] for r in rs["interaction"]] + \
             [r["p"] for r in vs["family_b"]]
    if len(stored) != len(rows) or any(abs(a - r["p"]) > 1e-12 for a, r in zip(stored, rows)):
        raise RuntimeError("复算的 10,000 次 p 值与已存主分析不一致")


def run() -> dict:
    review, olds = R.bases(False)
    groups = R.load_all(review, olds, S.N_TASKS)
    g_b, _ = V.family_b(load_groups(V.REV), groups)
    fns = {"mc10k": S.sign_flip_p, "mc100k": RC.sign_flip_p_hi, "exact": exact_sign_flip_p}
    per = {}
    for name in METHODS:
        with permutation_test(fns[name]):
            rows = collect(groups, g_b)
        per[name] = {"rows": rows, "adj": adjust(rows)}
    base = per["mc10k"]["rows"]
    check_against_stored(base)
    for name in METHODS[1:]:
        if [r["key"] for r in per[name]["rows"]] != [r["key"] for r in base]:
            raise RuntimeError(f"{name} 的比较顺序与主分析不一致")
    return summarize(per)


def summarize(per: dict) -> dict:
    base = per["mc10k"]["rows"]
    fams = list(dict.fromkeys(r["family"] for r in base))
    counts = {m: {s: {f: sum(1 for i, r in enumerate(base) if r["family"] == f
                             and per[m]["adj"][s][i] is not None and per[m]["adj"][s][i] < ALPHA)
                      for f in fams} for s in SCOPES} for m in METHODS}
    changed = []
    for i, r in enumerate(base):
        sig = {m: {s: None if per[m]["adj"][s][i] is None else per[m]["adj"][s][i] < ALPHA for s in SCOPES}
               for m in METHODS}
        if any(sig[m] != sig["mc10k"] for m in METHODS[1:]):
            changed.append({"key": list(r["key"]), "n": r["n"], "diff": r["diff"],
                            "p": {m: per[m]["rows"][i]["p"] for m in METHODS},
                            "p_holm": {m: {s: per[m]["adj"][s][i] for s in SCOPES} for m in METHODS}})
    n_scope = {s: sum(1 for x in per["mc10k"]["adj"][s] if x is not None) for s in SCOPES if s != "within"}
    return {"alpha": ALPHA, "n_tests": len(base), "n_scope": n_scope, "families": fams,
            "min_p": {m: min(r["p"] for r in per[m]["rows"]) for m in METHODS},
            "n_at_floor_10k": sum(1 for r in base if r["p"] <= 1 / (S.N_PERM + 1) + 1e-15),
            "counts": counts, "changed": changed}


def _label(key: list) -> str:
    fam, model, ds, prompt, a, b = key
    return f"{fam} {model} {ds} {prompt} {a}" + (f" vs {b}" if b else "")


def write_markdown(res: dict, path: str) -> None:
    L = ["# 置换分辨率与合并 Holm（自动生成）", "",
         "事后敏感性分析，不改变主分析的判定。三种 p 值：mc10k（主分析，10,000 次）、mc100k（100,000 次）、"
         "exact（精确枚举）。", "",
         f"共 {res['n_tests']} 个检验；合并范围的检验数："
         + "、".join(f"{SCOPE_LABEL[s]} {n}" for s, n in res["n_scope"].items())
         + f"。10,000 次置换下 p 取到下限 1/10,001 的检验 {res['n_at_floor_10k']} 个。", "",
         "## 各族显著数（α = 0.05）", "",
         "| p 值 | 校正范围 | " + " | ".join(res["families"]) + " |",
         "|---|---|" + "---|" * len(res["families"])]
    for m in METHODS:
        for s in SCOPES:
            c = res["counts"][m][s]
            L.append(f"| {m} | {SCOPE_LABEL[s]} | " + " | ".join(str(c[f]) for f in res["families"]) + " |")
    L += ["", "## 显著性随 p 值精度改变的检验", "",
          "| 检验 | n | 差值 | p（10k / 100k / 精确） | " + " | ".join(SCOPE_LABEL[s] for s in SCOPES) + " |",
          "|---|---|---|---|" + "---|" * len(SCOPES)]
    for c in res["changed"]:
        cells = [" / ".join("—" if c["p_holm"][m][s] is None else fmt_p(c["p_holm"][m][s]) for m in METHODS)
                 for s in SCOPES]
        L.append(f"| {_label(c['key'])} | {c['n']} | {c['diff']:+.2f} | "
                 + " / ".join(f"{c['p'][m]:.2e}" for m in METHODS) + " | " + " | ".join(cells) + " |")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def main():
    res = run()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "pooled_resolution.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    write_markdown(res, os.path.join(OUT, "pooled_resolution.md"))
    print(f"{res['n_tests']} 个检验，显著性改变 {len(res['changed'])} 个 → results/stats/pooled_resolution.md")


if __name__ == "__main__":
    main()
