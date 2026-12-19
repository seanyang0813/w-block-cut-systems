from __future__ import annotations

import copy

import pytest

from huang_hurwitz.certificate import CertificateError, replay_certificate
from huang_hurwitz.matsumoto_gluing import (
    MATCHING,
    MODEL,
    POINTED_MODEL,
    SHORT_STABILIZER_PATHS,
    matsumoto_gluing_audit_data,
    matsumoto_stabilizer_certificates,
    verify_matsumoto_gluing_audit,
)
from huang_hurwitz.neighbors import matsumoto_factorization


def _conjugator_for_certificate(key: str):
    factorization = matsumoto_factorization()
    factor_indices = {"b0": 0, "b1": 1, "b2": 2, "c": 3}
    if key in factor_indices:
        return factorization.factors[factor_indices[key]]
    letters, _ = SHORT_STABILIZER_PATHS[key]
    return MODEL.word(*letters)


def test_seven_stabilizer_certificates_replay_in_faithful_b6():
    factorization = matsumoto_factorization()
    certificates = matsumoto_stabilizer_certificates()
    assert set(certificates) == {
        "b0",
        "b1",
        "b2",
        "c",
        "t_3",
        "t_1_t_5",
        "t_2_t_4",
    }
    assert {key: len(value["steps"]) for key, value in certificates.items()} == {
        "b0": 14,
        "b1": 28,
        "b2": 42,
        "c": 56,
        "t_3": 4,
        "t_1_t_5": 2,
        "t_2_t_4": 2,
    }
    for key, certificate in certificates.items():
        replay = replay_certificate(certificate, MODEL)
        target = factorization.global_conjugate(
            _conjugator_for_certificate(key), MODEL
        )
        assert replay.final.equal(target, MODEL)
        assert all(step["verified"] is True for step in certificate["steps"])


def test_permutation_image_is_the_exact_matching_normalizer():
    data = matsumoto_gluing_audit_data()["permutation_image"]
    assert data["perfect_matching"] == [sorted(pair) for pair in sorted(MATCHING, key=min)]
    assert data["projected_hurwitz_orbit"]["state_count"] == 2520
    assert data["matching_normalizer"]["order"] == 48
    assert data["lower_bound"]["generated_order"] == 48
    assert data["lower_bound"]["equals_matching_normalizer"]
    assert data["conclusion"]["claim_status"] == "exact_external"


def test_pointed_capping_model_sits_strictly_between_raw_and_closed():
    data = matsumoto_gluing_audit_data()["pointed_capping"]
    hierarchy = data["capping_hierarchy"]
    assert data["factorization"]["pointed_total_is_identity"]
    assert hierarchy["pointed_equalities"] == {
        "z_is_identity": True,
        "r_is_identity": False,
        "r_squared_is_identity": True,
        "commutator_is_identity": False,
        "three_chain_relator_is_identity": False,
    }
    assert hierarchy["after_forgetting_marked_point"] == {
        "commutator_is_identity": True,
        "three_chain_relator_is_identity": True,
    }
    assert data["known_stabilizer_certificates"][
        "all_raw_B6_endpoints_remain_equal_pointedly"
    ]
    assert all(
        data["known_stabilizer_certificates"]["endpoint_checks"].values()
    )
    assert POINTED_MODEL.calibration_report()["chain_intersections_are_standard"]
    assert data["independent_checker_agrees_on_recorded_words"]
    push = data["explicit_point_push"]
    assert push["pushing_loop_homology_in_cover_basis"] == [-1, 1, 0, 0]
    assert push["primitive"]
    assert push["vectors_form_integral_basis"]
    assert push["closed_identity"] and push["pointed_nonidentity"]


def test_separating_curves_split_into_two_matching_normalizer_orbits():
    data = matsumoto_gluing_audit_data()["separating_curve_orbits"]
    assert data["all_partition_count"] == 10
    assert [(orbit["kind"], orbit["size"]) for orbit in data["orbits"]] == [
        ("transversal", 4),
        ("nontransversal", 6),
    ]
    assert data["source_c"]["orbit"] == "transversal"
    assert data["targeted_d"]["orbit"] == "nontransversal"
    assert data["targeted_d"]["pointed_nonidentity"]
    assert data["targeted_d"]["closed_homology_is_identity"]
    assert data["not_proved"].startswith("this orbit separation does not prove")


