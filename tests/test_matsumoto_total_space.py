from __future__ import annotations

import copy
from fractions import Fraction
from itertools import product
from math import gcd

import pytest

from huang_hurwitz.certificate import CertificateError
from huang_hurwitz.flipper_model import FlipperSphereBraidModel
from huang_hurwitz.free_group import FreeWord
from huang_hurwitz.factorization import Factorization
from huang_hurwitz.matsumoto_gluing import (
    MODEL as MATSUMOTO_BRAID_MODEL,
    POINTED_OUTER_MODEL,
    matsumoto_factorization,
    matsumoto_gluing_audit_data,
)
from huang_hurwitz.matsumoto_total_space import (
    D_CURVE_WORD,
    D_DOWNSTAIRS_ORBIFOLD_WORD,
    SURFACE_RELATOR_WORD,
    fox_row_in_ZZ2,
    matsumoto_total_space_audit_data,
    quotient_image,
    right_fox_row_in_ZZ2,
    verify_matsumoto_total_space_audit,
)


def _integer_determinant(matrix: list[list[int]]) -> int:
    """Independent fraction-free determinant for audit regression tests."""

    size = len(matrix)
    work = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for pivot_index in range(size - 1):
        if work[pivot_index][pivot_index] == 0:
            swap = next(
                index
                for index in range(pivot_index + 1, size)
                if work[index][pivot_index] != 0
            )
            work[pivot_index], work[swap] = work[swap], work[pivot_index]
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                work[row][column] = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                ) // previous
        previous = pivot
        for row in range(pivot_index + 1, size):
            work[row][pivot_index] = 0
    return sign * work[-1][-1]


def _matrix_vector(
    matrix: list[list[int]],
    vector: list[int],
) -> list[int]:
    return [
        sum(entry * coefficient for entry, coefficient in zip(row, vector, strict=True))
        for row in matrix
    ]


def test_separating_surgery_slope_dies_in_exact_matsumoto_quotient():
    assert D_DOWNSTAIRS_ORBIFOLD_WORD == (3, 4, 5, 3, 4, 5)
    assert quotient_image(D_CURVE_WORD) == (0, 0)
    data = matsumoto_total_space_audit_data()
    assert data["exact_group_screen"]["d_curve_lift_checked"]
    assert data["exact_group_screen"]["d_curve_image"] == [0, 0]
    assert data["exact_group_screen"]["all_vanishing_curve_images_zero"]


def test_exact_d_surface_B0_identity_is_independently_free_reduced():
    data = matsumoto_total_space_audit_data()
    screen = data["exact_group_screen"]["exact_d_surface_B0_identity"]

    g = FreeWord.from_letters((1, -2))
    surface_relator = FreeWord.from_letters(SURFACE_RELATOR_WORD)
    conjugated_surface = g.inverse() * surface_relator * g
    conjugated_negative_B0 = FreeWord.from_letters((2, -1, -2))
    positive_B0 = FreeWord.from_letters((1,))
    recovered = conjugated_surface * conjugated_negative_B0 * positive_B0

    assert recovered.letters == D_CURVE_WORD
    assert list(conjugated_surface.letters) == screen["conjugated_surface_relator"]
    assert list(recovered.letters) == screen["freely_reduced_product"]
    assert "not an embedded band" in screen["scope"]


def test_downstairs_d_support_and_matsumoto_arc_geometry_are_exact():
    data = matsumoto_total_space_audit_data()
    screen = data["exact_group_screen"]["downstairs_d_support_geometry"]
    sphere = FlipperSphereBraidModel(6)
    delta = tuple(screen["d_support_lamination_coordinates"])
    source_c = tuple(screen["source_c_support_lamination_coordinates"])

    assert sphere.is_right_twist_about_coordinates(
        sphere.word(4, 3).power(3), delta
    )
    assert sphere.is_right_twist_about_coordinates(
        sphere.word(4, 3).power(6), delta, power=2
    )
    assert sphere.is_right_twist_about_coordinates(
        sphere.word(2, 1).power(3), source_c
    )

    source_conjugators = (
        ((1, 2, 3, 4), 5),
        ((1, 1, 2, 3), 4),
        ((2, 1, 1, 2), 3),
    )
    observed = {}
    for label, (conjugator, central_generator) in zip(
        ("B_0", "B_1", "B_2"), source_conjugators, strict=True
    ):
        base_name = chr(ord("a") + central_generator - 1)
        coordinates = sphere.image_lamination_coordinates(
            sphere.word(*conjugator), base_name
        )
        factor = sphere.word(
            *conjugator,
            central_generator,
            *(-letter for letter in reversed(conjugator)),
        )
        assert sphere.is_right_twist_about_coordinates(
            factor, coordinates, half_twist=True
        )
        assert list(coordinates) == screen["nonseparating_arc_coordinates"][label]
        observed[label] = sphere.geometric_intersection_coordinates(
            coordinates, delta
        )
    observed["source_c_support"] = sphere.geometric_intersection_coordinates(
        source_c, delta
    )
    assert observed == {
        "B_0": 0,
        "B_1": 2,
        "B_2": 4,
        "source_c_support": 2,
    }
    assert observed == screen["downstairs_geometric_intersections_with_delta"]

    with pytest.raises(ValueError, match="wrong length"):
        sphere.geometric_intersection_coordinates((0,), delta)
    with pytest.raises(ValueError, match="nonnegative"):
        sphere.is_right_twist_about_coordinates(
            sphere.identity(), (-1,) + delta[1:]
        )


def test_identity_double_elliptic_model_and_deck_obstruction_are_exact():
    data = matsumoto_total_space_audit_data()
    screen = data["identity_sum_elliptic_model"]
    source = screen["source_model"]["branch_components"]
    identity = screen["identity_double"]
    branch = identity["branch_components"]

    # The identity sum glues the two S^2-disk quotient directions.  The two
    # horizontal pairs concatenate, while matching vertical halves join to
    # the same two vertical spheres.
    assert source == {
        "horizontal_T2": 2,
        "vertical_S2": 2,
        "normal_crossings": 4,
    }
    assert branch == {
        "horizontal_T2": 4,
        "vertical_S2": 2,
        "normal_crossings": 8,
    }
    assert branch["horizontal_T2"] == 2 * source["horizontal_T2"]
    assert branch["vertical_S2"] == source["vertical_S2"]
    assert branch["normal_crossings"] == (
        branch["horizontal_T2"] * branch["vertical_S2"]
    )

    # Euler characteristic of the normal-crossing branch union and its
    # resolved double cover.  Each A_1 resolution adds one.
    quotient_euler = 0  # e(T^2 x S^2)
    branch_euler = (
        branch["horizontal_T2"] * 0
        + branch["vertical_S2"] * 2
        - branch["normal_crossings"]
    )
    singular_cover_euler = 2 * quotient_euler - branch_euler
    resolved_euler = singular_cover_euler + branch["normal_crossings"]
    assert resolved_euler == identity["invariants"]["euler_characteristic"] == 12
    assert identity["invariants"]["signature"] == -8
    assert (
        resolved_euler + identity["invariants"]["signature"]
    ) // 4 == identity["invariants"]["holomorphic_euler_characteristic"] == 1
    assert identity["singular_fibers"] == {"Kodaira_type_I0_star": 2}

    # Independently reconstruct J from the first Matsumoto half and act on
    # the exact d-support lamination.  Intersection two makes the supports
    # distinct, which is the concrete input to the all-n nonzero twist-power
    # argument in the report.
    sphere = FlipperSphereBraidModel(6)
    factorization = matsumoto_factorization()
    half_monodromy = Factorization(factorization.factors[:4]).product(
        MATSUMOTO_BRAID_MODEL
    )
    obstruction = screen["nonzero_power_patch_obstruction"]
    delta = tuple(obstruction["d_support_lamination_coordinates"])
    observed_image = sphere.image_lamination_coordinates_from_coordinates(
        half_monodromy,
        delta,
    )
    assert list(observed_image) == obstruction[
        "J_d_support_lamination_coordinates"
    ]
    assert observed_image != delta
    assert sphere.geometric_intersection_coordinates(
        delta,
        observed_image,
    ) == obstruction["downstairs_geometric_intersection"] == 2
    assert obstruction["piecewise_deck_candidates"] == {
        "full_source_monodromy_centralizer": ["1", "J", "D", "J D"],
        "elliptic_involutions_with_torus_quotient": ["J", "J D"],
        "central_hyperelliptic_involution_with_sphere_quotient": "D",
        "homology_traces": {"J": 0, "D": -4, "J D": 0},
    }
    assert "exactly when k=0" in obstruction["proved_conclusion"]
    assert "not diffeomorphic" in obstruction["not_proved"][2]

    with pytest.raises(ValueError, match="wrong length"):
        sphere.image_lamination_coordinates_from_coordinates(
            half_monodromy,
            (0,),
        )


def test_full_ruled_pair_rohlin_obstruction_hypotheses_fail_exactly():
    data = matsumoto_total_space_audit_data()
    screen = data["full_pair_extension_literature_screen"]
    pair = screen["ambient_pair"]
    form = pair["intersection_form"]
    fiber = pair["fiber_class"]
    fiber_mod_two = [coefficient % 2 for coefficient in fiber]
    w2_dual = pair["PD_w2_mod_two"]

    assert pair["ordered_H2_basis"] == ["A", "B", "E_1", "E_2", "E_3", "E_4"]
    assert fiber == [2, 1, -1, -1, -1, -1]
    assert fiber_mod_two == pair["fiber_class_mod_two"] == [0, 1, 1, 1, 1, 1]
    assert w2_dual == [0, 0, 1, 1, 1, 1]

    # Independently verify the characteristic-vector identity for PD(w_2),
    # and exhibit A as a direct witness that the fiber is not characteristic.
    assert [value % 2 for value in _matrix_vector(form, w2_dual)] == [
        form[index][index] % 2 for index in range(len(form))
    ]
    assert sum(form[0][index] * fiber[index] for index in range(len(fiber))) % 2 == 1
    assert form[0][0] % 2 == 0
    assert fiber_mod_two != w2_dual
    assert pair["H1_mod_two_rank"] == 2

    # The independent closed mapping-class audit verifies that d is Torelli.
    # Hence any obstruction seeing only the induced mod-two homology action
    # would collapse even if a suitable quadratic refinement were available.
    gluing = matsumoto_gluing_audit_data()
    assert gluing["global_conjugation_obstruction"]["exact_closed_checks"][
        "d_homology_is_identity"
    ]
    assert gluing["torelli_stabilizer"]["separating_twist_d"][
        "closed_homology_is_identity"
    ]
    exterior = screen["exterior_group_peripheral_screen"]
    group_screen = gluing["torelli_stabilizer"]["fundamental_group_screen"]
    quotient_images = [
        group_screen["quotient_map_to_Z2"][generator]
        for generator in ("x_1", "x_2", "x_3", "x_4")
    ]
    assert exterior["fundamental_group"] == "Z^2"
    assert exterior["surface_generator_images"] == quotient_images
    assert exterior["d_induced_surface_generator_images"] == group_screen[
        "candidate_actions_on_Z2"
    ]["d"] == quotient_images
    assert exterior["fiber_meridian_image"] == [0, 0]
    assert "no extension obstruction" in exterior["scope"]
    relative = screen["relative_laurent_chain_screen"]
    family = data["section_completed_equivariant_family"]
    assert family["fox_power_law"] == relative["d_Fox_power_law"]
    assert all(family["nilpotence_checks"].values())
    assert all(family["B_boundary_transition_checks"].values())
    assert "no ambient diffeomorphism follows" in relative["smooth_gap"]
    assert "neither proves nor disproves" in screen["scope"]


