"""Exact algebra for the homology-kernel reduction of the Matsumoto pair.

The geometric proof is in ``reports/MATSUMOTO_HOMOLOGY_KERNEL.md``.  This
module checks the integral lattice portion of that proof and records the
source-locked group-theoretic reduction.  It deliberately does not turn the
remaining relative ``Gamma_square`` problem into a computational claim.
"""

from __future__ import annotations

import copy
from collections import Counter, deque
from itertools import product
from math import lcm
from typing import Any, Mapping

from .certificate import CertificateError
from .matsumoto_extension import (
    BASIS,
    FIBER_CLASS,
    INTERSECTION_FORM,
    RULING_FIBER,
    matsumoto_extension_audit_data,
)


SCHEMA = "huang-hurwitz/matsumoto-homology-kernel/v2"

Matrix6 = tuple[tuple[int, ...], ...]
Vector6 = tuple[int, ...]

# A D_4 simple-root system in the ordered basis
# (A,B,E_1,E_2,E_3,E_4).  The central vertex is alpha_2.
D4_ROOTS: dict[str, Vector6] = {
    "alpha_1=E_1-E_2": (0, 0, 1, -1, 0, 0),
    "alpha_2=E_2-E_3": (0, 0, 0, 1, -1, 0),
    "alpha_3=E_3-E_4": (0, 0, 0, 0, 1, -1),
    "alpha_4=B-E_1-E_2": (0, 1, -1, -1, 0, 0),
}


def _identity6() -> Matrix6:
    return tuple(
        tuple(1 if row == column else 0 for column in range(6))
        for row in range(6)
    )


def _transpose(matrix: Matrix6) -> Matrix6:
    return tuple(
        tuple(matrix[row][column] for row in range(6))
        for column in range(6)
    )


def _mat_mul(left: Matrix6, right: Matrix6) -> Matrix6:
    return tuple(
        tuple(
            sum(
                left[row][middle] * right[middle][column]
                for middle in range(6)
            )
            for column in range(6)
        )
        for row in range(6)
    )


def _mat_vec(matrix: Matrix6, vector: Vector6) -> Vector6:
    return tuple(
        sum(matrix[row][column] * vector[column] for column in range(6))
        for row in range(6)
    )


def _pair(left: Vector6, right: Vector6) -> int:
    return sum(
        left[row] * INTERSECTION_FORM[row][column] * right[column]
        for row in range(6)
        for column in range(6)
    )


def _reflection(root: Vector6) -> Matrix6:
    """Return ``x |-> x + (x.root) root`` for a square-minus-two root."""

    if _pair(root, root) != -2:
        raise ValueError("a root reflection requires square -2")
    columns: list[Vector6] = []
    for index in range(6):
        basis_vector = tuple(1 if coordinate == index else 0 for coordinate in range(6))
        coefficient = _pair(basis_vector, root)
        columns.append(
            tuple(
                basis_vector[coordinate] + coefficient * root[coordinate]
                for coordinate in range(6)
            )
        )
    return tuple(
        tuple(columns[column][row] for column in range(6))
        for row in range(6)
    )


def _generated_group(generators: tuple[Matrix6, ...]) -> tuple[Matrix6, ...]:
    identity = _identity6()
    seen = {identity}
    queue: deque[Matrix6] = deque([identity])
    while queue:
        current = queue.popleft()
        for generator in generators:
            successor = _mat_mul(current, generator)
            if successor not in seen:
                seen.add(successor)
                queue.append(successor)
    return tuple(sorted(seen))


def _matrix_order(matrix: Matrix6) -> int:
    identity = _identity6()
    power = identity
    for order in range(1, 25):
        power = _mat_mul(power, matrix)
        if power == identity:
            return order
    raise AssertionError("a D_4 matrix has order above the certified bound")


