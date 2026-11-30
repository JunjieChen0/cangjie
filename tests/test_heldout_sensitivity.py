import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import heldout_sensitivity as H  # noqa: E402


def row(file, group, rid, rounds, o=True, h=True):
    return {"file": file, "group": group, "rep": 1, "id": rid, "rounds_used": rounds, "O": o, "H": h, "timeouts": 0}


ROWS = [
    row("review/r0/m_or_direct_r0", "m_or_direct_r0", 1, 0, h=False),
    row("review/r0/m_or_direct_r0", "m_or_direct_r0", 2, 0),
    row("review/runs/m_or_direct_raw_rep1", "m_or_direct_raw", 1, 0, h=False),   # 第 0 轮复制行：去重时不计
    row("review/runs/m_or_direct_raw_rep1", "m_or_direct_raw", 3, 2, h=False),
    row("review/runs/m_or_direct_blind_rep1", "m_or_direct_blind", 3, 1),
    row("original30/runs/kimik31p_or_direct_raw_rep1", "kimik31p_or_direct_raw", 4, 1, h=False),
    row("original30/r0/kimik31p_or_direct_r0", "kimik31p_or_direct_r0", 4, 0),
]


def test_split_dedup_uses_r0_files_and_drops_early_kimi():
    repaired, initial = H.split_dedup(ROWS)
    assert [r["id"] for r in initial] == [1, 2]
    assert sorted(r["group"] for r in repaired) == ["m_or_direct_blind", "m_or_direct_raw"]


def test_rate_diff_counts():
    repaired, initial = H.split_dedup(ROWS)
    d = H.rate_diff(repaired, initial)
    assert (d["a_fail"], d["a_n"], d["b_fail"], d["b_n"]) == (1, 2, 1, 2)
    assert d["diff_pp"] == 0.0
    assert d["ci_lo"] <= d["diff_pp"] <= d["ci_hi"]