def test_ozbagci_stipsicz_twist_is_not_the_torelli_power_family():
    data = matsumoto_total_space_audit_data()
    comparison = data["adjacent_twisted_self_sum_comparison"]
    old = comparison["ozbagci_stipsicz_family"]
    present = comparison["present_family"]

    assert old["conjugator"] == "h=D(a_2), a nonseparating Dehn twist"
    assert old["fundamental_group"] == "Z direct_sum Z_n"
    assert present["conjugator"] == "d is a separating Torelli Dehn twist"
    assert present["fundamental_group"] == "Z^2 for every n"

    # Abelianizing the source-locked presentation
    # <a_2,b_2 | [a_2,b_2],a_2^n> leaves one free generator and one cyclic
    # summand of order |n| (with n=0 giving a second free generator).
    for exponent in range(-8, 9):
        relation_row = (exponent, 0)
        relation_rank = int(any(relation_row))
        free_rank = 2 - relation_rank
        nonzero_invariant = gcd(*(abs(entry) for entry in relation_row))
        torsion_orders = (
            [nonzero_invariant] if nonzero_invariant > 1 else []
        )
        if exponent == 0:
            assert (free_rank, torsion_orders) == (2, [])
        else:
            assert (free_rank, torsion_orders) == (
                1,
                [] if abs(exponent) == 1 else [abs(exponent)],
            )
    assert "not members" in comparison["conclusion"]


def test_equivariant_planar_candidate_and_bounded_screens_are_exact():
    data = matsumoto_total_space_audit_data()
    screen = data["relation_module_screen"]["framed_annulus_extension_screen"]
    ordinary_zero = screen["ordinary_zero_adjustment"]

    # Independently compute -(1-u)(1-u^-1).  Its augmentation is zero, but
    # the Laurent polynomial itself is nonzero; forgetting this distinction
    # would incorrectly promote a chain-level class to a planar-disk witness.
    def multiply(left, right):
        result = {}
        for (left_u, left_v), left_coefficient in left.items():
            for (right_u, right_v), right_coefficient in right.items():
                exponent = (left_u + right_u, left_v + right_v)
                result[exponent] = (
                    result.get(exponent, 0)
                    + left_coefficient * right_coefficient
                )
        return {
            exponent: coefficient
            for exponent, coefficient in result.items()
            if coefficient
        }

    def add(*polynomials):
        result = {}
        for polynomial in polynomials:
            for exponent, coefficient in polynomial.items():
                result[exponent] = result.get(exponent, 0) + coefficient
        return {
            exponent: coefficient
            for exponent, coefficient in result.items()
            if coefficient
        }

    def involute(polynomial):
        return {
            (-u_exponent, -v_exponent): coefficient
            for (u_exponent, v_exponent), coefficient in polynomial.items()
        }

    def deserialize(entries):
        return {
            (u_exponent, v_exponent): coefficient
            for u_exponent, v_exponent, coefficient in entries
        }

    one_minus_u = {(0, 0): 1, (1, 0): -1}
    one_minus_u_inverse = {(0, 0): 1, (-1, 0): -1}
    expected = {
        exponent: -coefficient
        for exponent, coefficient in multiply(
            one_minus_u, one_minus_u_inverse
        ).items()
    }
    serialized_expected = [
        [u_exponent, v_exponent, coefficient]
        for (u_exponent, v_exponent), coefficient in sorted(expected.items())
    ]

    assert screen["split_d_particular_self_pairing"] == [[0, 0, -2]]
    assert ordinary_zero["ordinary_self_value"] == 0
    assert ordinary_zero["full_equivariant_self_pairing"] == (
        serialized_expected
    )
    assert serialized_expected == [[-1, 0, 1], [0, 0, -2], [1, 0, 1]]
    assert sum(expected.values()) == 0
    assert expected

    gram_data = screen["affine_adjustment_gram"]
    assert gram_data["basis_labels"][:2] == [
        "split_d_particular",
        "B_0_difference",
    ]
    gram = [
        [deserialize(entries) for entries in row]
        for row in gram_data["matrix"]
    ]
    assert len(gram) == 7
    assert all(len(row) == 7 for row in gram)
    assert all(
        gram[row][column] == involute(gram[column][row])
        for row in range(7)
        for column in range(7)
    )
    coefficients = [{(0, 0): 1}, {(0, 0): -1}, *({} for _ in range(5))]
    replayed = {}
    for row in range(7):
        for column in range(7):
            replayed = add(
                replayed,
                multiply(
                    multiply(coefficients[row], gram[row][column]),
                    involute(coefficients[column]),
                ),
            )
    assert replayed == expected

    searches = screen["bounded_zero_pairing_searches"]
    assert (
        searches["constant_all_six_kernel_coefficients"]["cases_checked"],
        searches["constant_all_six_kernel_coefficients"][
            "zero_pairing_witnesses"
        ],
    ) == (15625, 0)
    assert (
        searches["one_signed_monomial_on_one_kernel_generator"]["cases_checked"],
        searches["one_signed_monomial_on_one_kernel_generator"][
            "zero_pairing_witnesses"
        ],
    ) == (2028, 0)
    assert (
        searches[
            "three_signed_duplicate_monomials_with_ordinary_square_zero"
        ]["cases_checked"],
        searches[
            "three_signed_duplicate_monomials_with_ordinary_square_zero"
        ]["zero_pairing_witnesses"],
    ) == (46950, 0)
    assert "finite falsification" in searches["scope"]
    assert data["claim_levels"][
        "simple_planar_candidate_adjustment_search"
    ] == "bounded_search"


def test_closed_kernel_isotropic_vectors_have_even_B0_augmentation():
    data = matsumoto_total_space_audit_data()
    screen = data["relation_module_screen"]["framed_annulus_extension_screen"]
    exact = screen["closed_kernel_isotropic_screen"]

    def deserialize(entries):
        return {
            (u_exponent, v_exponent): coefficient
            for u_exponent, v_exponent, coefficient in entries
        }

    def add(left, right):
        result = dict(left)
        for exponent, coefficient in right.items():
            result[exponent] = result.get(exponent, 0) + coefficient
        return {
            exponent: coefficient
            for exponent, coefficient in result.items()
            if coefficient
        }

    def multiply(left, right):
        result = {}
        for (left_u, left_v), left_coefficient in left.items():
            for (right_u, right_v), right_coefficient in right.items():
                exponent = (left_u + right_u, left_v + right_v)
                result[exponent] = (
                    result.get(exponent, 0)
                    + left_coefficient * right_coefficient
                )
        return {
            exponent: coefficient
            for exponent, coefficient in result.items()
            if coefficient
        }

    full_gram = screen["affine_adjustment_gram"]["matrix"]
    kernel_gram = [
        [deserialize(full_gram[row][column]) for column in range(1, 7)]
        for row in range(1, 7)
    ]
    radical_vectors = [
        [deserialize(entry) for entry in vector]
        for vector in exact["radical_generators_over_fraction_field"]
    ]
    for vector in radical_vectors:
        for row in kernel_gram:
            value = {}
            for entry, coefficient in zip(row, vector, strict=True):
                value = add(value, multiply(entry, coefficient))
            assert value == {}

    assert exact["fraction_field_rank"] == 4
    assert exact["all_5_by_5_minors_zero"]
    assert exact["unitary_signature"] == "four negative and two zero"
    assert exact["unitary_principal_minor_blocks"] == {
        "indices_0_1_4_5": [
            [[0, 0, -2]],
            [[-1, 0, -1], [0, 0, 2], [1, 0, -1]],
            [[-1, 0, 1], [0, 0, -2], [1, 0, 1]],
            [[-1, 0, -1], [0, 0, 2], [1, 0, -1]],
        ],
        "indices_2_3_4_5": [
            [[0, 0, -2]],
            [[-1, 0, 1], [0, 0, 2], [1, 0, 1]],
            [[-1, 0, -1], [0, 0, -2], [1, 0, -1]],
            [[-1, 0, 1], [0, 0, 2], [1, 0, 1]],
        ],
        "interpretation": (
            "on |u|=1 the respective second minors are "
            "2-u-u^-1=4 sin^2(theta/2) and "
            "2+u+u^-1=4 cos^2(theta/2); at least one is "
            "positive, and the leading signs are -,+,-,+"
        ),
    }
    assert "even augmentation" in exact["certified_parity_consequence"]
    assert "primitive odd B_0" in exact["fixed_handlebody_conclusion"]
    assert exact["claim_status"] == "formal"
    assert (
        data["claim_levels"]["fixed_handlebody_B0_cuff_isotropic_obstruction"]
        == "formal"
    )


def test_standard_fintushel_stern_page_boundary_shortcut_is_refuted():
    data = matsumoto_total_space_audit_data()
    screen = data["fintushel_stern_page_boundary_screen"]

    assert screen["all_source_factors_commute_with_J"]
    assert screen["source_c_separating_orbit"] == "transversal"
    assert screen["targeted_d_separating_orbit"] == "nontransversal"
    assert not screen["d_commutes_with_J"]
    assert "cannot be the boundary twist" in screen["conclusion"]
    assert "only the direct" in screen["scope"]
    assert "does not rule out" in screen["scope"]
    assert (
        data["claim_levels"]["standard_FS_page_boundary_shortcut_for_d"]
        == "exact_external"
    )


