from __future__ import annotations

import copy

import pytest

from huang_hurwitz.certificate import CertificateError
from huang_hurwitz.geometric_decomposition import (
    FIBER_EULER,
    W_SUMMANDS,
    d_cut_systems_pairwise_inequivalent,
    d_linear_cut_system,
    embedded_cut_invariant,
    genus2_kappa_one_decomposition_audit_data,
    geometric_decomposition_audit_data,
    individual_neck_invariant,
    individual_neck_orbit_audit_data,
    individual_neck_side_w_invariants,
    individual_neck_side_types,
    independent_check_geometric_decomposition,
    next_theorem_small_case_audit_data,
    small_m_exhaustive_audit,
    verify_geometric_decomposition_audit,
    verify_geometric_decomposition_independent_check,
    verify_genus2_kappa_one_decomposition_audit,
    verify_individual_neck_orbit_audit,
    verify_next_theorem_small_case_audit,
)
from huang_hurwitz.geometric_decomposition_literature import (
    geometric_decomposition_literature_audit_data,
    verify_geometric_decomposition_literature_audit,
)


def test_w_summand_topological_invariants_are_exact():
    assert FIBER_EULER == -2
    assert {
        index: (
            row.nonseparating,
            row.separating,
            row.euler_characteristic,
            row.signature,
            row.c1_squared,
            row.fundamental_group,
        )
        for index, row in W_SUMMANDS.items()
    } == {
        1: (4, 3, 3, -3, -3, "Z^2"),
        2: (6, 2, 4, -4, -4, "Z^2"),
        3: (16, 2, 14, -10, -2, "Z/2"),
        4: (18, 1, 15, -11, -3, "1"),
    }
    assert all(row.section_square == -1 for row in W_SUMMANDS.values())
    assert all(row.indecomposable for row in W_SUMMANDS.values())


def test_cut_and_cap_recovers_every_closed_summand():
    for m in range(1, 13):
        for r in range(m + 1):
            cut = d_linear_cut_system(m, r)
            assert len(cut["vertices"]) == 2 * m
            assert len(cut["edges"]) == 2 * m - 1
            for vertex in cut["vertices"]:
                assert (
                    vertex["complement_piece_euler"]
                    + vertex["boundary_components"] * FIBER_EULER
                    == vertex["recovered_capped_euler"]
                )
            assert cut["r_recovered_as_multiplicity_of_euler_4"] == r
            assert cut["total"] == {
                "nonseparating": 22 * m,
                "separating": 4 * m,
                "critical_points": 26 * m,
                "euler_characteristic": 26 * m - 4,
                "signature": -14 * m,
                "c1_squared": 10 * m - 8,
                "fundamental_group": "1",
                "boundary_power": 2 * m,
                "section_square": -2 * m,
                "summands": 2 * m,
                "necks": 2 * m - 1,
            }


def test_all_d_cut_systems_are_pairwise_distinguished_by_ambient_invariant():
    for m in range(1, 13):
        assert d_cut_systems_pairwise_inequivalent(m)
        invariants = [embedded_cut_invariant(m, r) for r in range(m + 1)]
        assert len(set(invariants)) == m + 1


def test_small_m_audit_exhausts_every_profile_and_pair():
    audit = small_m_exhaustive_audit(2, 4)
    assert audit["profiles_checked"] == 12
    assert audit["unordered_pairs_checked"] == 19
    assert audit["all_pairs_distinguished"]
    assert all(case["all_pairs_distinguished"] for case in audit["cases"])


def test_geometric_decomposition_artifacts_regenerate_and_independently_check():
    audit = geometric_decomposition_audit_data()
    verify_geometric_decomposition_audit(audit)
    independent = independent_check_geometric_decomposition(audit)
    verify_geometric_decomposition_independent_check(independent, audit)
    assert independent["profiles_checked"] == 12
    assert independent["unordered_pairs_checked"] == 19
    assert independent["every_profile_reconstructed"]
    assert independent["every_pair_checked"]
    assert audit["stretch_goal"]["all_prime_decompositions_classified"] is False
    assert audit["stretch_goal"]["forbidden_upgrade"] == (
        "do not claim #Dec(X_m)=m+1"
    )
    assert all(
        "not every individual neck" not in limit for limit in audit["limits"]
    )


def test_independent_checker_rejects_tampered_profile():
    audit = geometric_decomposition_audit_data()
    tampered = copy.deepcopy(audit)
    tampered["small_m_exhaustive"]["cases"][0]["profiles"][0][
        "closed_summand_euler_multiset"
    ][0] = 99
    with pytest.raises(CertificateError, match="wrong Euler multiset"):
        independent_check_geometric_decomposition(tampered)


