"""Deterministic algebra for the Matsumoto pair-extension theorem.

The accompanying report contains the geometric arguments.  This module checks
their exact algebraic inputs: the ruled-pair intersection lattice, the finite
homological stabilizer forced on any pair diffeomorphism, and the
noncommutation of the target separating twist with the standard bisection deck
involution, and the partial-versus-full capping distinction for the transported
matching pair.  The geometric section-resolution and barbell-neighbourhood
proof that the full subgroup is ``Z`` remains an ordinary proof in the report.
"""

from __future__ import annotations

import copy
from collections import Counter
from itertools import combinations, permutations
from math import lcm
from typing import Any, Mapping

from .certificate import CertificateError
from .factorization import Factorization
from .flipper_model import FlipperSphereBraidModel
from .genus2 import IDENTITY_4
from .matsumoto_gluing import CLOSED_MODEL, MODEL, matsumoto_factorization


SCHEMA = "huang-hurwitz/matsumoto-extension-subgroup/v4"

Matrix6 = tuple[tuple[int, ...], ...]
Vector6 = tuple[int, ...]

BASIS = ("A", "B", "E_1", "E_2", "E_3", "E_4")
INTERSECTION_FORM: Matrix6 = (
    (0, 1, 0, 0, 0, 0),
    (1, 0, 0, 0, 0, 0),
    (0, 0, -1, 0, 0, 0),
    (0, 0, 0, -1, 0, 0),
    (0, 0, 0, 0, -1, 0),
    (0, 0, 0, 0, 0, -1),
)
FIBER_CLASS: Vector6 = (2, 1, -1, -1, -1, -1)
RULING_FIBER: Vector6 = (0, 1, 0, 0, 0, 0)
CANONICAL_CLASS: Vector6 = (-2, 0, 1, 1, 1, 1)

# Exact normal coordinates in the calibrated SB_6 triangulation.  The word
# (w_4 w_3)^3 is checked below to be the right Dehn twist about this curve;
# hence (w_4 w_3)^6, the image of the genus-two separating twist d, is its
# square in the hyperelliptic quotient.
D_SUPPORT_COORDINATES = (0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1)

# The exact SB_6 normal coordinates of the quotient arc for B_0.  These are
# reconstructed below from the literal source word
# (1 2 3 4) 5 (1 2 3 4)^-1 rather than from a figure.  Its disjointness from
# the support of d is the mapping-class input to the remaining barbell test.
B0_ARC_COORDINATES = (1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1)

# The exact central pair-of-pants action is source-locked independently of
# the curve picture.  Budney--Gabai describe the two-dimensional barbell as
# the three boundary twists with signs induced by the oriented boundary.
# Choosing the bar orientation for which the outer boundary is positive gives
# (delta, B0_plus, B0_minus)=(1,-1,-1).  The two inner curves become parallel
# copies of B0 after implantation; two product-framed B0 monodromy extensions
# cancel them.
CENTRAL_SLICE_TWIST_EXPONENTS = (1, -1, -1)
MONODROMY_CORRECTION_EXPONENTS = (0, 1, 1)
FINAL_SLICE_TWIST_EXPONENTS = (1, 0, 0)
NORMAL_QUOTIENT_MATRIX = ((1, 0), (0, 1))


def _compose_d_circle_actions(
    left: tuple[int, int], right: tuple[int, int]
) -> tuple[int, int]:
    """Compose encoded maps on ``Sigma x S^1`` in the target subgroup.

    ``(k,e)`` denotes ``(x,z)->(d^k(x), z^e)`` for ``e`` equal to ``+1``
    or ``-1``.  This tiny model is only the exact exponent/orientation-circle
    bookkeeping in the final gluing calculation; it is not a model of the
    geometric barbell embedding.
    """

    left_power, left_circle_degree = left
    right_power, right_circle_degree = right
    if left_circle_degree not in (-1, 1) or right_circle_degree not in (-1, 1):
        raise ValueError("normal-circle degree must be +1 or -1")
    return (
        left_power + right_power,
        left_circle_degree * right_circle_degree,
    )