def test_monden_yabuguchi_changed_handlebody_shortcut_is_out_of_scope():
    data = matsumoto_total_space_audit_data()
    screen = data["monden_yabuguchi_changed_handlebody_screen"]

    assert screen["published_factorization_pattern"] == "Phi(W)^2 * W^2"
    assert screen["genus_two_half_word"] == "W=D_0 D_1 D_2 c_1"
    assert screen["source_locked_page_boundary"] == {
        "name": "c",
        "word": [2, 1] * 6,
        "formula": "c=(t_2 t_1)^6",
    }
    assert screen["target_transverse_boundary"] == {
        "name": "d",
        "word": [4, 3] * 6,
        "formula": "d=(t_4 t_3)^6",
    }
    assert screen["exact_page_boundary_intersection"] == 2
    assert screen["half_monodromy_test"] == {
        "aligned_page_boundary_twist_commutes_with_J": True,
        "target_d_commutes_with_J": False,
    }
    assert not screen["kirby_proof_scope"]["framings_tracked"]
    assert not screen["kirby_proof_scope"]["unused_two_handles_tracked"]
    assert "aligned c-page" in screen["conclusion"]
    assert "neither proves nor disproves" in screen["scope"]
    assert (
        data["claim_levels"][
            "monden_yabuguchi_changed_handlebody_shortcut_for_d"
        ]
        == "exact_external"
    )
    source = data["source_lock"]["monden_yabuguchi"]
    assert source["source_sha256"] == (
        "dd52c9a39a41c52386bb07644555de9f464cb0d8491c00f69f8bbd91a2647b2a"
    )


def test_total_space_arithmetic_and_complement_boundary_are_explicit():
    topology = matsumoto_total_space_audit_data()["topology"]
    assert topology["vanishing_cycle_type"] == [12, 4]
    assert (topology["euler_characteristic"], topology["signature"]) == (12, -8)
    assert (topology["b_1"], topology["b_2_plus"], topology["b_2_minus"]) == (
        2,
        3,
        11,
    )
    assert topology["surgery_torus_homology_class"] == 0
    assert topology["complement_H1"] == "Z^3"
    assert not topology["published_pi1_isomorphism_hypothesis_holds"]


def test_identity_sum_w2_type_and_reduced_integer_lattice_are_exact():
    data = matsumoto_total_space_audit_data()
    screen = data["identity_sum_w2_screen"]
    form = screen["intersection_form"]
    degree = screen["classifying_map_degree_vector"]
    characteristic = screen["characteristic_vector_PD_c_star_omega"]

    assert len(form) == len(degree) == len(characteristic) == 14
    assert all(len(row) == 14 for row in form)
    assert _integer_determinant(form) == -1
    assert [form[index][index] % 2 for index in range(14)] == [
        value % 2 for value in degree
    ]
    assert _matrix_vector(form, characteristic) == degree
    assert sum(
        coordinate * value
        for coordinate, value in zip(characteristic, degree, strict=True)
    ) == 0

    root_gram = screen["negative_E8_gram"]
    assert len(root_gram) == 8
    assert _integer_determinant(root_gram) == 1
    assert [root_gram[index][index] for index in range(8)] == [-2] * 8
    assert abs(screen["degree_kernel_completion_determinant"]) == 1

    reduced = screen["ordinary_reduced_form"]
    assert len(reduced) == 12
    assert _integer_determinant(reduced) == 1
    assert screen["type"] == "III (nonspin with spin universal cover)"
    assert screen["all_X_n_type"] == "III"
    assert "augmentation-level target" in screen["equivariant_scope"]
    assert "does not prove" in screen["equivariant_scope"]
    assert data["claim_levels"]["all_total_spaces_have_w2_type_III"] == (
        "exact_external"
    )
    assert data["claim_levels"]["equivariant_form_extended_from_integers"] == (
        "conjecture"
    )


def test_SW_basic_class_coefficient_screen_is_independently_exhaustive():
    data = matsumoto_total_space_audit_data()
    screen = data["seiberg_witten_basic_class_screen"]

    # Independently replay the complete finite domain forced by parity and
    # adjunction.  This deliberately does not call the production helper.
    observed = []
    for a in (-2, 0, 2):
        leaves_allowed = [
            value for value in range(a - 1, a + 2) if value % 2
        ]
        for leaves in product(leaves_allowed, repeat=8):
            for beta_dot_sigma in (-2, 0, 2):
                b = beta_dot_sigma - sum(leaves)
                if b % 2:
                    continue
                beta_square = (
                    2 * a * beta_dot_sigma
                    - sum(value * value for value in leaves)
                )
                if beta_square == 0:
                    observed.append((a, b, leaves, beta_dot_sigma))

    assert observed == [
        (-2, 6, (-1,) * 8, -2),
        (2, -6, (1,) * 8, 2),
    ]
    serialized = [
        (
            solution["a"],
            solution["b"],
            tuple(solution["leaf_coefficients"].values()),
            solution["beta_dot_Sigma"],
        )
        for solution in screen["solutions_modulo_rim_tori"]
    ]
    assert serialized == observed
    assert screen["complete_finite_constraints"][
        "exhaustive_not_bounded_search"
    ]
    assert "exactly {K_n,-K_n}" in screen["theorem"]
    assert "does not assume" in screen["correction_retained"]
    assert "neither diffeomorphism nor nondiffeomorphism" in screen["scope"]
    assert data["claim_levels"][
        "all_total_spaces_have_exactly_two_SW_basic_classes"
    ] == "exact_external"


def test_marked_ordinary_SW_lattice_orbit_is_independently_checked():
    data = matsumoto_total_space_audit_data()
    form = data["identity_sum_w2_screen"]["intersection_form"]
    canonical = data["identity_sum_w2_screen"][
        "characteristic_vector_PD_c_star_omega"
    ]
    orbit = data["seiberg_witten_basic_class_screen"][
        "marked_ordinary_lattice_orbit"
    ]

    def pairing(left: list[int], right: list[int]) -> int:
        return sum(
            left[row] * form[row][column] * right[column]
            for row in range(len(form))
            for column in range(len(form))
        )

    assert any(abs(coordinate) == 1 for coordinate in canonical)
    assert pairing(canonical, canonical) == 0
    canonical_pairings = _matrix_vector(form, canonical)
    assert [value % 2 for value in canonical_pairings] == [
        form[index][index] % 2 for index in range(len(form))
    ]

    # R_1 is an explicit dual with K.R_1=1 and square -1.  Replacing it by
    # R_1+K gives the normalized square-one vector in the elementary proof.
    dual = [0] * len(form)
    dual[2] = 1
    normalized_dual = [
        coordinate + canonical[index]
        for index, coordinate in enumerate(dual)
    ]
    negative_basis = [
        canonical[index] - normalized_dual[index]
        for index in range(len(form))
    ]
    assert pairing(canonical, dual) == 1
    assert pairing(dual, dual) == -1
    assert pairing(normalized_dual, normalized_dual) == 1
    assert pairing(negative_basis, negative_basis) == -1
    assert pairing(normalized_dual, negative_basis) == 0
    assert [
        normalized_dual[index] + negative_basis[index]
        for index in range(len(form))
    ] == canonical

    assert orbit["ordinary_intersection_lattice"] == "I_(3,11)"
    assert "one integral isometry orbit" in orbit["conclusion"]
    assert data["claim_levels"][
        "ordinary_SW_marked_lattice_orbit_constant"
    ] == "exact_external"


def test_canonical_classifying_class_collapse_has_exact_base_case():
    data = matsumoto_total_space_audit_data()
    identity = data["identity_sum_w2_screen"]
    screen = data["canonical_classifying_class_screen"]
    form = identity["intersection_form"]
    degree = identity["classifying_map_degree_vector"]
    canonical = screen["identity_sum"]["canonical_vector"]
    classifying_pd = screen["identity_sum"]["PD_c_0_star_eta_vector"]

    # Independently verify the only algebraic step in the base case.  The
    # adjunction and common-complement inputs are deliberately recorded as
    # exact_external geometry, not mislabelled as Python-formal mathematics.
    assert canonical == classifying_pd
    assert _matrix_vector(form, canonical) == degree
    assert canonical == [2, -6, *([1] * 8), 0, 0, 0, 0]
    assert screen["identity_sum"]["canonical_pairing_vector_from_adjunction"] == (
        [2, 2, *([1] * 8), 0, 0, 0, 0]
    )
    adjacent = screen["adjacent_common_complement"]
    assert "nullhomology makes this image zero" in adjacent[
        "restriction_injectivity"
    ]
    assert "since d=1" in adjacent["fundamental_group_identification"]
    assert "for every n in Z" in screen["theorem"]
    assert "neither constructs" in screen["scope"]
    assert data["claim_levels"][
        "canonical_equals_classifying_space_class_for_all_n"
    ] == "exact_external"


def test_common_zero_surgery_MMS_orbit_sums_are_independently_forced_zero():
    data = matsumoto_total_space_audit_data()
    screen = data["MMS_zero_surgery_screen"]
    family = screen["fixed_complement_family"]
    serialized_shears = family["boundary_shear_matrices_on_mu_d"]

    def multiply_2x2(left: list[list[int]], right: list[list[int]]) -> list[list[int]]:
        return [
            [
                sum(left[row][index] * right[index][column] for index in range(2))
                for column in range(2)
            ]
            for row in range(2)
        ]

    for left in range(-4, 5):
        for right in range(-4, 5):
            assert multiply_2x2(
                serialized_shears[str(left)],
                serialized_shears[str(right)],
            ) == serialized_shears[str(left + right)]

    assert family["boundary_slope"] == "mu_T+n*d"
    assert family["Dehn_surgery_notation"].endswith("(1/n)")
    zero_homology = screen["zero_surgery"]["homology"]
    assert zero_homology == {
        "euler_characteristic": 12,
        "signature": -8,
        "b_1": 3,
        "b_2": 16,
        "b_2_plus": 4,
        "b_2_minus": 12,
    }

    # Independently solve SW(X_n)=SW(X_0)+n*S.  The two canonical rows use
    # only |SW|=1, so the check is robust to the common-complement versus
    # symplectic homology-orientation sign.
    for row in screen["arithmetic_replay"]:
        base_value = row["SW_X_0"]
        if "required_absolute_filled_values" in row:
            independently_allowed = [
                orbit_sum
                for orbit_sum in range(-8, 9)
                if all(
                    abs(base_value + coefficient * orbit_sum) == required
                    for coefficient, required in zip(
                        row["tested_surgery_coefficients"],
                        row["required_absolute_filled_values"],
                        strict=True,
                    )
                )
            ]
        else:
            independently_allowed = [
                orbit_sum
                for orbit_sum in range(-8, 9)
                if all(
                    base_value + coefficient * orbit_sum == required
                    for coefficient, required in zip(
                        row["tested_surgery_coefficients"],
                        row["required_filled_values"],
                        strict=True,
                    )
                )
            ]
        assert independently_allowed == row[
            "allowed_zero_surgery_orbit_sums"
        ] == [0]

    assert "every relative characteristic" in screen["theorem"]
    assert "individual Seiberg-Witten invariants" in screen["not_proved"][0]
    assert data["claim_levels"][
        "fixed_complement_one_over_n_surgery_family"
    ] == "exact_external"
    assert data["claim_levels"][
        "MMS_zero_surgery_orbit_sums_vanish"
    ] == "exact_external"


