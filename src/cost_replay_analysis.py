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


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("grid")
    a = ap.parse_args()
    if a.cmd == "grid":
        cmd_grid()


if __name__ == "__main__":
    main()
