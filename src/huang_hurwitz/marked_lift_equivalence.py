"""Generalized-Hurwitz audit for the two marked Matsumoto lifts.

The earlier boundary audit identifies a noncentral point-push discrepancy for
fixed ordered representatives. This module checks the stronger and logically
separate fact that the discrepancy is removed by pure Hurwitz moves alone.
"""

from __future__ import annotations

import hashlib
import json
from functools import lru_cache
from typing import Any, Iterable, Mapping

from .braid import BraidWord
from .boundary_lift import boundary_lift_audit_data
from .certificate import (
    CertificateBuilder,
    CertificateError,
    certificate_json,
    replay_certificate,
)
from .factorization import Factorization
from .neighbors import (
    MATSUMOTO_BRAID_MODEL,
    NEIGHBOR_BLOCK_RELATIONS,
    baykur_korkmaz_matsumoto_rewrite_certificate,
    matsumoto_factorization,
)


SCHEMA = "huang-hurwitz/marked-lift-equivalence-audit/v2"
MODEL = MATSUMOTO_BRAID_MODEL
# The central full twist in the Hurwitz braid group on four factor positions
# acts on a factorization A by simultaneous conjugation with H=product(A).
# Applying it to the second copy of A in M=A*A therefore gives
# A*(H*A*H^-1)=R.  Indices are offset by four in the eight-factor word.
MATSUMOTO_TO_BK_FORWARD_POSITIONS = (4, 5, 6) * 4
BK_TO_MATSUMOTO_INVERSE_POSITIONS = tuple(
    reversed(MATSUMOTO_TO_BK_FORWARD_POSITIONS)
)
RELATIVE_HOMOLOGY_FALSIFICATION_POSITIONS = (4, 4, 5, 4, 4, 5)


Matrix5 = tuple[tuple[int, int, int, int, int], ...]


def _multiply(words: Iterable[BraidWord]) -> BraidWord:
    result = MODEL.identity()
    for word in words:
        result = MODEL.multiply(result, word)
    return result


def _conjugate(conjugator: BraidWord, word: BraidWord) -> BraidWord:
    return _multiply((conjugator, word, MODEL.inverse(conjugator)))


def _reconstructed_factorization() -> Factorization[BraidWord]:
    return replay_certificate(
        baykur_korkmaz_matsumoto_rewrite_certificate(),
        MODEL,
        block_registry=NEIGHBOR_BLOCK_RELATIONS,
    ).final


def _relative_components(
    left: Factorization[BraidWord], right: Factorization[BraidWord]
) -> tuple[BraidWord, ...]:
    if len(left.factors) != len(right.factors):
        raise ValueError("relative tuples require equal factor counts")
    return tuple(
        MODEL.multiply(left_factor, MODEL.inverse(right_factor))
        for left_factor, right_factor in zip(
            left.factors, right.factors, strict=True
        )
    )


def _forward_relative_formula(
    differences: tuple[BraidWord, ...],
    reference: Factorization[BraidWord],
    index: int,
) -> tuple[BraidWord, ...]:
    """Transform kappa_j=R_j M_j^-1 under a simultaneous forward move."""

    a = reference.factors[index]
    b = reference.factors[index + 1]
    kappa_a = differences[index]
    kappa_b = differences[index + 1]
    reference_conjugate = _conjugate(a, b)
    first = _multiply(
        (
            kappa_a,
            _conjugate(a, kappa_b),
            _conjugate(reference_conjugate, MODEL.inverse(kappa_a)),
        )
    )
    updated = list(differences)
    updated[index : index + 2] = (first, kappa_a)
    return tuple(updated)


def _inverse_relative_formula(
    differences: tuple[BraidWord, ...],
    reference: Factorization[BraidWord],
    index: int,
) -> tuple[BraidWord, ...]:
    """Transform kappa_j=R_j M_j^-1 under a simultaneous inverse move."""

    a = reference.factors[index]
    b = reference.factors[index + 1]
    kappa_a = differences[index]
    kappa_b = differences[index + 1]
    second = _conjugate(
        MODEL.inverse(b),
        _multiply((MODEL.inverse(kappa_b), kappa_a, _conjugate(a, kappa_b))),
    )
    updated = list(differences)
    updated[index : index + 2] = (kappa_b, second)
    return tuple(updated)


def _identity_matrix() -> Matrix5:
    return tuple(
        tuple(1 if row == column else 0 for column in range(5))
        for row in range(5)
    )