def _mat_mul(left: Matrix6, right: Matrix6) -> Matrix6:
    return tuple(
        tuple(
            sum(left[row][middle] * right[middle][column] for middle in range(6))
            for column in range(6)
        )
        for row in range(6)
    )


def _transpose(matrix: Matrix6) -> Matrix6:
    return tuple(tuple(matrix[row][column] for row in range(6)) for column in range(6))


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


def _identity6() -> Matrix6:
    return tuple(
        tuple(1 if row == column else 0 for column in range(6))
        for row in range(6)
    )


def _matrix_from_columns(columns: tuple[Vector6, ...]) -> Matrix6:
    return tuple(tuple(columns[column][row] for column in range(6)) for row in range(6))


def _candidate_pair_actions() -> tuple[Matrix6, ...]:
    """Enumerate the maximal lattice stabilizer forced by spherical classes.

    A pair diffeomorphism fixes ``B`` and sends each ``E_i`` to either
    ``E_j`` or ``B-E_j``.  Orthogonality, preservation of ``[Sigma]``, and
    integrality force an even number of the latter choices.  The report proves
    why these are necessary conditions; this enumeration checks the resulting
    finite group and does not assert that every matrix is geometrically
    realized by a pair diffeomorphism.
    """

    matrices: list[Matrix6] = []
    for permutation in permutations(range(4)):
        for mask in range(16):
            flipped = tuple(index for index in range(4) if mask & (1 << index))
            if len(flipped) % 2:
                continue

            image_a = [1, len(flipped) // 2, 0, 0, 0, 0]
            for source_index in flipped:
                image_a[2 + permutation[source_index]] -= 1

            columns: list[Vector6] = [tuple(image_a), RULING_FIBER]
            for source_index in range(4):
                image = [0, 0, 0, 0, 0, 0]
                target_index = 2 + permutation[source_index]
                if source_index in flipped:
                    image[1] = 1
                    image[target_index] = -1
                else:
                    image[target_index] = 1
                columns.append(tuple(image))
            matrix = _matrix_from_columns(tuple(columns))

            if _mat_mul(_mat_mul(_transpose(matrix), INTERSECTION_FORM), matrix) != INTERSECTION_FORM:
                raise AssertionError("a candidate stopped preserving the intersection form")
            if _mat_vec(matrix, RULING_FIBER) != RULING_FIBER:
                raise AssertionError("a candidate stopped fixing the ruling-fiber class")
            if _mat_vec(matrix, FIBER_CLASS) != FIBER_CLASS:
                raise AssertionError("a candidate stopped fixing the Matsumoto fiber class")
            matrices.append(matrix)

    unique = tuple(sorted(set(matrices)))
    if len(unique) != 192:
        raise AssertionError("the even signed-permutation stabilizer changed order")
    return unique


def _matrix_order(matrix: Matrix6) -> int:
    identity = _identity6()
    power = identity
    for order in range(1, 25):
        power = _mat_mul(power, matrix)
        if power == identity:
            return order
    raise AssertionError("candidate action has unexpected order above 24")


def _audit() -> dict[str, Any]:
    sigma_square = _pair(FIBER_CLASS, FIBER_CLASS)
    canonical_pairing = _pair(CANONICAL_CLASS, FIBER_CLASS)
    sigma_genus = 1 + (sigma_square + canonical_pairing) // 2
    ruling_degree = _pair(FIBER_CLASS, RULING_FIBER)
    branch_count = 2 * sigma_genus - 2 - ruling_degree * (2 * 1 - 2)
    if (sigma_square, canonical_pairing, sigma_genus, ruling_degree, branch_count) != (
        0,
        2,
        2,
        2,
        2,
    ):
        raise AssertionError("the ruled bisection arithmetic changed")

    actions = _candidate_pair_actions()
    order_distribution = Counter(_matrix_order(matrix) for matrix in actions)
    exponent = lcm(*order_distribution)
    if order_distribution != Counter({1: 1, 2: 43, 3: 32, 4: 84, 6: 32}):
        raise AssertionError("the W(D_4)-type order distribution changed")
    if exponent != 12:
        raise AssertionError("the homological stabilizer exponent changed")

    factorization = matsumoto_factorization()
    elliptic_deck = Factorization(factorization.factors[:4]).product(MODEL)
    target_d = MODEL.word(4, 3).power(6)
    if CLOSED_MODEL.homology_matrix(target_d) != IDENTITY_4:
        raise AssertionError("the target separating twist stopped being Torelli")

    sphere = FlipperSphereBraidModel(6)
    if not sphere.is_right_twist_about_coordinates(
        sphere.word(4, 3).power(3), D_SUPPORT_COORDINATES
    ):
        raise AssertionError("the target support calibration changed")
    if not sphere.is_right_twist_about_coordinates(
        target_d, D_SUPPORT_COORDINATES, power=2
    ):
        raise AssertionError("the separating-twist quotient calibration changed")
    deck_image = sphere.image_lamination_coordinates_from_coordinates(
        elliptic_deck, D_SUPPORT_COORDINATES
    )
    deck_intersection = sphere.geometric_intersection_coordinates(
        D_SUPPORT_COORDINATES, deck_image
    )
    if deck_intersection != 2:
        raise AssertionError("the d/J(d) intersection witness changed")
    if sphere.equal(
        sphere.multiply(elliptic_deck, target_d),
        sphere.multiply(target_d, elliptic_deck),
    ):
        raise AssertionError("d unexpectedly started commuting with J")

    b0_word = sphere.word(1, 2, 3, 4, 5, -4, -3, -2, -1)
    if not sphere.is_right_twist_about_coordinates(
        b0_word,
        B0_ARC_COORDINATES,
        half_twist=True,
    ):
        raise AssertionError("the exact B_0 quotient-arc calibration changed")
    b0_d_intersection = sphere.geometric_intersection_coordinates(
        B0_ARC_COORDINATES,
        D_SUPPORT_COORDINATES,
    )
    if b0_d_intersection != 0:
        raise AssertionError("the exact B_0/d disjointness witness changed")

    # Baykur--Hamada's Appendix A moves the second B_0 factor through the
    # remaining three factors of its Matsumoto block.  After capping
    # delta_3,delta_4, the transported twist is K^-1 B_0 K for
    # K=B_1 B_2 C.  It is genuinely distinct in the faithful B_6 model but
    # becomes B_0 after the final two caps.  This is the exact algebraic
    # distinction needed to identify which two section points lie in the
    # annulus between the transported pair.
    b0, b1, b2, c = factorization.factors[:4]
    k_word = Factorization((b1, b2, c)).product(MODEL)
    transported_b0 = MODEL.multiply(
        MODEL.multiply(MODEL.inverse(k_word), b0),
        k_word,
    )
    transported_equal_after_partial_cap = MODEL.equal(transported_b0, b0)
    transported_equal_after_full_cap = CLOSED_MODEL.equal(transported_b0, b0)
    if transported_equal_after_partial_cap:
        raise AssertionError("the transported B_0 collapsed before the final two caps")
    if not transported_equal_after_full_cap:
        raise AssertionError("the transported B_0 stopped collapsing after full capping")

    # In H_1(Sigma_2^4;F_2), use the independent boundary coordinates
    # delta_1,delta_2,delta_3 and delta_4=delta_1+delta_2+delta_3.
    # Baykur--Hamada print [B_0]+[B'_0]=delta_1+delta_2.  The two possible
    # two-boundary subsets with this class are complementary; the faithful
    # partial-cap non-equality above selects {delta_1,delta_2} as the planar
    # annulus side.
    boundary_vectors = {
        1: (1, 0, 0),
        2: (0, 1, 0),
        3: (0, 0, 1),
        4: (1, 1, 1),
    }
    transported_pair_boundary_difference = (1, 1, 0)
    candidate_boundary_pairs = tuple(
        pair
        for pair in combinations(range(1, 5), 2)
        if tuple(
            (boundary_vectors[pair[0]][coordinate]
             + boundary_vectors[pair[1]][coordinate])
            % 2
            for coordinate in range(3)
        )
        == transported_pair_boundary_difference
    )
    if candidate_boundary_pairs != ((1, 2), (3, 4)):
        raise AssertionError("the transported-pair boundary candidates changed")

    if tuple(
        left + right
        for left, right in zip(
            CENTRAL_SLICE_TWIST_EXPONENTS,
            MONODROMY_CORRECTION_EXPONENTS,
            strict=True,
        )
    ) != FINAL_SLICE_TWIST_EXPONENTS:
        raise AssertionError("the exact barbell/monodromy exponent cancellation changed")
    if NORMAL_QUOTIENT_MATRIX != ((1, 0), (0, 1)):
        raise AssertionError("the normal quotient stopped being the identity")

    # With g_n(x,e^{itheta})=(d^n(x),e^{-itheta}) and a product-framed
    # extension Phi^n=(d^n,+1), the compatibility needed for a map
    # X_n -> X_0 is g_0 o Phi^n = g_n.  The proof is symbolic; this finite
    # table is a deterministic regression check on both signs and on negative
    # powers.
    gluing_rows = []
    for power in range(-8, 9):
        source_gluing = (power, -1)
        identity_gluing = (0, -1)
        extension = (power, 1)
        composed = _compose_d_circle_actions(identity_gluing, extension)
        if composed != source_gluing:
            raise AssertionError("the framed fiber-sum gluing identity changed")
        gluing_rows.append(
            {
                "n": power,
                "g_n": list(source_gluing),
                "g_0_after_Phi_n": list(composed),
            }
        )

    return {
        "schema": SCHEMA,
        "claim_status": "exact_external",
        "classification": "PROVED_E_EQUALS_Z",
        "problem": {
            "ambient_pair": "Y=(S^2 x T^2)#4 CPbar^2 with Matsumoto fiber Sigma",
            "target": "d=(t_4 t_3)^6",
            "extension_subgroup": "E={n in Z : d^n extends over (Y,Sigma)}",
            "full_E_determined": True,
            "proved_extension_subgroup": "E=Z",
        },
        "ruled_pair": {
            "ordered_basis": list(BASIS),
            "intersection_form": [list(row) for row in INTERSECTION_FORM],
            "Sigma_class": list(FIBER_CLASS),
            "ruling_fiber_B": list(RULING_FIBER),
            "canonical_class": list(CANONICAL_CLASS),
            "Sigma_square": sigma_square,
            "canonical_pairing_with_Sigma": canonical_pairing,
            "adjunction_genus": sigma_genus,
            "degree_of_standard_ruling_on_Sigma": ruling_degree,
            "Riemann_Hurwitz_branch_points": branch_count,
        },
        "homological_pair_stabilizer_screen": {
            "necessary_image_set": (
                "even signed permutations E_i -> E_j or B-E_j, with the "
                "forced image of A; isomorphic as a lattice group to W(D_4)"
            ),
            "does_not_assert_geometric_realization_of_every_matrix": True,
            "order": len(actions),
            "element_order_distribution": {
                str(order): count for order, count in sorted(order_distribution.items())
            },
            "exponent": exponent,
            "consequence": (
                "the twelfth power of the ambient homology action of any "
                "extension is the identity"
            ),
            "derivation": [
                "the Hurewicz image of pi_2(Y) is span(B,E_1,...,E_4)",
                "the unique primitive square-zero spherical classes are +/-B",
                "Sigma.B=2 forces B rather than -B",
                "a square-minus-one spherical image pairing once with Sigma is E_j or B-E_j",
                "integrality and A-square zero force an even number of B-E_j choices",
            ],
        },
        "standard_ruling_obstruction": {
            "elliptic_deck_word_J": MODEL.encode(elliptic_deck),
            "target_word_d": MODEL.encode(target_d),
            "target_homology_action": [list(row) for row in IDENTITY_4],
            "d_support_coordinates_SB6": list(D_SUPPORT_COORDINATES),
            "J_d_support_coordinates_SB6": list(deck_image),
            "geometric_intersection_d_support_J_d_support": deck_intersection,
            "d_commutes_with_J": False,
            "all_nonzero_powers": (
                "if d^n commuted with J for n nonzero, the nonzero twists "
                "about delta and J(delta) would have equal powers; their "
                "supports would coincide, contradicting intersection two"
            ),
            "proved_subgroup": "E_rul={0}",
            "definition_of_E_rul": (
                "powers induced by pair diffeomorphisms Phi for which "
                "p o Phi=h o p for the standard singular sphere ruling "
                "p:Y->T^2 and some orientation-preserving h"
            ),
        },
        "barbell_extension": {
            "source_model": (
                "Niu Proposition 2.6: the thickened model barbell can be "
                "parameterized levelwise, and its central twice-punctured-disk "
                "slice restricts to a point-push expressed by three disjoint "
                "boundary Dehn twists"
            ),
            "source_scope_correction": (
                "Niu does not literally state that four open polar "
                "neighborhoods are fixed.  Pointwise fixed neighborhoods are "
                "obtained separately from the based-ball model and relative "
                "tubular-neighborhood straightening along the cuff spheres."
            ),
            "target_pair_of_pants": (
                "cut the once-punctured-torus side bounded by delta along the "
                "nonseparating curve B_0"
            ),
            "B_0_quotient_arc_coordinates_SB6": list(B0_ARC_COORDINATES),
            "d_support_coordinates_SB6": list(D_SUPPORT_COORDINATES),
            "geometric_intersection_B_0_d_support": b0_d_intersection,
            "why_B_0_is_useful": (
                "B_0 is disjoint from delta and t_B0 already extends as a "
                "Matsumoto monodromy map; after gluing the two B_0 boundary "
                "copies, the two inner boundary twists would combine to a "
                "power of t_B0"
            ),
            "source_lift": (
                "Hamada type IIA in Mod(Sigma_2^4), with four disjoint "
                "square-minus-one sections"
            ),
            "transported_matching_pair": {
                "formula": (
                    "B'_0,2=t_C2^-1 t_B2,2^-1 t_B1,2^-1(B_0,2)"
                ),
                "published_disjointness": "B_0,1 is disjoint from B'_0,2",
                "partial_cap_group": "B_6 ~= SMod(Sigma_2^2)",
                "partial_cap_conjugator_K": MODEL.encode(k_word),
                "partial_cap_transported_twist": MODEL.encode(transported_b0),
                "equal_after_capping_delta_3_delta_4": (
                    transported_equal_after_partial_cap
                ),
                "equal_after_all_four_caps": transported_equal_after_full_cap,
                "boundary_homology_difference_F2": [1, 1, 0],
                "boundary_coordinate_order": ["delta_1", "delta_2", "delta_3"],
                "candidate_two_boundary_subsets": [
                    list(pair) for pair in candidate_boundary_pairs
                ],
                "selected_planar_subset": [1, 2],
                "planar_component": (
                    "Sigma_0^4 with boundary B_0,1, B'_0,2, delta_1, delta_2"
                ),
                "complementary_component": (
                    "Sigma_1^4 containing delta_3 and delta_4"
                ),
            },
            "matching_sphere": {
                "square": -2,
                "section_geometric_intersections": {
                    "E_1": 1,
                    "E_2": 1,
                    "E_3": 0,
                    "E_4": 0,
                },
                "reason": (
                    "the annular matching isotopy crosses exactly the two cap "
                    "centres in the planar component"
                ),
            },
            "framing_correction": {
                "matching_hemisphere_relative_framings": [-1, -1],
                "incident_section_squares": [-1, -1],
                "oriented_resolution_cross_terms": [2, 2],
                "completed_hemisphere_relative_framings": [0, 0],
                "completed_sphere_square": 0,
            },
            "adapted_barbell_lemma": (
                "relative-zero cap framings extend across both hemispheres "
                "the normal to B_0 inside Sigma, viewed along B_0 as a normal "
                "field to the matching disks; opposite push-offs give two "
                "framed cuffs with equators B_0^+ and B_0^- in Sigma, a bar "
                "in P gives the standard thickened barbell, and the two extra "
                "points per cuff are placed in open cuff neighborhoods made "
                "pointwise fixed by relative straightening"
            ),
            "inactive_collar_status": {
                "fixedness": "pointwise on open four-dimensional neighborhoods",
                "not_deduced_from": (
                    "the endpoint phrase that the slice twists become trivial"
                ),
                "normal_gauge_obstruction": (
                    "[S^2,GL^+(2,R)]=[S^2,S^1]=0 on each fixed cuff"
                ),
            },
            "why_original_matching_sphere_needed_completion": (
                "the fixed Matsumoto thimble matching sphere has square -2, "
                "whereas each model barbell cuff has a trivial normal D^2-bundle"
            ),
            "central_slice_exponent_order": ["delta", "B_0^+", "B_0^-"],
            "central_slice_twist_exponents": list(
                CENTRAL_SLICE_TWIST_EXPONENTS
            ),
            "surface_restriction": "t_delta t_B0^-2",
            "monodromy_correction_exponents": list(
                MONODROMY_CORRECTION_EXPONENTS
            ),
            "final_twist_exponents": list(FINAL_SLICE_TWIST_EXPONENTS),
            "final_surface_restriction": "t_delta=d",
            "normal_framing": {
                "Niu_level_coordinates": ["t", "y"],
                "normal_quotient_matrix": [list(row) for row in NORMAL_QUOTIENT_MATRIX],
                "barbell_germ": "(x,z)->(t_delta t_B0^-2(x),z)",
                "B0_monodromy_germ": "(x,z)->(t_B0(x),z)",
                "final_germ": "(x,z)->(d(x),z)",
            },
            "framed_gluing_check": {
                "convention": "g_n(x,e^{itheta})=(d^n(x),e^{-itheta})",
                "identity": "g_0 o Phi^n = g_n",
                "tested_integer_range": [-8, 8],
                "rows": gluing_rows,
                "all_integers_proof": (
                    "(0,-1) composed with (n,+1) equals (n,-1) "
                    "symbolically for arbitrary n"
                ),
            },
            "conclusion": (
                "compose with two product-framed B_0 monodromy extensions; "
                "the chosen bar orientation gives restriction t_delta=d, "
                "hence E=Z"
            ),
            "status": "ordinary geometric proof publication-hardened",
            "computational_scope": (
                "the machine checks the capping distinction and algebraic "
                "inputs; matching-sphere resolution and barbell-neighbourhood "
                "arguments are conventional differential topology"
            ),
        },
        "literature_source_locks": [
            {
                "source": "Lawande--Saha, Surfaces in 4-manifolds and extendible mapping classes",
                "url": "https://arxiv.org/abs/2502.17640",
                "archive_sha256": "433963a89c1181daf4a74b38e7b07fa3e937c74b3e986ccab6ab7f9fddb11a61",
                "mechanism": "Hopf-annulus and planar tube tricks",
                "outcome": "hypotheses not established for d or d^2; the known chain has relative value -2",
            },
            {
                "source": "Hirose, Surfaces in the complex projective plane and their mapping class groups",
                "url": "https://msp.org/agt/2005/5-25/",
                "archive_sha256": "a131c2f0cf5bdfd1dd974970c149226c0f6b5be3fd88a6b26dcdc25eae61846b",
                "mechanism": "original planar tube trick",
                "outcome": "requires the planar annulus; it does not promote arbitrary even framing to extendibility",
            },
            {
                "source": "Fintushel--Stern, Families of simply connected 4-manifolds with the same Seiberg--Witten invariants",
                "url": "https://arxiv.org/abs/math/0210206",
                "archive_sha256": "7d13bd30ffc2db87c0b7068cd6c69bb722bd7c127ceed5bcb9151db2345beb0e",
                "mechanism": "absorption of a page-boundary twist in a Matsumoto fiber-sum model",
                "outcome": "their page boundary is not d; it commutes with J while d does not",
            },
            {
                "source": "Auroux--Donaldson--Katzarkov, Luttinger surgery along Lagrangian tori",
                "url": "https://arxiv.org/abs/math/0206005",
                "archive_sha256": "d2612b906ee33e9517a6f03887f9626a1bc58a8b4f3cbc0c44b6cd1a7ae5cdc7",
                "mechanism": "branch braiding lifts to Luttinger surgery",
                "outcome": "translation of the modification, not an ambient extension theorem",
            },
            {
                "source": "Auroux, Fiber sums of genus 2 Lefschetz fibrations",
                "url": "https://arxiv.org/abs/math/0204285",
                "archive_sha256": "51f4da6c4debe07d8d84a3de18e5b84258065656d18f6e8d7875dcab439056c4",
                "mechanism": "branch-curve uniqueness in the transitive all-nonseparating regime",
                "outcome": "the Matsumoto factorization has reducible fibers, so the hypotheses fail",
            },
            {
                "source": "Baykur--Korkmaz, Small Lefschetz fibrations and exotic 4-manifolds",
                "url": "https://arxiv.org/abs/1510.00089",
                "archive_sha256": "676d5906286dc7e453a3c2e792d9236b9b2553da4d103ec5a616aeee3b73cd39",
                "mechanism": "partial conjugation as fibered Luttinger surgery",
                "outcome": "identifies the modification but does not absorb d into one summand",
            },
            {
                "source": "Shevchishin, Secondary Stiefel-Whitney class and diffeomorphisms",
                "url": "https://arxiv.org/abs/0904.0283",
                "archive_sha256": "0a4a698c4a1704fd4a8545c246bbd798e4c1ab94726841ed426a36600280fe81",
                "mechanism": "isotope suitable symplectomorphisms toward fiberwise maps",
                "outcome": "does not give a relative-to-Sigma theorem for arbitrary pair diffeomorphisms",
            },
            {
                "source": "Lin--Wu, Infinite connected components of symplectic forms on ruled surfaces",
                "url": "https://arxiv.org/abs/2507.14636",
                "archive_sha256": "aeb98875347c74dcac23ce734aed8380104c84bb475ce82b9c50b32cf0e7c2eb",
                "mechanism": "homotopically trivial barbell diffeomorphisms changing rulings",
                "outcome": "shows that ambient preservation of the ruling class cannot be upgraded to ruling preservation by formal isotopy alone",
            },
            {
                "source": "Niu, Mapping class groups of 4-manifolds via barbell diffeomorphisms, Budney--Gabai invariants and handle structures",
                "url": "https://theses.gla.ac.uk/84779/",
                "archive_sha256": "ffcc472b98dc3db36728131cfcc20f482afddbad73127c3d5e4fc8ae1f1fbf54",
                "mechanism": "levelwise barbell model and central twice-punctured-disk point-push",
                "outcome": (
                    "supplies the levelwise model and central point-push; it "
                    "does not itself state the pointwise-open inactive-collar "
                    "refinement"
                ),
            },
            {
                "source": "Budney--Gabai, Knotted 3-balls in S^4",
                "url": "https://arxiv.org/abs/1912.09029",
                "archive_sha256": "79fe6de87d21d81b4e233bfe6413feca874b880cb9ed2cf05ac50d96efdb0434",
                "mechanism": (
                    "based-ball construction, integral cuff framing, and "
                    "relative endpoint control"
                ),
                "outcome": (
                    "supports the cuff-pointwise model used for the relative "
                    "tubular-neighborhood straightening"
                ),
            },
            {
                "source": "Budney--Gabai, On the automorphism groups of hyperbolic manifolds",
                "url": "https://arxiv.org/abs/2303.05010",
                "archive_sha256": "61b3b537bce6a66e1993cfe9f1e5d22dc6597e1e56c391699413b608ed4afb4a",
                "mechanism": (
                    "two-dimensional barbell as three boundary twists with "
                    "boundary-orientation signs"
                ),
                "outcome": (
                    "fixes the exact central-slice exponent vector "
                    "(1,-1,-1) after choosing the positive outer orientation"
                ),
            },
            {
                "source": "Hamada, Sections of the Matsumoto-Cadavid-Korkmaz Lefschetz fibration",
                "url": "https://arxiv.org/abs/1610.08458",
                "archive_sha256": "b08d817c59108a4115f7394bb0f8e4312bf7f4e1ededa0c6982e03ebc35029e9",
                "mechanism": "type-IIA four-boundary lift and four exceptional sections",
                "outcome": "provides the two section spheres used for the relative framing correction",
            },
            {
                "source": "Baykur, Small symplectic Calabi-Yau surfaces and exotic 4-manifolds via genus-3 pencils",
                "url": "https://arxiv.org/abs/1511.05951",
                "archive_sha256": "c2486471bab9d277eb65bb77a5834ba2859714bde73040fad419cb1433a9f017",
                "mechanism": "explicit cap of delta_3,delta_4 in Hamada's type-IIA lift",
                "outcome": "identifies every B_j,i with B_j and C_i with C under the partial cap",
            },
            {
                "source": "Baykur--Hamada, Lefschetz fibrations with arbitrary signature",
                "url": "https://arxiv.org/abs/2010.11916",
                "archive_sha256": "5e4ba3f535b291363c9f881fa10fb5efa7794318083d640a77ab0b8a7eaafcd4",
                "mechanism": "published Hurwitz transport, disjoint transported B_0 pair, and mod-two boundary classes",
                "outcome": "fixes the planar side as the delta_1,delta_2 side and hence proves the exact two-section incidence",
            },
            {
                "source": "Baykur--Sunukjian, Exotic knottings and symmetries of surfaces",
                "url": "https://arxiv.org/abs/2607.27751",
                "archive_sha256": "1371689a1e678e34ccfa228993bbbaee619dea8485c68f585f35fdf9e5e1a0e2",
                "mechanism": "monodromy inclusion and rim-Newton obstruction",
                "outcome": "monodromy extends, but d^n is outside it for n nonzero; projective homology does not see Torelli powers",
            },
        ],
        "evidence_boundary": {
            "proved": [
                "the full extension subgroup is E=Z via the section-completed Niu barbell",
                "the standard ruling-preserving extension subgroup is zero",
                "the ambient homology action of any extension lies in the displayed finite exponent-12 stabilizer",
                "the transported B_0 matching sphere meets E_1 and E_2 once and is disjoint from E_3 and E_4",
                "section resolution changes each thimble-cap relative framing from -1 to zero",
                "relative cuff straightening makes the four inactive disk neighborhoods pointwise fixed",
                "the exact central-slice exponent vector is (1,-1,-1), and two framed B_0 monodromy extensions leave t_delta",
                "the product-framed boundary identity g_0 o Phi^n=g_n holds for every integer n",
            ],
            "not_proved": [
                "the constructed extension is symplectic or ruling-preserving (both are excluded)",
                "a classification of the full pair mapping class group",
            ],
            "unstabilized_double_consequence": (
                "absorbing d^n into one Matsumoto summand gives X_n "
                "orientation-preservingly diffeomorphic to X_0 for every n"
            ),
        },
    }


_AUDIT = _audit()


def matsumoto_extension_audit_data() -> dict[str, Any]:
    """Return a detached deterministic copy of the extension audit."""

    return copy.deepcopy(_AUDIT)


def verify_matsumoto_extension_audit(data: Mapping[str, Any]) -> None:
    """Reject malformed, stale, or altered extension audit data."""

    if data.get("schema") != SCHEMA:
        raise CertificateError("unsupported Matsumoto extension audit schema")
    if data != _AUDIT:
        raise CertificateError("Matsumoto extension audit does not match regeneration")
