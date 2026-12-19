from __future__ import annotations

import math
import pytest

from huang_hurwitz.dual_tree import (
    canonical_weighted_tree,
    cayley_tree_lower_bound,
    central_block_insertion_certificate,
    exact_colored_path_count,
    exact_colored_tree_count,
    single_neck_es_formula,
    vandermonde_tree_lower_bound_fraction,
    verify_dual_tree_theorem_small_m,
    verify_single_neck_lattice_and_pi1,
)
from huang_hurwitz.substitution_transport import combined_instance
from huang_hurwitz.w_block_audit import independent_replay_certificate


def test_exact_dual_tree_counts_small_m():
    report = verify_dual_tree_theorem_small_m(3)
    cases = {row["m"]: row for row in report["cases"]}

    assert cases[1]["total_exact_paths"] == 2
    assert cases[1]["total_exact_trees"] == 2

    assert [p["exact_trees"] for p in cases[2]["per_r"]] == [6, 16, 6]
    assert cases[2]["total_exact_paths"] == 20
    assert cases[2]["total_cayley_lower_bound"] == 24
    assert cases[2]["total_exact_trees"] == 28

    assert [p["exact_trees"] for p in cases[3]["per_r"]] == [51, 359, 359, 51]
    assert cases[3]["total_exact_paths"] == 200
    assert cases[3]["total_cayley_lower_bound"] == 720
    assert cases[3]["total_exact_trees"] == 820


def test_path_and_cayley_bounds_larger_m():
    for m in range(1, 13):
        total_paths = sum(exact_colored_path_count(m, r) for r in range(m + 1))
        assert 2 * total_paths >= math.comb(2 * m, m) ** 2

        total_cayley = sum(cayley_tree_lower_bound(m, r) for r in range(m + 1))
        num, den = vandermonde_tree_lower_bound_fraction(m)
        assert total_cayley * den >= num
        if m >= 3:
            assert total_cayley > m + 1

    # Sanity check: exact_colored_tree_count matches r-symmetry N_{m,r} == N_{m,m-r}
    for m in (1, 2, 3):
        for r in range(m + 1):
            assert exact_colored_tree_count(m, r) == exact_colored_tree_count(m, m - r)


def test_central_block_insertion_certificate_replays():
    inst = combined_instance()
    # Slide W3 (18 factors) past W1 W4 (7 + 19 = 26 factors): 18 * 26 = 468 moves
    cert = central_block_insertion_certificate((2,), 3, (1, 4), instance=inst)
    replay = independent_replay_certificate(cert, inst.model)
    assert replay["operation_count"] == 18 * (7 + 19)
    assert replay["inverse_hurwitz"] == 0
    assert replay["every_local_move_checked"]
    assert replay["final_endpoint_checked"]

    # Also test inserting at the very end (right_blocks empty -> 0 moves)
    trivial = central_block_insertion_certificate((1, 2), 4, (), instance=inst)
    assert independent_replay_certificate(trivial, inst.model)["operation_count"] == 0


def test_canonical_weighted_tree_rejects_non_trees():
    # Disconnected graph with n-1 edges (triangle + isolated vertex) must raise, not loop.
    with pytest.raises(ValueError, match="connected tree"):
        canonical_weighted_tree([(0, 1), (1, 2), (2, 0)], [3, 4, 14, 15])
    # Duplicate edges must be rejected.
    with pytest.raises(ValueError, match="duplicate"):
        canonical_weighted_tree([(0, 1), (1, 0)], [3, 4, 14])


def test_single_neck_lattice_and_pi1_separation():
    report = verify_single_neck_lattice_and_pi1(8)
    cases = {row["m"]: row for row in report["cases"]}
    expected_es = {1: 2, 2: 9, 3: 21, 4: 39, 5: 61, 6: 89, 7: 121, 8: 159}
    for m, count in expected_es.items():
        assert cases[m]["all_tree_es_orbits"] == count
        assert single_neck_es_formula(m) == count
    # Exact threshold m=4 for (e, sigma) incompleteness via pi_1
    assert cases[3]["extra_provable_pi1_orbits"] == 0
    assert cases[4]["extra_provable_pi1_orbits"] == 1
    assert cases[4]["max_pi1_split_at_fixed_es"] == 2
    # Triple split at fixed (e, sigma) appears at m=8
    assert cases[7]["max_pi1_split_at_fixed_es"] == 2
    assert cases[8]["max_pi1_split_at_fixed_es"] == 3
    assert cases[8]["total_provable_single_neck_orbits"] == 184
