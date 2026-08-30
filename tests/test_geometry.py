from __future__ import annotations

import json
from pathlib import Path

from huang_hurwitz.geometric_decomposition import (
    d_cut_systems_pairwise_inequivalent,
    embedded_cut_invariant,
    verify_geometric_decomposition_independent_check,
)
from huang_hurwitz.w_block_geometry import (
    W_BLOCK_TYPES,
    admissible_proper_type_splits,
    d_fiber_sum_profile,
    satisfies_genus2_type_constraints,
    w_block_indecomposability_audit,
)


ROOT = Path(__file__).resolve().parents[1]


def test_all_four_blocks_are_indecomposable_by_published_constraints():
    for type_pair in W_BLOCK_TYPES.values():
        assert satisfies_genus2_type_constraints(*type_pair)
        assert admissible_proper_type_splits(*type_pair) == ()
    assert w_block_indecomposability_audit()["all_four_indecomposable"]


def test_d_family_common_data_and_ambient_distinction():
    for m in range(1, 13):
        for r in range(m + 1):
            profile = d_fiber_sum_profile(m, r)
            assert (profile.nonseparating, profile.separating) == (22 * m, 4 * m)
            assert profile.boundary_power == 2 * m
            assert profile.section_square == -2 * m
            assert profile.counts.total_blocks == 2 * m
        assert d_cut_systems_pairwise_inequivalent(m)


def test_m_equals_two_sanity_table():
    assert embedded_cut_invariant(2, 0) == (3, 3, 15, 15)
    assert embedded_cut_invariant(2, 1) == (3, 4, 14, 15)
    assert embedded_cut_invariant(2, 2) == (4, 4, 14, 14)


def test_independent_geometry_artifact():
    with (ROOT / "search" / "geometric_decomposition_audit.json").open(
        encoding="utf-8"
    ) as source:
        audit = json.load(source)
    with (
        ROOT / "search" / "geometric_decomposition_independent_check.json"
    ).open(encoding="utf-8") as source:
        independent = json.load(source)
    verify_geometric_decomposition_independent_check(independent, audit)
    assert independent["profiles_checked"] == 12
    assert independent["unordered_pairs_checked"] == 19