def _matrix_multiply(left: Matrix5, right: Matrix5) -> Matrix5:
    return tuple(
        tuple(
            sum(left[row][middle] * right[middle][column] for middle in range(5))
            for column in range(5)
        )
        for row in range(5)
    )


def _generator_matrix(index: int, power: int) -> Matrix5:
    """Five-chain transvection on H_1(Sigma_2^2; Z)."""

    if index < 1 or index > 5 or power not in (-1, 1):
        raise ValueError("invalid five-chain transvection")
    intersection = [[0 for _ in range(5)] for _ in range(5)]
    for position in range(4):
        intersection[position][position + 1] = 1
        intersection[position + 1][position] = -1
    column = index - 1
    result = [list(row) for row in _identity_matrix()]
    for target_column in range(5):
        result[column][target_column] += power * intersection[target_column][column]
    return tuple(tuple(row) for row in result)


def _relative_homology_matrix(word: BraidWord) -> Matrix5:
    result = _identity_matrix()
    for letter in word.letters:
        result = _matrix_multiply(
            result,
            _generator_matrix(abs(letter), 1 if letter > 0 else -1),
        )
    return result


def _factorwise_relative_homology_equal(
    left: Factorization[BraidWord], right: Factorization[BraidWord]
) -> bool:
    return all(
        _relative_homology_matrix(left_factor)
        == _relative_homology_matrix(right_factor)
        for left_factor, right_factor in zip(
            left.factors, right.factors, strict=True
        )
    )


@lru_cache(maxsize=1)
def _certificate_cached() -> dict[str, Any]:
    reconstructed = _reconstructed_factorization()
    matsumoto = matsumoto_factorization()
    first_block = Factorization(matsumoto.factors[:4])
    if matsumoto.factors != first_block.factors + first_block.factors:
        raise AssertionError("Matsumoto factorization is no longer A*A")

    half_monodromy_product = first_block.product(MODEL)
    garside = MODEL.word(1, 2, 1, 3, 2, 1, 4, 3, 2, 1, 5, 4, 3, 2, 1)
    if not MODEL.equal(half_monodromy_product, garside):
        raise AssertionError("Matsumoto half monodromy is not the Garside element")
    half_monodromy = garside
    if not MODEL.equal(
        MODEL.multiply(half_monodromy, half_monodromy),
        MODEL.central_full_twist(),
    ):
        raise AssertionError("the Garside square is not the full twist")

    conjugated_block = tuple(
        _conjugate(half_monodromy, factor) for factor in first_block.factors
    )
    expected_reconstructed = Factorization(first_block.factors + conjugated_block)
    if not expected_reconstructed.equal(reconstructed, MODEL):
        raise AssertionError("reconstructed lift is no longer A*(H A H^-1)")

    builder = CertificateBuilder(
        reconstructed,
        MODEL,
        title=(
            "Baykur-Korkmaz marked two-section lift to Matsumoto by a Hurwitz "
            "full twist on the second factor block"
        ),
        metadata={
            "claim_status": "exact_external",
            "purpose": (
                "prove pure-Hurwitz equivalence of the two marked lifts; no "
                "global conjugation, boundary permutation, or framing "
                "conjugation is used"
            ),
            "block_identity": "M=A*A and R=A*(H*A*H^-1), where H=product(A)",
            "half_monodromy": MODEL.encode(half_monodromy),
            "half_monodromy_is_garside": True,
            "half_monodromy_square_is_full_twist": True,
            "matsumoto_to_baykur_korkmaz_forward_positions": list(
                MATSUMOTO_TO_BK_FORWARD_POSITIONS
            ),
            "hurwitz_full_twist_identity": (
                "(g_1,...,g_m) acted on by (sigma_1...sigma_(m-1))^m "
                "equals H*(g_1,...,g_m)*H^-1"
            ),
            "direction": "reconstructed Baykur-Korkmaz lift to Matsumoto lift",
        },
    )
    for position in BK_TO_MATSUMOTO_INVERSE_POSITIONS:
        builder.inverse_hurwitz(position)
    certificate = builder.as_dict()
    replay = replay_certificate(certificate, MODEL)
    if not replay.final.equal(matsumoto, MODEL):
        raise AssertionError("marked-lift equivalence certificate has wrong endpoint")
    if replay.steps_checked != 12:
        raise AssertionError("marked-lift equivalence operation count changed")
    return certificate


