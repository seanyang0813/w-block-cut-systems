"""Exact audit of the two boundary-sensitive Matsumoto lifts.

This module deliberately stops at algebraic facts.  The interpretation of the
kernel elements as point-pushing/section-marking data is documented separately
in ``reports/BAYKUR_KORKMAZ_MATSUMOTO_BOUNDARY_LIFT.md``.
"""

from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Iterable, Mapping

from .braid import ArtinBraidModel, BraidWord
from .certificate import CertificateError, replay_certificate
from .flipper_model import FlipperSphereBraidModel
from .free_group import FreeWord
from .genus2 import IDENTITY_4, NEGATIVE_IDENTITY_4
from .neighbors import (
    BAYKUR_KORKMAZ_SOURCE,
    CLOSED_GENUS_TWO_MODEL,
    MATSUMOTO_BRAID_MODEL,
    MATSUMOTO_SOURCE,
    NEIGHBOR_BLOCK_RELATIONS,
    baykur_korkmaz_matsumoto_rewrite_certificate,
    matsumoto_factorization,
)


SCHEMA = "huang-hurwitz/boundary-lift-audit/v2"
MODEL = MATSUMOTO_BRAID_MODEL
SPHERE_MODEL = FlipperSphereBraidModel(6)


def _multiply(words: Iterable[BraidWord]) -> BraidWord:
    result = MODEL.identity()
    for word in words:
        result = MODEL.multiply(result, word)
    return result


def _conjugate(conjugator: BraidWord, word: BraidWord) -> BraidWord:
    return _multiply((conjugator, word, MODEL.inverse(conjugator)))


def _commutator(left: BraidWord, right: BraidWord) -> BraidWord:
    return _multiply((left, right, MODEL.inverse(left), MODEL.inverse(right)))


def _sphere_word(word: FreeWord) -> FreeWord:
    """Impose x_1...x_6=1 and return a reduced word on x_1,...,x_5."""

    images = tuple(FreeWord.generator(index) for index in range(1, 6)) + (
        FreeWord.from_letters((-5, -4, -3, -2, -1)),
    )
    return word.substitute(images)


def _inner_conjugator(word: BraidWord) -> tuple[int, ...]:
    """Recover gamma when the induced F_5 action is x |-> gamma*x*gamma^-1.

    This is only called after an independent exact check that ``word`` dies in
    ``Mod(S_0,6)``.  The candidate is recovered from cyclic reductions of the
    five generator images and then checked against every image.
    """

    images = tuple(
        _sphere_word(image) for image in MODEL.automorphism(word).images[:5]
    )
    candidates: list[tuple[int, ...]] = []
    for index, image in enumerate(images, start=1):
        letters = image.letters
        if len(letters) % 2 == 0:
            continue
        middle = (len(letters) - 1) // 2
        prefix = letters[:middle]
        if letters[middle] != index:
            continue
        if letters[middle + 1 :] != tuple(-letter for letter in reversed(prefix)):
            continue
        candidates.append(prefix)

    for candidate in sorted(candidates, key=len, reverse=True):
        conjugator = FreeWord(candidate)
        inverse = conjugator.inverse()
        if all(
            image == conjugator * FreeWord.generator(index) * inverse
            for index, image in enumerate(images, start=1)
        ):
            return candidate
    raise AssertionError("sphere-kernel element did not induce an inner F_5 action")


def _permutation_and_linking(
    word: BraidWord,
) -> tuple[tuple[int, ...], dict[str, int]]:
    """Return the strand permutation and pure-braid pairwise linking numbers."""

    order = list(range(1, MODEL.strands + 1))
    signed_crossings = {
        (left, right): 0
        for left in range(1, MODEL.strands + 1)
        for right in range(left + 1, MODEL.strands + 1)
    }
    for letter in word.letters:
        position = abs(letter) - 1
        left = order[position]
        right = order[position + 1]
        pair = tuple(sorted((left, right)))
        signed_crossings[pair] += 1 if letter > 0 else -1
        order[position], order[position + 1] = right, left

    linking: dict[str, int] = {}
    if tuple(order) == tuple(range(1, MODEL.strands + 1)):
        for pair, crossings in signed_crossings.items():
            if crossings % 2:
                raise AssertionError("pure braid has an odd signed crossing count")
            value = crossings // 2
            if value:
                linking[f"{pair[0]},{pair[1]}"] = value
    return tuple(order), linking


