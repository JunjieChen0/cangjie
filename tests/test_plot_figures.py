import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import plot_figures as F  # noqa: E402


def test_curve_band_mean_and_sd():
    reps = {1: {"curve": [10.0, 20.0]}, 2: {"curve": [10.0, 30.0]}, 3: {"curve": [10.0, 40.0]}}
    mean, sd = F.curve_band(reps)
    assert mean == [10.0, 30.0] and sd == [0.0, 10.0]
    assert F.curve_band({1: {"curve": [5.0, 6.0]}}) == ([5.0, 6.0], [0.0, 0.0])


def test_run_cost_adds_shared_r0_to_mean_repair_cost():
    reps = {1: {"tokens": (1_000_000, 0)}, 2: {"tokens": (3_000_000, 2_000_000)}}
    # doubao 0.2 / 2.0 元每百万：输入 1M(R0) + 平均 2M，输出 0 + 平均 1M；按 6.67 元/美元折算
    assert abs(F.run_cost(reps, (1_000_000, 0), "doubao_mini") - (3 * 0.2 + 1 * 2.0) / 6.67) < 1e-9
    # DeepSeek 取高峰价 2 / 8
    assert abs(F.run_cost({1: {"tokens": (1_000_000, 1_000_000)}}, (0, 0), "ds_v41f") - 10.0 / 6.67) < 1e-9


def test_budget15_series_uses_main_analysis_rows_only():
    summary = [{"model": "gpt6l", "feedback": "raw15", "source": "MyUSAPI", "curve_mean": [1.0, 2.0], "r5_mean": 2.0},
               {"model": "gpt6l", "feedback": "raw", "source": "MyUSAPI", "curve_mean": [1.0], "r5_mean": 59.12},
               {"model": "gpt6l", "feedback": "raw", "source": "AMR", "curve_mean": [1.0], "r5_mean": 59.52},
               {"model": "ds_v41f", "feedback": "agent15", "source": "", "curve_mean": [3.0], "r5_mean": 3.0},
               {"model": "kimik31p", "feedback": "raw15", "source": "", "curve_mean": [9.0], "r5_mean": 9.0}]
    out = F.budget15_series(summary)
    assert set(out) == {"doubao21l", "ds_v41f", "gpt6l"}
    assert out["gpt6l"] == {"curves": {"raw15": [1.0, 2.0]}, "endpoints": {"raw": 59.12}}
    assert out["ds_v41f"]["curves"] == {"agent15": [3.0]}


def test_merge_small_categories_into_other():
    cats = {str(i): "foreign_syntax" for i in range(10)} | {"a": "timeout", "b": "test_failure"}
    out = F.merge_small_categories(cats)
    assert out["0"] == "foreign_syntax" and out["a"] == out["b"] == "other"


def test_error_repair_rates_by_category():
    cats = {"0": "foreign_syntax", "1": "foreign_syntax", "2": "test_failure"}
    reps = {1: {"passed": {"0": True, "1": False, "2": True}}, 2: {"passed": {"0": True, "1": True, "2": False}}}
    out = F.error_repair_rates(cats, reps)
    assert out["foreign_syntax"][:2] == (2, 75.0)
    assert out["test_failure"][:2] == (1, 50.0)


def _replay_unit(p_agent, p_raw, p_rag, points, b_idx=1):
    def pair(a, b):
        return {m: {"points": points, "p_a": a, "p_b": b, "b_star_index": b_idx,
                    "diff": [x - y for x, y in zip(a, b)], "ci_lo": [0.0] * len(a), "ci_hi": [1.0] * len(a)}
                for m in ("tokens", "usd")}
    return {"pairs": {"agent15-raw15": pair(p_agent, p_raw), "agent15-rag15": pair(p_agent, p_rag),
                      "rag15-raw15": pair(p_rag, p_raw)}}


def test_cost_replay_series_extracts_arms_and_b_star():
    pts = [1.0, 2.0, 3.0]
    replay = {"main:m_ce_direct": _replay_unit([1, 2, 3], [0, 1, 1], [1, 1, 2], pts)}
    grid = {"main:m_ce_direct": {"tokens": {"b_star": 2.0}, "usd": {"b_star": 2.0}}}
    s = F.cost_replay_series(replay, grid, "main:m_ce_direct", "usd", n_points=3)
    assert s["points"] == pts and s["b_star"] == 2.0
    assert s["arms"] == {"raw15": [0, 1, 1], "rag15": [1, 1, 2], "agent15": [1, 2, 3]}
    assert s["diff"]["agent15-raw15"] == ([1, 1, 2], [0.0] * 3, [1.0] * 3)


def test_cost_replay_series_rejects_inconsistent_inputs():
    import pytest
    pts = [1.0, 2.0, 3.0]
    grid = {"u": {"usd": {"b_star": 2.0}}}
    bad = _replay_unit([1, 2, 3], [0, 1, 1], [1, 1, 2], pts)
    bad["pairs"]["rag15-raw15"]["usd"]["p_a"] = [9, 9, 9]           # rag15 两处取值不一致
    with pytest.raises(ValueError):
        F.cost_replay_series({"u": bad}, grid, "u", "usd", n_points=3)
    dec = _replay_unit([1, 3, 2], [0, 1, 1], [1, 1, 2], pts)          # 曲线下降
    with pytest.raises(ValueError):
        F.cost_replay_series({"u": dec}, grid, "u", "usd", n_points=3)
    off = _replay_unit([1, 2, 3], [0, 1, 1], [1, 1, 2], pts, b_idx=0)  # b_star_index 与网格 B* 不符
    with pytest.raises(ValueError):
        F.cost_replay_series({"u": off}, grid, "u", "usd", n_points=3)