def test_independent_checker_rejects_missing_pair():
    audit = geometric_decomposition_audit_data()
    tampered = copy.deepcopy(audit)
    tampered["small_m_exhaustive"]["cases"][1]["pair_checks"].pop()
    with pytest.raises(CertificateError, match="wrong pair-check count"):
        independent_check_geometric_decomposition(tampered)


def test_exact_regeneration_rejects_tampering():
    audit = geometric_decomposition_audit_data()
    tampered = copy.deepcopy(audit)
    tampered["theorem"]["decomposition_count_lower_bound"] = "m"
    with pytest.raises(CertificateError, match="does not match regeneration"):
        verify_geometric_decomposition_audit(tampered)


def test_literature_audit_is_conservative_and_regenerable():
    audit = geometric_decomposition_literature_audit_data()
    verify_geometric_decomposition_literature_audit(audit)
    assert audit["important_nonclaim"]["Baykur_problem_9_answered"] is False
    assert (
        audit["prior_art_boundary"]["exact_D_m_r_unbounded_genus2_family"][
            "level"
        ]
        == "conjecture"
    )
    assert audit["Park_bridge_status"]["type_pattern_match"] is True
    assert audit["Park_bridge_status"]["Z2_equals_W3"] is False
    assert "figure-only" in audit["Park_bridge_status"]["exact_word_source_lock"]
    assert "six special curves" in audit["Park_bridge_status"]["geometry_gate"]


def test_genus2_kappa_one_type_profiles_are_rigid():
    audit = genus2_kappa_one_decomposition_audit_data()
    verify_genus2_kappa_one_decomposition_audit(audit)
    assert audit["equality_summand_types"] == [[6, 2], [20, 0]]
    assert {
        tuple(row["total_type"]): tuple(
            tuple(item) for item in row["summand_type_multiset"]
        )
        for row in audit["possible_total_profiles"]
    } == {
        (12, 4): ((6, 2), (6, 2)),
        (26, 2): ((6, 2), (20, 0)),
        (40, 0): ((20, 0), (20, 0)),
    }
    assert all(
        row["profile_count"] == 1 for row in audit["possible_total_profiles"]
    )


def test_genus2_kappa_one_audit_rejects_tampering():
    audit = genus2_kappa_one_decomposition_audit_data()
    tampered = copy.deepcopy(audit)
    tampered["equality_summand_types"].append([13, 1])
    with pytest.raises(CertificateError, match="does not match regeneration"):
        verify_genus2_kappa_one_decomposition_audit(tampered)


def test_next_theorem_small_case_audit_separates_profiles_from_orbits():
    audit = next_theorem_small_case_audit_data()
    verify_next_theorem_small_case_audit(audit)
    direction_a = audit["direction_A_m1"]
    assert direction_a["maximum_number_of_nontrivial_summands"] == 2
    assert direction_a["admissible_prime_type_profiles"] == [
        [[4, 3], [18, 1]],
        [[6, 2], [16, 2]],
    ]
    assert "not proved" not in direction_a["proved"]
    assert "remain unclassified" in direction_a["not_proved"]
    assert direction_a["m2_started"] is False


def test_next_theorem_small_case_audit_screens_naive_w5_family():
    audit = next_theorem_small_case_audit_data()
    screen = audit["direction_B_kappa_one"]["standard_mixed_profile_screen"]
    assert set(screen["W5_factor_labels"]) == {
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
    }
    assert "Auroux Lemma 6(b)" in screen["structural_result"]
    assert "selected native neck is preserved" in screen["relative_consequence"]
    assert "singleton" in screen["double_coset_consequence"]
    assert "cannot produce" in screen["verdict"]
    assert "(12,4)" in audit["direction_B_kappa_one"][
        "smallest_surviving_test"
    ]


def test_next_theorem_small_case_audit_rejects_tampering():
    audit = next_theorem_small_case_audit_data()
    tampered = copy.deepcopy(audit)
    tampered["direction_A_m1"]["maximum_number_of_nontrivial_summands"] = 3
    with pytest.raises(CertificateError, match="does not match regeneration"):
        verify_next_theorem_small_case_audit(tampered)


