from __future__ import annotations

import pytest

from huang_hurwitz.w_block_geometry import (
    W_BLOCK_TYPES,
    admissible_proper_type_splits,
    d_family_geometric_audit,
    d_fiber_sum_profile,
    d_profiles_are_pairwise_distinct,
    satisfies_genus2_type_constraints,
    w_block_indecomposability_audit,
)


def test_all_four_w_types_satisfy_the_published_constraints_and_do_not_split():
    for type_pair in W_BLOCK_TYPES.values():
        assert satisfies_genus2_type_constraints(*type_pair)
        assert admissible_proper_type_splits(*type_pair) == ()
    audit = w_block_indecomposability_audit()
    assert audit["all_four_indecomposable"]


def test_d_family_has_the_claimed_type_boundary_and_section_data():
    for m in range(1, 13):
        for r in range(m + 1):
            profile = d_fiber_sum_profile(m, r)
            assert profile.nonseparating == 22 * m
            assert profile.separating == 4 * m
            assert profile.boundary_power == 2 * m
            assert profile.section_square == -2 * m
            assert profile.counts.total_blocks == 2 * m
        assert d_profiles_are_pairwise_distinct(m)


def test_profile_audit_points_to_the_stronger_embedded_followup():
    audit = d_family_geometric_audit(4)
    assert "04_embedded_system_invariant.md" in audit["scope_warning"]
    assert audit["symbolic_formulas"]["pairwise_distinct_profiles"] == "m+1"
    assert all(
        row["pairwise_distinct_type_multisets"]
        for row in audit["finite_sanity_check_only"]["samples"]
    )


@pytest.mark.parametrize(("m", "r"), [(0, 0), (2, 3), (True, 0)])
def test_d_family_rejects_invalid_parameters(m, r):
    with pytest.raises(ValueError):
        d_fiber_sum_profile(m, r)