def _component_record(
    index: int, reconstructed: BraidWord, matsumoto: BraidWord
) -> dict[str, Any]:
    difference = MODEL.multiply(reconstructed, MODEL.inverse(matsumoto))
    raw_identity = MODEL.equal(difference, MODEL.identity())
    sphere_identity = SPHERE_MODEL.is_identity(difference)
    closed_identity = CLOSED_GENUS_TWO_MODEL.is_identity(difference)
    if not sphere_identity or not closed_identity:
        raise AssertionError("factorwise difference escaped the capping kernel")
    permutation, linking = _permutation_and_linking(difference)
    if permutation != tuple(range(1, MODEL.strands + 1)):
        raise AssertionError("factorwise capping-kernel difference is not pure")
    noncommuting_generator = next(
        (
            generator
            for generator in range(1, MODEL.strands)
            if not MODEL.equal(
                MODEL.multiply(difference, MODEL.word(generator)),
                MODEL.multiply(MODEL.word(generator), difference),
            )
        ),
        None,
    )
    if raw_identity != (noncommuting_generator is None):
        # For the four identity components this is immediate.  For every
        # nonidentity component in this audit we demand a direct noncentrality
        # witness instead of relying only on the theorem Z(B_6)=<Delta^2>.
        raise AssertionError("missing direct noncentrality witness")
    return {
        "zero_based_index": index,
        "reconstructed_factor": MODEL.encode(reconstructed),
        "matsumoto_factor": MODEL.encode(matsumoto),
        "difference_convention": "kappa_i = reconstructed_i * matsumoto_i^-1",
        "difference": MODEL.encode(difference),
        "exponent_sum": difference.exponent_sum,
        "identity_in_raw_b6": raw_identity,
        "identity_in_six_punctured_sphere": sphere_identity,
        "identity_in_closed_genus2": closed_identity,
        "strand_permutation": list(permutation),
        "pure_braid_linking_numbers": linking,
        "sphere_pi1_inner_conjugator": list(_inner_conjugator(difference)),
        "noncentrality_witness_generator": noncommuting_generator,
    }