def test_exact_fox_rows_and_unframed_handle_candidate_are_audited():
    data = matsumoto_total_space_audit_data()
    words = data["exact_group_screen"]["vanishing_curve_words"]
    assert fox_row_in_ZZ2(tuple(words["B_1"])) == (
        {(-1, 0): 1, (0, 0): 2},
        {(-1, 0): -1, (0, 0): -1},
        {(1, -1): 1},
        {(1, -1): -1},
    )
    assert fox_row_in_ZZ2(D_CURVE_WORD) == (
        {(0, 0): 1, (2, 0): -1},
        {(0, 0): -1, (2, 0): 1},
        {(0, 0): 1, (3, -1): -1},
        {(2, 0): -1, (3, -1): 1},
    )

    screen = data["relation_module_screen"]
    assert screen["exact_span_identities"] == {
        "c": "Fox(c)=(v/u)Fox(B_0)-(v/u)Fox(B_1)+Fox(B_2)",
        "d": (
            "Fox(d)=(v+1)Fox(B_0)-(u^2+v)Fox(B_1)"
            "+(u^2+u)Fox(B_2)"
        ),
    }
    assert screen["tietze_elimination"]["reduced_relators"] == {
        "B_0": [],
        "B_1": [],
        "B_2": [-1, 2, 1, -2],
        "c": [-1, 2, 1, -2],
        "d": [2, 1, 1, -2, -1, -1],
    }

    extension = screen["framed_annulus_extension_screen"]
    ordered_form = extension["first_block_ordered_thimble_form"]
    coefficients = extension["candidate_coefficients"]
    independently_recomputed_self_value = sum(
        coefficients[row] * ordered_form[row][column] * coefficients[column]
        for row in range(4)
        for column in range(4)
    )
    assert ordered_form == [
        [-1, -2, -2, 0],
        [0, -1, -2, 0],
        [0, 0, -1, 0],
        [0, 0, 0, -1],
    ]
    assert independently_recomputed_self_value == -2
    assert extension["candidate_ordered_self_value"] == -2
    assert "neither proves nor disproves" in extension["scope"]
    assert data["claim_levels"][
        "displayed_d_core_ordered_self_value_minus_two"
    ] == "formal"
    parity = screen["augmentation_and_framing_parity"]
    assert parity["ordered_source_handles"] == ["B_0", "B_1", "B_2", "c"]
    assert parity["c_coefficients_over_B_handles"] == [1, -1, 1]
    assert parity["d_coefficients_over_B_handles"] == [2, -2, 2]
    assert parity["d_from_c_core_coefficients"] == [1, -1, 1, 1]
    assert parity["source_handle_framing_parities"] == [1, 1, 1, 1]
    assert parity["candidate_framing_parity"] == 0
    assert parity["positive_lefschetz_handle_framing_parity"] == 1
    independently_recovered_core = [
        d_coefficient - c_coefficient
        for d_coefficient, c_coefficient in zip(
            parity["d_coefficients_over_B_handles"],
            parity["c_coefficients_over_B_handles"],
            strict=True,
        )
    ] + [1]
    assert independently_recovered_core == parity["d_from_c_core_coefficients"]
    assert (
        sum(
            coefficient * framing
            for coefficient, framing in zip(
                independently_recovered_core,
                parity["source_handle_framing_parities"],
                strict=True,
            )
        )
        % 2
        == parity["candidate_framing_parity"]
    )
    assert "displayed" in parity["scope"]
    assert "does not classify all framed disks" in screen["limitation"]


def test_full_disk_piece_two_handle_slide_obstruction_is_audited():
    data = matsumoto_total_space_audit_data()
    screen = data["relation_module_screen"]["full_disk_piece_slide_obstruction"]

    assert fox_row_in_ZZ2(SURFACE_RELATOR_WORD) == (
        {(0, 0): 1, (1, 0): -1},
        {(-1, 0): -1, (1, 0): 1},
        {(-1, 0): 1, (2, -1): -1},
        {(1, 0): -1, (2, -1): 1},
    )
    assert screen["surface_relator_word"] == list(SURFACE_RELATOR_WORD)
    assert screen["independence_minor_rows_0_1_3"] == [
        [0, -1, -1],
        [0, 0, 1],
    ]
    assert screen["kernel_generators"] == {
        "c_syzygy": [
            [[-1, 1, -1]],
            [[-1, 1, 1]],
            [[0, 0, -1]],
            [[0, 0, 1]],
            [],
        ],
        "surface_syzygy": [
            [[-1, 1, -1], [0, 0, -1]],
            [[-1, 1, 1], [1, 0, 1]],
            [[0, 0, -1], [1, 0, -1]],
            [],
            [[0, 0, 1]],
        ],
    }
    assert screen["d_particular_solution"] == [
        [[0, 0, 1], [1, 0, -1]],
        [],
        [],
        [],
        [[1, 0, 1]],
    ]
    assert screen["solution_and_kernel_odd_handle_augmentations"] == [0, 0, -2]
    assert screen["all_solution_framing_parity"] == 0
    assert screen["handle_framing_parities"] == [1] * 8 + [0]
    assert "one-handlebody fixed" in screen["conclusion"]
    assert "new canceling handle pairs" in screen["scope"]


def test_full_nine_column_disk_piece_kernel_basis_is_independently_replayed():
    data = matsumoto_total_space_audit_data()
    screen = data["relation_module_screen"]["full_disk_piece_slide_obstruction"]
    kernel = screen["full_nine_column_kernel"]

    assert kernel["common_whisker_column_order"] == [
        "B_0^(1)",
        "B_1^(1)",
        "B_2^(1)",
        "c^(1)",
        "B_0^(2)",
        "B_1^(2)",
        "B_2^(2)",
        "c^(2)",
        "surface_R",
    ]
    assert kernel["rank"] == 6
    assert list(kernel["basis"]) == [
        "B_0_difference",
        "B_1_difference",
        "B_2_difference",
        "c_difference",
        "c_syzygy",
        "surface_syzygy",
    ]

    def deserialize(serialized):
        return {
            (u_exponent, v_exponent): coefficient
            for u_exponent, v_exponent, coefficient in serialized
        }

    def add(left, right):
        result = dict(left)
        for exponent, coefficient in right.items():
            result[exponent] = result.get(exponent, 0) + coefficient
            if result[exponent] == 0:
                del result[exponent]
        return result

    def scale(left, right):
        result = {}
        for (left_u, left_v), left_coefficient in left.items():
            for (right_u, right_v), right_coefficient in right.items():
                exponent = (left_u + right_u, left_v + right_v)
                result[exponent] = (
                    result.get(exponent, 0)
                    + left_coefficient * right_coefficient
                )
                if result[exponent] == 0:
                    del result[exponent]
        return result

    def negate(polynomial):
        return {exponent: -coefficient for exponent, coefficient in polynomial.items()}

    words = data["exact_group_screen"]["vanishing_curve_words"]
    columns = [
        fox_row_in_ZZ2(tuple(words["B_0"])),
        fox_row_in_ZZ2(tuple(words["B_1"])),
        fox_row_in_ZZ2(tuple(words["B_2"])),
        fox_row_in_ZZ2(tuple(words["c"])),
        fox_row_in_ZZ2(tuple(words["B_0"])),
        fox_row_in_ZZ2(tuple(words["B_1"])),
        fox_row_in_ZZ2(tuple(words["B_2"])),
        fox_row_in_ZZ2(tuple(words["c"])),
        fox_row_in_ZZ2(SURFACE_RELATOR_WORD),
    ]
    basis = {
        label: [deserialize(coefficient) for coefficient in vector]
        for label, vector in kernel["basis"].items()
    }
    zero_row = [{}, {}, {}, {}]
    for vector in basis.values():
        boundary = [{}, {}, {}, {}]
        for coefficient, column in zip(vector, columns, strict=True):
            for row, entry in enumerate(column):
                boundary[row] = add(boundary[row], scale(coefficient, entry))
        assert boundary == zero_row

    # Independently check the explicit inverse of the claimed nine-vector
    # basis completion.  This proves unimodularity over the Laurent ring,
    # rather than only after augmentation.
    zero = {}
    one = {(0, 0): 1}
    complement = [
        [one if index == pivot else zero for index in range(9)]
        for pivot in range(3)
    ]
    completed_basis = complement + list(basis.values())

    def coordinates(vector):
        duplicate = [negate(vector[index]) for index in range(4, 8)]
        surface = vector[8]
        c_coefficient = add(vector[3], vector[7])
        c_syzygy = basis["c_syzygy"]
        surface_syzygy = basis["surface_syzygy"]
        first = [
            add(
                add(vector[index], negate(duplicate[index])),
                add(
                    negate(scale(c_coefficient, c_syzygy[index])),
                    negate(scale(surface, surface_syzygy[index])),
                ),
            )
            for index in range(3)
        ]
        return [
            *first,
            *duplicate,
            c_coefficient,
            surface,
        ]

    for standard_index in range(9):
        vector = [one if index == standard_index else zero for index in range(9)]
        recovered = [dict() for _ in range(9)]
        for coefficient, basis_vector in zip(
            coordinates(vector), completed_basis, strict=True
        ):
            for index, entry in enumerate(basis_vector):
                recovered[index] = add(recovered[index], scale(coefficient, entry))
        assert recovered == vector

    assert "not its equivariant intersection pairing" in kernel["scope"]


