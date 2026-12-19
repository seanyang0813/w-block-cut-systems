from __future__ import annotations

import copy

import pytest

from huang_hurwitz.certificate import CertificateError
from huang_hurwitz.matsumoto_extension import (
    CANONICAL_CLASS,
    FIBER_CLASS,
    INTERSECTION_FORM,
    RULING_FIBER,
    matsumoto_extension_audit_data,
    verify_matsumoto_extension_audit,
)


def _pair(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    return sum(
        left[row] * INTERSECTION_FORM[row][column] * right[column]
        for row in range(6)
        for column in range(6)
    )


def test_ruled_bisection_arithmetic_is_independent():
    data = matsumoto_extension_audit_data()["ruled_pair"]
    assert _pair(FIBER_CLASS, FIBER_CLASS) == data["Sigma_square"] == 0
    assert _pair(CANONICAL_CLASS, FIBER_CLASS) == data[
        "canonical_pairing_with_Sigma"
    ] == 2
    assert 1 + (
        _pair(FIBER_CLASS, FIBER_CLASS)
        + _pair(CANONICAL_CLASS, FIBER_CLASS)
    ) // 2 == data["adjunction_genus"] == 2
    assert _pair(FIBER_CLASS, RULING_FIBER) == data[
        "degree_of_standard_ruling_on_Sigma"
    ] == 2
    assert data["Riemann_Hurwitz_branch_points"] == 2


def test_pair_homology_stabilizer_has_exact_WD4_screen():
    screen = matsumoto_extension_audit_data()[
        "homological_pair_stabilizer_screen"
    ]
    assert screen["order"] == 192
    assert screen["element_order_distribution"] == {
        "1": 1,
        "2": 43,
        "3": 32,
        "4": 84,
        "6": 32,
    }
    assert screen["exponent"] == 12
    assert screen["does_not_assert_geometric_realization_of_every_matrix"]


def test_standard_ruling_extension_subgroup_is_exactly_zero():
    screen = matsumoto_extension_audit_data()["standard_ruling_obstruction"]
    assert screen["geometric_intersection_d_support_J_d_support"] == 2
    assert not screen["d_commutes_with_J"]
    assert screen["proved_subgroup"] == "E_rul={0}"


def test_section_completed_barbell_proves_full_extension_subgroup():
    data = matsumoto_extension_audit_data()
    assert data["classification"] == "PROVED_E_EQUALS_Z"
    assert data["problem"]["full_E_determined"]
    assert data["problem"]["proved_extension_subgroup"] == "E=Z"

    screen = data["barbell_extension"]
    assert screen["geometric_intersection_B_0_d_support"] == 0
    assert screen["status"] == "ordinary geometric proof publication-hardened"
    pair = screen["transported_matching_pair"]
    assert not pair["equal_after_capping_delta_3_delta_4"]
    assert pair["equal_after_all_four_caps"]
    assert pair["candidate_two_boundary_subsets"] == [[1, 2], [3, 4]]
    assert pair["selected_planar_subset"] == [1, 2]
    assert screen["matching_sphere"]["section_geometric_intersections"] == {
        "E_1": 1,
        "E_2": 1,
        "E_3": 0,
        "E_4": 0,
    }
    assert screen["framing_correction"][
        "completed_hemisphere_relative_framings"
    ] == [0, 0]
    assert screen["framing_correction"]["completed_sphere_square"] == 0
    assert screen["central_slice_exponent_order"] == [
        "delta",
        "B_0^+",
        "B_0^-",
    ]
    assert screen["central_slice_twist_exponents"] == [1, -1, -1]
    assert screen["monodromy_correction_exponents"] == [0, 1, 1]
    assert screen["final_twist_exponents"] == [1, 0, 0]
    assert screen["final_surface_restriction"] == "t_delta=d"
    assert screen["inactive_collar_status"]["fixedness"].startswith("pointwise")
    assert screen["normal_framing"]["normal_quotient_matrix"] == [[1, 0], [0, 1]]
    assert "E=Z" in screen["conclusion"]


def test_product_framed_gluing_cancels_every_recorded_positive_and_negative_power():
    gluing = matsumoto_extension_audit_data()["barbell_extension"][
        "framed_gluing_check"
    ]
    assert gluing["identity"] == "g_0 o Phi^n = g_n"
    assert gluing["tested_integer_range"] == [-8, 8]
    rows = gluing["rows"]
    assert [row["n"] for row in rows] == list(range(-8, 9))
    assert all(row["g_n"] == row["g_0_after_Phi_n"] for row in rows)
    assert rows[0]["g_n"] == [-8, -1]
    assert rows[8]["g_n"] == [0, -1]
    assert rows[-1]["g_n"] == [8, -1]


def test_audit_rejects_tampering_and_wrong_schema():
    data = matsumoto_extension_audit_data()
    verify_matsumoto_extension_audit(data)

    tampered = copy.deepcopy(data)
    tampered["classification"] = "STRUCTURAL_PROGRESS"
    with pytest.raises(CertificateError, match="does not match"):
        verify_matsumoto_extension_audit(tampered)

    wrong_schema = copy.deepcopy(data)
    wrong_schema["schema"] = "wrong"
    with pytest.raises(CertificateError, match="unsupported"):
        verify_matsumoto_extension_audit(wrong_schema)
