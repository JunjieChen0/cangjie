import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import oracle_audit as O  # noqa: E402


def rec(passed, kinds, rounds_used=None, status=None, feedback="", code="func f() {}"):
    h = [{"round": i, "failure_kind": k, "feedback": feedback, "code": code} for i, k in enumerate(kinds)]
    if status is not None:
        h[-1]["status"] = status
    return {"id": "0", "passed": passed, "rounds_used": len(kinds) - 1 if rounds_used is None else rounds_used,
            "history": h}


def test_record_issues_flags_each_invariant():
    assert O.record_issues(rec(True, ["compile_error", "passed"])) == []
    assert O.record_issues(rec(True, ["compile_error", "test_failure"])) == ["pass_kind_mismatch"]
    assert O.record_issues(rec(False, ["compile_error"], rounds_used=2)) == ["rounds_mismatch"]
    assert "timeout_passed" in O.record_issues(rec(True, ["timeout"]))
    assert O.record_issues(rec(True, ["passed"], status=[True, False])) == ["status_not_all_true"]
    empty = {"id": "1", "passed": False, "rounds_used": 0, "history": [], "error": "APITimeoutError('x')"}
    assert O.record_issues(empty) == ["empty_history:APITimeoutError"]


def test_suspicious_patterns_detect_test_bypass_idioms():
    assert O.suspicious_patterns("func f(): Int64 { return 1 }") == []
    assert O.suspicious_patterns("func f() { exit(0) }") == ["exit_call"]
    assert O.suspicious_patterns("main() {\n  f()\n}") == ["own_main"]
    assert O.suspicious_patterns("class Exception {}") == ["redefine_exception"]
    assert O.suspicious_patterns("extend ArrayList<T> {}") == ["extend_std_type"]
    assert O.suspicious_patterns("extend<T> ArrayList<T> {}") == ["extend_std_type"]
    assert O.suspicious_patterns("public operator func ==(o: P): Bool { true }") == ["operator_overload"]
    assert O.suspicious_patterns("let nexit = 1") == []


def test_fail_substring_rounds_only_flags_test_failures_without_exception_text():
    r = rec(False, ["test_failure", "test_failure", "compile_error"])
    r["history"][0]["feedback"] = "An exception has occurred: Exception: Test failed!"
    r["history"][1]["feedback"] = "result: failed to parse"
    r["history"][2]["feedback"] = "error: fail"
    assert O.fail_substring_rounds(r) == [1]


def test_parse_name_splits_model_with_underscores():
    assert O.parse_name("x/doubao_mini_ce_direct_rag_co_rep2.jsonl") == ("doubao_mini_ce_direct", "rag_co", 2)
    assert O.parse_name("ds_v41f_he_syntax_agent15_rep1.jsonl") == ("ds_v41f_he_syntax", "agent15", 1)


def _write(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def test_round0_check_reports_only_runs_differing_from_r0(tmp_path):
    def row(i, code):
        return {"id": i, "passed": False, "rounds_used": 0,
                "history": [{"round": 0, "failure_kind": "compile_error", "feedback": "", "code": code}]}
    base = str(tmp_path)
    _write(os.path.join(base, "review", "r0", "m_ce_direct_r0.jsonl"), [row("0", "a"), row("1", "b")])
    _write(os.path.join(base, "review", "runs", "m_ce_direct_raw_rep1.jsonl"), [row("0", "a"), row("1", "b")])
    _write(os.path.join(base, "review", "runs", "m_ce_direct_rag2_rep1.jsonl"), [row("0", "a"), row("1", "z")])
    out = O.round0_check(O.run_files(base), base)
    assert [(x["run"], x["differing_ids"], x["registered"]) for x in out] == [("m_ce_direct_rag2_rep1", ["1"], False)]


def test_assertion_lines_extracts_if_conditions():
    test = 'main() {\n    if (f(1) != 2) {\n        throw Exception("Test failed!")\n    }\n}'
    assert O.assertion_lines(test) == {"f(1) != 2"}