def test_formal_thimble_lattice_is_independently_reconstructed():
    data = matsumoto_total_space_audit_data()
    screen = data["identity_sum_formal_thimble_screen"]
    assert (
        data["claim_levels"]["identity_sum_formal_equivariant_thimble_lattice"]
        == "formal"
    )

    def deserialize(serialized):
        return {
            (u_exponent, v_exponent): coefficient
            for u_exponent, v_exponent, coefficient in serialized
        }

    def add(left, right):
        result = dict(left)
        for exponent, coefficient in right.items():
            result[exponent] = result.get(exponent, 0) + coefficient
            if result[exponent] == 0:
                del result[exponent]
        return result

    def negate(polynomial):
        return {
            exponent: -coefficient
            for exponent, coefficient in polynomial.items()
        }

    def multiply(left, right):
        result = {}
        for (left_u, left_v), left_coefficient in left.items():
            for (right_u, right_v), right_coefficient in right.items():
                exponent = left_u + right_u, left_v + right_v
                result[exponent] = (
                    result.get(exponent, 0)
                    + left_coefficient * right_coefficient
                )
                if result[exponent] == 0:
                    del result[exponent]
        return result

    def involute(polynomial):
        return {
            (-u_exponent, -v_exponent): coefficient
            for (u_exponent, v_exponent), coefficient in polynomial.items()
        }

    def sum_products(left, right):
        result = {}
        for left_entry, right_entry in zip(left, right, strict=True):
            result = add(result, multiply(left_entry, right_entry))
        return result

    quotient_images = ((0, 0), (1, 0), (0, 1), (-2, 1))

    def independent_fox_rows(word):
        left = [{}, {}, {}, {}]
        prefix = (0, 0)
        for letter in word:
            index = abs(letter) - 1
            image = quotient_images[index]
            if letter > 0:
                left[index] = add(left[index], {prefix: 1})
                prefix = prefix[0] + image[0], prefix[1] + image[1]
            else:
                prefix = prefix[0] - image[0], prefix[1] - image[1]
                left[index] = add(left[index], {prefix: -1})
        assert prefix == (0, 0)

        right = [{}, {}, {}, {}]
        suffix = (0, 0)
        for letter in reversed(word):
            index = abs(letter) - 1
            image = quotient_images[index]
            if letter > 0:
                right[index] = add(right[index], {suffix: 1})
                suffix = suffix[0] + image[0], suffix[1] + image[1]
            else:
                suffix = suffix[0] - image[0], suffix[1] - image[1]
                right[index] = add(right[index], {suffix: -1})
        assert suffix == (0, 0)
        return left, right

    zero = {}
    one = {(0, 0): 1}
    minus_one = {(0, 0): -1}
    u = {(1, 0): 1}
    v = {(0, 1): 1}
    v_over_u_squared = {(-2, 1): 1}
    expected_homotopy_matrix = [
        [zero, u, v, v_over_u_squared],
        [
            minus_one,
            add(u, minus_one),
            add(add(u, v), minus_one),
            add(add(u, minus_one), v_over_u_squared),
        ],
        [
            minus_one,
            minus_one,
            add(v, minus_one),
            add(add(v, minus_one), v_over_u_squared),
        ],
        [
            minus_one,
            minus_one,
            minus_one,
            add(minus_one, v_over_u_squared),
        ],
    ]
    homotopy_matrix = [
        [deserialize(entry) for entry in row]
        for row in screen["homotopy_intersection_generator_matrix"]
    ]
    assert homotopy_matrix == expected_homotopy_matrix

    words = {
        **data["exact_group_screen"]["vanishing_curve_words"],
        "surface_R": list(SURFACE_RELATOR_WORD),
    }
    fox_rows = {}
    right_fox_rows = {}
    for label, word in words.items():
        left_row, right_row = independent_fox_rows(word)
        fox_rows[label] = left_row
        right_fox_rows[label] = right_row
        assert right_row == [
            deserialize(entry) for entry in screen["right_fox_rows"][label]
        ]

    def homotopy_intersection(left_label, right_label):
        matrix_times_right = [
            sum_products(row, right_fox_rows[right_label])
            for row in homotopy_matrix
        ]
        return sum_products(fox_rows[left_label], matrix_times_right)

    labels = screen["ordered_two_handle_labels"]
    assert labels == ["B_0", "B_1", "B_2", "c"] * 4 + ["surface_R"]
    handle_count = len(labels)
    pairing = [[{} for _ in range(handle_count)] for _ in range(handle_count)]
    for row in range(16):
        pairing[row][row] = minus_one
        for column in range(row + 1, 16):
            pairing[row][column] = homotopy_intersection(
                labels[row], labels[column]
            )
    assert all(
        not homotopy_intersection("surface_R", label)
        and not homotopy_intersection(label, "surface_R")
        for label in labels[:16]
    )

    expected_cycle_labels = [
        f"{label}_block_{block}_difference"
        for block in range(1, 4)
        for label in ("B_0", "B_1", "B_2", "c")
    ] + ["c_syzygy", "surface_syzygy"]
    assert list(screen["formal_cycle_basis"]) == expected_cycle_labels
    cycle_columns = [
        [deserialize(entry) for entry in screen["formal_cycle_basis"][label]]
        for label in expected_cycle_labels
    ]
    for column in cycle_columns:
        assert all(
            not entry
            for entry in [
                sum_products(column, [fox_rows[label][index] for label in labels])
                for index in range(4)
            ]
        )

    reconstructed_form = []
    for left_cycle in cycle_columns:
        row = []
        for right_cycle in cycle_columns:
            value = {}
            for handle_row, left_coefficient in enumerate(left_cycle):
                for handle_column, right_coefficient in enumerate(right_cycle):
                    value = add(
                        value,
                        multiply(
                            multiply(
                                left_coefficient,
                                pairing[handle_row][handle_column],
                            ),
                            involute(right_coefficient),
                        ),
                    )
            row.append(value)
        reconstructed_form.append(row)

    artifact_form = [
        [deserialize(entry) for entry in row]
        for row in screen["formal_hermitian_form"]
    ]
    assert reconstructed_form == artifact_form
    assert all(
        reconstructed_form[row][column]
        == involute(reconstructed_form[column][row])
        for row in range(14)
        for column in range(14)
    )
    radical_basis = [
        [deserialize(entry) for entry in vector]
        for vector in screen["fraction_field_radical_basis"]
    ]
    assert len(radical_basis) == 2
    assert all(
        not sum_products(row, vector)
        for vector in radical_basis
        for row in reconstructed_form
    )
    assert multiply(radical_basis[0][2], radical_basis[1][0])
    assert screen["fraction_field_rank"] == 12
    assert "no saturated integral-radical claim" in screen["radical_scope"]

    def divide_exact(numerator, denominator):
        assert denominator
        if not numerator:
            return {}
        denominator_lead = max(denominator)
        denominator_coefficient = denominator[denominator_lead]
        remainder = dict(numerator)
        quotient = {}
        while remainder:
            remainder_lead = max(remainder)
            remainder_coefficient = remainder[remainder_lead]
            assert remainder_coefficient % denominator_coefficient == 0
            exponent = (
                remainder_lead[0] - denominator_lead[0],
                remainder_lead[1] - denominator_lead[1],
            )
            coefficient = remainder_coefficient // denominator_coefficient
            quotient[exponent] = quotient.get(exponent, 0) + coefficient
            remainder = add(
                remainder,
                negate(multiply({exponent: coefficient}, denominator)),
            )
        assert multiply(quotient, denominator) == numerator
        return quotient

    def laurent_determinant(matrix):
        work = [[dict(entry) for entry in row] for row in matrix]
        sign = 1
        previous = one
        for pivot_index in range(len(work) - 1):
            if not work[pivot_index][pivot_index]:
                swap = next(
                    index
                    for index in range(pivot_index + 1, len(work))
                    if work[index][pivot_index]
                )
                work[pivot_index], work[swap] = work[swap], work[pivot_index]
                sign *= -1
            pivot = work[pivot_index][pivot_index]
            for row in range(pivot_index + 1, len(work)):
                for column in range(pivot_index + 1, len(work)):
                    numerator = add(
                        multiply(work[row][column], pivot),
                        negate(
                            multiply(
                                work[row][pivot_index],
                                work[pivot_index][column],
                            )
                        ),
                    )
                    work[row][column] = divide_exact(numerator, previous)
            previous = pivot
            for row in range(pivot_index + 1, len(work)):
                work[row][pivot_index] = {}
            for column in range(pivot_index + 1, len(work)):
                work[pivot_index][column] = {}
        return work[-1][-1] if sign > 0 else negate(work[-1][-1])

    indices = screen["nondegenerate_minor_indices"]
    minor = [
        [reconstructed_form[row][column] for column in indices]
        for row in indices
    ]
    determinant = laurent_determinant(minor)
    assert determinant == {(-1, 0): 1, (0, 0): 2, (1, 0): 1}
    assert determinant == deserialize(screen["nondegenerate_minor_determinant"])

    augmented = [
        [sum(entry.values()) for entry in row]
        for row in reconstructed_form
    ]
    assert all(
        _matrix_vector(augmented, vector) == [0] * 14
        for vector in screen["augmentation"]["radical_basis"]
    )
    augmented_minor = [
        [augmented[row][column] for column in indices]
        for row in indices
    ]
    assert _integer_determinant(augmented_minor) == 4
    assert "not the full equivariant intersection form" in screen["scope"]