def test_separating_torelli_twist_has_an_exact_centralizer_obstruction():
    data = matsumoto_gluing_audit_data()["torelli_stabilizer"]
    invariant = data["factorwise_centralizer_invariant"]
    assert invariant["source_pattern"] == [True] * 8
    assert invariant["doubled_source_pattern"] == [True] * 16
    assert invariant["doubled_d_target_pattern"] == [
        True,
    ] * 8 + [True, False, False, False] * 2

    candidate = data["separating_twist_d"]
    assert candidate["closed_homology_is_identity"]
    assert candidate["conjugated_factor_centralizer_pattern"] == [
        True,
        False,
        False,
        False,
    ] * 2
    assert candidate["noncommuting_zero_based_factor_indices"] == [
        1,
        2,
        3,
        5,
        6,
        7,
    ]
    witness = candidate["sphere_witness"]
    assert witness["before_coordinates"] != witness["after_coordinates"]
    assert witness["commutator_is_nonidentity"]
    assert candidate["proved_conclusions"] == [
        "F^d is not pure-Hurwitz equivalent to F in Gamma_(2,1)",
        "d is not in A_F",
        "the Torelli gluing double coset of d is nontrivial",
        "F F^d is not pure-Hurwitz equivalent to F F in Gamma_(2,1)",
    ]


def test_certified_point_push_stabilizers_span_the_minus_eigenspace():
    data = matsumoto_gluing_audit_data()["torelli_stabilizer"][
        "certified_torelli_stabilizer_elements"
    ]
    assert [row["pushing_loop_homology"] for row in data["elements"]] == [
        [-1, 0, 0, 0],
        [-3, 2, -1, 1],
        [-2, 2, -1, 1],
        [0, 0, 0, 0],
    ]
    assert all(row["pointed_nonidentity"] for row in data["elements"])
    assert all(row["closed_identity"] for row in data["elements"])
    assert data["minus_eigenspace"]["basis"] == [
        [1, 0, 0, 0],
        [0, -2, 1, -1],
    ]
    assert "contains all of V_-" in data["proved_conclusion"]


def test_point_push_candidate_is_not_overclaimed():
    data = matsumoto_gluing_audit_data()["torelli_stabilizer"]["point_push_k"]
    assert data["closed_homology_is_identity"]
    assert data["closed_identity"]
    assert data["conjugated_factor_centralizer_pattern"] == [True] * 8
    assert "membership in A_F remains unresolved" in data["status"]


def test_exact_pushing_loops_are_the_inverse_vanishing_cycles():
    data = matsumoto_gluing_audit_data()["torelli_stabilizer"]
    loops = data["exact_pushing_loops"]
    assert [
        row["pushing_loop"]
        for row in loops["half_monodromy_commutators"]
    ] == [
        [-1],
        [-1, 2, -3, 4, -1, 2, -1],
        [4, -1, 2, -3, 2, -1],
        [3, -2, 1, -3, 2, -1],
    ]
    assert all(
        row["equals_inverse_vanishing_cycle"]
        and row["all_four_inner_automorphism_images_verified"]
        and row["image_in_vanishing_quotient_Z2"] == [0, 0]
        for row in loops["half_monodromy_commutators"]
    )
    assert loops["point_push_k"] == {
        "pushing_loop": [2, -1],
        "notation": "x_2 x_1^-1",
        "all_four_inner_automorphism_images_verified": True,
        "image_in_vanishing_quotient_Z2": [1, 0],
        "proved_not_in_normal_closure_of_vanishing_cycles": True,
    }