@lru_cache(maxsize=1)
def _audit_cached() -> dict[str, Any]:
    replay = replay_certificate(
        baykur_korkmaz_matsumoto_rewrite_certificate(),
        MODEL,
        block_registry=NEIGHBOR_BLOCK_RELATIONS,
    )
    reconstructed = replay.final
    matsumoto = matsumoto_factorization()
    if len(reconstructed.factors) != len(matsumoto.factors):
        raise AssertionError("factor count changed")

    full_twist = MODEL.central_full_twist()
    reconstructed_total = reconstructed.product(MODEL)
    matsumoto_total = matsumoto.product(MODEL)
    if not MODEL.equal(reconstructed_total, full_twist):
        raise AssertionError("reconstructed total is not the B_6 full twist")
    if not MODEL.equal(matsumoto_total, full_twist):
        raise AssertionError("Matsumoto total is not the B_6 full twist")

    components = [
        _component_record(index, left, right)
        for index, (left, right) in enumerate(
            zip(reconstructed.factors, matsumoto.factors, strict=True)
        )
    ]
    if [record["identity_in_raw_b6"] for record in components] != [
        True,
        True,
        True,
        True,
        False,
        False,
        False,
        False,
    ]:
        raise AssertionError("unexpected factorwise equality pattern")

    # The relative tuple closes only after transporting each component by the
    # preceding Matsumoto prefix.  Record this ordered cocycle explicitly.
    prefix = MODEL.identity()
    transported_product = MODEL.identity()
    transported: list[dict[str, Any]] = []
    for component, matsumoto_factor in zip(
        components, matsumoto.factors, strict=True
    ):
        difference = MODEL.decode(component["difference"])
        transported_difference = _conjugate(prefix, difference)
        transported_product = MODEL.multiply(
            transported_product, transported_difference
        )
        transported.append(
            {
                "zero_based_index": component["zero_based_index"],
                "matsumoto_prefix": MODEL.encode(prefix),
                "transported_difference": MODEL.encode(transported_difference),
                "sphere_pi1_inner_conjugator": list(
                    _inner_conjugator(transported_difference)
                ),
                "cumulative_product_is_identity": MODEL.equal(
                    transported_product, MODEL.identity()
                ),
                "cumulative_sphere_pi1_inner_conjugator": (
                    []
                    if MODEL.equal(transported_product, MODEL.identity())
                    else list(_inner_conjugator(transported_product))
                ),
            }
        )
        prefix = MODEL.multiply(prefix, matsumoto_factor)
    if not MODEL.equal(transported_product, MODEL.identity()):
        raise AssertionError("relative capping-kernel cocycle did not close")

    sphere_relation = MODEL.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    sphere_relation_square = sphere_relation.power(2)
    centrality_relator = _commutator(MODEL.word(1), sphere_relation)
    if CLOSED_GENUS_TWO_MODEL.homology_matrix(sphere_relation) != NEGATIVE_IDENTITY_4:
        raise AssertionError("sphere relation no longer detects the involution")
    for relator in (sphere_relation_square, full_twist, centrality_relator):
        if not CLOSED_GENUS_TWO_MODEL.is_identity(relator):
            raise AssertionError("declared Birman--Hilden relator survived capping")

    # A readable exact witness for the noncentral kernel mechanism.
    c_left = MODEL.word(2, 1).power(6)
    c_right = MODEL.word(5, 4).power(6)

    # Verify the compact human-readable formula used in the report.  The six
    # recovered conjugators are the stable-partition output before and after
    # the source's simultaneous conjugation by (454)^-1.
    source_conjugator = MODEL.word(-4, -5, -4)
    first_conjugators = tuple(
        _multiply((MODEL.word(1, 2), MODEL.word(4, 5, 1, 2).power(index)))
        for index in range(3)
    )
    second_conjugators = tuple(
        _multiply(
            (
                MODEL.word(1, 2).power(-5),
                MODEL.word(4, 5, 1, 2).power(index + 3),
            )
        )
        for index in range(3)
    )
    compact_reconstructed = (
        *(
            _conjugate(
                MODEL.multiply(source_conjugator, conjugator), MODEL.word(3)
            )
            for conjugator in first_conjugators
        ),
        c_left,
        *(
            _conjugate(
                MODEL.multiply(source_conjugator, conjugator), MODEL.word(3)
            )
            for conjugator in second_conjugators
        ),
        c_right,
    )
    if any(
        not MODEL.equal(compact, actual)
        for compact, actual in zip(
            compact_reconstructed, reconstructed.factors, strict=True
        )
    ):
        raise AssertionError("compact reconstructed formula changed")

    separating_difference = MODEL.multiply(c_right, MODEL.inverse(c_left))
    last_difference = MODEL.decode(components[-1]["difference"])
    if not MODEL.equal(last_difference, separating_difference):
        raise AssertionError("last relative factor is not c_right*c_left^-1")
    expected_loop = (-3, -2, -1, -3, -2, -1)
    if _inner_conjugator(separating_difference) != expected_loop:
        raise AssertionError("separating point-push loop changed")

    # rho_j is the standard sphere-relation point push with strand j moved to
    # the first position.  The first nontrivial component has a short exact
    # normal-closure witness kappa_4=rho_6*rho_1^-1.
    point_pushes: list[BraidWord] = []
    for strand in range(1, MODEL.strands + 1):
        mover = MODEL.word(*range(strand - 1, 0, -1))
        point_pushes.append(_conjugate(mover, sphere_relation))
    first_nontrivial = MODEL.decode(components[4]["difference"])
    point_push_ratio = MODEL.multiply(
        point_pushes[5], MODEL.inverse(point_pushes[0])
    )
    if not MODEL.equal(first_nontrivial, point_push_ratio):
        raise AssertionError("first point-push ratio witness changed")

    return {
        "schema": SCHEMA,
        "claim_status": {
            "raw_b6_equalities": "exact_external",
            "closed_genus2_equalities": "exact_external",
            "birman_hilden_group_identification": "exact_external",
            "section_interpretation": "exact_external",
            "marked_pair_equivalence": "exact_external",
        },
        "conventions": {
            "product": "ordered left-to-right; mapping classes act rightmost first",
            "conjugation": "phi*g*phi^-1",
            "difference": "kappa_i=reconstructed_i*matsumoto_i^-1",
            "free_group": "positive j denotes x_j; negative j denotes x_j^-1",
        },
        "sources": {
            "matsumoto_word": MATSUMOTO_SOURCE,
            "reconstructed_word": BAYKUR_KORKMAZ_SOURCE,
            "reconstruction_replay": "certificates/baykur_korkmaz_matsumoto_rewrite.json",
        },
        "homomorphism": {
            "source": "B_6 = Mod(D^2,{1,...,6}) ~= SMod(Sigma_2^2)",
            "generator_map": "sigma_i maps to the right Dehn twist t_i on the five-chain",
            "map": "q=cap_{delta_+,delta_-} after the Birman--Hilden lift",
            "target": "Mod(Sigma_2)=H_2",
            "project_checker": dict(CLOSED_GENUS_TWO_MODEL.descriptor()),
            "kernel_normal_generators": {
                "sphere_word_r_squared": MODEL.encode(sphere_relation_square),
                "full_twist_z": MODEL.encode(full_twist),
                "centrality_commutator_[sigma1,r]": MODEL.encode(
                    centrality_relator
                ),
                "statement": "ker(q)=normal_closure(r^2,z,[sigma_1,r])",
            },
            "calibration": {
                "r": MODEL.encode(sphere_relation),
                "r_sphere_class_is_identity": SPHERE_MODEL.is_identity(
                    sphere_relation
                ),
                "r_closed_homology": [
                    list(row)
                    for row in CLOSED_GENUS_TWO_MODEL.homology_matrix(
                        sphere_relation
                    )
                ],
                "r_squared_closed_is_identity": CLOSED_GENUS_TWO_MODEL.is_identity(
                    sphere_relation_square
                ),
                "z_closed_is_identity": CLOSED_GENUS_TWO_MODEL.is_identity(
                    full_twist
                ),
                "centrality_relator_closed_is_identity": (
                    CLOSED_GENUS_TWO_MODEL.is_identity(centrality_relator)
                ),
            },
        },
        "words": {
            "compact_notation": {
                "conjugation": "x^y means y*x*y^-1",
                "matsumoto": "M=(B_0,B_1,B_2,c_L,B_0,B_1,B_2,c_L)",
                "reconstructed": "R=(B_0,B_1,B_2,c_L,D_0,D_1,D_2,c_R)",
                "source_conjugator_psi": "(454)^-1",
                "first_conjugators_a_j": "12*(4512)^j",
                "second_conjugators_b_j": "(12)^-5*(4512)^(j+3)",
                "D_j": "3^(psi*b_j)",
                "j_range": [0, 1, 2],
            },
            "reconstructed_baykur_korkmaz": [
                MODEL.encode(factor) for factor in reconstructed.factors
            ],
            "matsumoto": [MODEL.encode(factor) for factor in matsumoto.factors],
            "full_twist_z": MODEL.encode(full_twist),
        },
        "total_comparison": {
            "reconstructed_total": MODEL.encode(reconstructed_total),
            "matsumoto_total": MODEL.encode(matsumoto_total),
            "both_equal_full_twist_in_raw_b6": True,
            "raw_total_difference_is_identity": MODEL.equal(
                MODEL.multiply(
                    reconstructed_total, MODEL.inverse(matsumoto_total)
                ),
                MODEL.identity(),
            ),
            "closed_total_is_identity": CLOSED_GENUS_TWO_MODEL.is_identity(
                full_twist
            ),
            "closed_total_homology": [list(row) for row in IDENTITY_4],
        },
        "componentwise_difference": components,
        "ordered_transported_cocycle": transported,
        "recognizable_witnesses": {
            "kappa_4_as_point_push_ratio": {
                "rho_1": MODEL.encode(point_pushes[0]),
                "rho_6": MODEL.encode(point_pushes[5]),
                "equality": "kappa_4=rho_6*rho_1^-1 in raw B_6",
            },
            "kappa_7_separating": {
                "c_left": MODEL.encode(c_left),
                "c_right": MODEL.encode(c_right),
                "kappa_7": MODEL.encode(separating_difference),
                "equality": "kappa_7=c_right*c_left^-1 in raw B_6",
                "sphere_pi1_inner_conjugator": list(expected_loop),
                "loop_notation": "(x_1*x_2*x_3)^-2",
            },
        },
        "classification": {
            "standard_central_element": False,
            "boundary_dehn_twist_power": False,
            "reason": (
                "each nontrivial kappa_i has a direct noncommuting-generator "
                "witness; the boundary twist is the central full twist z"
            ),
            "capping_kernel_type": "even point-pushing / marked-section lift ambiguity",
            "fixed_order_only": True,
            "generalized_hurwitz_invariant": False,
            "pure_hurwitz_invariant": False,
            "pure_hurwitz_equivalence_move_count": 12,
            "equivalence_certificate": (
                "certificates/"
                "baykur_korkmaz_matsumoto_marked_equivalence.json"
            ),
            "same_boundary_total": "t_delta_plus*t_delta_minus",
            "same_section_self_intersections": [-1, -1],
        },
    }


def boundary_lift_audit_data() -> dict[str, Any]:
    """Return a JSON-safe copy of the deterministic exact audit."""

    return json.loads(json.dumps(_audit_cached(), sort_keys=True))


def verify_boundary_lift_audit(data: Mapping[str, Any]) -> None:
    """Reject any audit that differs from exact regeneration."""

    if data.get("schema") != SCHEMA:
        raise CertificateError(f"unsupported boundary-lift audit schema {data.get('schema')!r}")
    if data != boundary_lift_audit_data():
        raise CertificateError("boundary-lift audit does not match exact regeneration")
