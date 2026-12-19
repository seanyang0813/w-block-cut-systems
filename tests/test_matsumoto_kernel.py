from __future__ import annotations

import copy

import pytest

from huang_hurwitz.certificate import CertificateError
from huang_hurwitz.matsumoto_kernel import (
    matsumoto_kernel_audit_data,
    verify_matsumoto_kernel_audit,
)


def test_simple_roots_generate_the_certified_D4_group():
    screen = matsumoto_kernel_audit_data()["D4_root_cancellation"]
    assert screen["root_gram_matrix"] == [
        [-2, 1, 0, 0],
        [1, -2, 1, 1],
        [0, 1, -2, 0],
        [0, 1, 0, -2],
    ]
    assert screen["generated_group_order"] == 192
    assert screen["element_order_distribution"] == {
        "1": 1,
        "2": 43,
        "3": 32,
        "4": 84,
        "6": 32,
    }
    assert screen["exponent"] == 12


def test_kernel_reduction_records_the_section_completed_endpoint():
    data = matsumoto_kernel_audit_data()
    assert data["classification"] == "PROVED_E_EQUALS_Z"
    assert data["problem"]["full_E_determined"]
    assert data["problem"]["proved_extension_subgroup"] == "E=Z"
    assert data["evidence_boundary"]["classification"] == (
        "literal ruling containment is false; a different, explicitly "
        "section-completed Niu barbell is ruling-changing and proves "
        "the full extension subgroup E=Z"
    )
    assert data["relative_exact_reduction"]["does_not_claim_the_sequence_splits"]


def test_harmless_factors_have_trivial_unmarked_restriction():
    factors = matsumoto_kernel_audit_data()["ruling_preserving_pair_factors"]
    assert factors["point_shifts"]["rank"] == 6
    assert factors["point_shifts"]["ruling_preserving"]
    assert factors["point_shifts"]["surface_restriction"] == (
        "identity in the unmarked Mod(Sigma)"
    )
    assert factors["secondary_rotations"]["group"] == "H^1(T^2;Z_2)=(Z/2)^2"
    assert factors["secondary_rotations"]["ruling_preserving"]


def test_blowup_kills_the_minimal_barbell_dax_detector():
    screen = matsumoto_kernel_audit_data()["barbell_blowup_negative_control"]
    assert screen["literal_K_subset_R_determined"]
    assert not screen["literal_K_subset_R"]
    assert screen["minimal_ruled_detector"]["nonzero_before_blowup"]
    assert screen["exceptional_sphere_indeterminacy"]["Dax_consequence"] == (
        "d_3([E,gE]) kills the symmetric barbell term "
        "+/-([g]+[g^-1])"
    )
    assert "cannot certify" in screen["negative_control"]


def test_relative_barbells_disprove_containment_but_not_E_zero():
    screen = matsumoto_kernel_audit_data()["relative_barbell_kernel"]
    pair = screen["pair_properties"]
    assert "Proposition 2.6" in screen["relative_support_source"]
    assert pair["fixes_neighborhood_of_Sigma"]
    assert pair["framed_boundary_restriction"] == "identity"
    assert pair["H2_action"] == "identity"
    assert pair["pairwise_nonisotopic_for_distinct_n"]
    assert not pair["ruling_preserving_representative_for_nonzero_n"]
    assert screen["secondary_class"]["value"] == "zero"
    assert screen["secondary_class"]["absolute_subgroup"] == "Gamma_square(Y)"
    assert "Shevchishin Theorem 3" in screen["ruling_class_gate"]["blowup_source"]
    assert screen["conclusion"] == "literal K subset R is false"
    assert "no nonzero d power" in screen["extension_consequence"]


