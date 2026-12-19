from __future__ import annotations

import copy

import pytest

from huang_hurwitz.certificate import CertificateError
from huang_hurwitz.matsumoto_infinite import (
    AUDIT_RANGE,
    matsumoto_infinite_twist_audit_data,
    verify_matsumoto_infinite_twist_audit,
)


def test_matsumoto_infinite_twist_theorem_inputs_regenerate_exactly():
    data = matsumoto_infinite_twist_audit_data()
    verify_matsumoto_infinite_twist_audit(data)

    assert data["H_intersect_Torelli"]["Kurosh_Euler_calculation"]["solutions"] == [
        {"free_rank": 3, "C2_factor_count": 0}
    ]
    assert data["H_intersect_Torelli"]["kernel_conclusion"] == (
        "H intersect I_2 is the normal closure <<c>>_H"
    )
    profiles = data["normalizer_obstruction"][
        "unoriented_mod_two_splitting_profiles"
    ]
    assert profiles["s_c_profile"] == [0, 0]
    assert profiles["s_d_profile"] == [1, 1]
    assert profiles["profiles_distinct"]
    assert data["normalizer_obstruction"]["d_orbit_nontrivial_witness"][
        "splittings_distinct"
    ]


def test_n_1_through_8_have_exactly_varying_Mess_content():
    data = matsumoto_infinite_twist_audit_data()
    rows = data["finite_falsification_and_replay"]["rows"]
    assert [row["n"] for row in rows] == list(AUDIT_RANGE)
    assert [row["Mess_coefficient_content"] for row in rows] == list(AUDIT_RANGE)
    assert [row["Mess_coordinates_on_[s_d,B2(s_d)]"] for row in rows] == [
        [n, -n] for n in AUDIT_RANGE
    ]
    assert all(row["witness_closed_homology_is_identity"] for row in rows)
    assert all(row["witness_closed_nonidentity"] for row in rows)


def test_sign_symmetry_is_replayed_by_elementary_Hurwitz_moves():
    data = matsumoto_infinite_twist_audit_data()
    replays = data["finite_falsification_and_replay"]["sign_symmetry_replays"]
    assert [row["n"] for row in replays] == list(AUDIT_RANGE)
    assert all(row["pure_hurwitz_operation_count"] == 120 for row in replays)
    assert all(row["global_conjugation_endpoint_checked"] for row in replays)
    assert all(row["every_elementary_move_product_checked"] for row in replays)
    assert all(row["final_endpoint_is_W_minus_n"] for row in replays)


def test_infinite_twist_audit_preserves_claim_boundaries():
    data = matsumoto_infinite_twist_audit_data()
    allowed = {"formal", "exact_external", "bounded_search", "assumption", "conjecture"}
    assert set(data["claim_levels"].values()) <= allowed
    assert data["claim_levels"]["total_space_diffeomorphism"] == "exact_external"
    scope = data["geometric_scope"]
    assert "not_proved_by_this_factorization_classification" in scope
    assert "E=Z" in scope["resolved_by_separate_pair_extension"]
    assert "orientation-preservingly diffeomorphic" in scope[
        "resolved_by_separate_pair_extension"
    ]
    assert data["finite_falsification_and_replay"]["search_used"] is False


def test_infinite_twist_audit_rejects_tampering():
    data = matsumoto_infinite_twist_audit_data()
    tampered = copy.deepcopy(data)
    tampered["finite_falsification_and_replay"]["rows"][3][
        "Mess_coefficient_content"
    ] = 1
    with pytest.raises(CertificateError, match="does not match regeneration"):
        verify_matsumoto_infinite_twist_audit(tampered)