def test_ordinary_cap_completion_is_independently_reconstructed():
    data = matsumoto_total_space_audit_data()
    screen = data["identity_sum_ordinary_cap_completion"]
    formal = data["identity_sum_formal_thimble_screen"]
    assert data["claim_levels"]["identity_sum_ordinary_cap_completion"] == (
        "exact_external"
    )
    labels = ["B_0", "B_1", "B_2", "c"] * 4 + [
        "fiber_R",
        "section_S",
    ]
    assert screen["ordered_two_handle_labels"] == labels
    assert screen["handle_counts"] == {
        "one_handles": 4,
        "two_handles": 18,
        "three_handles": 4,
        "four_handles": 1,
    }

    words = {
        **data["exact_group_screen"]["vanishing_curve_words"],
        "fiber_R": list(SURFACE_RELATOR_WORD),
        "section_S": [],
    }

    def exponent_sums(word):
        return tuple(
            sum(1 if letter == generator else -1 if letter == -generator else 0 for letter in word)
            for generator in range(1, 5)
        )

    boundary_columns = [exponent_sums(words[label]) for label in labels]
    assert [list(column) for column in boundary_columns] == screen[
        "two_handle_boundary_columns"
    ]
    assert boundary_columns[1] == tuple(
        left + right
        for left, right in zip(
            boundary_columns[0],
            boundary_columns[2],
            strict=True,
        )
    )

    cycle_columns = []
    cycle_labels = []
    for block in range(1, 4):
        for factor, label in enumerate(("B_0", "B_1", "B_2", "c")):
            vector = [0] * 18
            vector[factor] = 1
            vector[4 * block + factor] = -1
            cycle_columns.append(tuple(vector))
            cycle_labels.append(f"{label}_block_{block}_difference")
    c_syzygy = [-1, 1, -1, 1] + [0] * 14
    surface_syzygy = [-2, 2, -2, 0] + [0] * 12 + [1, 0]
    augmentation_only_q = [-1, 1, -1, 0] + [0] * 14
    section = [0] * 17 + [1]
    cycle_columns.extend(
        tuple(vector)
        for vector in (
            c_syzygy,
            surface_syzygy,
            augmentation_only_q,
            section,
        )
    )
    cycle_labels.extend(
        ["c_syzygy", "surface_syzygy", "augmentation_only_q", "section_S"]
    )
    assert list(screen["cycle_basis"]) == cycle_labels
    assert screen["cycle_basis"] == {
        label: list(vector)
        for label, vector in zip(cycle_labels, cycle_columns, strict=True)
    }
    assert all(
        sum(
            coefficient * boundary_columns[handle][generator]
            for handle, coefficient in enumerate(vector)
        )
        == 0
        for vector in cycle_columns
        for generator in range(4)
    )

    def columns_to_matrix(columns):
        return [list(row) for row in zip(*columns, strict=True)]

    handle_complement = [
        tuple(1 if index == handle else 0 for index in range(18))
        for handle in (0, 1)
    ]
    kernel_completion = columns_to_matrix(
        [*handle_complement, *cycle_columns]
    )
    assert _integer_determinant(kernel_completion) == -1
    assert screen["cycle_kernel_completion_determinant"] == -1

    homotopy_matrix = [
        [sum(term[2] for term in entry) for entry in row]
        for row in formal["homotopy_intersection_generator_matrix"]
    ]
    fox_rows = {
        label: exponent_sums(words[label])
        for label in ("B_0", "B_1", "B_2", "c")
    }

    def homotopy_intersection(left, right):
        return sum(
            fox_rows[left][row]
            * homotopy_matrix[row][column]
            * fox_rows[right][column]
            for row in range(4)
            for column in range(4)
        )

    handle_pairing = [[0] * 18 for _ in range(18)]
    vanishing_labels = labels[:16]
    for row, left in enumerate(vanishing_labels):
        handle_pairing[row][row] = -1
        for column in range(row + 1, 16):
            handle_pairing[row][column] = homotopy_intersection(
                left,
                vanishing_labels[column],
            )
    handle_pairing[16][17] = 1
    handle_pairing[17][16] = 1
    handle_pairing[17][17] = -2
    assert handle_pairing == screen["ordinary_handle_pairing"]

    cycle_form = [
        [
            sum(
                left_coefficient
                * handle_pairing[handle_row][handle_column]
                * right_coefficient
                for handle_row, left_coefficient in enumerate(left_cycle)
                for handle_column, right_coefficient in enumerate(right_cycle)
            )
            for right_cycle in cycle_columns
        ]
        for left_cycle in cycle_columns
    ]
    assert cycle_form == screen["completed_cycle_form"]
    assert cycle_form == [list(row) for row in zip(*cycle_form, strict=True)]
    radical = screen["radical_basis"]
    assert all(
        _matrix_vector(cycle_form, vector) == [0] * 16 for vector in radical
    )

    quotient_indices = screen["radical_completion_indices"]
    assert quotient_indices == list(range(2, 16))
    quotient = [
        [cycle_form[row][column] for column in quotient_indices]
        for row in quotient_indices
    ]
    assert quotient == screen["quotient_form"]
    assert _integer_determinant(quotient) == -1
    coordinate_complement = [
        tuple(1 if coordinate == index else 0 for coordinate in range(16))
        for index in quotient_indices
    ]
    radical_completion = columns_to_matrix(
        [*coordinate_complement, *(tuple(vector) for vector in radical)]
    )
    assert _integer_determinant(radical_completion) == 1

    def exact_inertia(matrix):
        work = [[Fraction(entry) for entry in row] for row in matrix]
        positive = negative = zero = 0
        while work:
            size = len(work)
            diagonal = next(
                (index for index in range(size) if work[index][index]),
                None,
            )
            if diagonal is not None:
                order = [diagonal, *(i for i in range(size) if i != diagonal)]
                work = [[work[row][column] for column in order] for row in order]
                pivot = work[0][0]
                positive += pivot > 0
                negative += pivot < 0
                work = [
                    [
                        work[row][column]
                        - work[row][0] * work[0][column] / pivot
                        for column in range(1, size)
                    ]
                    for row in range(1, size)
                ]
                continue
            pair = next(
                (
                    (row, column)
                    for row in range(size)
                    for column in range(row + 1, size)
                    if work[row][column]
                ),
                None,
            )
            if pair is None:
                zero += size
                break
            first, second = pair
            order = [
                first,
                second,
                *(i for i in range(size) if i not in (first, second)),
            ]
            work = [[work[row][column] for column in order] for row in order]
            pivot = work[0][1]
            work = [
                [
                    work[row][column]
                    - (
                        work[row][0] * work[1][column]
                        + work[row][1] * work[0][column]
                    )
                    / pivot
                    for column in range(2, size)
                ]
                for row in range(2, size)
            ]
            positive += 1
            negative += 1
        return positive, negative, zero

    assert exact_inertia(cycle_form) == (3, 11, 2)
    assert exact_inertia(quotient) == (3, 11, 0)
    assert screen["cycle_form_inertia"] == [3, 11, 2]
    assert screen["quotient_form_inertia"] == [3, 11, 0]
    assert "does not lift q" in screen["scope"]


