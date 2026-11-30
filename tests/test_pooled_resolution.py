import itertools
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import pooled_resolution as P  # noqa: E402


def brute_force_p(diffs):
    obs = abs(sum(diffs))
    if obs == 0:
        return 1.0
    nz = [d for d in diffs if d != 0]
    hits = sum(1 for s in itertools.product((1, -1), repeat=len(nz))
               if abs(sum(a * b for a, b in zip(s, nz))) >= obs - 1e-12)
    return hits / 2 ** len(nz)


@pytest.mark.parametrize("diffs", [
    [1.0, 1.0, 1.0],
    [1.0, -1.0, 0.5, 1 / 3, 0.0],
    [2 / 3, 1 / 3, -1 / 3, 1.0, 0.5, -0.5, 1.0, 1.0],
    [0.2, 0.4, -0.6, 0.8, 1.0, 1.0, -0.2, 0.25, 0.75, 0.0, 1.0],
])
def test_exact_matches_brute_force(diffs):
    assert P.exact_sign_flip_p(diffs) == pytest.approx(brute_force_p(diffs), abs=1e-12)


def test_exact_all_same_sign_is_two_over_two_to_n():
    assert P.exact_sign_flip_p([1.0] * 11) == pytest.approx(2 / 2 ** 11)


def test_exact_zero_effect_is_one():
    assert P.exact_sign_flip_p([1.0, -1.0, 0.0]) == 1.0


def test_exact_rejects_unscalable_diffs():
    with pytest.raises(ValueError):
        P.exact_sign_flip_p([0.123])


def test_adjust_scopes():
    rows = [{"family": f, "p": p} for f, p in
            [("G", 0.01), ("G", 0.02), ("A", 0.03), ("B", 0.001), ("I", 0.04)]]
    adj = P.adjust(rows)
    assert adj["within"][:2] == [pytest.approx(0.02), pytest.approx(0.02)]
    assert adj["gar"][3] is None and adj["gar"][4] is None
    assert adj["garb"][3] == pytest.approx(0.004)
    assert all(x is not None for x in adj["all"])