def test_class_two_outer_quotient_excludes_k_from_monodromy_not_stabilizer():
    data = matsumoto_gluing_audit_data()["torelli_stabilizer"][
        "class_two_monodromy_screen"
    ]
    assert data["state_coordinate_count"] == 80
    assert data["inner_state_count"] == 81
    assert data["projected_M_order"] == 216
    assert not data["k_in_projected_M"]
    assert data["d_in_projected_M"]
    assert data["k_conjugates_each_factor_into_projected_M"]
    assert data["proved_conclusion"] == (
        "k is not in the pointed monodromy subgroup M"
    )
    assert "does not exclude k" in data["limitation"]


def test_candidate_gluings_pass_the_exact_fundamental_group_screen():
    data = matsumoto_gluing_audit_data()["torelli_stabilizer"][
        "fundamental_group_screen"
    ]
    assert data["vanishing_curve_words"] == {
        "B_0": [1],
        "B_1": [1, -2, 1, -4, 3, -2, 1],
        "B_2": [1, -2, 3, -2, 1, -4],
        "c": [1, -2, 3, -1, 2, -3],
    }
    expected_action = [[0, 0], [1, 0], [0, 1], [-2, 1]]
    assert data["candidate_actions_on_Z2"] == {
        "d": expected_action,
        "k": expected_action,
    }
    assert data["tietze_reduction"][-1] == (
        "the quotient is freely generated abelianly by x_2,x_3"
    )