def test_residual_is_normalized_to_the_dax_zero_component_fiber():
    data = matsumoto_kernel_audit_data()
    form_gate = data["relative_form_obstruction"]
    assert "absolute space" in form_gate["statement"]

    residual = data["dax_normalized_residual"]
    assert residual["restriction_to_Gamma_square_surjective"]
    assert "without changing m" in residual["normalization"]
    assert residual["remaining_target"] == (
        "a non-base, minimal-Dax-zero form component in the pair stabilizer"
    )
    assert not residual["coordinate_is_canonical"]
    assert "injectivity" in residual["not_proved"]

    section_screen = residual["section_stabilizer_screen"]
    assert "contained in ker(Psi_0)" in section_screen["proved_inclusion"]
    assert "same fixed ruling sphere" in section_screen["conditional_converse"]
    assert "f(S_0)" in section_screen["missing_hypothesis_for_general_f"]
    assert section_screen["complement_after_section_straightening"] == "T^2 x D^2"
    assert section_screen["dual_straightening_status"] == (
        "stopped_at_uncontrolled_meridional_disk_isotopy"
    )
    assert "meridional disk" in section_screen["punctured_problem"]
    assert "boundary T^3" in section_screen["boundary_dual_obstruction"]
    assert "neither proves" in section_screen["claim_boundary"]


def test_niu_branch_records_framing_and_homology_gates():
    branch = matsumoto_kernel_audit_data()["niu_positive_branch"]
    framing = branch["framing_gap"]
    assert framing["standard_thimble_relative_framing"] == -1
    assert framing["standard_matching_sphere_square"] == -2
    assert framing["required_cuff_square"] == 0
    assert "two units" in framing["required_correction"]

    exact = branch["fixed_handlebody_isotropic_obstruction"]
    assert exact["claim_status"] == "formal"
    assert (exact["kernel_form_rank"], exact["kernel_form_nullity"]) == (4, 2)
    assert "even augmentation" in exact["parity_consequence"]
    assert "primitive one-matching-pair" in exact["conclusion"]
    assert "does not rule out" in exact["scope"]

    localization = branch["exterior_square_zero_localization"]
    assert localization["square"] == "-sum_i c_i^2"
    assert localization["Sigma_pairing_after_square_zero"] == "2b"
    assert "nullhomologous" in localization["conclusion"]
    assert "does not obstruct" in localization["scope"]

    ruling_tube = branch["naive_ruling_tube_screen"]
    assert ruling_tube["claim_status"] == "exact homology obstruction"
    assert "intersection zero with B" in ruling_tube["ruling_pairing"]
    assert "cannot" in ruling_tube["conclusion"]

    sections = branch["section_completed_barbell"]
    assert sections["claim_status"] == "exact_external geometric theorem"
    assert "type IIA" in sections["source_lift"]
    assert "four disjoint square -1 sections" in sections["verified_source_fact"]
    pair = sections["transported_matching_pair"]
    assert not pair["equal_after_capping_delta_3_delta_4"]
    assert pair["equal_after_all_four_caps"]
    assert pair["selected_planar_subset"] == [1, 2]
    assert sections["matching_sphere"]["section_geometric_intersections"] == {
        "E_1": 1,
        "E_2": 1,
        "E_3": 0,
        "E_4": 0,
    }
    completion = sections["exhaustive_root_completion_screen"]
    assert completion["root_count"] == 24
    assert completion["all_have_exactly_two_unit_section_pairings"]
    assert completion["all_signed_section_completions_square_zero"]
    assert len(completion["records"]) == 24
    assert {
        tuple(record["completed_class"]) for record in completion["records"]
    } == {
        (0, -1, 0, 0, 0, 0),
        (0, 0, 0, 0, 0, 0),
        (0, 1, 0, 0, 0, 0),
    }
    assert sections["relative_framing"][
        "completed_hemisphere_relative_framings"
    ] == [0, 0]
    assert "raw B_0,1/B_0,2 pair" in sections["source_correction"]
    assert "E=Z" in sections["conclusion"]


def test_audit_rejects_tampering_and_wrong_schema():
    data = matsumoto_kernel_audit_data()
    verify_matsumoto_kernel_audit(data)

    tampered = copy.deepcopy(data)
    tampered["problem"]["full_E_determined"] = False
    with pytest.raises(CertificateError, match="does not match"):
        verify_matsumoto_kernel_audit(tampered)

    wrong_schema = copy.deepcopy(data)
    wrong_schema["schema"] = "wrong"
    with pytest.raises(CertificateError, match="unsupported"):
        verify_matsumoto_kernel_audit(wrong_schema)
