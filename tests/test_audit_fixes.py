from __future__ import annotations

import pytest

from huang_hurwitz.geometric_decomposition import (
    genus2_kappa_one_decomposition_audit_data,
    individual_neck_orbit_audit_data,
    next_theorem_small_case_audit_data,
)
from huang_hurwitz.substitution_transport import combined_instance, local_instance
from huang_hurwitz.w_block_audit import independent_replay_certificate
from huang_hurwitz.w_block_transport import (
    family_formula_word,
    local_epx_to_xep_certificate,
    w_family_family_certificate,
)


def test_local_epx_to_xep_certificate_replays_cleanly():
    cert = local_epx_to_xep_certificate()
    replay = independent_replay_certificate(cert, local_instance().model)
    assert replay["operation_count"] == 77
    assert replay["every_recorded_state_checked"]
    assert replay["every_local_move_checked"]
    assert replay["every_step_product_checked"]
    assert replay["final_endpoint_checked"]


def test_family_formula_word_supports_negative_b_chart():
    # Single W3 has (a, b, c) = (1, -1, 1) and unique feasible r = 1.
    assert family_formula_word(1, -1, 1, 1) == (3,)
    with pytest.raises(ValueError, match="max\\(0, -b\\)"):
        family_formula_word(1, -1, 1, 0)
    with pytest.raises(ValueError, match="must be an integer"):
        family_formula_word(1, True, 1, 1)  # type: ignore[arg-type]


def test_family_certificate_supports_negative_b_chart():
    # (a, b, c) = (2, -1, 2) has feasible r in [1, 2]:
    # r=1 -> W1 W3 W4, r=2 -> W2 W3^2.
    cert = w_family_family_certificate(2, -1, 2, 1, r_target=2)
    replay = independent_replay_certificate(cert, combined_instance().model)
    assert replay["every_local_move_checked"]
    assert replay["final_endpoint_checked"]
    with pytest.raises(ValueError, match="max\\(0, -b\\)"):
        w_family_family_certificate(2, -1, 2, 1, r_target=0)


def test_previously_untested_geometric_audit_functions():
    neck_audit = individual_neck_orbit_audit_data(max_m=12)
    assert len(neck_audit["finite_audit"]) == 12
    for row in neck_audit["finite_audit"]:
        m = row["m"]
        assert row["ambient_diffeomorphism_orbits"] == (m + 1) ** 2 - 2
        assert row["within_each_system_pairwise_inequivalent"]

    kappa_one = genus2_kappa_one_decomposition_audit_data()
    assert kappa_one["equality_summand_types"] == [[6, 2], [20, 0]]
    assert set(kappa_one["remaining_profiles"]) == {"(12,4)", "(26,2)", "(40,0)"}

    next_audit = next_theorem_small_case_audit_data()
    assert next_audit["direction_A_m1"]["admissible_prime_type_profiles"] == [
        [[4, 3], [18, 1]],
        [[6, 2], [16, 2]],
    ]
    assert next_audit["direction_A_m1"]["maximum_number_of_nontrivial_summands"] == 2