def test_homology_image_saturates_the_integral_lattice_stabilizer():
    data = matsumoto_gluing_audit_data()["homology_image"]
    assert data["vanishing_lattice"]["description"] == "L={(x,y,x,y): x,y in Z}"
    assert data["vanishing_lattice"]["primitive_minor_determinant"] == 1
    assert data["half_monodromy"]["uv_basis_matrix"] == [
        [-1, 0, 0, 0],
        [0, -1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ]
    assert data["integral_stabilizer_theorem_inputs"]["conclusion"] == (
        "rho(A_F)=Stab_Sp4Z(L)"
    )
    assert data["finite_quotient_cross_checks"] == {
        "2": {
            "full_Sp4_image_order": 720,
            "full_lattice_stabilizer_order": 48,
            "generated_image_order": 48,
            "saturated": True,
        },
        "3": {
            "expected_SL2xSL2_order": 576,
            "generated_image_order": 576,
            "saturated": True,
        },
        "5": {
            "expected_SL2xSL2_order": 14400,
            "generated_image_order": 14400,
            "saturated": True,
        },
    }


def test_closed_normalizer_collapses_all_torelli_candidates_into_monodromy():
    data = matsumoto_gluing_audit_data()["closed_normalizer"]
    sources = data["literature_sources"]
    assert set(sources) == {
        "closed_centralizer",
        "liftable_group_presentation",
        "torus_braid_center",
    }
    assert all(len(source["pdf_sha256"]) == 64 for source in sources.values())
    cover = data["elliptic_cover_identification"]
    assert cover["J_squared_is_identity"]
    assert cover["J_chain_images"] == [5, 4, 3, 2, 1]

    centralizer = data["closed_centralizer_generators"]
    assert centralizer["all_commute_with_J"]
    assert set(centralizer["normalizes_H"]) == {
        "J",
        "A=t_1_t_5",
        "B=t_2_t_4",
        "C=t_3",
        "D=hyperelliptic",
    }

    presentation = data["kernel_presentation"]
    assert all(presentation["right_twist_lift_checks"].values())
    assert presentation["right_twist_lift_checks"]["(B A C)^3=J_upstairs"]
    assert presentation["normal_generators_upstairs"] == [
        "J",
        "C A^-2",
        "D (A B)^-3",
    ]
    assert all(
        presentation["specialized_presentation_checks_in_faithful_B3"].values()
    )
    assert [row["equal_in_faithful_closed_model"] for row in data["exact_kernel_identities"]] == [
        True,
        True,
        True,
    ]
    assert [row["right"] for row in data["exact_kernel_identities"]] == [
        "c^-1 B_2^-1",
        "c^-1",
        "c^2",
    ]

    theorems = data["proved_group_theorems"]
    assert theorems["monodromy_kernel"] == "H=ker(lambda) inside C_Gamma2(J)"
    assert theorems["normalizer"] == "N_Gamma2(H)=C_Gamma2(J)"
    assert theorems["torelli_intersection"] == (
        "N_Gamma2(H) intersect I_2 = H intersect I_2"
    )
    center = data["center_input"]
    assert "Mod(T^2,{two points})" in center["full_surface_braid_kernel"]
    assert "LMod_p2" in center["actual_liftable_kernel"]
    assert center["liftable_index"] == "[P:K]=4"
    assert center["quotient_center_is_trivial"]
    assert data["search_verdict"]["finite_non_Birman_candidate_list"] == []
    assert data["search_verdict"]["action"] == (
        "stop the Matsumoto normalizer branch"
    )


def test_intrinsic_centralizer_obstructs_arbitrary_global_conjugation():
    data = matsumoto_gluing_audit_data()["global_conjugation_obstruction"]
    assert set(data["literature_sources"]) == {
        "irreducible_subgroups",
        "pseudo_anosov_centralizers",
    }
    theorem = data["ordinary_group_theorem"]
    assert theorem["source_centralizer"] == (
        "C_Gamma2(H)=<J,D> is Klein four"
    )
    assert theorem["combined_centralizer"] == (
        "C_Gamma2(H_d)=<D> has order two"
    )
    assert theorem["torelli_classification"].startswith(
        "for every phi in I_2"
    )
    assert theorem["off_monodromy_centralizer"].endswith("=<D>")
    assert theorem["claim_status"] == "exact_external"

    exact = data["exact_closed_checks"]
    assert exact["J_squared_is_identity"]
    assert exact["D_squared_is_identity"]
    assert exact["D_commutes_with_standard_chain"]
    assert exact["d_homology_is_identity"]
    assert not exact["d_commutes_with_J"]
    assert exact["d_J_d_inverse_has_same_homology_as_J"]
    assert not exact["d_J_d_inverse_in_source_centralizer"]
    assert exact["homology_distinguishes_J_from_1_D_JD"]
    assert set(exact["source_centralizer_homology_matrices"]) == {
        "1",
        "J",
        "D",
        "J D",
    }
    assert exact["intersection_order"] == 2
    assert [row["name"] for row in exact["intersection"]] == ["1", "D"]

    conclusion = data["proved_conclusion"]
    assert "if and only if" in conclusion["torelli_iff"]
    assert "arbitrary simultaneous global conjugation" in conclusion[
        "closed_generalized_hurwitz"
    ]
    assert "not isomorphic" in conclusion["geometric_consequence"]
    assert conclusion["not_proved"] == [
        "the underlying four-manifolds are nondiffeomorphic",
        "either fibration has a second prime neck",
        "all Matsumoto self-sum gluing classes are classified",
    ]
    assert not data["evidence_boundary"]["bounded_search_used"]


def test_standard_twist_gluings_have_the_declared_H1_screen():
    candidates = matsumoto_gluing_audit_data()["homology_image"][
        "standard_gluing_candidates"
    ]
    assert candidates["identity"]["H1_quotient"] == {
        "determinantal_divisors": [1, 1],
        "free_rank": 2,
        "torsion_invariant_factors": [],
    }
    assert candidates["t_3"]["H1_quotient"] == candidates["identity"][
        "H1_quotient"
    ]
    for key in ("t_1", "t_2", "t_4", "t_5"):
        assert candidates[key]["H1_quotient"]["free_rank"] == 1
        assert candidates[key]["H1_quotient"]["torsion_invariant_factors"] == []
        assert not candidates[key]["preserves_L"]
    assert candidates["t_3"]["preserves_L"]


def test_matsumoto_gluing_audit_and_certificates_reject_tampering():
    data = matsumoto_gluing_audit_data()
    verify_matsumoto_gluing_audit(data)
    tampered = copy.deepcopy(data)
    tampered["research_reduction"]["not_proved"] = []
    with pytest.raises(CertificateError, match="exact regeneration"):
        verify_matsumoto_gluing_audit(tampered)

    certificate = copy.deepcopy(matsumoto_stabilizer_certificates()["t_3"])
    certificate["steps"][0]["index"] = 99
    with pytest.raises(CertificateError):
        replay_certificate(certificate, MODEL)