def _audit() -> dict[str, Any]:
    roots = tuple(D4_ROOTS.values())
    root_names = tuple(D4_ROOTS)
    root_gram = tuple(tuple(_pair(left, right) for right in roots) for left in roots)
    expected_gram = (
        (-2, 1, 0, 0),
        (1, -2, 1, 1),
        (0, 1, -2, 0),
        (0, 1, 0, -2),
    )
    if root_gram != expected_gram:
        raise AssertionError("the displayed roots stopped forming D_4")
    if any(_pair(root, FIBER_CLASS) for root in roots):
        raise AssertionError("a D_4 root stopped being orthogonal to Sigma")

    reflections = tuple(_reflection(root) for root in roots)
    identity = _identity6()
    for reflection in reflections:
        if _mat_mul(reflection, reflection) != identity:
            raise AssertionError("a root reflection stopped being involutive")
        if (
            _mat_mul(
                _mat_mul(_transpose(reflection), INTERSECTION_FORM),
                reflection,
            )
            != INTERSECTION_FORM
        ):
            raise AssertionError("a root reflection stopped preserving Q_Y")
        if _mat_vec(reflection, FIBER_CLASS) != FIBER_CLASS:
            raise AssertionError("a root reflection stopped fixing [Sigma]")
        if _mat_vec(reflection, RULING_FIBER) != RULING_FIBER:
            raise AssertionError("a root reflection stopped fixing B")

    group = _generated_group(reflections)
    order_distribution = Counter(_matrix_order(matrix) for matrix in group)
    expected_distribution = Counter({1: 1, 2: 43, 3: 32, 4: 84, 6: 32})
    if len(group) != 192 or order_distribution != expected_distribution:
        raise AssertionError("the root reflections stopped generating W(D_4)")
    exponent = lcm(*order_distribution)
    if exponent != 12:
        raise AssertionError("the generated W(D_4) exponent changed")

    # A spherical class has zero A-coordinate.  Square -2 then forces exactly
    # two exceptional coefficients to be +/-1, and orthogonality to Sigma
    # determines its B-coordinate.  The finite enumeration below is therefore
    # exhaustive, not a coefficient-box search.
    exceptional_classes: tuple[Vector6, ...] = tuple(
        tuple(1 if coordinate == index else 0 for coordinate in range(6))
        for index in range(2, 6)
    )
    spherical_roots: list[Vector6] = []
    section_completions: list[dict[str, Any]] = []
    for b_coefficient in range(-1, 2):
        for exceptional_coefficients in product((-1, 0, 1), repeat=4):
            candidate: Vector6 = (
                0,
                b_coefficient,
                *exceptional_coefficients,
            )
            if (
                _pair(candidate, candidate) != -2
                or _pair(candidate, FIBER_CLASS) != 0
            ):
                continue
            section_pairings = tuple(
                _pair(candidate, section) for section in exceptional_classes
            )
            completed = tuple(
                candidate[coordinate]
                + sum(
                    section_pairings[index]
                    * exceptional_classes[index][coordinate]
                    for index in range(4)
                )
                for coordinate in range(6)
            )
            if sum(pairing != 0 for pairing in section_pairings) != 2:
                raise AssertionError("a spherical root lost its two section incidences")
            if any(abs(pairing) != 1 for pairing in section_pairings if pairing):
                raise AssertionError("a spherical root acquired a nonunit section pairing")
            if completed != (0, b_coefficient, 0, 0, 0, 0):
                raise AssertionError("oriented section completion left exceptional terms")
            if _pair(completed, completed) != 0:
                raise AssertionError("oriented section completion is not square zero")
            spherical_roots.append(candidate)
            section_completions.append(
                {
                    "root": list(candidate),
                    "section_pairings": list(section_pairings),
                    "completed_class": list(completed),
                    "completed_square": 0,
                }
            )
    if len(spherical_roots) != 24 or len(set(spherical_roots)) != 24:
        raise AssertionError("the exhaustive orthogonal root count changed")

    extension_audit = matsumoto_extension_audit_data()
    if extension_audit["classification"] != "PROVED_E_EQUALS_Z":
        raise AssertionError("the section-completed barbell theorem disappeared")
    barbell_extension = extension_audit["barbell_extension"]

    return {
        "schema": SCHEMA,
        "claim_status": "exact_external",
        "classification": "PROVED_E_EQUALS_Z",
        "problem": {
            "closed_pair": "(Y,Sigma), Y=(S^2 x T^2)#4 CPbar^2",
            "exterior": "M=Y\\int(nu(Sigma)), boundary=Sigma x S^1 after a framing",
            "target": "E={m in Z : d^m is the surface restriction of an oriented pair diffeomorphism}",
            "full_E_determined": True,
            "proved_extension_subgroup": "E=Z",
        },
        "D4_root_cancellation": {
            "ordered_basis": list(BASIS),
            "roots": {
                name: list(root) for name, root in D4_ROOTS.items()
            },
            "root_gram_matrix": [list(row) for row in root_gram],
            "all_roots_square_minus_two": True,
            "all_roots_orthogonal_to_Sigma": True,
            "reflection_matrices": [
                [list(row) for row in reflection] for reflection in reflections
            ],
            "generated_group_order": len(group),
            "element_order_distribution": {
                str(order): count
                for order, count in sorted(order_distribution.items())
            },
            "exponent": exponent,
            "geometric_input": (
                "tube oppositely signed intersections of E_i, -E_j, and, "
                "for alpha_4, B, -E_1, -E_2 along disjoint arcs in Sigma; "
                "this gives embedded square-minus-two spheres disjoint from Sigma"
            ),
            "pair_consequence": (
                "sphere twists about these disjoint-from-Sigma roots fix a "
                "neighborhood of Sigma and realize the four generating "
                "reflections; every allowed W(D_4) action can therefore be "
                "cancelled without changing the surface restriction"
            ),
            "improvement_over_exponent_12": (
                "a hypothetical extension of d^m reduces directly to a "
                "homology-trivial extension of the same d^m, not merely to "
                "an extension of d^(12m)"
            ),
        },
        "absolute_kernel_decomposition": {
            "source": "Shevchishin, arXiv:0904.0283, Theorems 1 and 3",
            "H2_trivial_pi1_trivial_factors": [
                "Gamma_square(Y)",
                "H^1(T^2;Z_2)=(Z/2)^2 secondary rotations",
                "H_1(T^2;Z)^4/diagonal=Z^6 blow-up point shifts",
            ],
            "why_pi1_is_trivial_for_d_power": (
                "H_1(Sigma)->H_1(Y)=Z^2 is onto and d is Torelli; the "
                "peripheral quotient calculation also checks i_* d_*=i_*"
            ),
        },
        "ruling_preserving_pair_factors": {
            "point_shifts": {
                "rank": 6,
                "construction": (
                    "move each blow-up value around a chosen base loop; add "
                    "a zero-homology branch meridian when needed so the "
                    "strand lifts closed to the bisection, lift the base "
                    "isotopy fiberwise, and blow up equivariantly"
                ),
                "surface_restriction": "identity in the unmarked Mod(Sigma)",
                "ruling_preserving": True,
            },
            "secondary_rotations": {
                "group": "H^1(T^2;Z_2)=(Z/2)^2",
                "construction": (
                    "over base loops avoiding the two branch values, rotate "
                    "each S^2 fiber once about the axis through the two "
                    "bisection points; this represents pi_1(SO(3))=Z/2"
                ),
                "surface_restriction": "identity (the bisection points are fixed)",
                "ruling_preserving": True,
            },
            "consequence": (
                "after composition with ruling-preserving pair maps having "
                "trivial surface restriction, the absolute class of every "
                "homology-trivial d^m-extension lies in Gamma_square(Y)"
            ),
        },
        "relative_exact_reduction": {
            "definition": (
                "Gamma_square^Sigma is the inverse image in pi_0 Diff^+(Y,Sigma) "
                "of the absolute black-box subgroup Gamma_square(Y)"
            ),
            "exact_criterion": (
                "E=<d> intersection res(Gamma_square^Sigma), with exponents "
                "identified by d^m"
            ),
            "surface_motion_sequence": [
                "pi_1 Diff^+(Y)",
                "pi_1 Orbit(Sigma)",
                "pi_0 Diff^+(Y,Sigma)",
                "pi_0 Diff^+(Y)",
            ],
            "two_residual_sources": [
                "the stabilizer of the embedding-isotopy class of Sigma inside Gamma_square(Y)",
                "the surface-pushing image of loops in the unparametrized embedding orbit of Sigma",
            ],
            "does_not_claim_the_sequence_splits": True,
        },
        "barbell_blowup_negative_control": {
            "literal_K_subset_R_determined": True,
            "literal_K_subset_R": False,
            "source": (
                "Lin--Wu--Xie--Zhang, arXiv:2501.16083v5, the "
                "self-referential barbell and Dax constructions"
            ),
            "minimal_ruled_detector": {
                "barbell_Dax_value": "+/-([g]+[g^-1])",
                "nonzero_before_blowup": True,
            },
            "exceptional_sphere_indeterminacy": {
                "root": "E with E.E=-1",
                "sesquilinear_pairing": (
                    "lambda(E,gE)+lambda(gE,E)=-(g^-1+g), up to the "
                    "global sign convention"
                ),
                "Dax_consequence": (
                    "d_3([E,gE]) kills the symmetric barbell term "
                    "+/-([g]+[g^-1])"
                ),
            },
            "negative_control": (
                "the minimal ruled Dax obstruction cannot certify that the "
                "lifted barbell remains nontrivial after even one blow-up"
            ),
            "not_a_conclusion": (
                "vanishing of this Dax class does not imply that the lifted "
                "barbell is isotopic to the identity"
            ),
        },
        "relative_barbell_kernel": {
            "construction": (
                "implant a self-referential barbell on S^2 x T^2 with its "
                "two bisection intersections placed in the inactive polar "
                "caps of Niu's level-preserving first cuff and the bar "
                "attachment in its active equatorial disk; choose the bar, "
                "second cuff, and four blow-up balls outside the trace and "
                "apply relative isotopy extension"
            ),
            "relative_support_source": (
                "Niu, Proposition 2.6: the thickened model is t- and y-level "
                "preserving and becomes trivial as either level approaches "
                "+/-1"
            ),
            "minimal_detector": (
                "Dax(T_0,beta_g^n(T_0))=+/-n([g]+[g^-1]) for n nonzero"
            ),
            "blowup_detector": (
                "Shevchishin's natural identification of components of "
                "cohomologous symplectic-form spaces under blow-up keeps "
                "omega and (tilde beta_g^n)^*omega in distinct components"
            ),
            "pair_properties": {
                "fixes_neighborhood_of_Sigma": True,
                "framed_boundary_restriction": "identity",
                "H2_action": "identity",
                "pairwise_nonisotopic_for_distinct_n": True,
                "ruling_preserving_representative_for_nonzero_n": False,
            },
            "secondary_class": {
                "value": "zero",
                "reason": (
                    "H_1 classes have loop representatives disjoint from "
                    "the cuff-and-bar support; over their mapping-torus "
                    "tori the tangent bundle is the product bundle"
                ),
                "absolute_subgroup": "Gamma_square(Y)",
            },
            "ruling_class_gate": {
                "statement": (
                    "every homology-trivial mapping class with a standard "
                    "singular-ruling-preserving representative has an "
                    "omega-symplectic representative"
                ),
                "minimal_source": (
                    "Lin--Wu, arXiv:2507.14636, proposition that the images "
                    "of fiber-preserving and symplectic mapping classes agree"
                ),
                "blowup_source": (
                    "Shevchishin Theorem 3(ii),(iii), providing symplectic "
                    "representatives for secondary rotations and marked-base "
                    "motions; H_2-triviality removes the Weyl factor"
                ),
            },
            "conclusion": "literal K subset R is false",
            "extension_consequence": (
                "the displayed non-ruling subgroup lies in ker(res_Sigma), "
                "so it realizes no nonzero d power"
            ),
            "residual_quotient": (
                "the normal subgroup B_Sigma generated by these relative "
                "barbells is contained in ker(res_Sigma) and can be quotiented "
                "out without changing E"
            ),
        },
        "symplectic_centralizer_gate": {
            "proved_statement": (
                "the restriction of every pair symplectomorphism of "
                "(Y,omega,Sigma) centralizes the elliptic deck involution J"
            ),
            "reason": (
                "Sigma-adapted tame almost-complex structures are connected; "
                "the unique J-holomorphic singular ruling in class B varies "
                "in families, so its induced double-cover deck mapping class "
                "is constant and natural under pair symplectomorphisms"
            ),
            "target_test": "i(delta,J(delta))=2, hence d^m does not centralize J for m nonzero",
            "conclusion": "no nonzero d^m has a symplectic pair extension",
        },
        "relative_form_obstruction": {
            "statement": (
                "if Phi restricts to d^m with m nonzero, then omega and "
                "Phi^*omega lie in distinct path components of the absolute "
                "space of cohomologous symplectic forms, and hence also in "
                "distinct relative components for the fixed Sigma"
            ),
            "source": (
                "McDuff--Opshtein, arXiv:1309.6425, relative symplectic-cone "
                "path-connectivity and deformation-to-isotopy theorems"
            ),
            "logic": (
                "inside one absolute component, cohomologous endpoint forms "
                "nondegenerate on Sigma can be joined through such forms; "
                "relative Moser would then give a pair-isotopic symplectic "
                "representative with the same restriction, contradicting "
                "the centralizer gate"
            ),
            "remaining_unknown": (
                "whether the actual Matsumoto bisection meets more than one "
                "Gamma_square component of the cohomologous symplectic-form space"
            ),
        },
        "dax_normalized_residual": {
            "minimal_homomorphism": (
                "Psi_0:Gamma_bullet(S^2 x T^2)->Z[C]^sigma, "
                "[f]|->Dax(T_0,f(T_0))"
            ),
            "source": (
                "Lin--Wu--Xie--Zhang, arXiv:2501.16083v5, the surjective "
                "minimal ruled mapping-class Dax homomorphism"
            ),
            "restriction_to_Gamma_square_surjective": True,
            "reason": (
                "the relative self-referential barbells have secondary "
                "class zero and map to the symmetric basis elements "
                "+/-([g]+[g^-1])"
            ),
            "blowup_transfer": (
                "Shevchishin's natural bijection of cohomologous-form "
                "components transports the minimal Dax coordinate; lifted "
                "relative barbells commute with transfer because they are "
                "identity near the blow-up balls"
            ),
            "coordinate_choices": [
                "base symplectic form omega_0",
                "standard torus section T_0",
                "the displayed four-point blow-down",
            ],
            "coordinate_is_canonical": False,
            "normalization": (
                "compose any homology-trivial d^m extension with "
                "boundary-trivial relative barbells to make its minimal "
                "Dax coordinate zero without changing m"
            ),
            "remaining_target": (
                "a non-base, minimal-Dax-zero form component in the pair "
                "stabilizer"
            ),
            "sufficient_for_E_zero": (
                "the zero fiber of the minimal Dax component coordinate "
                "contains only the base component"
            ),
            "not_proved": (
                "injectivity of the Dax coordinate or triviality of its "
                "zero fiber"
            ),
            "section_stabilizer_screen": {
                "proved_inclusion": (
                    "Gamma_square intersect image(pi_0 Diff(X_0,T_0)) "
                    "is contained in ker(Psi_0)"
                ),
                "conditional_converse": (
                    "Psi_0(f)=0 gives a section-preserving representative "
                    "when T_0 and f(T_0) agree near and are geometrically "
                    "dual to the same fixed ruling sphere S_0"
                ),
                "missing_hypothesis_for_general_f": (
                    "the evident dual of f(T_0) is f(S_0), not the fixed "
                    "sphere S_0"
                ),
                "complement_after_section_straightening": "T^2 x D^2",
                "dual_straightening_status": (
                    "stopped_at_uncontrolled_meridional_disk_isotopy"
                ),
                "punctured_problem": (
                    "after the favorable normalization near T_0, a ruling "
                    "sphere punctures to a meridional disk in T^2 x D^2; "
                    "the required relative sphere straightening contains a "
                    "rel-boundary isotopy problem for such disks"
                ),
                "boundary_dual_obstruction": (
                    "the boundary T^3 has no embedded 2-sphere geometrically "
                    "dual to the essential meridian, so the disk light-bulb "
                    "hypothesis used by the common-dual theorem is absent"
                ),
                "bisection_not_a_dual": (
                    "the punctured Matsumoto bisection is genus-positive and "
                    "meets a ruling disk twice, not once"
                ),
                "claim_boundary": (
                    "this closes the proposed proof route; it neither proves "
                    "knotted disks exist nor proves E={0}"
                ),
            },
        },
        "niu_positive_branch": {
            "surface_input": (
                "i(B_0,delta)=0 and cutting the punctured-torus side of "
                "delta along B_0 gives a pair of pants with boundary "
                "delta, B_0^+, B_0^-"
            ),
            "local_boundary_action": (
                "a correctly framed thickened model gives "
                "t_delta^(+/-1) t_B0^q with q in {-2,0,2}"
            ),
            "realized_consequence": "the section-completed embedding gives d and E=Z",
            "framing_gap": {
                "standard_thimble_relative_framing": -1,
                "standard_matching_sphere_square": -2,
                "required_cuff_square": 0,
                "required_correction": (
                    "two units relative to the standard matching-sphere "
                    "framing"
                ),
            },
            "fixed_handlebody_isotropic_obstruction": {
                "claim_status": "formal",
                "source_artifact": (
                    "search/matsumoto_total_space.json, "
                    "relation_module_screen.framed_annulus_extension_screen."
                    "closed_kernel_isotropic_screen"
                ),
                "kernel_form_rank": 4,
                "kernel_form_nullity": 2,
                "unitary_signature": "four negative and two zero",
                "parity_consequence": (
                    "every exactly equivariantly square-zero closed-kernel "
                    "chain has even augmentation on its B_0_difference "
                    "coefficient"
                ),
                "conclusion": (
                    "a primitive one-matching-pair B_0 cuff cannot be "
                    "produced by the fixed common-whisker thimble-chain "
                    "operations"
                ),
                "scope": (
                    "does not rule out a changed handlebody, a new canceling "
                    "handle pair, or other embedded cuff geometry"
                ),
            },
            "exterior_square_zero_localization": {
                "spherical_class_form": "b B + sum_i c_i E_i",
                "square": "-sum_i c_i^2",
                "Sigma_pairing_after_square_zero": "2b",
                "conclusion": (
                    "every square-zero sphere disjoint from Sigma is "
                    "nullhomologous"
                ),
                "scope": (
                    "rules out an essential ruling-fiber cuff entirely in "
                    "the exterior; it does not obstruct a clean-intersection "
                    "central-slice cuff"
                ),
            },
            "naive_ruling_tube_screen": {
                "claim_status": "exact homology obstruction",
                "matching_sphere_class": (
                    "a square -2 spherical root orthogonal to Sigma, hence "
                    "+/-(E_i-E_j) or +/-(B-E_i-E_j)"
                ),
                "ruling_pairing": (
                    "every such root has algebraic intersection zero with B"
                ),
                "conclusion": (
                    "tubing one B_0 matching sphere to a ruling sphere cannot "
                    "erase its exceptional coefficients or yield a square-zero "
                    "spherical class"
                ),
                "scope": (
                    "this rules out the one-tube proposal, not a construction "
                    "using the exceptional section spheres themselves"
                ),
            },
            "section_completed_barbell": {
                "claim_status": "exact_external geometric theorem",
                "source_lift": barbell_extension["source_lift"],
                "source_factorization": (
                    "t_delta1 t_delta2 t_delta3 t_delta4 = "
                    "t_B0,1 t_B1,1 t_B2,1 t_C1 "
                    "t_B0,2 t_B1,2 t_B2,2 t_C2"
                ),
                "verified_source_fact": (
                    "the type-IIA lift gives four disjoint square -1 sections; "
                    "Baykur--Hamada's transported B'_0,2 is disjoint from "
                    "B_0,1"
                ),
                "transported_matching_pair": barbell_extension[
                    "transported_matching_pair"
                ],
                "matching_sphere": barbell_extension["matching_sphere"],
                "proved_mechanism": (
                    "the transported matching sphere meets E_1 and E_2 once; "
                    "resolving one section into each matching hemisphere "
                    "changes both relative framings from -1 to zero while "
                    "leaving the B_0 equator untouched"
                ),
                "class_calculation": (
                    "for either possible root type, add each incident section "
                    "with coefficient equal to the signed intersection: "
                    "B-E_i-E_j completes to B and E_i-E_j completes to 0; "
                    "in both cases (-2)+(-1)+(-1)+2+2=0"
                ),
                "exhaustive_root_completion_screen": {
                    "ordered_basis": list(BASIS),
                    "root_count": len(spherical_roots),
                    "root_types": [
                        "+/-(E_i-E_j)",
                        "+/-(B-E_i-E_j)",
                    ],
                    "all_have_exactly_two_unit_section_pairings": True,
                    "all_signed_section_completions_square_zero": True,
                    "records": section_completions,
                    "exhaustiveness_reason": (
                        "square -2 forces exactly two exceptional coefficients "
                        "to be +/-1, and Sigma-orthogonality determines b"
                    ),
                },
                "relative_framing": barbell_extension["framing_correction"],
                "adapted_barbell_lemma": barbell_extension[
                    "adapted_barbell_lemma"
                ],
                "surface_restriction": barbell_extension["surface_restriction"],
                "source_correction": (
                    "the raw B_0,1/B_0,2 pair and Hamada's omitted i=0 "
                    "homology formula are not used; the proof uses the "
                    "published Hurwitz-transported B_0,1/B'_0,2 pair"
                ),
                "computational_scope": barbell_extension["computational_scope"],
                "conclusion": (
                    "the implanted pair diffeomorphism restricts to "
                    "t_delta^(+/-1) times an extendible B_0 power; therefore "
                    "d extends and E=Z"
                ),
            },
        },
        "source_locks": [
            {
                "source": "Shevchishin, Secondary Stiefel-Whitney class and diffeomorphisms",
                "url": "https://arxiv.org/abs/0904.0283",
                "sha256": "0a4a698c4a1704fd4a8545c246bbd798e4c1ab94726841ed426a36600280fe81",
            },
            {
                "source": "Lin--Wu, Infinite connected components of symplectic forms on ruled surfaces",
                "url": "https://arxiv.org/abs/2507.14636",
                "sha256": "daa22ae346413251474a7f5e53b0fc44e33c8fa3a810c10b4c320b010d23c411",
            },
            {
                "source": "Lin--Wu--Xie--Zhang, Dax invariants, light bulbs, and isotopies of symplectic structures",
                "url": "https://arxiv.org/abs/2501.16083v5",
                "sha256": "4a7ceb5dd705b45888fbe5e35c60d573058a18830a1f5a3da489ca547f512721",
            },
            {
                "source": "McDuff--Opshtein, Nongeneric J-holomorphic curves and singular inflation",
                "url": "https://arxiv.org/abs/1309.6425",
                "sha256": "4c110a45a10924cddc5293c00e96435e38f875e6ae65360a0eb16588623f9aee",
            },
            {
                "source": "Niu, Mapping class groups of 4-manifolds via barbell diffeomorphisms",
                "url": "https://theses.gla.ac.uk/84779/",
                "sha256": "ffcc472b98dc3db36728131cfcc20f482afddbad73127c3d5e4fc8ae1f1fbf54",
            },
            {
                "source": "Hamada, Sections of the Matsumoto-Cadavid-Korkmaz Lefschetz fibration",
                "url": "https://arxiv.org/abs/1610.08458",
                "sha256": "b08d817c59108a4115f7394bb0f8e4312bf7f4e1ededa0c6982e03ebc35029e9",
            },
            {
                "source": "Baykur, Small symplectic Calabi-Yau surfaces and exotic 4-manifolds via genus-3 pencils",
                "url": "https://arxiv.org/abs/1511.05951",
                "sha256": "c2486471bab9d277eb65bb77a5834ba2859714bde73040fad419cb1433a9f017",
            },
            {
                "source": "Baykur--Hamada, Lefschetz fibrations with arbitrary signature",
                "url": "https://arxiv.org/abs/2010.11916",
                "sha256": "5e4ba3f535b291363c9f881fa10fb5efa7794318083d640a77ab0b8a7eaafcd4",
            },
            {
                "source": "Hamada--Hayano, Topology of holomorphic Lefschetz pencils on the four-torus",
                "url": "https://doi.org/10.2140/agt.2018.18.1515",
                "sha256": "f69f79d77332286cdf9f9087b6e873cbeaf2ce13808d5726e60d47bc533f3109",
            },
            {
                "source": "Lee--Servan, Infinitely many Lefschetz pencils on ruled surfaces",
                "url": "https://arxiv.org/abs/2602.10051",
                "sha256": "cb576316cae571a2778d68379d067ed59b3d1ef782905919a01c53ab319321f2",
            },
        ],
        "evidence_boundary": {
            "proved": [
                "direct boundary-neutral cancellation of the W(D_4) homology action",
                "reduction of the remaining absolute class to Gamma_square using ruling-preserving identity-restriction factors",
                "the exact stabilizer/motion formulation of the relative obstruction",
                "the exceptional-sphere d_3 relation showing why the minimal ruled Dax barbell detector does not survive the Matsumoto blow-ups",
                "an infinite family of non-ruling homology-trivial pair maps, detected after blow-up by symplectic-form components, all with identity framed boundary restriction",
                "the symplectic pair centralizer obstruction and its absolute-form-component consequence",
                "normalization of every residual component to the minimal-Dax-zero fiber using boundary-trivial relative barbells",
                "the common-dual conditional converse for Dax-zero sections, with the moving-dual gap left explicit",
                "the common-dual negative route stops at an uncontrolled rel-boundary meridional-disk isotopy problem in T^2 x D^2",
                "the square-zero exterior-cuff homological localization and the two-unit Niu framing gap",
                "the homological failure of the naive one-ruling-tube correction",
                "the transported B_0 pair bounds the planar delta_1,delta_2 side and its matching sphere meets exactly E_1,E_2",
                "section completion changes each hemisphere relative framing from -1 to zero",
                "the adapted Niu barbell gives a pair diffeomorphism restricting to d times an extendible B_0 power, hence E=Z",
            ],
            "not_proved": [
                "a classification of the full homology-trivial pair mapping class group",
                "relative straightening of arbitrary moving dual spheres; the negative route still stops at uncontrolled meridional-disk knotting",
                "a symplectic or standard-ruling-preserving representative of the extension (both are excluded)",
            ],
            "classification": (
                "literal ruling containment is false; a different, explicitly "
                "section-completed Niu barbell is ruling-changing and proves "
                "the full extension subgroup E=Z"
            ),
        },
    }


_AUDIT = _audit()


def matsumoto_kernel_audit_data() -> dict[str, Any]:
    """Return a detached deterministic copy of the kernel audit."""

    return copy.deepcopy(_AUDIT)


def verify_matsumoto_kernel_audit(data: Mapping[str, Any]) -> None:
    """Reject malformed, stale, or altered kernel audit data."""

    if data.get("schema") != SCHEMA:
        raise CertificateError("unsupported Matsumoto kernel audit schema")
    if data != _AUDIT:
        raise CertificateError("Matsumoto kernel audit does not match regeneration")