def test_individual_neck_orbit_formula_and_complete_collisions():
    audit = individual_neck_orbit_audit_data()
    verify_individual_neck_orbit_audit(audit)
    for case in audit["finite_audit"]:
        m = case["m"]
        assert case["neck_occurrences"] == (m + 1) * (2 * m - 1)
        assert case["ambient_diffeomorphism_orbits"] == (m + 1) ** 2 - 2
        assert case["within_each_system_pairwise_inequivalent"]
        assert len(case["occurrences"]) == case["neck_occurrences"]
        assert {
            (item["r"], item["edge"])
            for item in case["occurrences"]
        } == {
            (r, edge)
            for r in range(m + 1)
            for edge in range(1, 2 * m)
        }
        for occurrence in case["occurrences"]:
            r = occurrence["r"]
            edge = occurrence["edge"]
            assert occurrence["side_types"] == [
                list(item) for item in individual_neck_side_types(m, r, edge)
            ]
            assert occurrence["side_w_invariants"] == [
                list(item)
                for item in individual_neck_side_w_invariants(m, r, edge)
            ]
            assert occurrence["side_euler_signature"] == [
                list(item) for item in individual_neck_invariant(m, r, edge)
            ]
        expected = {
            tuple((r, edge) for r in range(m - edge + 1))
            for edge in range(1, m)
        } | {
            tuple((r, 2 * m - edge) for r in range(m - edge + 1))
            for edge in range(1, m)
        }
        observed = {
            tuple((item["r"], item["edge"]) for item in collision["occurrences"])
            for collision in case["collision_orbits"]
        }
        assert observed == expected
        for collision in case["collision_orbits"]:
            expected_w_invariants = tuple(
                tuple(item) for item in collision["side_w_invariants"]
            )
            assert collision["boundary_power_check"] is True
            assert all(
                individual_neck_side_w_invariants(
                    m, occurrence["r"], occurrence["edge"]
                )
                == expected_w_invariants
                for occurrence in collision["occurrences"]
            )


def test_individual_neck_side_invariant_recovers_type_pair():
    for m in range(1, 9):
        for r in range(m + 1):
            for edge in range(1, 2 * m):
                types = individual_neck_side_types(m, r, edge)
                invariant = individual_neck_invariant(m, r, edge)
                reconstructed = []
                for euler, signature in invariant:
                    total_cycles = euler + 4
                    weighted_cycles = -5 * signature
                    nonseparating = (weighted_cycles - total_cycles) // 2
                    separating = total_cycles - nonseparating
                    reconstructed.append((nonseparating, separating))
                assert tuple(sorted(reconstructed)) == types


def test_matching_n_s_does_not_in_general_determine_boundary_power():
    # W3^3 and W2^2 W4^2 have the same aggregate vanishing-cycle type but
    # different products t_delta^3 and t_delta^4 in Gamma_2^1.
    assert (3, 3 * 16, 3 * 2) == (3, 48, 6)
    assert (4, 2 * 6 + 2 * 18, 2 * 2 + 2 * 1) == (4, 48, 6)
    assert individual_neck_orbit_audit_data()["matching_type_warning"] == {
        "same_n_s_does_not_force_same_k": True,
        "counterexample": {
            "left": {"word": "W3^3", "k": 3, "n": 48, "s": 6},
            "right": {"word": "W2^2 W4^2", "k": 4, "n": 48, "s": 6},
            "consequence": (
                "the two sides have different products t_delta^3 and "
                "t_delta^4, so the arbitrary-W theorem cannot be applied "
                "from (n,s) alone"
            ),
        },
    }


def test_individual_neck_audit_rejects_tampering():
    audit = individual_neck_orbit_audit_data()
    tampered = copy.deepcopy(audit)
    tampered["finite_audit"][1]["ambient_diffeomorphism_orbits"] += 1
    with pytest.raises(CertificateError, match="does not match regeneration"):
        verify_individual_neck_orbit_audit(tampered)


def test_all_claim_levels_use_the_spec_vocabulary():
    allowed = {"formal", "exact_external", "bounded_search", "assumption", "conjecture"}
    audit = geometric_decomposition_audit_data()
    assert set(audit["claim_levels"].values()) <= allowed
    literature = geometric_decomposition_literature_audit_data()
    assert {
        item["level"] for item in literature["prior_art_boundary"].values()
    } <= allowed
    kappa_one = genus2_kappa_one_decomposition_audit_data()
    assert set(kappa_one["claim_levels"].values()) <= allowed
    necks = individual_neck_orbit_audit_data()
    assert set(necks["claim_levels"].values()) <= allowed
    next_theorem = next_theorem_small_case_audit_data()
    assert set(next_theorem["claim_levels"].values()) <= allowed


@pytest.mark.parametrize(("m", "r"), [(0, 0), (2, -1), (2, 3), (True, 0)])
def test_cut_system_rejects_invalid_parameters(m, r):
    with pytest.raises(ValueError):
        d_linear_cut_system(m, r)


@pytest.mark.parametrize(("m", "r", "edge"), [(1, 0, 0), (1, 0, 2), (2, 3, 1), (2, 0, True)])
def test_individual_neck_rejects_invalid_parameters(m, r, edge):
    with pytest.raises(ValueError):
        individual_neck_side_types(m, r, edge)