def test_section_completed_equivariant_family_is_independently_reconstructed():
    data = matsumoto_total_space_audit_data()
    screen = data["section_completed_equivariant_family"]
    assert data["claim_levels"]["section_completed_equivariant_family"] == (
        "exact_external"
    )

    def deserialize(serialized):
        return {
            (u_exponent, v_exponent): coefficient
            for u_exponent, v_exponent, coefficient in serialized
        }

    def add(left, right):
        result = dict(left)
        for exponent, coefficient in right.items():
            result[exponent] = result.get(exponent, 0) + coefficient
            if result[exponent] == 0:
                del result[exponent]
        return result

    def negate(polynomial):
        return {
            exponent: -coefficient
            for exponent, coefficient in polynomial.items()
        }

    def scale(polynomial, coefficient):
        return {
            exponent: coefficient * value
            for exponent, value in polynomial.items()
            if coefficient * value
        }

    def multiply(left, right):
        result = {}
        for (left_u, left_v), left_coefficient in left.items():
            for (right_u, right_v), right_coefficient in right.items():
                exponent = left_u + right_u, left_v + right_v
                result[exponent] = (
                    result.get(exponent, 0)
                    + left_coefficient * right_coefficient
                )
                if result[exponent] == 0:
                    del result[exponent]
        return result

    def involute(polynomial):
        return {
            (-u_exponent, -v_exponent): coefficient
            for (u_exponent, v_exponent), coefficient in polynomial.items()
        }

    def sum_products(left, right):
        result = {}
        for left_entry, right_entry in zip(left, right, strict=True):
            result = add(result, multiply(left_entry, right_entry))
        return result

    def matrix_add(left, right):
        return [
            [add(a, b) for a, b in zip(left_row, right_row, strict=True)]
            for left_row, right_row in zip(left, right, strict=True)
        ]

    def matrix_scale(matrix, coefficient):
        return [[scale(entry, coefficient) for entry in row] for row in matrix]

    def matrix_multiply(left, right):
        columns = list(zip(*right, strict=True))
        return [
            [sum_products(row, column) for column in columns]
            for row in left
        ]

    def transpose(matrix):
        return [list(column) for column in zip(*matrix, strict=True)]

    def matrix_involute(matrix):
        return [[involute(entry) for entry in row] for row in matrix]

    def matrix_star(matrix):
        return transpose(matrix_involute(matrix))

    def outer_product(column, row):
        return [[multiply(left, right) for right in row] for left in column]

    zero = {}
    one = {(0, 0): 1}
    minus_one = {(0, 0): -1}

    def identity(size):
        return [
            [one if row == column else zero for column in range(size)]
            for row in range(size)
        ]

    quotient_images = ((0, 0), (1, 0), (0, 1), (-2, 1))

    def fox_rows_and_endpoint(word):
        left = [{}, {}, {}, {}]
        prefix = (0, 0)
        for letter in word:
            index = abs(letter) - 1
            image = quotient_images[index]
            if letter > 0:
                left[index] = add(left[index], {prefix: 1})
                prefix = prefix[0] + image[0], prefix[1] + image[1]
            else:
                prefix = prefix[0] - image[0], prefix[1] - image[1]
                left[index] = add(left[index], {prefix: -1})

        right = [{}, {}, {}, {}]
        suffix = (0, 0)
        for letter in reversed(word):
            index = abs(letter) - 1
            image = quotient_images[index]
            if letter > 0:
                right[index] = add(right[index], {suffix: 1})
                suffix = suffix[0] + image[0], suffix[1] + image[1]
            else:
                suffix = suffix[0] - image[0], suffix[1] - image[1]
                right[index] = add(right[index], {suffix: -1})
        assert suffix == prefix
        return left, right, prefix

    def divide_exact(numerator, denominator):
        assert denominator
        if not numerator:
            return {}
        denominator_lead = max(denominator)
        denominator_coefficient = denominator[denominator_lead]
        remainder = dict(numerator)
        quotient = {}
        while remainder:
            remainder_lead = max(remainder)
            remainder_coefficient = remainder[remainder_lead]
            assert remainder_coefficient % denominator_coefficient == 0
            exponent = (
                remainder_lead[0] - denominator_lead[0],
                remainder_lead[1] - denominator_lead[1],
            )
            coefficient = remainder_coefficient // denominator_coefficient
            quotient[exponent] = quotient.get(exponent, 0) + coefficient
            remainder = add(
                remainder,
                negate(multiply({exponent: coefficient}, denominator)),
            )
        assert multiply(quotient, denominator) == numerator
        return quotient

    def laurent_determinant(matrix):
        work = [[dict(entry) for entry in row] for row in matrix]
        sign = 1
        previous = one
        for pivot_index in range(len(work) - 1):
            if not work[pivot_index][pivot_index]:
                swap = next(
                    index
                    for index in range(pivot_index + 1, len(work))
                    if work[index][pivot_index]
                )
                work[pivot_index], work[swap] = work[swap], work[pivot_index]
                sign *= -1
            pivot = work[pivot_index][pivot_index]
            for row in range(pivot_index + 1, len(work)):
                for column in range(pivot_index + 1, len(work)):
                    numerator = add(
                        multiply(work[row][column], pivot),
                        negate(
                            multiply(
                                work[row][pivot_index],
                                work[pivot_index][column],
                            )
                        ),
                    )
                    work[row][column] = divide_exact(numerator, previous)
            previous = pivot
            for row in range(pivot_index + 1, len(work)):
                work[row][pivot_index] = {}
            for column in range(pivot_index + 1, len(work)):
                work[pivot_index][column] = {}
        determinant = work[-1][-1]
        return determinant if sign > 0 else negate(determinant)

    base_words = {
        label: tuple(word)
        for label, word in data["exact_group_screen"][
            "vanishing_curve_words"
        ].items()
    }
    labels = ("B_0", "B_1", "B_2", "c")
    homotopy_matrix = [
        [deserialize(entry) for entry in row]
        for row in data["identity_sum_formal_thimble_screen"][
            "homotopy_intersection_generator_matrix"
        ]
    ]

    d_automorphism = POINTED_OUTER_MODEL.automorphism(
        MATSUMOTO_BRAID_MODEL.word(4, 3).power(6)
    )
    left_jacobian = []
    right_jacobian = []
    for expected_endpoint, image in zip(
        quotient_images,
        d_automorphism.images,
        strict=True,
    ):
        left_row, right_row, endpoint = fox_rows_and_endpoint(image.letters)
        assert endpoint == expected_endpoint
        left_jacobian.append(left_row)
        right_jacobian.append(right_row)
    left_nilpotent = matrix_add(left_jacobian, matrix_scale(identity(4), -1))
    right_nilpotent = matrix_add(right_jacobian, matrix_scale(identity(4), -1))
    assert matrix_multiply(left_nilpotent, left_nilpotent) == [
        [{}, {}, {}, {}] for _ in range(4)
    ]
    assert matrix_multiply(right_nilpotent, right_nilpotent) == [
        [{}, {}, {}, {}] for _ in range(4)
    ]
    assert matrix_add(
        matrix_multiply(left_nilpotent, homotopy_matrix),
        matrix_multiply(homotopy_matrix, transpose(right_nilpotent)),
    ) == [[{}, {}, {}, {}] for _ in range(4)]
    assert matrix_multiply(
        matrix_multiply(left_nilpotent, homotopy_matrix),
        transpose(right_nilpotent),
    ) == [[{}, {}, {}, {}] for _ in range(4)]

    transition_generator = [
        [deserialize(entry) for entry in row]
        for row in screen["B_boundary_transition_generator_M"]
    ]
    assert matrix_multiply(transition_generator, transition_generator) == [
        [{}, {}, {}] for _ in range(3)
    ]
    relation_rows = [
        fox_rows_and_endpoint(base_words[label])[0]
        for label in labels[:3]
    ]
    assert matrix_multiply(relation_rows, left_jacobian) == matrix_multiply(
        matrix_add(identity(3), transition_generator),
        relation_rows,
    )

    selected_indices = screen["selected_nonsingular_indices"]

    def reconstruct(exponent):
        automorphism = POINTED_OUTER_MODEL.automorphism(
            MATSUMOTO_BRAID_MODEL.word(4, 3).power(6 * exponent)
        )
        conjugated_words = {
            label: automorphism.apply(FreeWord(base_words[label])).letters
            for label in labels
        }
        ordered_words = [
            base_words[label] for _ in range(2) for label in labels
        ] + [
            conjugated_words[label] for _ in range(2) for label in labels
        ]
        fox_data = [fox_rows_and_endpoint(word) for word in ordered_words]
        assert all(endpoint == (0, 0) for _, _, endpoint in fox_data)

        pairing = [[{} for _ in range(18)] for _ in range(18)]
        for left in range(16):
            pairing[left][left] = minus_one
            left_row = fox_data[left][0]
            for right in range(left + 1, 16):
                right_row = fox_data[right][1]
                pairing[left][right] = sum_products(
                    left_row,
                    [sum_products(row, right_row) for row in homotopy_matrix],
                )
        pairing[16][17] = one
        pairing[17][16] = one
        pairing[17][17] = {(0, 0): -2}

        transition_three = matrix_add(
            identity(3),
            matrix_scale(transition_generator, exponent),
        )
        transition_four = [[{} for _ in range(4)] for _ in range(4)]
        for row in range(3):
            for column in range(3):
                transition_four[row][column] = transition_three[row][column]
        c_coefficients = ({(-1, 1): 1}, {(-1, 1): -1}, one)
        for column in range(3):
            transition_four[3][column] = sum_products(
                c_coefficients,
                [
                    scale(
                        transition_generator[row][column],
                        exponent,
                    )
                    for row in range(3)
                ],
            )
        transition_four[3][3] = one

        cycles = []
        for block in (1, 2, 3):
            transition = identity(4) if block == 1 else transition_four
            for factor in range(4):
                vector = [{} for _ in range(18)]
                vector[4 * block + factor] = one
                for source in range(4):
                    vector[source] = negate(transition[factor][source])
                cycles.append(vector)
        c_syzygy = ({(-1, 1): -1}, {(-1, 1): 1}, minus_one, one)
        vector = [{} for _ in range(18)]
        vector[:4] = c_syzygy
        cycles.append(vector)
        surface_syzygy = (
            {(0, 0): -1, (-1, 1): -1},
            {(1, 0): 1, (-1, 1): 1},
            {(1, 0): -1, (0, 0): -1},
            {},
            one,
        )
        vector = [{} for _ in range(18)]
        vector[:4] = surface_syzygy[:4]
        vector[16] = surface_syzygy[4]
        cycles.append(vector)
        vector = [{} for _ in range(18)]
        vector[17] = one
        cycles.append(vector)
        assert len(cycles) == 15

        surface_left, _, surface_endpoint = fox_rows_and_endpoint(
            SURFACE_RELATOR_WORD
        )
        assert surface_endpoint == (0, 0)
        boundary_rows = [left for left, _, _ in fox_data] + [
            surface_left,
            [{}, {}, {}, {}],
        ]
        assert all(
            not sum_products(cycle, [row[index] for row in boundary_rows])
            for cycle in cycles
            for index in range(4)
        )

        cycle_form = []
        for left_cycle in cycles:
            row = []
            for right_cycle in cycles:
                value = {}
                for handle_row, left_coefficient in enumerate(left_cycle):
                    for handle_column, right_coefficient in enumerate(right_cycle):
                        value = add(
                            value,
                            multiply(
                                multiply(
                                    left_coefficient,
                                    pairing[handle_row][handle_column],
                                ),
                                involute(right_coefficient),
                            ),
                        )
                row.append(value)
            cycle_form.append(row)
        assert all(
            cycle_form[row][column] == involute(cycle_form[column][row])
            for row in range(15)
            for column in range(15)
        )
        reduced = [
            [cycle_form[row][column] for column in selected_indices]
            for row in selected_indices
        ]
        completed_columns = []
        for index in range(3):
            vector = [{} for _ in range(18)]
            vector[index] = one
            completed_columns.append(vector)
        completed_columns.extend(cycles)
        completion = [
            [column[row] for column in completed_columns]
            for row in range(18)
        ]
        return reduced, laurent_determinant(completion)

    base = [
        [deserialize(entry) for entry in row]
        for row in screen["base_matrix_P_0"]
    ]
    first_difference = [
        [deserialize(entry) for entry in row]
        for row in screen["first_forward_difference"]
    ]
    second_difference = [
        [deserialize(entry) for entry in row]
        for row in screen["second_forward_difference"]
    ]

    def predicted(exponent):
        return matrix_add(
            matrix_add(base, matrix_scale(first_difference, exponent)),
            matrix_scale(
                second_difference,
                exponent * (exponent - 1) // 2,
            ),
        )

    for exponent in (-1, 0, 1, 2, 3):
        reconstructed, completion_determinant = reconstruct(exponent)
        assert reconstructed == predicted(exponent)
        assert completion_determinant == one

    determinant_screen = screen["determinant_identity"]
    assert determinant_screen["determinant_degree_bound"] == 24
    assert determinant_screen["evaluation_points"] == list(range(-12, 13))
    for exponent in determinant_screen["evaluation_points"]:
        determinant = laurent_determinant(predicted(exponent))
        assert determinant == one
        assert determinant == deserialize(
            determinant_screen["evaluations"][str(exponent)]
        )

    # Independently replay the explicit all-n Laurent congruence.  This code
    # deliberately rebuilds A and B from the serialized rank-one data rather
    # than importing the production matrix helpers.
    congruence = screen["exact_all_n_congruence"]
    row_r = [deserialize(entry) for entry in congruence["row_r"]]
    column_x = [[deserialize(entry)] for entry in congruence["column_x"]]
    column_z = [[deserialize(entry)] for entry in congruence["column_z"]]
    alpha = deserialize(congruence["alpha"])
    row_r_matrix = [row_r]
    zero_one = [[{}]]
    zero_twelve = [[{} for _ in range(12)] for _ in range(12)]
    assert matrix_multiply(row_r_matrix, column_x) == zero_one
    assert matrix_multiply(row_r_matrix, column_z) == zero_one
    assert matrix_multiply(base, column_z) == matrix_star(row_r_matrix)
    assert matrix_multiply(
        matrix_multiply(matrix_star(column_z), base),
        column_z,
    ) == zero_one
    assert matrix_multiply(
        matrix_multiply(matrix_star(column_x), base),
        column_z,
    ) == zero_one

    column_alpha_z = [
        [multiply(alpha, entry[0])] for entry in column_z
    ]
    matrix_a = outer_product([entry[0] for entry in column_x], row_r)
    matrix_b = outer_product([entry[0] for entry in column_alpha_z], row_r)
    assert matrix_multiply(matrix_a, matrix_a) == zero_twelve
    assert matrix_multiply(matrix_a, matrix_b) == zero_twelve
    assert matrix_multiply(matrix_b, matrix_a) == zero_twelve
    assert matrix_multiply(matrix_b, matrix_b) == zero_twelve

    linear = [
        [deserialize(entry) for entry in row]
        for row in screen["linear_coefficient_L"]
    ]
    quadratic = [
        [deserialize(entry) for entry in row]
        for row in screen["quadratic_coefficient_Q"]
    ]
    assert first_difference == matrix_add(linear, quadratic)
    assert second_difference == matrix_scale(quadratic, 2)
    assert matrix_add(
        matrix_multiply(matrix_star(matrix_a), base),
        matrix_multiply(base, matrix_a),
    ) == linear
    assert matrix_add(
        matrix_multiply(
            matrix_multiply(matrix_star(matrix_a), base),
            matrix_a,
        ),
        matrix_add(
            matrix_multiply(matrix_star(matrix_b), base),
            matrix_multiply(base, matrix_b),
        ),
    ) == quadratic
    assert matrix_add(
        matrix_multiply(
            matrix_multiply(matrix_star(matrix_a), base),
            matrix_b,
        ),
        matrix_multiply(
            matrix_multiply(matrix_star(matrix_b), base),
            matrix_a,
        ),
    ) == zero_twelve
    assert matrix_multiply(
        matrix_multiply(matrix_star(matrix_b), base),
        matrix_b,
    ) == zero_twelve

    def u_matrix(exponent):
        return matrix_add(
            matrix_add(identity(12), matrix_scale(matrix_a, exponent)),
            matrix_scale(matrix_b, exponent * exponent),
        )

    def u_inverse(exponent):
        return matrix_add(
            matrix_add(identity(12), matrix_scale(matrix_a, -exponent)),
            matrix_scale(matrix_b, -(exponent * exponent)),
        )

    for exponent in congruence["sample_exponents_checked_directly"]:
        u = u_matrix(exponent)
        inverse = u_inverse(exponent)
        assert matrix_multiply(u, inverse) == identity(12)
        assert matrix_multiply(inverse, u) == identity(12)
        assert matrix_multiply(
            matrix_multiply(matrix_star(u), base),
            u,
        ) == predicted(exponent)
        v = matrix_involute(u)
        assert matrix_multiply(
            matrix_multiply(transpose(v), base),
            matrix_involute(v),
        ) == predicted(exponent)

    for left_exponent, right_exponent in ((-3, 2), (-1, 3), (0, 1)):
        pairwise_change = matrix_multiply(
            u_inverse(left_exponent),
            u_matrix(right_exponent),
        )
        assert matrix_multiply(
            matrix_multiply(
                matrix_star(pairwise_change),
                predicted(left_exponent),
            ),
            pairwise_change,
        ) == predicted(right_exponent)

    assert data["claim_levels"][
        "reduced_equivariant_family_congruence"
    ] == "exact_external"
    assert screen["geometric_identification"]["claim_level"] == "exact_external"
    assert "leaves precisely P_n" in screen["geometric_identification"][
        "reduced_form_argument"
    ]
    assert "orientation-preserving homeomorphism" in screen["scope"]
    assert "does not itself prove the unstabilized diffeomorphism" in screen["scope"]
    assert "pair-extension theorem does" in screen["scope"]


