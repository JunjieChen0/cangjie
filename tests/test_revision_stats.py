import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import revision_stats as V  # noqa: E402


def _rep(passed: dict) -> dict:
    return {"passed": passed}


def test_served_class_treats_unversioned_coding_plan_ids_as_same():
    same = V.SAME_MODEL_IDS["ds_v41f"]
    assert V.served_class([], same) == "none"
    assert V.served_class(["deepseek-v4-1-flash"], same) == "same"
    assert V.served_class(["deepseek-v4-1-flash-261017"], same) == "same"
    assert V.served_class(["deepseek-v4.1-flash-1017"], same) == "other"
    assert V.served_class(["deepseek-v4-1-flash-261017", "deepseek-v4.1-flash"], same) == "mixed"


def test_mismatch_ids_collects_any_rep_and_ignores_rows_without_record():
    same = V.SAME_MODEL_IDS["gpt6l"]
    rows = [{"1": {"served_models": ["gpt-6-luna"]}, "2": {"served_models": ["other"]}},
            {"1": {}, "3": {"served_models": ["gpt-6-luna", "x"]}}]
    assert V.mismatch_ids(rows, same) == frozenset({"2", "3"})


def test_first5_diffs_counts_only_passes_within_five_rounds():
    early = [{"a": {"passed": True, "rounds_used": 3}, "b": {"passed": True, "rounds_used": 9}},
             {"a": {"passed": True, "rounds_used": 5}, "b": {"passed": False, "rounds_used": 15}}]
    late = [{"a": False, "b": True}, {"a": False, "b": True}]
    assert V.first5_diffs(early, late) == [1.0, -1.0]


def test_mixed_rep_diffs_averages_dropped_problem_over_remaining_reps():
    a = {1: _rep({"x": True, "y": True}), 2: _rep({"x": True, "y": False})}
    b = {1: _rep({"x": False, "y": True}), 2: _rep({"x": True, "y": True}), 3: _rep({"x": True, "y": False})}
    diffs = V.mixed_rep_diffs(a, b, {1: {"x"}})
    assert diffs[0] == 0.0                        # x：B 只用 rep2、rep3（都通过）
    assert abs(diffs[1] - (0.5 - 2 / 3)) < 1e-12  # y：不去掉


def test_resub_holm_recomputes_within_family_and_overall():
    comps = [{"family": "G", "model": "m", "ds": "ce", "prompt": "direct", "a": "raw", "b": "blind", "p": 0.01},
             {"family": "G", "model": "n", "ds": "ce", "prompt": "direct", "a": "raw", "b": "blind", "p": 0.04},
             {"family": "A", "model": "m", "ds": "ce", "prompt": "direct", "a": "agent", "b": "rag", "p": 0.5}]
    key = V._ckey(comps[0])
    adj = V.resub_holm(comps, {key: 0.03})
    assert set(adj) == {key}
    assert adj[key] == (0.06, 0.09)               # 族 G：2 × 0.03；三个合并：3 × 0.03


def test_cjc_timeout_ids_reads_history_failure_kind():
    rows = {"1": {"history": [{"failure_kind": "compile_error"}, {"failure_kind": "timeout"}]},
            "2": {"history": [{"failure_kind": "passed"}]}, "3": {}}
    assert V.cjc_timeout_ids(rows) == frozenset({"1"})


def test_median_tokens_per_call_skips_round0_passes():
    rows = [{"1": {"rounds_used": 0, "usage": {"completion_tokens": 0}},
             "2": {"rounds_used": 2, "usage": {"completion_tokens": 2000}},
             "3": {"rounds_used": 1, "usage": {"completion_tokens": 600}}}]
    assert V.median_tokens_per_call(rows) == 800
