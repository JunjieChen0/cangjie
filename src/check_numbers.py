"""核对文档中的统计数字是否都能在 results/stats/*_stats.json 中找到。

用法：
  python src/check_numbers.py docs/实验汇总报告.md paper/main.tex

检查四类数字（其余数字不检查）：
- 带正负号的两位小数：差值与 95% CI（+16.67、−3.33、[+7.78, +26.67]），以及各组相对第 0 轮的提升（R5 均值 − R0）；
- 「均值 ± SD」：R5 均值 ± 标准差（44.44 ± 7.70，可带 %）；
- 4 位小数：p、p(Holm) 与逐次重复 McNemar p 值（0.0192）；「<0.0001」不检查；
- 美元金额（$139.30、$1,234.56）：须出自 token_cost_stats.json。
找不到出处的数字连同行号列出，退出码为 1。来自其他实验（如第 2 阶段、pass@6）的数字也会被列出，需人工确认。
只支持纯文本（.md、.tex、.txt）；Word 文档请先另存为纯文本。
"""
import argparse
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIGNED = re.compile(r"(?<![\w.])([+\-−])(\d+\.\d{2})(?!\d)")
MEAN_SD = re.compile(r"(?<![\d.])(\d+\.\d{2})%?\s*±\s*(\d+\.\d{2})(?!\d)")
P_VALUE = re.compile(r"(?<![\d.<])0\.\d{4}(?!\d)")
DOLLAR = re.compile(r"\$\s?(\d[\d,]*\.\d{2})(?!\d)")


def known_values(stats: list[dict]) -> dict[str, set]:
    """从统计 json 中收集可引用的数值：带号差值/CI、(均值, SD) 对、p 值。"""
    signed, mean_sd, p, usd = set(), set(), set(), set()
    for s in stats:
        for r in s.get("summary", []):
            mean_sd.add((round(r["r5_mean"], 2), round(r["r5_sd"], 2)))
            for k in ("r0", "r0_rep1"):                                         # 相对第 0 轮的提升（共享值与重评值）
                if k in r:
                    signed.add(round(round(r["r5_mean"], 2) - round(r[k], 2), 2))
        for r in s.get("feedback", []):                                        # rounds10_stats.json
            for m, sd in (("r5_mean", "r5_sd"), ("r10_mean", "r10_sd")):
                mean_sd.add((round(r[m], 2), round(r[sd], 2)))
                signed.add(round(round(r[m], 2) - round(r["r0"], 2), 2))
            signed.update(round(g, 2) for g in r.get("gains", []))             # 逐轮增量
        for r in s.get("summary", []) + s.get("feedback", []):                 # 4 位小数的成本（美元）
            p.update(round(r[k], 4) for k in ("usd_per_pass", "usd_per_solve_with_r0") if r.get(k) is not None)
        for r in s.get("comparisons", []) + s.get("sensitivity_excl_flaky", []) + s.get("comparisons_r10", []):
            signed.update(round(r[k], 2) for k in ("diff", "ci_lo", "ci_hi") if k in r)
            p.update(round(x, 4) for x in [r.get("p"), r.get("p_holm"), *r.get("mcnemar_per_rep", [])]
                     if x is not None)
        for v in s.get("holm_variants", []):
            p.update(round(x, 4) for x in (v.get("p_holm_informative"), v.get("p_holm_by_type")) if x is not None)
        for r in map(_at_b_star, _ci_rows(s)):  # 其余带 CI 的结果：族 B、敏感性、留出测试、天花板检验、等成本回放（B*）等
            signed.update(round(r[k], 2) for k in ("diff", "diff_pp", "interaction", "ci_lo", "ci_hi") if _num(r.get(k)))
            p.update(round(r[k], 4) for k in ("p", "p_holm", "p_holm_all", "p_holm_merged") if _num(r.get(k)))
        usd.update(round(r["usd"], 2) for r in s.get("token_cost", []))          # token_cost_stats.json
        usd.update(round(v[k], 2) for v in s.get("usd_prices", {}).values() for k in ("input", "output"))
        p.update(round(v[k], 4) for v in s.get("usd_prices", {}).values() for k in ("input", "output"))  # 4 位小数单价
    return {"signed": signed, "mean_sd": mean_sd, "p": p, "usd": usd}


def _num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _at_b_star(r: dict) -> dict:
    """等成本回放（cost_replay_stats.json）的曲线字段只取 B* 处的值；正文只引用 B*，整条曲线会造成误匹配。"""
    i = r.get("b_star_index")
    if not isinstance(i, int):
        return r
    return {k: (v[i] if isinstance(v, list) and len(v) > i else v) for k, v in r.items()}


def _ci_rows(obj) -> list[dict]:
    """递归找出所有带 ci_lo 或 p_holm 字段的字典（含嵌套在列表、字典中的）。"""
    if isinstance(obj, list):
        return [r for x in obj for r in _ci_rows(x)]
    if not isinstance(obj, dict):
        return []
    return ([obj] if "ci_lo" in obj or "p_holm" in obj else []) + [r for v in obj.values() for r in _ci_rows(v)]


def check_text(text: str, known: dict[str, set]) -> list[tuple[int, str]]:
    """返回找不到出处的数字 [(行号, 原文)]，按出现顺序。"""
    bad = []
    for no, line in enumerate(text.splitlines(), 1):
        found = []
        for m in SIGNED.finditer(line):
            v = float(m.group(2)) * (-1 if m.group(1) in "-−" else 1)
            if round(v, 2) not in known["signed"]:
                found.append((m.start(), m.group(0)))
        for m in MEAN_SD.finditer(line):
            if (float(m.group(1)), float(m.group(2))) not in known["mean_sd"]:
                found.append((m.start(), f"{m.group(1)} ± {m.group(2)}"))
        for m in P_VALUE.finditer(line):
            if round(float(m.group(0)), 4) not in known["p"]:
                found.append((m.start(), m.group(0)))
        for m in DOLLAR.finditer(line):
            if round(float(m.group(1).replace(",", "")), 2) not in known.get("usd", set()):
                found.append((m.start(), m.group(0)))
        bad +=[(no, tok) for _, tok in sorted(found)]
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("docs", nargs="+", help="要检查的文档（.md / .tex / .txt）")
    ap.add_argument("--stats", nargs="*", help="统计 json（默认 results/stats/*_stats.json 与 posthoc_checks.json）")
    args = ap.parse_args()
    paths = args.stats or (sorted(glob.glob(os.path.join(ROOT, "results", "stats", "*_stats.json")))
                           + [os.path.join(ROOT, "results", "stats", "posthoc_checks.json")])
    stats = []
    for p in paths:
        with open(p, encoding="utf-8") as f:
            stats.append(json.load(f))
    known = known_values(stats)
    n_bad = 0
    for doc in args.docs:
        if doc.lower().endswith(".docx"):
            sys.exit(f"{doc}：不支持 Word 文档，请先另存为纯文本")
        with open(doc, encoding="utf-8") as f:
            bad = check_text(f.read(), known)
        n_bad += len(bad)
        print(f"{doc}：{len(bad)} 个数字在统计文件中找不到")
        for no, tok in bad:
            print(f"  第 {no} 行：{tok}")
    sys.exit(1 if n_bad else 0)


if __name__ == "__main__":
    main()
