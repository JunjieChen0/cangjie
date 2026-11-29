import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import cost_replay_analysis as C  # noqa: E402


def test_quantile_matches_linear_interpolation():
    xs = [1, 2, 3, 4]
    assert C.quantile(xs, 0) == 1 and C.quantile(xs, 1) == 4
    assert C.quantile(xs, 0.5) == 2.5
    assert abs(C.quantile(xs, 0.1) - 1.3) < 1e-12


def test_grid_points_union_of_deciles_and_log_scale():
    g = C.grid_points([float(i) for i in range(1, 101)], 2)
    assert g["n"] == 100 and g["b_star"] == 50.5
    assert len(g["points"]) == len(set(g["points"])) and g["points"] == sorted(g["points"])
    assert 10.9 in g["points"]                                   # 10% 分位
    assert min(g["points"]) == round(C.quantile(list(range(1, 101)), 0.05), 2)


def test_repair_costs_skip_round0_and_empty():
    rec = {"history": [{}], "rounds_used": 0, "usage": {"prompt_tokens": 5, "completion_tokens": 5}, "model": "u2-flash"}
    assert C.repair_costs(rec) is None
    assert C.repair_costs({"history": [], "rounds_used": 0}) is None
    rec = {"history": [{}, {}], "rounds_used": 1, "usage": {"prompt_tokens": 1_000_000, "completion_tokens": 0},
           "model": "u2-flash"}
    tok, usd = C.repair_costs(rec)
    assert tok == 1_000_000 and abs(usd - 1.0 / 6.67) < 1e-12   # u2-flash 输入 1 元 / 百万


def _touch(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").close()


def test_unit_files_source_rules(tmp_path):
    b = str(tmp_path)
    for rel in ("revision/runs/ds_v41f_ce_direct_raw15_rep1.jsonl",
                "review/runs/ds_v41f_ce_direct_agent15_rep1.jsonl",      # 主单元的 agent15 取自 review
                "review/runs/ds_v41f_ce_direct_raw_rep1.jsonl",          # 主单元不收 raw
                "review/runs/gpt6l_ce_direct_agent15_rep1.jsonl",        # revision 已有时不取 review
                "revision/runs/gpt6l_ce_direct_agent15_rep1.jsonl",
                "stage3/runs/ds_v41f_ce_direct_rag_rep1.jsonl",          # REUSE_R0 且 review 中没有 → 取 stage3
                "stage3/runs/ds_v41f_ce_direct_raw_rep1.jsonl",          # review 已有 → 不取
                "stage3/runs/kimik31p_ce_direct_rag_rep1.jsonl",         # 非 REUSE_R0 → 不取
                "review/runs/glm53f_ce_direct_rag_co_rep1.jsonl"):       # compile-only → 不取
        _touch(os.path.join(b, rel))
    u = C.unit_files(b)
    norm = {k: sorted((a, os.path.normpath(p).split(os.sep)[-3]) for a, _, p in v) for k, v in u.items()}
    assert norm == {
        "main:ds_v41f_ce_direct": [("agent15", "review"), ("raw15", "revision")],
        "main:gpt6l_ce_direct": [("agent15", "revision")],
        "five:ds_v41f_ce_direct": [("rag", "stage3"), ("raw", "review")],
    }


def _r(passed, rounds, tokens, missing=False):
    return {"passed": passed, "rounds": rounds, "tokens": tokens, "usd": tokens / 1e6, "missing": missing,
            "rewrite_usd": 0.0}


def test_paired_curves_counts_success_only_within_budget():
    # 两题、各 1 次重复。a：题 1 花 10 通过、题 2 花 30 通过；b：题 1 花 20 通过、题 2 失败
    a = {1: {"1": _r(True, 1, 10), "2": _r(True, 2, 30)}}
    b = {1: {"1": _r(True, 1, 20), "2": _r(False, 5, 50)}}
    out = C.paired_curves(a, b, [5, 15, 25, 100], "tokens")
    assert out["n_tasks"] == 2
    assert out["p_a"] == [0.0, 50.0, 50.0, 100.0] and out["p_b"] == [0.0, 0.0, 50.0, 50.0]
    assert out["diff"] == [0.0, 50.0, 0.0, 50.0]
    assert all(lo <= d <= hi for d, lo, hi in zip(out["diff"], out["ci_lo"], out["ci_hi"]))


def test_paired_curves_round0_pass_counts_at_any_budget():
    a = {1: {"1": _r(True, 0, 0)}, 2: {"1": _r(False, 5, 9)}}
    b = {1: {"1": _r(False, 5, 9)}, 2: {"1": _r(False, 5, 9)}}
    out = C.paired_curves(a, b, [0], "tokens")
    assert out["p_a"] == [50.0] and out["diff"] == [50.0]


def test_censored_share_uses_cap_and_missing_fill():
    reps = {1: {"1": _r(False, 5, 10), "2": _r(False, 3, 10), "3": _r(False, 0, 0, missing=True),
                "4": _r(True, 1, 10)}}
    ids = ["1", "2", "3", "4"]
    # 题 1 用满上限且 10 < 20 → 截尾；题 2 未用满；题 3 缺失：按 0 代入算截尾，按最大值（10）代入 10 < 20 也算
    assert C.censored_share(reps, ids, [20], "tokens", 5, "zero") == [50.0]
    assert C.censored_share(reps, ids, [10], "tokens", 5, "zero") == [25.0]     # 只有缺失题（0 < 10）
    assert C.censored_share(reps, ids, [10], "tokens", 5, "max") == [0.0]


def test_infinite_budget_equals_final_pass_rate():
    a = {1: {"1": _r(True, 2, 10), "2": _r(False, 5, 99)}}
    b = {1: {"1": _r(False, 5, 99), "2": _r(False, 5, 99)}}
    out = C.paired_curves(a, b, [float("inf")], "tokens")
    assert out["p_a"] == [50.0] and out["p_b"] == [0.0]


import marginal_gain_analysis as M  # noqa: E402


def _rec(passed, rounds, lens=None, tokens=100):
    h = [{"code": "x" * (lens[i] if lens else 1), "feedback": ""} for i in range(rounds + 1)]
    return {"passed": passed, "rounds_used": rounds, "history": h,
            "usage": {"prompt_tokens": tokens, "completion_tokens": 0}, "model": "u2-flash"}


def test_curve_and_gains_definitions():
    recs = [_rec(True, 0), _rec(True, 1), _rec(True, 3), _rec(False, 5)]
    p = M.curve(recs, 4, 5)
    assert p == [25.0, 50.0, 50.0, 75.0, 75.0, 75.0]
    g = M.gains(p)
    assert g["delta"] == [25.0, 0.0, 25.0, 0.0, 0.0]
    assert g["G"][1] == 0.5 and g["G"][3] == 1.0
    assert g["H"][0] == round(25 / 75, 4)
    assert g["segments"] == {"first3": 1.0, "r4_5": 0.0}
    assert M.gains([10.0, 10.0])["segments"] is None          # P_K = P_0 → N/A


def test_cost_curve_exact_after_stop_and_bounds_before():
    # 一题 2 次调用、总成本 100；前缀长度：第 1 次 = 轮 0 的 30，第 2 次 = 30 + 10 = 40
    r = _rec(False, 2, lens=[30, 10, 5], tokens=100)
    assert M.prefix_lengths(r["history"]) == [30, 40]
    c = M.cost_curve([r], 3, lambda x: 100)
    assert c["lo"] == [0.0, 0.0, 100.0, 100.0] and c["hi"] == [100.0] * 4
    assert c["est"][1] == round(100 * 30 / 70, 6) and c["est"][2] == 100.0
