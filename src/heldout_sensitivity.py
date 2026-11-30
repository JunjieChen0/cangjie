"""留出测试的事后敏感性分析（看过主结果之后补做，不改变 heldout_stats 的主判定）。

1. 去重：主分析把第 0 轮通过题次按行计数，包括各修复组文件中 rounds_used = 0 的复制行，
   并纳入 original30 目录里 Kimi or_direct 的早期批次。这里第 0 轮只取 r0/ 文件（每个初始程序一次），
   并去掉 original30 中的 Kimi 批次（九模型矩阵使用 review 目录的批次）。
2. blind 对照：比较 blind（修复轮不接触测试与报错输出）与接触测试反馈各组的修复通过的留出失败率。

两项都用与主分析相同的按题整群 bootstrap（seed 0，10,000 次）。只读 results/heldout/rows.jsonl，不调用 API：
  python src/heldout_sensitivity.py     # → results/stats/heldout_sensitivity.{md,json}
"""
from __future__ import annotations

import json
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from heldout_eval import AMBIGUOUS, N_BOOT, ROWS, SEED, fb_of  # noqa: E402
from data import ROOT  # noqa: E402

OUT = os.path.join(ROOT, "results", "stats", "heldout_sensitivity")
EARLY_KIMI = "original30/runs/kimik31p_or_direct_", "original30/r0/kimik31p_or_direct_r0"
TEST_FEEDBACK = ("raw", "hint", "rag", "rag2", "agent", "agent15")


def is_early_kimi(row: dict) -> bool:
    return row["file"].startswith(EARLY_KIMI)


def split_dedup(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    """(修复通过题次, 去重后的第 0 轮通过题次)；第 0 轮只取 r0/ 文件。"""
    keep = [r for r in rows if r["O"] and not is_early_kimi(r)]
    repaired = [r for r in keep if r["rounds_used"] >= 1 and "/runs/" in r["file"]]
    initial = [r for r in keep if "/r0/" in r["file"]]
    return repaired, initial


def _rate(rows: list[dict], w: dict | None = None) -> tuple[float, int, int]:
    n = f = 0
    for r in rows:
        k = 1 if w is None else w.get(r["id"], 0)
        n += k
        f += k * (not r["H"])
    return (100 * f / n if n else float("nan")), f, n


def rate_diff(a: list[dict], b: list[dict]) -> dict:
    """a、b 两组留出失败率之差（百分点）与按题整群 bootstrap 95% 区间。"""
    ra, fa, na = _rate(a)
    rb, fb, nb = _rate(b)
    ids = sorted({r["id"] for r in a} | {r["id"] for r in b})
    rng = random.Random(SEED)
    boots = []
    for _ in range(N_BOOT):
        w: dict[int, int] = defaultdict(int)
        for _ in ids:
            w[rng.choice(ids)] += 1
        d = _rate(a, w)[0] - _rate(b, w)[0]
        if d == d:
            boots.append(d)
    boots.sort()
    return {"a_fail": fa, "a_n": na, "a_pct": round(ra, 2), "b_fail": fb, "b_n": nb, "b_pct": round(rb, 2),
            "diff_pp": round(ra - rb, 2), "ci_lo": round(boots[int(0.025 * len(boots))], 2),
            "ci_hi": round(boots[min(int(0.975 * len(boots)), len(boots) - 1)], 2)}


def comparisons(rows: list[dict]) -> dict:
    repaired, initial = split_dedup(rows)
    blind = [r for r in repaired if fb_of(r) == "blind"]
    tested = [r for r in repaired if fb_of(r) in TEST_FEEDBACK]
    return {"dedup_repaired_vs_initial": rate_diff(repaired, initial),
            "tested_vs_blind": rate_diff(tested, blind),
            "tested_vs_initial": rate_diff(tested, initial),
            "blind_vs_initial": rate_diff(blind, initial)}


def run(rows: list[dict]) -> dict:
    return {"n_rows": len(rows), "early_kimi_rows": sum(map(is_early_kimi, rows)),
            "initial_files": len({r["file"] for r in rows if "/r0/" in r["file"] and not is_early_kimi(r)}),
            "all_tasks": comparisons(rows),
            "drop_ambiguous": comparisons([r for r in rows if r["id"] not in AMBIGUOUS]),
            "ambiguous": sorted(AMBIGUOUS), "n_boot": N_BOOT, "seed": SEED}


def _line(name: str, a: str, b: str, d: dict) -> str:
    return (f"| {name} | {a} {d['a_pct']}%（{d['a_fail']}/{d['a_n']}） | {b} {d['b_pct']}%（{d['b_fail']}/{d['b_n']}） | "
            f"{d['diff_pp']:+.2f} [{d['ci_lo']:+.2f}, {d['ci_hi']:+.2f}] |")


def _table(c: dict) -> list[str]:
    return ["| 比较 | 第一组 | 第二组 | 差值（百分点）[95% CI] |", "|---|---|---|---|",
            _line("修复通过 vs 去重后的第 0 轮通过", "修复", "第 0 轮", c["dedup_repaired_vs_initial"]),
            _line("接触测试反馈的修复 vs blind 修复", "测试反馈组", "blind", c["tested_vs_blind"]),
            _line("接触测试反馈的修复 vs 去重后的第 0 轮", "测试反馈组", "第 0 轮", c["tested_vs_initial"]),
            _line("blind 修复 vs 去重后的第 0 轮", "blind", "第 0 轮", c["blind_vs_initial"]), ""]


def render(res: dict) -> str:
    return "\n".join([
        "# 留出测试的事后敏感性分析（自动生成）", "",
        f"共 {res['n_rows']:,} 行；去掉 original30 中 Kimi or_direct 早期批次 {res['early_kimi_rows']} 行；"
        f"第 0 轮只取 {res['initial_files']} 个 r0 文件。区间为按题整群 bootstrap 95% 区间"
        f"（seed {res['seed']}，{res['n_boot']:,} 次）。测试反馈组 = {', '.join(TEST_FEEDBACK)}。", "",
        "## 全部题", "", *_table(res["all_tasks"]),
        f"## 去掉边界有歧义的题（{', '.join(map(str, res['ambiguous']))}，同 heldout_stats）", "",
        *_table(res["drop_ambiguous"])])


def main():
    with open(ROWS, encoding="utf-8") as f:
        rows = [json.loads(x) for x in f if x.strip()]
    res = run(rows)
    with open(OUT + ".json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    with open(OUT + ".md", "w", encoding="utf-8", newline="\n") as f:
        f.write(render(res))
    print(render(res))


if __name__ == "__main__":
    main()
