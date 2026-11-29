import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import check_numbers as C  # noqa: E402

STATS = {
    "summary": [{"r0": 10.98, "r5_mean": 51.63, "r5_sd": 1.86, "curve_mean": [10.98, 51.63]}],
    "comparisons": [{"diff": -2.03, "ci_lo": -7.11, "ci_hi": 3.05, "p": 0.485, "p_holm": 1.0,
                     "mcnemar_per_rep": [0.7266]}],
    "sensitivity_excl_flaky": [{"diff": 0.0, "ci_lo": 0.0, "ci_hi": 0.0, "p": 1.0, "p_holm": 0.0208,
                                "mcnemar_per_rep": []}],
}


def test_matching_numbers_pass_in_any_minus_and_percent_style():
    known = C.known_values([STATS])
    text = "差值 −2.03 [−7.11, +3.05]，p = 0.4850，p(Holm) 0.0208；R5 51.63% ± 1.86%，R0 10.98%"
    assert C.check_text(text, known) == []


def test_gain_over_round0_counts_as_known():
    known = C.known_values([STATS])
    assert C.check_text("提升 +40.65 pp", known) == []          # 51.63 − 10.98


def test_rounds10_stats_layout_is_known():
    r10 = {"feedback": [{"r0": 10.98, "r5_mean": 53.86, "r5_sd": 1.27, "r10_mean": 70.73, "r10_sd": 2.2}],
           "comparisons_r10": [{"diff": 19.31, "ci_lo": 14.63, "ci_hi": 24.19, "p": 0.0001, "p_holm": 0.0003,
                                "mcnemar_per_rep": []}]}
    known = C.known_values([r10])
    text = "R5 53.86 ± 1.27，R10 70.73 ± 2.20（+59.75），hint vs raw +19.31 [+14.63, +24.19]，p(Holm) 0.0003"
    assert C.check_text(text, known) == []


def test_unknown_numbers_reported_with_line_number():
    known = C.known_values([STATS])
    text = "第一行 +2.03 正确符号错\n第二行 51.63 ± 1.87\n第三行 p = 0.4851，<0.0001 不检查"
    assert C.check_text(text, known) == [(1, "+2.03"), (2, "51.63 ± 1.87"), (3, "0.4851")]


def test_nested_rows_with_ci_are_known():
    known = C.known_values([{"family_b": [{"diff": 1.19, "ci_lo": -3.57, "ci_hi": 6.75, "p": 0.77243, "p_holm_merged": 0.03579}],
                             "primary": {"diff_pp": 4.41, "ci_lo": -1.37, "ci_hi": 11.61},
                             "ceiling": [{"interaction": 6.88, "ci_lo": 1.06, "ci_hi": 13.23, "p_holm": 0.93021}]}])
    assert C.check_text("+1.19 [-3.57, +6.75] p = 0.7724，合并 0.0358；+4.41 [-1.37, +11.61]；+6.88，0.9302", known) == []
    assert C.check_text("+1.20", known) == [(1, "+1.20")]


def test_dollar_amounts_checked_against_token_cost():
    known = C.known_values([{"token_cost": [{"usd": 139.3}, {"usd": 1234.56}],
                             "usd_prices": {"m": {"input": 0.1, "output": 0.4}}}])
    assert C.check_text("正式实验 $139.30，全量 US$1,234.56，单价 $0.10 / $0.40", known) == []
    assert C.check_text("按汇率折算 $125.77", known) == [(1, "$125.77")]


def test_cost_replay_curves_known_only_at_b_star():
    replay = {"cell": {"pairs": {"agent15-raw15": {"usd": {
        "b_star_index": 1, "diff": [2.0, 11.9, 20.0], "ci_lo": [0.0, 5.56, 9.0], "ci_hi": [3.0, 18.65, 30.0],
        "p_a": [1.0, 2.0, 3.0], "points": [0.1, 0.2, 0.3]}}}}}
    known = C.known_values([replay])
    assert C.check_text("+11.90 [+5.56, +18.65]", known) == []
    assert C.check_text("+20.00", known) == [(1, "+20.00")]          # 非 B* 处的值不算已知


def test_list_valued_ci_fields_without_b_star_do_not_crash():
    known = C.known_values([{"rows": [{"diff": [1.0, 2.0], "ci_lo": [0.5], "ci_hi": None, "p_holm": "n/a"}]}])
    assert C.check_text("+1.00", known) == [(1, "+1.00")]