def test_lifted_rim_torus_class_and_middle_sphere_obstruction_are_exact():
    data = matsumoto_total_space_audit_data()
    screen = data["section_completed_equivariant_family"]
    rim = screen["lifted_rim_torus_class"]

    assert data["claim_levels"][
        "lifted_surgery_torus_reduced_class_nonzero"
    ] == "exact_external"
    assert data["claim_levels"][
        "canonical_middle_spheres_not_homotopic"
    ] == "exact_external"
    assert rim["lift_to_universal_cover"]["exists_as_compact_torus"]
    assert rim["lift_to_universal_cover"]["pointed_total_is_identity"]

    def deserialize(serialized):
        return {
            (u_exponent, v_exponent): coefficient
            for u_exponent, v_exponent, coefficient in serialized
        }

    def add(left, right):
        result = dict(left)
        for exponent, coefficient in right.items():
            result[exponent] = result.get(exponent, 0) + coefficient
            if result[exponent] == 0:
                del result[exponent]
        return result

    def multiply(left, right):
        result = {}
        for (left_u, left_v), left_coefficient in left.items():
            for (right_u, right_v), right_coefficient in right.items():
                exponent = left_u + right_u, left_v + right_v
                result[exponent] = (
                    result.get(exponent, 0)
                    + left_coefficient * right_coefficient
                )
                if result[exponent] == 0:
                    del result[exponent]
        return result

    source_pairings = {
        label: deserialize(pairing)
        for label, pairing in rim["detector_cycles"]["source_pairings"].items()
    }
    expected_pairings = {
        "B_0": {},
        "B_1": {(-2, 0): -1, (0, 0): 1},
        "B_2": {
            (-3, 1): -1,
            (-2, 1): 1,
            (-1, 0): -1,
            (0, 0): 1,
        },
        "c": {
            (-2, 1): 1,
            (-1, 0): -1,
            (-1, 1): -1,
            (0, 0): 1,
        },
    }
    assert source_pairings == expected_pairings
    assert source_pairings["B_1"] == {(-2, 0): -1, (0, 0): 1}
    assert all(sum(pairing.values()) == 0 for pairing in source_pairings.values())
    assert rim["detector_cycles"]["all_augmentations_zero"]
    for exponent, serialized_pairings in rim["detector_cycles"][
        "sample_exponents_checked"
    ].items():
        assert int(exponent) in (-1, 0, 1, 2, 3)
        assert {
            label: deserialize(pairing)
            for label, pairing in serialized_pairings.items()
        } == expected_pairings

    congruence = screen["exact_all_n_congruence"]
    coordinate_screen = rim["reduced_right_pairing_coordinate_all_n"]
    rho = deserialize(coordinate_screen["rho"])
    z = [deserialize(entry) for entry in congruence["column_z"]]
    coordinate = [
        deserialize(entry)
        for entry in coordinate_screen["coordinate"]
    ]
    assert rho == {(-1, 0): -1, (0, 0): 1}
    assert coordinate == [multiply(rho, entry) for entry in z]
    assert any(coordinate)
    assert all(sum(entry.values()) == 0 for entry in coordinate)

    base = [
        [deserialize(entry) for entry in row]
        for row in screen["base_matrix_P_0"]
    ]
    independently_multiplied = []
    for row in base:
        value = {}
        for entry, coefficient in zip(row, coordinate, strict=True):
            value = add(value, multiply(entry, coefficient))
        independently_multiplied.append(value)
    recorded_pairing_vector = [
        deserialize(entry)
        for entry in coordinate_screen["P_0_times_coordinate"]
    ]
    assert independently_multiplied == recorded_pairing_vector
    assert recorded_pairing_vector == [
        {},
        {},
        {},
        {},
        {},
        expected_pairings["B_1"],
        expected_pairings["B_2"],
        expected_pairings["c"],
        {},
        {},
        {},
        {},
    ]
    selected_labels = [
        screen["cycle_labels"][index]
        for index in screen["selected_nonsingular_indices"]
    ]
    assert selected_labels[5:8] == [
        "B_1_block_2_transport",
        "B_2_block_2_transport",
        "c_block_2_transport",
    ]
    zero_vector = [{} for _ in range(12)]
    for coefficient_name in ("linear_coefficient_L", "quadratic_coefficient_Q"):
        coefficient_matrix = [
            [deserialize(entry) for entry in row]
            for row in screen[coefficient_name]
        ]
        product_vector = []
        for row in coefficient_matrix:
            value = {}
            for entry, coefficient in zip(row, coordinate, strict=True):
                value = add(value, multiply(entry, coefficient))
            product_vector.append(value)
        assert product_vector == zero_vector
    assert coordinate_screen["deformation_annihilation"] == {
        "L_times_coordinate_zero": True,
        "Q_times_coordinate_zero": True,
        "consequence": "P_n times coordinate is independent of n",
    }
    row_r = [deserialize(entry) for entry in congruence["row_r"]]
    row_times_coordinate = {}
    for entry, coefficient in zip(row_r, coordinate, strict=True):
        row_times_coordinate = add(
            row_times_coordinate,
            multiply(entry, coefficient),
        )
    assert row_times_coordinate == {}
    assert coordinate_screen["marked_congruence"][
        "r_times_coordinate_zero"
    ]
    assert coordinate_screen["marked_congruence"][
        "U_n_times_tau_n_equals_tau_n"
    ]
    assert "marked lifted rim-torus classes" in coordinate_screen[
        "marked_congruence"
    ]["consequence"]
    assert "not homotopic" in rim["middle_level_consequence"]
    assert "neither diffeomorphism nor nondiffeomorphism" in rim["scope"]


def test_fox_screen_rejects_nonrelators_and_invalid_letters():
    with pytest.raises(ValueError, match="only audited for relators"):
        fox_row_in_ZZ2((2,))
    with pytest.raises(ValueError, match="letters must lie"):
        fox_row_in_ZZ2((0,))
    with pytest.raises(ValueError, match="only audited for relators"):
        right_fox_row_in_ZZ2((2,))
    with pytest.raises(ValueError, match="letters must lie"):
        right_fox_row_in_ZZ2((5,))


def test_pair_extension_promotes_the_family_to_unstabilized_diffeomorphism():
    data = matsumoto_total_space_audit_data()
    assert "X_m#(S^2 x S^2)" in data["stable_theorem"]["statement"]
    assert not data["stable_theorem"]["uses_published_proposition_verbatim"]
    assert "orientation-preservingly homeomorphic" in data[
        "unstabilized_homeomorphism_theorem"
    ]["statement"]
    assert data["claim_levels"]["unstabilized_homeomorphism"] == (
        "exact_external"
    )
    smooth = data["unstabilized_diffeomorphism_theorem"]
    assert "orientation-preservingly diffeomorphic" in smooth["statement"]
    assert smooth["pair_extension_subgroup"] == "E=Z"
    assert not smooth["preserves_displayed_fibration_or_neck"]
    assert data["claim_levels"]["unstabilized_diffeomorphism"] == (
        "exact_external"
    )
    missing = data["evidence_boundary"]["not_proved"]
    assert "that the X_n are all diffeomorphic" not in missing
    assert "that the X_n are all homeomorphic" not in missing


def test_total_space_audit_rejects_tampering():
    data = matsumoto_total_space_audit_data()
    tampered = copy.deepcopy(data)
    tampered["topology"]["complement_H1"] = "Z^2"
    with pytest.raises(CertificateError, match="does not match regeneration"):
        verify_matsumoto_total_space_audit(tampered)
