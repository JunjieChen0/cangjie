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
