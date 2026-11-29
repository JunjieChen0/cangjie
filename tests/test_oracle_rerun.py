import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import oracle_audit as O  # noqa: E402
import oracle_rerun as R  # noqa: E402


def _row(i, passed, code, status=None):
    last = {"round": 0, "failure_kind": "passed" if passed else "test_failure", "feedback": "", "code": code}
    if status is not None:
        last["status"] = status
    return {"id": i, "passed": passed, "rounds_used": 0, "history": [last]}


def _write(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def test_collect_dedups_codes_and_tags_sets(tmp_path):
    base = str(tmp_path)
    _write(os.path.join(base, "revision", "runs", "m_ce_direct_raw15_rep1.jsonl"),
           [_row("1", True, "A", [True]), _row("2", False, "B", [False])])
    _write(os.path.join(base, "review", "runs", "m_or_direct_raw_rep1.jsonl"), [_row("1000", True, "C")])
    _write(os.path.join(base, "review", "runs", "m_or_direct_raw_rep2.jsonl"), [_row("1000", True, "C")])
    jobs, strata = R.collect(O.run_files(base), suspicious={O.sha("B")})
    by_id = {j["id"]: j for j in jobs.values()}
    assert by_id["1"]["sets"] == {"revision"} and by_id["1"]["all_tests"]
    assert by_id["2"]["sets"] == set()          # 失败代码不进 revision / suspicious 集合
    assert len(by_id["1000"]["orig"]) == 2 and by_id["1000"]["sets"] == {"original30"}
    assert strata[("review", "or", True)] == {by_id["1000"]["key"]}


def test_select_samples_strata_deterministically_and_repeats_flaky():
    jobs = {f"he|{i}|0|x": {"key": f"he|{i}|0|x", "ds": "he", "id": str(i), "all_tests": False, "code": "",
                            "orig": [], "sets": set()} for i in (20, 21, 22)}
    strata = {("review", "he", True): set(jobs)}
    a = R.select({k: dict(v, sets=set()) for k, v in jobs.items()}, strata, per_stratum=2, seed=0)
    b = R.select({k: dict(v, sets=set()) for k, v in jobs.items()}, strata, per_stratum=2, seed=0)
    assert [j["key"] for j in a] == [j["key"] for j in b] and len(a) == 2
    assert all(j["repeats"] == (R.FLAKY_REPEATS if j["id"] == "20" else 1) for j in a)


def test_compare_classifies_false_positive_negative_and_nondeterminism():
    jobs = [{"key": k, "ds": "he", "id": k, "sets": ["stratified"], "orig": [["review", "r", p]]}
            for k, p in (("a", True), ("b", False), ("c", True), ("d", True))]
    rows = [{"key": "a", "passed": True}, {"key": "b", "passed": True}, {"key": "c", "passed": False},
            {"key": "d", "passed": True}, {"key": "d", "passed": False}]
    res = R.compare(jobs, {"linux": rows})
    s = res["summary"]["linux"]
    assert (s["agree"], s["false_negative"], s["false_positive"], s["mixed"], s["rerun_nondeterministic"]) == (1, 1, 1, 1, 1)
    assert sorted(m["key"] for m in res["mismatches"]) == ["b", "c", "d"]


def test_has_timeout_covers_kind_and_aggregated_feedback():
    r = _row("1", False, "x")
    r["history"][-1]["failure_kind"] = "timeout"
    assert R.has_timeout(r)
    r = _row("1", False, "x")
    r["history"][-1]["feedback"] = "1 of 4 tests failed.\n\n[test #3 timeout]\nExecution timed out"
    assert R.has_timeout(r)
    assert not R.has_timeout(_row("1", False, "x"))
    passed = _row("1", True, "x")
    passed["history"][-1]["feedback"] = "timed out"
    assert not R.has_timeout(passed)