def marked_lift_equivalence_certificate() -> dict[str, Any]:
    return json.loads(certificate_json(_certificate_cached()))


@lru_cache(maxsize=1)
def _audit_cached() -> dict[str, Any]:
    reconstructed = _reconstructed_factorization()
    matsumoto = matsumoto_factorization()
    first_block = Factorization(matsumoto.factors[:4])
    half_monodromy_product = first_block.product(MODEL)
    half_monodromy = MODEL.word(1, 2, 1, 3, 2, 1, 4, 3, 2, 1, 5, 4, 3, 2, 1)
    if not MODEL.equal(half_monodromy_product, half_monodromy):
        raise AssertionError("Matsumoto half monodromy is not the Garside element")
    differences = _relative_components(reconstructed, matsumoto)

    for index in range(len(matsumoto.factors) - 1):
        actual_forward = _relative_components(
            reconstructed.forward_hurwitz(index, MODEL),
            matsumoto.forward_hurwitz(index, MODEL),
        )
        predicted_forward = _forward_relative_formula(
            differences, matsumoto, index
        )
        if any(
            not MODEL.equal(actual, predicted)
            for actual, predicted in zip(
                actual_forward, predicted_forward, strict=True
            )
        ):
            raise AssertionError("forward relative-cocycle formula failed")

        actual_inverse = _relative_components(
            reconstructed.inverse_hurwitz(index, MODEL),
            matsumoto.inverse_hurwitz(index, MODEL),
        )
        predicted_inverse = _inverse_relative_formula(
            differences, matsumoto, index
        )
        if any(
            not MODEL.equal(actual, predicted)
            for actual, predicted in zip(
                actual_inverse, predicted_inverse, strict=True
            )
        ):
            raise AssertionError("inverse relative-cocycle formula failed")

    conjugated_differences = _relative_components(
        reconstructed.global_conjugate(half_monodromy, MODEL),
        matsumoto.global_conjugate(half_monodromy, MODEL),
    )
    if any(
        not MODEL.equal(actual, _conjugate(half_monodromy, original))
        for actual, original in zip(
            conjugated_differences, differences, strict=True
        )
    ):
        raise AssertionError("global relative-cocycle formula failed")

    if _factorwise_relative_homology_equal(reconstructed, matsumoto):
        raise AssertionError("relative homology unexpectedly missed the initial lift")
    homology_moved = reconstructed
    for position in RELATIVE_HOMOLOGY_FALSIFICATION_POSITIONS:
        homology_moved = homology_moved.forward_hurwitz(position, MODEL)
    if not _factorwise_relative_homology_equal(homology_moved, matsumoto):
        raise AssertionError("relative-homology falsification path changed")

    boundary_audit = boundary_lift_audit_data()
    point_push_abelianizations = []
    for component in boundary_audit["componentwise_difference"][4:]:
        vector = [0, 0, 0, 0, 0]
        for letter in component["sphere_pi1_inner_conjugator"]:
            vector[abs(letter) - 1] += 1 if letter > 0 else -1
        point_push_abelianizations.append(vector)
    if not any(any(vector) for vector in point_push_abelianizations):
        raise AssertionError("point-push abelianization unexpectedly vanished")

    certificate = marked_lift_equivalence_certificate()
    certificate_bytes = certificate_json(certificate).encode("ascii")
    return {
        "schema": SCHEMA,
        "claim_status": {
            "raw_b6_equivalence": "exact_external",
            "relative_cocycle_formulas": "exact_external",
            "marked_fibration_interpretation": "exact_external",
            "literature_novelty_absence": "conjecture",
        },
        "conventions": {
            "product": "ordered left-to-right; mapping classes act rightmost first",
            "conjugation": "phi*g*phi^-1",
            "difference": "kappa_i=R_i*M_i^-1",
            "indices": "zero-based",
        },
        "block_decomposition": {
            "A": [MODEL.encode(factor) for factor in first_block.factors],
            "H": MODEL.encode(half_monodromy),
            "H_is_garside_half_twist": True,
            "H_squared": MODEL.encode(
                MODEL.multiply(half_monodromy, half_monodromy)
            ),
            "H_squared_is_full_twist_z": True,
            "M": "A*A",
            "R": "A*(H*A*H^-1)",
        },
        "equivalence": {
            "direction": "R to M",
            "operations": [
                *(
                    {"kind": "inverse_hurwitz", "index": position}
                    for position in BK_TO_MATSUMOTO_INVERSE_POSITIONS
                ),
            ],
            "operation_count": 12,
            "certificate": (
                "certificates/"
                "baykur_korkmaz_matsumoto_marked_equivalence.json"
            ),
            "certificate_sha256": hashlib.sha256(certificate_bytes).hexdigest(),
            "pure_hurwitz_equivalent": True,
            "uses_global_conjugation": False,
            "uses_boundary_permutation": False,
            "uses_framing_conjugation": False,
            "holds_in_boundary_fixing_b6_subgroup": True,
        },
        "relative_cocycle_transformation_laws": {
            "notation": "{}^g k means g*k*g^-1; a=M_i, b=M_(i+1)",
            "forward_hurwitz": {
                "kappa_i_prime": (
                    "kappa_i * {}^a(kappa_(i+1)) * "
                    "{}^(a*b*a^-1)(kappa_i^-1)"
                ),
                "kappa_(i+1)_prime": "kappa_i",
            },
            "inverse_hurwitz": {
                "kappa_i_prime": "kappa_(i+1)",
                "kappa_(i+1)_prime": (
                    "{}^(b^-1)(kappa_(i+1)^-1 * kappa_i * "
                    "{}^a(kappa_(i+1)))"
                ),
            },
            "global_conjugation": "kappa_i_prime={}^phi(kappa_i)",
            "section_relabeling": (
                "the canonical boundary swap is the deck involution and "
                "centralizes ell(B_6), so it fixes every kappa_i"
            ),
            "framing_conjugation": (
                "trivial on these factors: all are interior Dehn twists for a "
                "pure two-section, hence commute with boundary twists"
            ),
            "machine_checked_hurwitz_positions": list(range(7)),
            "machine_checked_global_conjugator": MODEL.encode(half_monodromy),
        },
        "candidate_invariant_falsification": {
            "closed_symplectic_homology": (
                "identical factorwise before any move; cannot distinguish"
            ),
            "b6_abelianization": {
                "factor_exponent_profiles_equal": True,
                "all_kappa_exponent_sums_zero": all(
                    component["exponent_sum"] == 0
                    for component in boundary_audit["componentwise_difference"]
                ),
            },
            "point_push_abelianization_F5": {
                "initial_vectors": point_push_abelianizations,
                "not_invariant_under_full_equivalence": True,
            },
            "relative_boundary_homology": {
                "model": (
                    "integral five-chain transvections on the rank-5 degenerate "
                    "intersection lattice H_1(Sigma_2^2;Z)"
                ),
                "initial_factorwise_equal": False,
                "destroying_forward_hurwitz_positions": list(
                    RELATIVE_HOMOLOGY_FALSIFICATION_POSITIONS
                ),
                "factorwise_equal_after_destroying_path": True,
            },
            "factor_conjugacy_multiset": (
                "identical: the second R block is H*A*H^-1"
            ),
            "generated_subgroup": (
                "identical, since H=product(A) lies in <A> and R=A*(H*A*H^-1)"
            ),
            "products_commutators_and_cocycle_class": (
                "the ordered cocycle is in the stabilizer orbit of the trivial "
                "cocycle by the explicit certificate"
            ),
            "lower_central_nilpotent_configuration_and_cohomology_quotients": (
                "none can separate under the declared equivalence: the raw B_6 "
                "certificate maps to a valid equivalence in every functorial quotient"
            ),
        },
        "conclusion": {
            "classification": "presentation-level pure-Hurwitz coboundary",
            "genuine_marked_lift_invariant": False,
            "marked_section_pairs_inequivalent": False,
            "strongest_result": (
                "the displayed lifts are pure-Hurwitz equivalent in raw B_6, "
                "with both boundary components fixed individually"
            ),
        },
    }


def marked_lift_equivalence_audit_data() -> dict[str, Any]:
    return json.loads(json.dumps(_audit_cached(), sort_keys=True))


def verify_marked_lift_equivalence_audit(data: Mapping[str, Any]) -> None:
    if data.get("schema") != SCHEMA:
        raise CertificateError(
            f"unsupported marked-lift audit schema {data.get('schema')!r}"
        )
    if data != marked_lift_equivalence_audit_data():
        raise CertificateError(
            "marked-lift equivalence audit does not match exact regeneration"
        )
