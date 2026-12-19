"""Exact algebraic audit for Matsumoto self-sum gluing data.

The module separates three statements which are easy to conflate:

* exact Hurwitz self-equivalences of the source-locked Matsumoto word;
* the permutation and integral-homology images of its factorization
  stabilizer; and
* cheap homology obstructions for twisted self-sums.

The geometric double-coset interpretation is stated and proved separately in
``reports/MATSUMOTO_GLUING_MODEL.md``.  No bounded Hurwitz non-equivalence is
promoted to a theorem here.
"""

from __future__ import annotations

import hashlib
import itertools
import json
from functools import lru_cache
from math import gcd
from typing import Any, Iterable, Mapping

from .braid import ArtinBraidModel, BraidWord
from .certificate import (
    CertificateBuilder,
    CertificateError,
    certificate_json,
    replay_certificate,
)
from .factorization import Factorization
from .flipper_model import FlipperSphereBraidModel
from .free_group import FreeWord
from .genus2 import (
    IDENTITY_4,
    STANDARD_CHAIN_CLASSES,
    Matrix,
    matrix_multiply,
)
from .neighbors import (
    CLOSED_GENUS_TWO_MODEL,
    MATSUMOTO_BRAID_MODEL,
    MATSUMOTO_SOURCE,
    matsumoto_factorization,
)
from .pointed_genus2 import PointedGenusTwoModel
from .pointed_outer import (
    BOUNDARY_WORD,
    PointedOuterAutomorphismModel,
    generated_class_two_outer_subgroup,
    lift_even_orbifold_word,
)


SCHEMA = "huang-hurwitz/matsumoto-gluing-audit/v6"
MODEL = MATSUMOTO_BRAID_MODEL
CLOSED_MODEL = CLOSED_GENUS_TWO_MODEL
POINTED_MODEL = PointedGenusTwoModel()
POINTED_OUTER_MODEL = PointedOuterAutomorphismModel()

FACTOR_LABELS = ("B_0", "B_1", "B_2", "c") * 2
MATCHING = frozenset(
    (
        frozenset((0, 5)),
        frozenset((1, 4)),
        frozenset((2, 3)),
    )
)

# These paths were first found by a bounded search, but the stored result does
# not depend on that search: every path is regenerated and replayed directly
# in faithful B_6.
SHORT_STABILIZER_PATHS: Mapping[str, tuple[tuple[int, ...], tuple[int, ...]]] = {
    "t_3": ((3,), (6, 2, 2, 6)),
    "t_1_t_5": ((1, 5), (4, 0)),
    "t_2_t_4": ((2, 4), (1, 5)),
}

VANISHING_CONJUGATORS = (
    ((1, 2, 3, 4), 5),
    ((1, 1, 2, 3), 4),
    ((2, 1, 1, 2), 3),
)

# The primitive rank-two vanishing lattice in the ordered basis
# (a_1,b_1,a_2,b_2).
LATTICE_BASIS = (
    (1, 0, 1, 0),
    (0, 1, 0, 1),
)
ORTHOGONAL_BASIS = (
    (1, 0, -1, 0),
    (0, 1, 0, -1),
)
UV_BASIS = LATTICE_BASIS + ORTHOGONAL_BASIS


Vector4 = tuple[int, int, int, int]
Permutation6 = tuple[int, int, int, int, int, int]
Matrix2 = tuple[tuple[int, int], tuple[int, int]]


def _canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _digest(value: Any) -> str:
    return hashlib.sha256(_canonical_json(value).encode("ascii")).hexdigest()


def _matrix_vector(matrix: Matrix, vector: Vector4) -> Vector4:
    return tuple(
        sum(matrix[row][column] * vector[column] for column in range(4))
        for row in range(4)
    )  # type: ignore[return-value]


def _conjugate(conjugator: BraidWord, word: BraidWord) -> BraidWord:
    return MODEL.multiply(
        MODEL.multiply(conjugator, word), MODEL.inverse(conjugator)
    )


def _factor_stabilizer_positions(index: int, length: int) -> tuple[tuple[str, int], ...]:
    """Return a conventional central-factor Hurwitz path.

    The selected factor is first brought to the front by literal cyclic
    rotations, each expanded into inverse Hurwitz moves.  For a central total,
    the two forward sweeps conjugate the whole rotated word by its first
    factor.  The initial rotations are then undone in the conjugated word.
    """

    if index < 0 or index >= length:
        raise IndexError("factor stabilizer index out of range")
    rotations = tuple(
        ("inverse", position)
        for _ in range(index)
        for position in range(length - 1)
    )
    conjugation = tuple(
        ("forward", position) for position in range(length - 1)
    ) + tuple(
        ("forward", position) for position in reversed(range(length - 1))
    )
    undo = tuple(("forward", position) for _, position in reversed(rotations))
    return rotations + conjugation + undo


@lru_cache(maxsize=1)
def _stabilizer_certificates_cached() -> dict[str, dict[str, Any]]:
    factorization = matsumoto_factorization()
    result: dict[str, dict[str, Any]] = {}

    for index, label in enumerate(FACTOR_LABELS[:4]):
        conjugator = factorization.factors[index]
        builder = CertificateBuilder(
            factorization,
            MODEL,
            title=f"Matsumoto stabilizer witness: conjugation by {label}",
            metadata={
                "claim_status": "exact_external",
                "source": MATSUMOTO_SOURCE,
                "purpose": (
                    "expand the central-factor lemma into elementary Hurwitz "
                    "moves in faithful B_6"
                ),
                "conjugator": MODEL.encode(conjugator),
                "selected_zero_based_factor": index,
                "total_is_central_full_twist": True,
                "uses_global_conjugation": False,
            },
        )
        for kind, position in _factor_stabilizer_positions(
            index, len(factorization.factors)
        ):
            if kind == "forward":
                builder.forward_hurwitz(position)
            else:
                builder.inverse_hurwitz(position)
        certificate = builder.as_dict()
        target = factorization.global_conjugate(conjugator, MODEL)
        replay = replay_certificate(certificate, MODEL)
        if not replay.final.equal(target, MODEL):
            raise AssertionError(f"{label} stabilizer certificate has wrong endpoint")
        result[label.lower().replace("_", "")] = certificate

    for key, (letters, positions) in SHORT_STABILIZER_PATHS.items():
        conjugator = MODEL.word(*letters)
        builder = CertificateBuilder(
            factorization,
            MODEL,
            title=f"Matsumoto short stabilizer witness: conjugation by {key}",
            metadata={
                "claim_status": "exact_external",
                "source": MATSUMOTO_SOURCE,
                "purpose": (
                    "replay a short exact factorization symmetry in faithful B_6"
                ),
                "conjugator": MODEL.encode(conjugator),
                "inverse_hurwitz_positions": list(positions),
                "uses_global_conjugation": False,
                "search_provenance": (
                    "the positions were discovered by bounded search, but this "
                    "artifact is a direct exact replay, not a search claim"
                ),
            },
        )
        for position in positions:
            builder.inverse_hurwitz(position)
        certificate = builder.as_dict()
        target = factorization.global_conjugate(conjugator, MODEL)
        replay = replay_certificate(certificate, MODEL)
        if not replay.final.equal(target, MODEL):
            raise AssertionError(f"{key} stabilizer certificate has wrong endpoint")
        result[key] = certificate

    return result


def matsumoto_stabilizer_certificates() -> dict[str, dict[str, Any]]:
    """Return seven independently replayable exact stabilizer certificates."""

    return json.loads(certificate_json(_stabilizer_certificates_cached()))


def _strand_permutation(word: BraidWord) -> Permutation6:
    images = list(range(6))
    # With the project's function-composition convention, multiply the
    # adjacent transpositions in the displayed left-to-right word order.
    for letter in word.letters:
        position = abs(letter) - 1
        transposition = list(range(6))
        transposition[position], transposition[position + 1] = (
            transposition[position + 1],
            transposition[position],
        )
        images = [images[transposition[source]] for source in range(6)]
    return tuple(images)  # type: ignore[return-value]


def _permutation_multiply(left: Permutation6, right: Permutation6) -> Permutation6:
    return tuple(left[right[index]] for index in range(6))  # type: ignore[return-value]


def _permutation_inverse(permutation: Permutation6) -> Permutation6:
    result = [0] * 6
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)  # type: ignore[return-value]


def _permutation_subgroup(generators: Iterable[Permutation6]) -> set[Permutation6]:
    identity: Permutation6 = (0, 1, 2, 3, 4, 5)
    generator_list = tuple(generators)
    moves = generator_list + tuple(
        _permutation_inverse(generator) for generator in generator_list
    )
    subgroup = {identity}
    queue = [identity]
    while queue:
        current = queue.pop()
        for generator in moves:
            neighbor = _permutation_multiply(current, generator)
            if neighbor not in subgroup:
                subgroup.add(neighbor)
                queue.append(neighbor)
    return subgroup


def _normalizes_matching(permutation: Permutation6) -> bool:
    image = frozenset(
        frozenset(permutation[point] for point in pair) for pair in MATCHING
    )
    return image == MATCHING


def _projected_hurwitz_orbit(
    factor_permutations: tuple[Permutation6, ...],
) -> set[tuple[Permutation6, ...]]:
    # The four distinct projected factors commute, so every Hurwitz move is
    # just an adjacent transposition.  Enumerating all list permutations is an
    # independent finite check of the resulting multiset orbit.
    return set(itertools.permutations(factor_permutations))


def _uv_coordinates(vector: Vector4) -> tuple[int, int, int, int]:
    a_1, b_1, a_2, b_2 = vector
    numerators = (a_1 + a_2, b_1 + b_2, a_1 - a_2, b_1 - b_2)
    if any(value % 2 for value in numerators):
        raise ValueError("vector has half-integral coordinates in the (u,v) basis")
    return tuple(value // 2 for value in numerators)  # type: ignore[return-value]


def _matrix_in_uv_basis(matrix: Matrix) -> Matrix:
    columns = tuple(
        _uv_coordinates(_matrix_vector(matrix, basis_vector))
        for basis_vector in UV_BASIS
    )
    return tuple(
        tuple(columns[column][row] for column in range(4)) for row in range(4)
    )


def _block_pair(matrix: Matrix) -> tuple[Matrix2, Matrix2]:
    transformed = _matrix_in_uv_basis(matrix)
    if any(
        transformed[row][column] != 0
        for row in range(4)
        for column in range(4)
        if (row < 2) != (column < 2)
    ):
        raise ValueError("matrix does not preserve L and its symplectic orthogonal")
    first: Matrix2 = (
        (transformed[0][0], transformed[0][1]),
        (transformed[1][0], transformed[1][1]),
    )
    second: Matrix2 = (
        (transformed[2][2], transformed[2][3]),
        (transformed[3][2], transformed[3][3]),
    )
    return first, second


def _determinant(matrix: tuple[tuple[int, ...], ...]) -> int:
    if not matrix:
        return 1
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(
        (-1) ** column
        * matrix[0][column]
        * _determinant(
            tuple(
                tuple(row[index] for index in range(len(matrix)) if index != column)
                for row in matrix[1:]
            )
        )
        for column in range(len(matrix))
    )


def _abelian_quotient_invariants(columns: tuple[Vector4, ...]) -> dict[str, Any]:
    """Return the Smith invariants of Z^4 modulo the supplied columns."""

    matrix = tuple(
        tuple(columns[column][row] for column in range(len(columns)))
        for row in range(4)
    )
    determinantal_divisors: list[int] = []
    for size in range(1, min(4, len(columns)) + 1):
        divisor = 0
        for rows in itertools.combinations(range(4), size):
            for selected_columns in itertools.combinations(range(len(columns)), size):
                minor = tuple(
                    tuple(matrix[row][column] for column in selected_columns)
                    for row in rows
                )
                divisor = gcd(divisor, abs(_determinant(minor)))
        if divisor == 0:
            break
        determinantal_divisors.append(divisor)

    invariant_factors: list[int] = []
    previous = 1
    for divisor in determinantal_divisors:
        if divisor % previous:
            raise AssertionError("determinantal divisors do not divide")
        invariant_factors.append(divisor // previous)
        previous = divisor
    return {
        "free_rank": 4 - len(determinantal_divisors),
        "torsion_invariant_factors": [
            factor for factor in invariant_factors if factor > 1
        ],
        "determinantal_divisors": determinantal_divisors,
    }


def _matrix_mod(matrix: Matrix, modulus: int) -> Matrix:
    return tuple(tuple(value % modulus for value in row) for row in matrix)


def _matrix_subgroup_mod(
    generators: Iterable[Matrix], modulus: int
) -> set[Matrix]:
    identity = _matrix_mod(IDENTITY_4, modulus)
    moves = tuple(_matrix_mod(generator, modulus) for generator in generators)
    subgroup = {identity}
    queue = [identity]
    while queue:
        current = queue.pop()
        for generator in moves:
            neighbor = _matrix_mod(matrix_multiply(current, generator), modulus)
            if neighbor not in subgroup:
                subgroup.add(neighbor)
                queue.append(neighbor)
    return subgroup


def _span_mod(vectors: tuple[Vector4, ...], modulus: int) -> set[Vector4]:
    return {
        tuple(
            sum(coefficients[index] * vectors[index][coordinate] for index in range(len(vectors)))
            % modulus
            for coordinate in range(4)
        )  # type: ignore[misc]
        for coefficients in itertools.product(range(modulus), repeat=len(vectors))
    }


def _preserves_lattice_mod_two(matrix: Matrix) -> bool:
    span = _span_mod(LATTICE_BASIS, 2)
    return all(
        tuple(value % 2 for value in _matrix_vector(matrix, vector)) in span
        for vector in LATTICE_BASIS
    )


def _vanishing_vectors() -> tuple[Vector4, Vector4, Vector4]:
    vectors = []
    for conjugator_letters, generator in VANISHING_CONJUGATORS:
        conjugator_matrix = CLOSED_MODEL.homology_matrix(
            CLOSED_MODEL.word(*conjugator_letters)
        )
        vectors.append(
            _matrix_vector(
                conjugator_matrix,
                STANDARD_CHAIN_CLASSES[generator - 1],
            )
        )
    return tuple(vectors)  # type: ignore[return-value]


def _homology_record() -> dict[str, Any]:
    factorization = matsumoto_factorization()
    first_block = Factorization(factorization.factors[:4])
    half_product = first_block.product(MODEL)
    factor_matrices = tuple(
        CLOSED_MODEL.homology_matrix(factor) for factor in factorization.factors[:4]
    )
    vectors = _vanishing_vectors()
    expected_vectors = (
        (0, 1, 0, 1),
        (1, 1, 1, 1),
        (1, 0, 1, 0),
    )
    if vectors != expected_vectors:
        raise AssertionError("Matsumoto vanishing homology classes changed")
    if vectors[1] != tuple(
        vectors[0][index] + vectors[2][index] for index in range(4)
    ):
        raise AssertionError("middle Matsumoto class is not the sum of the outer two")

    conjugator_words = {
        "B_0": factorization.factors[0],
        "B_1": factorization.factors[1],
        "B_2": factorization.factors[2],
        "t_3": MODEL.word(3),
        "t_1_t_5": MODEL.word(1, 5),
        "t_2_t_4": MODEL.word(2, 4),
    }
    generator_matrices = {
        name: CLOSED_MODEL.homology_matrix(word)
        for name, word in conjugator_words.items()
    }
    block_pairs = {
        name: _block_pair(matrix) for name, matrix in generator_matrices.items()
    }

    upper: Matrix2 = ((1, 1), (0, 1))
    lower: Matrix2 = ((1, 0), (-1, 1))
    identity_2: Matrix2 = ((1, 0), (0, 1))
    expected_pairs = {
        "B_0": (((1, 0), (-2, 1)), identity_2),
        "B_1": (((-1, 2), (-2, 3)), identity_2),
        "B_2": (((1, 2), (0, 1)), identity_2),
        "t_3": (identity_2, ((1, 2), (0, 1))),
        "t_1_t_5": (upper, upper),
        "t_2_t_4": (lower, lower),
    }
    if block_pairs != expected_pairs:
        raise AssertionError("known stabilizer block matrices changed")

    half_matrix = CLOSED_MODEL.homology_matrix(half_product)
    half_pair = _block_pair(half_matrix)
    negative_identity_2: Matrix2 = ((-1, 0), (0, -1))
    if half_pair != (negative_identity_2, identity_2):
        raise AssertionError("Matsumoto half product has wrong (L,L-perp) action")
    first_three_product = matrix_multiply(
        matrix_multiply(factor_matrices[0], factor_matrices[1]),
        factor_matrices[2],
    )
    if _block_pair(first_three_product) != (negative_identity_2, identity_2):
        raise AssertionError("B_0 B_1 B_2 no longer supplies (-I,I)")

    known_matrices = tuple(generator_matrices.values())
    mod_two_known = _matrix_subgroup_mod(known_matrices, 2)
    full_mod_two = _matrix_subgroup_mod(
        tuple(CLOSED_MODEL.homology_matrix(CLOSED_MODEL.word(index)) for index in range(1, 6)),
        2,
    )
    full_mod_two_lattice_stabilizer = {
        matrix for matrix in full_mod_two if _preserves_lattice_mod_two(matrix)
    }
    if mod_two_known != full_mod_two_lattice_stabilizer:
        raise AssertionError("known stabilizers do not saturate the mod-two lattice stabilizer")

    odd_quotients: dict[str, Any] = {}
    for prime in (3, 5):
        subgroup = _matrix_subgroup_mod(known_matrices, prime)
        expected_order = (prime * (prime * prime - 1)) ** 2
        if len(subgroup) != expected_order:
            raise AssertionError(f"known stabilizer image is too small modulo {prime}")
        odd_quotients[str(prime)] = {
            "generated_image_order": len(subgroup),
            "expected_SL2xSL2_order": expected_order,
            "saturated": True,
        }

    self_sum_candidates: dict[str, Any] = {}
    candidate_words = {"identity": MODEL.identity()} | {
        f"t_{index}": MODEL.word(index) for index in range(1, 6)
    }
    for name, word in candidate_words.items():
        matrix = CLOSED_MODEL.homology_matrix(word)
        moved_basis = tuple(_matrix_vector(matrix, vector) for vector in LATTICE_BASIS)
        quotient = _abelian_quotient_invariants(LATTICE_BASIS + moved_basis)
        self_sum_candidates[name] = {
            "conjugator": MODEL.encode(word),
            "moved_lattice_basis": [list(vector) for vector in moved_basis],
            "H1_quotient": quotient,
            "preserves_L": False,
        }

    # Set equality, rather than ordered-basis equality, is needed for arbitrary
    # stabilizers.  For the six standard candidates above only t_3 and the
    # identity fix this chosen ordered basis literally; check preservation by
    # integral coordinates for the recorded truth value.
    for name, record in self_sum_candidates.items():
        moved = tuple(tuple(vector) for vector in record["moved_lattice_basis"])
        record["preserves_L"] = all(
            vector[0] == vector[2] and vector[1] == vector[3] for vector in moved
        )

    return {
        "representation": dict(CLOSED_MODEL.descriptor()),
        "basis": ["a_1", "b_1", "a_2", "b_2"],
        "vanishing_cycle_classes": {
            label: list(vector)
            for label, vector in zip(("B_0", "B_1", "B_2"), vectors, strict=True)
        },
        "separating_factor_c_homology_matrix": [list(row) for row in factor_matrices[3]],
        "vanishing_lattice": {
            "basis": [list(vector) for vector in LATTICE_BASIS],
            "description": "L={(x,y,x,y): x,y in Z}",
            "rank": 2,
            "primitive_minor_rows": [0, 1],
            "primitive_minor_determinant": 1,
            "symplectic_orthogonal_basis": [list(vector) for vector in ORTHOGONAL_BASIS],
        },
        "half_monodromy": {
            "word": MODEL.encode(half_product),
            "standard_basis_matrix": [list(row) for row in half_matrix],
            "uv_basis_matrix": [list(row) for row in _matrix_in_uv_basis(half_matrix)],
            "interpretation": "(-I) on L and (+I) on L-perp; it is not -I on all H_1",
        },
        "known_stabilizer_generators": {
            name: {
                "word": MODEL.encode(conjugator_words[name]),
                "standard_basis_matrix": [list(row) for row in generator_matrices[name]],
                "L_block": [list(row) for row in block_pairs[name][0]],
                "L_perp_block": [list(row) for row in block_pairs[name][1]],
            }
            for name in conjugator_words
        },
        "integral_stabilizer_theorem_inputs": {
            "ambient_stabilizer": (
                "P_L={(A,D) in SL(2,Z)^2 : A congruent to D mod 2} in the "
                "rational basis (u_1,u_2,v_1,v_2)"
            ),
            "Gamma_2_generators_on_first_block": ["B_0", "B_1", "B_2"],
            "relations_checked": {
                "B_2_is_(T_squared,I)": True,
                "B_0_is_(U_squared,I)": True,
                "B_0_B_1_B_2_is_(-I,I)": True,
            },
            "diagonal_SL2_generators": ["t_1_t_5", "t_2_t_4"],
            "decomposition": "(A,D)=(A D^-1,I)(D,D)",
            "conclusion": "rho(A_F)=Stab_Sp4Z(L)",
            "claim_status": "exact_external",
        },
        "finite_quotient_cross_checks": {
            "2": {
                "full_Sp4_image_order": len(full_mod_two),
                "full_lattice_stabilizer_order": len(full_mod_two_lattice_stabilizer),
                "generated_image_order": len(mod_two_known),
                "saturated": True,
            },
            **odd_quotients,
        },
        "self_sum_homology_formula": "H_1(X_phi)=Z^4/(L+rho(phi)L)",
        "standard_gluing_candidates": self_sum_candidates,
    }


def _permutation_record() -> dict[str, Any]:
    factorization = matsumoto_factorization()
    factor_permutations = tuple(
        _strand_permutation(factor) for factor in factorization.factors
    )
    expected = (
        (5, 1, 2, 3, 4, 0),
        (0, 4, 2, 3, 1, 5),
        (0, 1, 3, 2, 4, 5),
        (0, 1, 2, 3, 4, 5),
    ) * 2
    if factor_permutations != expected:
        raise AssertionError("Matsumoto factor permutation pattern changed")
    if any(
        _permutation_multiply(left, right)
        != _permutation_multiply(right, left)
        for left in factor_permutations
        for right in factor_permutations
    ):
        raise AssertionError("projected Matsumoto factors stopped commuting")

    orbit = _projected_hurwitz_orbit(factor_permutations)
    if len(orbit) != 2520:
        raise AssertionError("projected Hurwitz multiset orbit has wrong size")

    all_permutations = tuple(itertools.permutations(range(6)))
    normalizer = {permutation for permutation in all_permutations if _normalizes_matching(permutation)}
    if len(normalizer) != 48:
        raise AssertionError("perfect-matching normalizer has wrong order")

    certificates = _stabilizer_certificates_cached()
    conjugators = {
        "B_0": factorization.factors[0],
        "B_1": factorization.factors[1],
        "B_2": factorization.factors[2],
        **{
            key: MODEL.word(*letters)
            for key, (letters, _) in SHORT_STABILIZER_PATHS.items()
        },
    }
    generated = _permutation_subgroup(
        _strand_permutation(word) for word in conjugators.values()
    )
    if generated != normalizer:
        raise AssertionError("known exact stabilizers do not generate the matching normalizer")
    if set(certificates) != {"b0", "b1", "b2", "c", *SHORT_STABILIZER_PATHS}:
        raise AssertionError("stabilizer certificate inventory changed")

    return {
        "projection": "B_6 -> S_6 by strand permutation",
        "factor_permutations": [
            {"label": label, "images": list(permutation)}
            for label, permutation in zip(FACTOR_LABELS, factor_permutations, strict=True)
        ],
        "perfect_matching": [sorted(pair) for pair in sorted(MATCHING, key=min)],
        "projected_factors_pairwise_commute": True,
        "projected_hurwitz_orbit": {
            "description": "all reorderings of {id^2,(05)^2,(14)^2,(23)^2}",
            "state_count": len(orbit),
            "states_sha256": _digest(
                sorted(
                    ([list(permutation) for permutation in state] for state in orbit),
                    key=_canonical_json,
                )
            ),
            "enumeration": "all 8! permutations with exact duplicate removal",
        },
        "upper_bound": {
            "statement": (
                "the S_6 image of every factorization stabilizer element "
                "normalizes the displayed perfect matching"
            ),
            "reason": (
                "projected Hurwitz moves only reorder the commuting factor multiset"
            ),
        },
        "matching_normalizer": {
            "description": "C_2 wreath S_3",
            "order": len(normalizer),
            "elements": [list(permutation) for permutation in sorted(normalizer)],
            "elements_sha256": _digest([list(permutation) for permutation in sorted(normalizer)]),
        },
        "lower_bound": {
            "exact_stabilizer_generators": {
                name: list(_strand_permutation(word)) for name, word in conjugators.items()
            },
            "generated_order": len(generated),
            "equals_matching_normalizer": True,
        },
        "conclusion": {
            "statement": "the permutation image of A_F is exactly C_2 wreath S_3",
            "claim_status": "exact_external",
        },
    }


def _commutator(left: BraidWord, right: BraidWord) -> BraidWord:
    return MODEL.multiply(
        MODEL.multiply(
            MODEL.multiply(left, right), MODEL.inverse(left)
        ),
        MODEL.inverse(right),
    )


def _closed_normalizer_record() -> dict[str, Any]:
    """Record the exact word input to the closed normalizer theorem.

    The finite presentation and covering-space steps are ordinary mathematics
    documented in the accompanying report.  This routine independently checks
    every identification in the source-locked five-chain model on which that
    argument depends.
    """

    factorization = matsumoto_factorization()
    b_0, b_1, b_2, separating = factorization.factors[:4]
    deck = Factorization(factorization.factors[:4]).product(MODEL)
    paired_a = MODEL.word(1, 5)
    paired_b = MODEL.word(2, 4)
    middle = MODEL.word(3)
    hyperelliptic = MODEL.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    identity_2: Matrix2 = ((1, 0), (0, 1))
    upper: Matrix2 = ((1, 1), (0, 1))
    lower: Matrix2 = ((1, 0), (-1, 1))
    negative_identity_2: Matrix2 = ((-1, 0), (0, -1))

    if not CLOSED_MODEL.is_identity(deck.power(2)):
        raise AssertionError("Matsumoto deck word stopped being an involution")
    chain_reversal = tuple(
        next(
            target
            for target in range(1, 6)
            if CLOSED_MODEL.equal(
                _conjugate(deck, MODEL.word(source)), MODEL.word(target)
            )
        )
        for source in range(1, 6)
    )
    if chain_reversal != (5, 4, 3, 2, 1):
        raise AssertionError("Matsumoto involution stopped reversing the five-chain")
    if not all(
        CLOSED_MODEL.is_identity(_commutator(deck, word))
        for word in (b_0, b_1, b_2, separating)
    ):
        raise AssertionError("a Matsumoto factor left the deck centralizer")
    if not all(
        CLOSED_MODEL.is_identity(_commutator(deck, word))
        for word in (paired_a, paired_b, middle, hyperelliptic)
    ):
        raise AssertionError("a declared closed-centralizer generator stopped commuting with J")
    if not all(
        CLOSED_MODEL.is_identity(_commutator(hyperelliptic, MODEL.word(index)))
        for index in range(1, 6)
    ):
        raise AssertionError("the declared hyperelliptic word stopped being central")

    # Ghaswala's presentation is downstairs in the liftable mapping class
    # group of the twice-marked quotient torus.  These checks calibrate its
    # generators against our right-twist five-chain lifts: every defining
    # relation holds literally upstairs except (B A C)^3, which is exactly
    # the deck involution and hence becomes trivial downstairs.
    presentation_lift_checks = {
        "[A,D]=1": CLOSED_MODEL.is_identity(_commutator(paired_a, hyperelliptic)),
        "[A,C]=1": CLOSED_MODEL.is_identity(_commutator(paired_a, middle)),
        "[C,D]=1": CLOSED_MODEL.is_identity(_commutator(middle, hyperelliptic)),
        "[B,D]=1": CLOSED_MODEL.is_identity(_commutator(paired_b, hyperelliptic)),
        "D^2=1": CLOSED_MODEL.is_identity(hyperelliptic.power(2)),
        "A B A=B A B": CLOSED_MODEL.equal(
            Factorization((paired_a, paired_b, paired_a)).product(MODEL),
            Factorization((paired_b, paired_a, paired_b)).product(MODEL),
        ),
        "B C B C=C B C B": CLOSED_MODEL.equal(
            Factorization((paired_b, middle, paired_b, middle)).product(MODEL),
            Factorization((middle, paired_b, middle, paired_b)).product(MODEL),
        ),
        "(B A C)^3=J_upstairs": CLOSED_MODEL.equal(
            Factorization((paired_b, paired_a, middle) * 3).product(MODEL), deck
        ),
    }
    if not all(presentation_lift_checks.values()):
        raise AssertionError("a lifted Ghaswala presentation relation changed")

    block_pairs = {
        name: _block_pair(CLOSED_MODEL.homology_matrix(word))
        for name, word in {
            "J": deck,
            "A=t_1_t_5": paired_a,
            "B=t_2_t_4": paired_b,
            "C=t_3": middle,
            "D=hyperelliptic": hyperelliptic,
        }.items()
    }
    expected_pairs = {
        "J": (negative_identity_2, identity_2),
        "A=t_1_t_5": (upper, upper),
        "B=t_2_t_4": (lower, lower),
        "C=t_3": (identity_2, ((1, 2), (0, 1))),
        "D=hyperelliptic": (negative_identity_2, negative_identity_2),
    }
    if block_pairs != expected_pairs:
        raise AssertionError("closed-normalizer block matrices changed")
    if any(
        _block_pair(CLOSED_MODEL.homology_matrix(factor))[1] != identity_2
        for factor in (b_0, b_1, b_2, separating)
    ):
        raise AssertionError("a Matsumoto generator acts nontrivially on quotient-torus homology")

    first_kernel_word = MODEL.multiply(middle, paired_a.power(-2))
    first_kernel_in_h = MODEL.multiply(separating.power(-1), b_2.power(-1))
    second_kernel_word = MODEL.multiply(
        hyperelliptic, MODEL.multiply(paired_a, paired_b).power(-3)
    )
    if not CLOSED_MODEL.equal(first_kernel_word, first_kernel_in_h):
        raise AssertionError("C A^-2 stopped equalling c^-1 B_2^-1")
    if not CLOSED_MODEL.equal(second_kernel_word, separating.power(-1)):
        raise AssertionError("D (A B)^-3 stopped equalling c^-1")
    if not CLOSED_MODEL.equal(
        MODEL.multiply(paired_a, paired_b).power(6), separating.power(2)
    ):
        raise AssertionError("(A B)^6 stopped equalling c^2")

    # The two Tietze checks used after imposing C=A^2 and D=(AB)^3 in
    # Ghaswala's presentation of LMod_p2.  Faithful B_3 equality proves that
    # the remaining length-four and (BAC)^3 relations introduce nothing
    # beyond the standard SL(2,Z) quotient of B_3.
    braid_three = ArtinBraidModel(3)
    a = braid_three.word(1)
    b = braid_three.word(2)
    length_four_left = Factorization((b, a, a, b, a, a)).product(braid_three)
    length_four_right = Factorization((a, a, b, a, a, b)).product(braid_three)
    ba_cubed = Factorization((b, a, a, a) * 3).product(braid_three)
    central_square = Factorization((a, b) * 6).product(braid_three)
    if not braid_three.equal(length_four_left, length_four_right):
        raise AssertionError("the specialized length-four relation failed in B_3")
    if not braid_three.equal(ba_cubed, central_square):
        raise AssertionError("the specialized (B A C)^3 relation failed in B_3")

    certificates = _stabilizer_certificates_cached()
    if not {"t_3", "t_1_t_5", "t_2_t_4"}.issubset(certificates):
        raise AssertionError("a closed-centralizer stabilizer certificate disappeared")

    return {
        "literature_sources": {
            "closed_centralizer": {
                "citation": (
                    "Pankaj Kapari, Liftable mapping class groups of certain "
                    "branched covers of torus, arXiv:2509.11788v2, "
                    "Proposition 4.2 and Corollary 4.2.1"
                ),
                "url": "https://arxiv.org/abs/2509.11788v2",
                "pdf_sha256": (
                    "430b2476a0c17d0b574dc4be0e0cb623476a83a2e04a7c1353b0dc2da25f9bbd"
                ),
                "convention_translation": (
                    "Kapari uses left Dehn twists; the project uses the inverse "
                    "right-twist generators, which generate the same subgroup"
                ),
            },
            "liftable_group_presentation": {
                "citation": (
                    "Tyrone Ghaswala, The Liftable Mapping Class Group (2017), "
                    "Section 5.1.3 and Corollary 5.1.6"
                ),
                "url": (
                    "https://uwspace.uwaterloo.ca/items/"
                    "074c2187-8a60-4680-b5ea-079d861b1396"
                ),
                "pdf_sha256": (
                    "54e36be5f68dc4220d53ef21cb599343152fa55cfd8843ee7fd09ad78de7ea0b"
                ),
            },
            "torus_braid_center": {
                "citation": (
                    "Paolo Bellingeri and Eddy Godelle, Questions on surface "
                    "braid groups, arXiv:math/0503658v1, Proposition 4.4"
                ),
                "url": "https://arxiv.org/abs/math/0503658v1",
                "pdf_sha256": (
                    "28e2750c198ec9ecda90ffbb3f1d61005a3db5cdf59f9d745443daba131d681e"
                ),
            },
        },
        "notation": {
            "monodromy_subgroup": "H=<B_0,B_1,B_2,c> in Gamma_2",
            "elliptic_involution": "J=B_0 B_1 B_2 c",
            "quotient_action": (
                "lambda:C_Gamma2(J)->Mod(T^2)=SL(2,Z), induced on the "
                "+1 eigenspace L_perp of J"
            ),
        },
        "elliptic_cover_identification": {
            "J_word": MODEL.encode(deck),
            "J_squared_is_identity": True,
            "J_chain_images": list(chain_reversal),
            "J_homology_blocks": [
                [list(row) for row in block_pairs["J"][0]],
                [list(row) for row in block_pairs["J"][1]],
            ],
            "interpretation": (
                "J is the genus-two elliptic involution; its quotient is a "
                "torus with two branch points"
            ),
        },
        "closed_centralizer_generators": {
            "source": (
                "Kapari, arXiv:2509.11788v2, Proposition 4.2 and "
                "Corollary 4.2.1, specialized to p_2:S_2->S_(1,2)"
            ),
            "right_twist_words": {
                "J": MODEL.encode(deck),
                "A=t_1_t_5": MODEL.encode(paired_a),
                "B=t_2_t_4": MODEL.encode(paired_b),
                "C=t_3": MODEL.encode(middle),
                "D=hyperelliptic": MODEL.encode(hyperelliptic),
            },
            "all_commute_with_J": True,
            "homology_block_pairs_L_then_L_perp": {
                name: [
                    [list(row) for row in pair[0]],
                    [list(row) for row in pair[1]],
                ]
                for name, pair in block_pairs.items()
            },
            "normalizes_H": {
                "J": "J lies in H and centralizes every Matsumoto factor",
                "A=t_1_t_5": "two-move exact Hurwitz stabilizer certificate",
                "B=t_2_t_4": "two-move exact Hurwitz stabilizer certificate",
                "C=t_3": "four-move exact Hurwitz stabilizer certificate",
                "D=hyperelliptic": "central in Gamma_2",
            },
        },
        "kernel_presentation": {
            "downstairs_presentation_source": (
                "Ghaswala, The Liftable Mapping Class Group (2017), "
                "Section 5.1.3, presentation of LMod_2(Sigma_1,B)"
            ),
            "right_twist_lift_checks": presentation_lift_checks,
            "lambda_on_generators": {
                "A": "T",
                "B": "U",
                "C": "T^2",
                "D": "-I=(T U)^3",
                "J": "I",
            },
            "normal_generators_upstairs": [
                "J",
                "C A^-2",
                "D (A B)^-3",
            ],
            "specialized_presentation_checks_in_faithful_B3": {
                "B A^2 B A^2_equals_A^2 B A^2 B": True,
                "(B A^3)^3_equals_(A B)^6": True,
            },
        },
        "exact_kernel_identities": [
            {
                "left": "t_3 (t_1 t_5)^-2",
                "right": "c^-1 B_2^-1",
                "left_word": MODEL.encode(first_kernel_word),
                "right_word": MODEL.encode(first_kernel_in_h),
                "equal_in_faithful_closed_model": True,
            },
            {
                "left": "hyperelliptic ((t_1 t_5)(t_2 t_4))^-3",
                "right": "c^-1",
                "left_word": MODEL.encode(second_kernel_word),
                "right_word": MODEL.encode(separating.power(-1)),
                "equal_in_faithful_closed_model": True,
            },
            {
                "left": "((t_1 t_5)(t_2 t_4))^6",
                "right": "c^2",
                "left_word": MODEL.encode(
                    MODEL.multiply(paired_a, paired_b).power(6)
                ),
                "right_word": MODEL.encode(separating.power(2)),
                "equal_in_faithful_closed_model": True,
            },
        ],
        "proved_group_theorems": {
            "monodromy_kernel": "H=ker(lambda) inside C_Gamma2(J)",
            "center": "Z(H)=<J>",
            "normalizer": "N_Gamma2(H)=C_Gamma2(J)",
            "closed_factorization_stabilizer": (
                "A_F^closed=N_Gamma2(H)=C_Gamma2(J)"
            ),
            "torelli_intersection": (
                "N_Gamma2(H) intersect I_2 = H intersect I_2"
            ),
        },
        "center_input": {
            "full_surface_braid_kernel": (
                "P=ker(Mod(T^2,{two points})->Mod(T^2)) is "
                "B_2(T^2)/Z(B_2(T^2))"
            ),
            "actual_liftable_kernel": (
                "K=H/<J> is ker(LMod_p2(T^2,{two points})->Mod(T^2))"
            ),
            "literature_identification": (
                "Bellingeri--Godelle, Questions on surface braid groups, "
                "Proposition 4.4: P is C_2*C_2*C_2"
            ),
            "liftable_index": "[P:K]=4",
            "center_argument": (
                "K is finite index in the non-virtually-cyclic free product P; "
                "the centralizer in P of every nonidentity element is virtually "
                "cyclic, so Z(K)=1"
            ),
            "quotient_center_is_trivial": True,
        },
        "search_verdict": {
            "finite_non_Birman_candidate_list": [],
            "statement": (
                "the closed normalizer supplies no useful non-Birman Torelli "
                "candidate: every such element already lies in the Matsumoto "
                "monodromy subgroup and hence has a factor-word lift in the "
                "pointed Hurwitz stabilizer"
            ),
            "method": (
                "finite covering-group presentations and exact word identities; "
                "no bounded word-ball nonmembership claim"
            ),
            "action": "stop the Matsumoto normalizer branch",
        },
        "evidence_boundary": {
            "machine_checked": (
                "source words, involution and chain action, homology blocks, "
                "three kernel identities, specialized B_3 presentation checks, "
                "and the Hurwitz stabilizer certificates"
            ),
            "ordinary_mathematics": (
                "Birman-Hilden, the exceptional Birman exact sequence for the "
                "torus, Kapari/Ghaswala's liftable-group generators and "
                "presentation, and Bellingeri-Godelle's surface-braid center"
            ),
            "not_formalized": (
                "the covering-space identification and the group-theoretic "
                "normalizer proof are not formalized in Lean"
            ),
        },
    }


def _global_conjugation_obstruction_record() -> dict[str, Any]:
    """Check the concrete inputs to the intrinsic-centralizer obstruction.

    The proof that the displayed finite groups are the *full* subgroup
    centralizers is ordinary mapping-class-group mathematics, recorded in
    ``reports/MATSUMOTO_GLOBAL_CONJUGATION_OBSTRUCTION.md``.  This routine
    checks only the source words and the exact intersection of the two
    resulting Klein four groups in the faithful closed genus-two model.
    """

    factorization = matsumoto_factorization()
    half_monodromy = Factorization(factorization.factors[:4]).product(MODEL)
    hyperelliptic = MODEL.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    separating_twist = MODEL.word(4, 3).power(6)
    identity = MODEL.identity()

    if not CLOSED_MODEL.is_identity(half_monodromy.power(2)):
        raise AssertionError("Matsumoto half monodromy stopped being an involution")
    if not CLOSED_MODEL.is_identity(hyperelliptic.power(2)):
        raise AssertionError("hyperelliptic word stopped being an involution")
    if not all(
        CLOSED_MODEL.is_identity(_commutator(hyperelliptic, MODEL.word(index)))
        for index in range(1, 6)
    ):
        raise AssertionError("hyperelliptic involution stopped being central")
    if CLOSED_MODEL.homology_matrix(separating_twist) != IDENTITY_4:
        raise AssertionError("the separating conjugator stopped being Torelli")
    if CLOSED_MODEL.is_identity(_commutator(separating_twist, half_monodromy)):
        raise AssertionError("the separating conjugator started centralizing J")

    half_times_hyperelliptic = MODEL.multiply(half_monodromy, hyperelliptic)
    source_centralizer = (
        identity,
        half_monodromy,
        hyperelliptic,
        half_times_hyperelliptic,
    )
    moved_half_monodromy = _conjugate(separating_twist, half_monodromy)
    moved_centralizer = tuple(
        _conjugate(separating_twist, element) for element in source_centralizer
    )

    def exact_membership(element: BraidWord, candidates: tuple[BraidWord, ...]) -> bool:
        return any(CLOSED_MODEL.equal(element, candidate) for candidate in candidates)

    if any(
        CLOSED_MODEL.equal(source_centralizer[left], source_centralizer[right])
        for left in range(len(source_centralizer))
        for right in range(left)
    ):
        raise AssertionError("the declared source Klein four group collapsed")
    if any(
        CLOSED_MODEL.equal(moved_centralizer[left], moved_centralizer[right])
        for left in range(len(moved_centralizer))
        for right in range(left)
    ):
        raise AssertionError("the conjugated Klein four group collapsed")

    intersection = tuple(
        element
        for element in source_centralizer
        if exact_membership(element, moved_centralizer)
    )
    if len(intersection) != 2 or not all(
        exact_membership(expected, intersection)
        for expected in (identity, hyperelliptic)
    ):
        raise AssertionError("the two exact Klein groups have the wrong intersection")
    if exact_membership(moved_half_monodromy, source_centralizer):
        raise AssertionError("d J d^-1 unexpectedly lies in <J,D>")
    if (
        CLOSED_MODEL.homology_matrix(moved_half_monodromy)
        != CLOSED_MODEL.homology_matrix(half_monodromy)
    ):
        raise AssertionError("Torelli conjugation changed the homology action of J")
    if CLOSED_MODEL.equal(
        moved_half_monodromy, half_times_hyperelliptic
    ):
        raise AssertionError("homology failed to separate d J d^-1 from J D")

    source_homology = tuple(
        CLOSED_MODEL.homology_matrix(element) for element in source_centralizer
    )
    if any(
        source_homology[1] == source_homology[index]
        for index in (0, 2, 3)
    ):
        raise AssertionError("homology stopped distinguishing J inside <J,D>")

    names = ("1", "J", "D", "J D")
    moved_names = ("1", "d J d^-1", "D", "(d J d^-1) D")
    return {
        "literature_sources": {
            "irreducible_subgroups": {
                "citation": (
                    "Nikolai V. Ivanov, Subgroups of Teichmuller Modular "
                    "Groups, AMS Translations of Mathematical Monographs 115 "
                    "(1992), Chapters 5--7"
                ),
                "url": "https://bookstore.ams.org/mmono-115/",
                "edition": (
                    "AMS Translations of Mathematical Monographs 115, 1992, "
                    "ISBN 978-1-4704-4526-3"
                ),
                "input": (
                    "an infinite irreducible mapping-class subgroup contains "
                    "a pseudo-Anosov element"
                ),
            },
            "pseudo_anosov_centralizers": {
                "citation": (
                    "John D. McCarthy, Normalizers and centralizers of "
                    "pseudo-Anosov mapping classes, preprint revised 1994, "
                    "Theorem 1"
                ),
                "url": (
                    "https://users.math.msu.edu/users/mccarthy/publications/"
                    "normcent.abstract.html"
                ),
                "source_version": (
                    "preprint dated June 8, 1994; author page last revised "
                    "September 2, 1999"
                ),
                "input": (
                    "the centralizer and normalizer of a pseudo-Anosov cyclic "
                    "subgroup are virtually cyclic"
                ),
            },
        },
        "notation": {
            "factor_subgroup": "H=<B_0,B_1,B_2,c> in Gamma_2",
            "half_monodromy": "J=B_0 B_1 B_2 c",
            "hyperelliptic_involution": "D",
            "separating_conjugator": "d=(t_4 t_3)^6",
            "combined_subgroup": "H_d=<H,d H d^-1>",
        },
        "generated_subgroup_invariant": {
            "hurwitz_statement": (
                "elementary Hurwitz moves preserve the subgroup generated by "
                "all factors"
            ),
            "global_conjugation_statement": (
                "simultaneous conjugation by phi replaces that subgroup by "
                "phi H phi^-1"
            ),
            "consequence": (
                "generalized Hurwitz equivalence forces the generated "
                "subgroups, and hence their centralizers, to be conjugate"
            ),
        },
        "ordinary_group_theorem": {
            "source_centralizer": "C_Gamma2(H)=<J,D> is Klein four",
            "combined_centralizer": "C_Gamma2(H_d)=<D> has order two",
            "torelli_classification": (
                "for every phi in I_2, F F^phi is generalized-Hurwitz "
                "equivalent to F F if and only if phi lies in H intersect I_2"
            ),
            "off_monodromy_centralizer": (
                "for phi in I_2 minus H, "
                "C_Gamma2(<H,phi H phi^-1>)=<D>"
            ),
            "quotient_torus_inputs": [
                "H/<J> is the index-four liftable kernel K inside the full torus Birman kernel P",
                "P is C_2*C_2*C_2 and every nonidentity element has virtually cyclic centralizer",
                "Mod(T^2,{two points}) is PMod(T^2,{two points}) times <D>",
                "PMod(T^2,{two points}) is B_4/Z(B_4)",
                "Ivanov: an infinite irreducible mapping-class subgroup contains a pseudo-Anosov element",
                "the centralizer and virtual normalizer of a pseudo-Anosov cyclic subgroup are virtually cyclic",
            ],
            "proof_location": "reports/MATSUMOTO_GLOBAL_CONJUGATION_OBSTRUCTION.md",
            "claim_status": "exact_external",
        },
        "exact_closed_checks": {
            "J_squared_is_identity": True,
            "D_squared_is_identity": True,
            "D_commutes_with_standard_chain": True,
            "d_homology_is_identity": True,
            "d_commutes_with_J": False,
            "d_J_d_inverse_has_same_homology_as_J": True,
            "d_J_d_inverse_in_source_centralizer": False,
            "source_centralizer_homology_matrices": {
                name: [[entry for entry in row] for row in matrix]
                for name, matrix in zip(names, source_homology, strict=True)
            },
            "homology_distinguishes_J_from_1_D_JD": True,
            "source_centralizer_elements": [
                {"name": name, "word": MODEL.encode(element)}
                for name, element in zip(names, source_centralizer, strict=True)
            ],
            "moved_centralizer_elements": [
                {"name": name, "word": MODEL.encode(element)}
                for name, element in zip(moved_names, moved_centralizer, strict=True)
            ],
            "intersection": [
                {"name": name, "word": MODEL.encode(element)}
                for name, element in zip(
                    ("1", "D"), intersection, strict=True
                )
            ],
            "intersection_order": len(intersection),
            "claim_status": "exact_external",
        },
        "proved_conclusion": {
            "torelli_iff": (
                "for phi in I_2, F F^phi is equivalent to F F under "
                "Hurwitz moves and arbitrary simultaneous global conjugation "
                "if and only if phi is in H intersect I_2"
            ),
            "closed_generalized_hurwitz": (
                "F F^d is not equivalent to F F by Hurwitz moves and arbitrary "
                "simultaneous global conjugation in Gamma_2"
            ),
            "pointed_consequence": (
                "no such generalized equivalence exists in Gamma_(2,1), since "
                "it would survive after forgetting the marked point"
            ),
            "geometric_consequence": (
                "the twisted and untwisted Matsumoto self-sums are not "
                "isomorphic as genus-two Lefschetz fibrations"
            ),
            "not_proved": [
                "the underlying four-manifolds are nondiffeomorphic",
                "either fibration has a second prime neck",
                "all Matsumoto self-sum gluing classes are classified",
            ],
        },
        "evidence_boundary": {
            "machine_checked": (
                "the concrete words, involutions, centrality, homology actions, "
                "noncommutation, and exact Klein-group intersection"
            ),
            "ordinary_mathematics": (
                "the quotient-torus proof that the displayed groups are the "
                "full subgroup centralizers, generated-subgroup invariance, "
                "and the standard factorization-to-fibration implication"
            ),
            "bounded_search_used": False,
        },
    }


def _pointed_capping_record() -> dict[str, Any]:
    """Audit the exact chain map relevant to retaining one section point."""

    factorization = matsumoto_factorization()
    total = factorization.product(MODEL)
    full_twist = MODEL.word(1, 2, 3, 4, 5).power(6)
    palindrome = MODEL.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    centrality_relator = _commutator(palindrome, MODEL.word(1))
    three_chain_relator = MODEL.multiply(
        MODEL.word(1, 2, 3).power(4), MODEL.word(5).power(-2)
    )
    if not MODEL.equal(total, full_twist):
        raise AssertionError("Matsumoto total stopped being the B_6 full twist")
    if not POINTED_MODEL.is_identity(full_twist):
        raise AssertionError("B_6 full twist survived the pointed capping map")
    if POINTED_MODEL.is_identity(palindrome):
        raise AssertionError("palindromic lift unexpectedly died after one-point capping")
    if not POINTED_MODEL.is_identity(palindrome.power(2)):
        raise AssertionError("square of palindromic lift survived one-point capping")
    if POINTED_MODEL.is_identity(centrality_relator):
        raise AssertionError("marked-point commutator unexpectedly died")
    if POINTED_MODEL.is_identity(three_chain_relator):
        raise AssertionError("marked-point three-chain discrepancy unexpectedly died")
    if not CLOSED_MODEL.is_identity(centrality_relator):
        raise AssertionError("marked-point commutator survived forgetting the point")
    if not CLOSED_MODEL.is_identity(three_chain_relator):
        raise AssertionError("three-chain relator survived in closed genus two")
    comparison_words = (
        MODEL.identity(),
        full_twist,
        palindrome,
        palindrome.power(2),
        centrality_relator,
        three_chain_relator,
        *factorization.factors,
    )
    if any(
        POINTED_MODEL.is_identity(word)
        != POINTED_OUTER_MODEL.is_identity(word)
        for word in comparison_words
    ):
        raise AssertionError("independent pointed models disagree")

    point_push_homology = POINTED_OUTER_MODEL.closed_point_push_homology(
        centrality_relator
    )
    if point_push_homology != (-1, 1, 0, 0):
        raise AssertionError("centrality point-push homology changed")
    push_conjugators = (
        MODEL.identity(),
        MODEL.word(-2),
        MODEL.word(-3, -2),
        MODEL.word(-4, -3, -2),
    )
    push_vectors = tuple(
        _matrix_vector(
            POINTED_OUTER_MODEL.homology_matrix(conjugator),
            point_push_homology,
        )
        for conjugator in push_conjugators
    )
    if abs(_determinant(tuple(zip(*push_vectors, strict=True)))) != 1:
        raise AssertionError("explicit point-push conjugates stopped spanning H_1")

    endpoint_checks: dict[str, bool] = {}
    certificates = _stabilizer_certificates_cached()
    factor_indices = {"b0": 0, "b1": 1, "b2": 2, "c": 3}
    for key, certificate in certificates.items():
        replay = replay_certificate(certificate, MODEL)
        if key in factor_indices:
            conjugator = factorization.factors[factor_indices[key]]
        else:
            conjugator = MODEL.word(*SHORT_STABILIZER_PATHS[key][0])
        target = factorization.global_conjugate(conjugator, POINTED_MODEL)
        endpoint_checks[key] = replay.final.equal(target, POINTED_MODEL)
    if not all(endpoint_checks.values()):
        raise AssertionError("raw stabilizer endpoint failed in pointed genus two")

    return {
        "homomorphism": {
            "source": "B_6 = Mod(D^2,{1,...,6}) ~= SMod(Sigma_2^2)",
            "target": "Gamma_(2,1)=Mod(Sigma_2,p)",
            "topological_definition": (
                "lift across the double branched cover, cap both boundary "
                "components, retain one cap centre p, and forget the other"
            ),
            "generator_map": (
                "sigma_i maps to the right Dehn twist about curve i in the "
                "standard five-chain"
            ),
            "exact_checker": dict(POINTED_MODEL.descriptor()),
            "independent_checker": dict(POINTED_OUTER_MODEL.descriptor()),
        },
        "calibration": dict(POINTED_MODEL.calibration_report()),
        "independent_outer_calibration": dict(
            POINTED_OUTER_MODEL.calibration_report()
        ),
        "independent_checker_agrees_on_recorded_words": True,
        "capping_hierarchy": {
            "z": MODEL.encode(full_twist),
            "r": MODEL.encode(palindrome),
            "r_squared": MODEL.encode(palindrome.power(2)),
            "commutator_[r,sigma_1]": MODEL.encode(centrality_relator),
            "closed_three_chain_relator": MODEL.encode(three_chain_relator),
            "pointed_equalities": {
                "z_is_identity": POINTED_MODEL.is_identity(full_twist),
                "r_is_identity": POINTED_MODEL.is_identity(palindrome),
                "r_squared_is_identity": POINTED_MODEL.is_identity(
                    palindrome.power(2)
                ),
                "commutator_is_identity": POINTED_MODEL.is_identity(
                    centrality_relator
                ),
                "three_chain_relator_is_identity": POINTED_MODEL.is_identity(
                    three_chain_relator
                ),
            },
            "after_forgetting_marked_point": {
                "commutator_is_identity": CLOSED_MODEL.is_identity(
                    centrality_relator
                ),
                "three_chain_relator_is_identity": CLOSED_MODEL.is_identity(
                    three_chain_relator
                ),
            },
            "proved_kernel_information_only": (
                "z and r^2 lie in the pointed kernel, while [r,sigma_1] "
                "does not; no complete kernel presentation is asserted here"
            ),
        },
        "explicit_point_push": {
            "word": MODEL.encode(centrality_relator),
            "notation": "k=[r,sigma_1]",
            "pointed_nonidentity": True,
            "closed_identity": CLOSED_MODEL.is_identity(centrality_relator),
            "closed_homology_identity": CLOSED_MODEL.homology_matrix(
                centrality_relator
            )
            == IDENTITY_4,
            "pushing_loop_homology_in_cover_basis": list(point_push_homology),
            "primitive": gcd(*point_push_homology) == 1,
            "four_conjugators": [
                MODEL.encode(conjugator) for conjugator in push_conjugators
            ],
            "conjugate_loop_homology_vectors": [
                list(vector) for vector in push_vectors
            ],
            "vectors_form_integral_basis": True,
            "interpretation": (
                "r sends the first chain curve to a disjoint curve which "
                "becomes isotopic after forgetting p; k is the resulting "
                "point-pushing bounding-pair map"
            ),
        },
        "factorization": {
            "pointed_total_is_identity": POINTED_MODEL.is_identity(total),
            "interpretation": (
                "the one-boundary relation F=t_delta becomes an identity "
                "factorization after capping while retaining the section point"
            ),
        },
        "known_stabilizer_certificates": {
            "all_raw_B6_endpoints_remain_equal_pointedly": all(
                endpoint_checks.values()
            ),
            "endpoint_checks": endpoint_checks,
        },
    }


def _canonical_three_partition(points: Iterable[int]) -> tuple[int, int, int]:
    subset = tuple(sorted(points))
    if len(subset) != 3 or len(set(subset)) != 3 or any(
        point < 0 or point >= 6 for point in subset
    ):
        raise ValueError("a separating partition needs three distinct points")
    complement = tuple(point for point in range(6) if point not in subset)
    return min(subset, complement)


def _partition_image(
    partition: tuple[int, int, int], permutation: Permutation6
) -> tuple[int, int, int]:
    return _canonical_three_partition(permutation[point] for point in partition)


def _separating_curve_record() -> dict[str, Any]:
    """Classify the two matching-normalizer orbits of separating curves."""

    partitions = {
        _canonical_three_partition(subset)
        for subset in itertools.combinations(range(6), 3)
    }
    if len(partitions) != 10:
        raise AssertionError("six points should have ten unordered 3+3 partitions")
    normalizer = {
        permutation
        for permutation in itertools.permutations(range(6))
        if _normalizes_matching(permutation)
    }
    remaining = set(partitions)
    orbits: list[set[tuple[int, int, int]]] = []
    while remaining:
        representative = min(remaining)
        orbit = {
            _partition_image(representative, permutation)
            for permutation in normalizer
        }
        orbits.append(orbit)
        remaining -= orbit
    orbits.sort(key=lambda orbit: (len(orbit), min(orbit)))
    if sorted(len(orbit) for orbit in orbits) != [4, 6]:
        raise AssertionError("matching normalizer separating-curve orbits changed")

    def is_transversal(partition: tuple[int, int, int]) -> bool:
        subset = set(partition)
        return all(len(subset & set(pair)) == 1 for pair in MATCHING)

    transversal = next(orbit for orbit in orbits if is_transversal(min(orbit)))
    nontransversal = next(orbit for orbit in orbits if orbit is not transversal)
    if not all(is_transversal(partition) for partition in transversal):
        raise AssertionError("transversal orbit contains a nontransversal partition")
    if any(is_transversal(partition) for partition in nontransversal):
        raise AssertionError("nontransversal orbit contains a transversal partition")

    source_support = _canonical_three_partition((0, 1, 2))
    candidate_support = _canonical_three_partition((2, 3, 4))
    if source_support not in transversal or candidate_support not in nontransversal:
        raise AssertionError("source/candidate separating supports changed orbit")
    source_twist = MODEL.word(2, 1).power(6)
    candidate_twist = MODEL.word(4, 3).power(6)
    if POINTED_MODEL.is_identity(source_twist) or POINTED_MODEL.is_identity(
        candidate_twist
    ):
        raise AssertionError("separating twist died in the pointed model")
    if CLOSED_MODEL.homology_matrix(candidate_twist) != IDENTITY_4:
        raise AssertionError("candidate separating twist escaped Torelli")

    return {
        "dictionary": (
            "a genus-two separating curve corresponds downstairs to an "
            "unordered 3+3 partition of the six branch points"
        ),
        "matching_normalizer": "C_2 wreath S_3",
        "all_partition_count": len(partitions),
        "orbits": [
            {
                "kind": "transversal" if orbit is transversal else "nontransversal",
                "size": len(orbit),
                "partitions": [list(partition) for partition in sorted(orbit)],
            }
            for orbit in orbits
        ],
        "source_c": {
            "word": MODEL.encode(source_twist),
            "support_partition": list(source_support),
            "orbit": "transversal",
        },
        "targeted_d": {
            "word": MODEL.encode(candidate_twist),
            "support_partition": list(candidate_support),
            "orbit": "nontransversal",
            "pointed_nonidentity": True,
            "closed_homology_is_identity": True,
        },
        "proved_consequence": (
            "no factorization stabilizer element can conjugate c to d, since "
            "its mod-two/S_6 image must normalize the matching"
        ),
        "not_proved": (
            "this orbit separation does not prove d is outside A_F or that "
            "the gluing double coset of d is nontrivial"
        ),
    }


def _matsumoto_torelli_record() -> dict[str, Any]:
    """Certify the first nontrivial Torelli gluing class.

    Pure Hurwitz moves preserve the property that every factor lies in the
    centralizer of one fixed element.  The half monodromy below supplies that
    element after forgetting the section point.
    """

    factorization = matsumoto_factorization()
    half_monodromy = Factorization(factorization.factors[:4]).product(MODEL)
    if not CLOSED_MODEL.is_identity(half_monodromy.power(2)):
        raise AssertionError("Matsumoto half monodromy stopped being a closed involution")

    source_commutators = tuple(
        _commutator(half_monodromy, factor)
        for factor in factorization.factors
    )
    if not all(CLOSED_MODEL.is_identity(word) for word in source_commutators):
        raise AssertionError("a Matsumoto source factor left the half-monodromy centralizer")

    separating_twist = MODEL.word(4, 3).power(6)
    palindrome = MODEL.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    point_push = _commutator(palindrome, MODEL.word(1))
    if CLOSED_MODEL.homology_matrix(separating_twist) != IDENTITY_4:
        raise AssertionError("targeted separating twist is not Torelli")
    if CLOSED_MODEL.homology_matrix(point_push) != IDENTITY_4:
        raise AssertionError("targeted point push is not Torelli")

    d_endpoint = tuple(
        _conjugate(separating_twist, factor)
        for factor in factorization.factors
    )
    d_commutators = tuple(
        _commutator(half_monodromy, factor) for factor in d_endpoint
    )
    d_pattern = tuple(
        CLOSED_MODEL.is_identity(word) for word in d_commutators
    )
    expected_pattern = (True, False, False, False) * 2
    if d_pattern != expected_pattern:
        raise AssertionError("targeted separating-twist centralizer pattern changed")

    sphere = FlipperSphereBraidModel()
    witness_index = 2
    witness = d_commutators[witness_index]
    witness_before = sphere.lamination_coordinates("a")
    witness_after = sphere.image_lamination_coordinates(witness, "a")
    if witness_before == witness_after or sphere.is_identity(witness):
        raise AssertionError("closed noncentrality witness stopped moving its test curve")

    k_endpoint = tuple(
        _conjugate(point_push, factor)
        for factor in factorization.factors
    )
    k_commutators = tuple(
        _commutator(half_monodromy, factor) for factor in k_endpoint
    )
    if not all(CLOSED_MODEL.is_identity(word) for word in k_commutators):
        raise AssertionError("point push should disappear in the closed centralizer screen")

    def point_push_vector(factor: BraidWord) -> tuple[int, int, int, int]:
        relator = _commutator(half_monodromy, factor)
        if not CLOSED_MODEL.is_identity(relator):
            raise AssertionError("point-push cocycle called outside the closed centralizer")
        vector = POINTED_OUTER_MODEL.closed_point_push_homology(relator)
        if vector is None:
            raise AssertionError("point-push cocycle was not recovered exactly")
        return vector

    source_vectors = tuple(point_push_vector(factor) for factor in factorization.factors)
    k_vectors = tuple(point_push_vector(factor) for factor in k_endpoint)
    source_point_pushes = source_commutators[:4]
    if any(POINTED_MODEL.is_identity(word) for word in source_point_pushes):
        raise AssertionError("a certified half-monodromy point push became trivial")
    minus_basis = ((1, 0, 0, 0), (0, -2, 1, -1))
    half_matrix = POINTED_OUTER_MODEL.homology_matrix(half_monodromy)
    if any(
        _matrix_vector(half_matrix, vector)
        != tuple(-coordinate for coordinate in vector)
        for vector in minus_basis
    ):
        raise AssertionError("declared anti-invariant lattice basis changed")
    first_vector, second_vector = source_vectors[:2]
    recovered_basis = (
        tuple(-coordinate for coordinate in first_vector),
        tuple(
            -(second_vector[index] - 3 * first_vector[index])
            for index in range(4)
        ),
    )
    if recovered_basis != minus_basis:
        raise AssertionError("certified point pushes stopped spanning the minus lattice")

    chain_curves = tuple(
        lift_even_orbifold_word((index, index + 1))
        for index in range(1, 6)
    )
    nonseparating_curves = tuple(
        POINTED_OUTER_MODEL.automorphism(MODEL.word(*conjugator)).apply(
            chain_curves[generator - 1]
        )
        for conjugator, generator in VANISHING_CONJUGATORS
    )
    separating_curve = lift_even_orbifold_word((1, 2, 3, 1, 2, 3))
    vanishing_curves = nonseparating_curves + (separating_curve,)
    expected_curves = (
        (1,),
        (1, -2, 1, -4, 3, -2, 1),
        (1, -2, 3, -2, 1, -4),
        (1, -2, 3, -1, 2, -3),
    )
    if tuple(curve.letters for curve in vanishing_curves) != expected_curves:
        raise AssertionError("Matsumoto vanishing words in the cover basis changed")
    if any(
        POINTED_OUTER_MODEL.automorphism(factor).apply(curve) != curve
        for factor, curve in zip(
            factorization.factors[:4], vanishing_curves, strict=True
        )
    ):
        raise AssertionError("a factor twist stopped fixing its vanishing curve")

    quotient_generator_images = ((0, 0), (1, 0), (0, 1), (-2, 1))

    def quotient_image(word) -> tuple[int, int]:
        result = [0, 0]
        for letter in word.letters:
            vector = quotient_generator_images[abs(letter) - 1]
            sign = 1 if letter > 0 else -1
            result[0] += sign * vector[0]
            result[1] += sign * vector[1]
        return result[0], result[1]

    if any(quotient_image(curve) != (0, 0) for curve in vanishing_curves):
        raise AssertionError("a vanishing curve survived the declared Z^2 quotient")

    quotient_actions: dict[str, list[list[int]]] = {}
    for name, candidate in (
        ("d", separating_twist),
        ("k", point_push),
    ):
        automorphism = POINTED_OUTER_MODEL.automorphism(candidate)
        images = [quotient_image(image) for image in automorphism.images]
        if tuple(images) != quotient_generator_images:
            raise AssertionError(f"{name} stopped acting trivially on the Z^2 quotient")
        if any(
            quotient_image(automorphism.apply(curve)) != (0, 0)
            for curve in vanishing_curves
        ):
            raise AssertionError(f"{name} stopped preserving the vanishing normal closure")
        quotient_actions[name] = [list(vector) for vector in images]

    exact_push_loops = tuple(curve.inverse() for curve in vanishing_curves)
    if any(
        not POINTED_OUTER_MODEL.closed_inner_conjugator_matches(push, loop)
        for push, loop in zip(
            source_point_pushes, exact_push_loops, strict=True
        )
    ):
        raise AssertionError(
            "a half-monodromy commutator stopped pushing an inverse "
            "vanishing cycle"
        )
    point_push_loop = FreeWord.from_letters((2, -1))
    if not POINTED_OUTER_MODEL.closed_inner_conjugator_matches(
        point_push, point_push_loop
    ):
        raise AssertionError("the exact pushing loop for k changed")
    exact_push_quotient_images = tuple(
        quotient_image(loop) for loop in exact_push_loops
    )
    if exact_push_quotient_images != ((0, 0),) * 4:
        raise AssertionError("an inverse vanishing loop survived the Z^2 quotient")
    point_push_loop_quotient = quotient_image(point_push_loop)
    if point_push_loop_quotient != (1, 0):
        raise AssertionError("the k pushing loop changed in the Z^2 quotient")

    class_two_modulus = 3
    factor_state_pairs = tuple(
        (
            POINTED_OUTER_MODEL.class_two_outer_state(
                factor, class_two_modulus
            ),
            POINTED_OUTER_MODEL.class_two_outer_state(
                MODEL.inverse(factor), class_two_modulus
            ),
        )
        for factor in factorization.factors[:4]
    )
    monodromy_class_two_image = generated_class_two_outer_subgroup(
        factor_state_pairs, class_two_modulus
    )
    point_push_state = POINTED_OUTER_MODEL.class_two_outer_state(
        point_push, class_two_modulus
    )
    separating_state = POINTED_OUTER_MODEL.class_two_outer_state(
        separating_twist, class_two_modulus
    )
    if len(monodromy_class_two_image) != 216:
        raise AssertionError("the class-two Matsumoto monodromy image changed")
    if point_push_state in monodromy_class_two_image:
        raise AssertionError("the class-two quotient stopped excluding k from M")
    if separating_state not in monodromy_class_two_image:
        raise AssertionError("the separating twist left the class-two M image")
    conjugated_factor_states = tuple(
        POINTED_OUTER_MODEL.class_two_outer_state(factor, class_two_modulus)
        for factor in k_endpoint[:4]
    )
    if any(
        state not in monodromy_class_two_image
        for state in conjugated_factor_states
    ):
        raise AssertionError("k stopped normalizing the projected M image")

    return {
        "half_monodromy": {
            "notation": "J=B_0 B_1 B_2 c",
            "word": MODEL.encode(half_monodromy),
            "closed_square_is_identity": True,
            "closed_homology_matrix": [
                list(row) for row in CLOSED_MODEL.homology_matrix(half_monodromy)
            ],
            "geometric_interpretation": (
                "the nonhyperelliptic genus-two involution commuting with the "
                "four Matsumoto vanishing twists after forgetting the section point"
            ),
        },
        "factorwise_centralizer_invariant": {
            "subgroup": "C_Gamma2(J)",
            "source_pattern": [
                CLOSED_MODEL.is_identity(word) for word in source_commutators
            ],
            "doubled_source_pattern": [True] * 16,
            "doubled_d_target_pattern": [True] * 8 + list(d_pattern),
            "closure_proof": (
                "if a and b commute with J, then a*b*a^-1 and a commute "
                "with J; the inverse Hurwitz pair b,b^-1*a*b does too"
            ),
            "pure_hurwitz_invariant": True,
        },
        "certified_torelli_stabilizer_elements": {
            "construction": (
                "J and every factor lie in A_F, so [J,g] lies in "
                "A_F intersect I_(2,1) for g=B_0,B_1,B_2,c"
            ),
            "elements": [
                {
                    "notation": f"[J,{label}]",
                    "word": MODEL.encode(word),
                    "pointed_nonidentity": True,
                    "closed_identity": True,
                    "pushing_loop_homology": list(vector),
                }
                for label, word, vector in zip(
                    FACTOR_LABELS[:4],
                    source_point_pushes,
                    source_vectors[:4],
                    strict=True,
                )
            ],
            "minus_eigenspace": {
                "definition": "V_- = ker(J_*+I) in H_1(Sigma_2;Z)",
                "basis": [list(vector) for vector in minus_basis],
                "integer_kernel_equations_in_cover_basis": [
                    "x_4=-x_3",
                    "x_2=-2*x_3",
                    "x_1 is free",
                ],
                "spanned_by": ["-[J,B_0]", "-([J,B_1]-3[J,B_0])"],
            },
            "proved_conclusion": (
                "the pushing-loop homology image of "
                "(A_F intersect Push(pi_1(Sigma_2))) contains all of V_-"
            ),
        },
        "exact_pushing_loops": {
            "surface_group_presentation": {
                "generators": ["x_1", "x_2", "x_3", "x_4"],
                "relator": list(BOUNDARY_WORD.letters),
                "word_problem": (
                    "exact symmetrized Dehn reduction for the genus-two "
                    "polygon relator"
                ),
            },
            "half_monodromy_commutators": [
                {
                    "notation": f"[J,{label}]",
                    "pushing_loop": list(loop.letters),
                    "equals_inverse_vanishing_cycle": True,
                    "all_four_inner_automorphism_images_verified": True,
                    "image_in_vanishing_quotient_Z2": list(image),
                }
                for label, loop, image in zip(
                    FACTOR_LABELS[:4],
                    exact_push_loops,
                    exact_push_quotient_images,
                    strict=True,
                )
            ],
            "point_push_k": {
                "pushing_loop": list(point_push_loop.letters),
                "notation": "x_2 x_1^-1",
                "all_four_inner_automorphism_images_verified": True,
                "image_in_vanishing_quotient_Z2": list(
                    point_push_loop_quotient
                ),
                "proved_not_in_normal_closure_of_vanishing_cycles": True,
            },
            "scope": (
                "this separates k from the normal subgroup generated by the "
                "four certified vanishing-cycle pushes, not from A_F"
            ),
        },
        "class_two_monodromy_screen": {
            "construction": (
                "degree-two Magnus automorphisms of F_4 modulo 3, quotiented "
                "by all 3^4 inner states"
            ),
            "state_coordinate_count": 80,
            "inner_state_count": class_two_modulus**4,
            "monodromy_subgroup": "M=<B_0,B_1,B_2,c>",
            "projected_M_order": len(monodromy_class_two_image),
            "projected_M_sha256": _digest(
                [list(state) for state in sorted(monodromy_class_two_image)]
            ),
            "k_in_projected_M": point_push_state in monodromy_class_two_image,
            "d_in_projected_M": separating_state in monodromy_class_two_image,
            "k_conjugates_each_factor_into_projected_M": all(
                state in monodromy_class_two_image
                for state in conjugated_factor_states
            ),
            "proved_conclusion": "k is not in the pointed monodromy subgroup M",
            "limitation": (
                "the quotient does not exclude k from the larger Hurwitz "
                "stabilizer A_F and does not obstruct normalization of M"
            ),
        },
        "separating_twist_d": {
            "word": MODEL.encode(separating_twist),
            "notation": "d=(t_4 t_3)^6",
            "closed_homology_is_identity": True,
            "conjugated_factor_centralizer_pattern": list(d_pattern),
            "noncommuting_zero_based_factor_indices": [
                index for index, commutes in enumerate(d_pattern) if not commutes
            ],
            "sphere_witness": {
                "zero_based_factor_index": witness_index,
                "commutator_word": MODEL.encode(witness),
                "test_lamination": "SB_6:a",
                "before_coordinates": list(witness_before),
                "after_coordinates": list(witness_after),
                "commutator_is_nonidentity": True,
            },
            "proved_conclusions": [
                "F^d is not pure-Hurwitz equivalent to F in Gamma_(2,1)",
                "d is not in A_F",
                "the Torelli gluing double coset of d is nontrivial",
                "F F^d is not pure-Hurwitz equivalent to F F in Gamma_(2,1)",
            ],
            "proof_scope": (
                "pointed equivalence would descend to closed equivalence, "
                "where the exact factorwise centralizer invariant separates "
                "both pairs"
            ),
        },
        "point_push_k": {
            "word": MODEL.encode(point_push),
            "notation": "k=[r,t_1]",
            "closed_homology_is_identity": True,
            "closed_identity": CLOSED_MODEL.is_identity(point_push),
            "conjugated_factor_centralizer_pattern": [
                CLOSED_MODEL.is_identity(word) for word in k_commutators
            ],
            "source_point_push_cocycle_vectors": [
                list(vector) for vector in source_vectors
            ],
            "conjugated_point_push_cocycle_vectors": [
                list(vector) for vector in k_vectors
            ],
            "status": (
                "the closed centralizer invariant is silent; an exact finite "
                "outer quotient proves k is not in the monodromy subgroup M, "
                "while membership in A_F remains unresolved"
            ),
        },
        "fundamental_group_screen": {
            "cover_basis": ["x_1", "x_2", "x_3", "x_4"],
            "vanishing_curve_words": {
                label: list(curve.letters)
                for label, curve in zip(
                    FACTOR_LABELS[:4], vanishing_curves, strict=True
                )
            },
            "quotient_map_to_Z2": {
                f"x_{index + 1}": list(vector)
                for index, vector in enumerate(quotient_generator_images)
            },
            "tietze_reduction": [
                "B_0 sets x_1=1",
                "c then gives [x_2,x_3]=1",
                "B_1 and B_2 reduce to x_4=x_3*x_2^-2",
                "the quotient is freely generated abelianly by x_2,x_3",
            ],
            "candidate_actions_on_Z2": quotient_actions,
            "proved_algebraic_conclusion": (
                "d and k preserve the vanishing-cycle normal closure and "
                "act trivially on its quotient Z^2"
            ),
            "geometric_scope": (
                "under the standard sectioned Lefschetz-fibration pi_1 "
                "presentation, ordinary fundamental group does not distinguish "
                "F F^d or F F^k from F F"
            ),
        },
        "claim_status": {
            "d_not_in_A_F": "exact_external",
            "d_relative_double_coset_nontrivial": "exact_external",
            "FFd_not_pure_hurwitz_FF": "exact_external",
            "k_not_in_monodromy_subgroup_M": "exact_external",
            "k_membership": "conjecture",
            "ambient_neck_statement": "conjecture",
        },
    }


@lru_cache(maxsize=1)
def _audit_cached() -> dict[str, Any]:
    factorization = matsumoto_factorization()
    total = factorization.product(MODEL)
    if not MODEL.equal(total, MODEL.central_full_twist()):
        raise AssertionError("source-locked Matsumoto total is not the B_6 full twist")
    certificates = _stabilizer_certificates_cached()
    certificate_inventory = {}
    for key, certificate in certificates.items():
        replay = replay_certificate(certificate, MODEL)
        certificate_inventory[key] = {
            "step_count": replay.steps_checked,
            "operation_counts": {
                kind: sum(step["kind"] == kind for step in certificate["steps"])
                for kind in ("forward_hurwitz", "inverse_hurwitz")
            },
            "sha256": hashlib.sha256(certificate_json(certificate).encode("ascii")).hexdigest(),
            "all_steps_verified": all(step["verified"] for step in certificate["steps"]),
        }

    return {
        "schema": SCHEMA,
        "claim_status": {
            "source_word_and_raw_braid_checks": "exact_external",
            "stabilizer_certificates": "exact_external",
            "permutation_image": "exact_external",
            "integral_homology_image": "exact_external",
            "standard_candidate_self_sum_H1": "exact_external",
            "pointed_capping_model": "exact_external",
            "separating_partition_orbits": "exact_external",
            "torelli_centralizer_obstruction": "exact_external",
            "closed_monodromy_normalizer": "exact_external",
            "global_conjugation_word_checks": "exact_external",
            "global_conjugation_obstruction": "exact_external",
            "geometric_double_coset_interpretation": "assumption",
            "ambient_neck_equivalence_or_inequivalence": "conjecture",
        },
        "source": MATSUMOTO_SOURCE,
        "conventions": {
            "factor_product": "left-to-right",
            "mapping_class_action": "rightmost first",
            "conjugation": "phi g phi^-1",
            "forward_hurwitz": "(a,b)->(a b a^-1,a)",
            "inverse_hurwitz": "(a,b)->(b,b^-1 a b)",
        },
        "factorization": {
            "labels": list(FACTOR_LABELS),
            "factors": [MODEL.encode(factor) for factor in factorization.factors],
            "raw_B6_total": MODEL.encode(total),
            "raw_B6_total_is_full_twist": True,
            "closed_genus2_total_is_identity": CLOSED_MODEL.is_identity(total),
            "one_boundary_source_relation": (
                "Baykur--Korkmaz arXiv:1510.00089v2, Section 3.3: "
                "(t_B0 t_B1 t_B2 t_c)^2=t_delta in Gamma_2^1"
            ),
        },
        "stabilizer_certificates": certificate_inventory,
        "pointed_capping": _pointed_capping_record(),
        "permutation_image": _permutation_record(),
        "separating_curve_orbits": _separating_curve_record(),
        "torelli_stabilizer": _matsumoto_torelli_record(),
        "homology_image": _homology_record(),
        "closed_normalizer": _closed_normalizer_record(),
        "global_conjugation_obstruction": _global_conjugation_obstruction_record(),
        "research_reduction": {
            "proved_statement": (
                "if a twisted Matsumoto self-sum has the same H1 free rank as "
                "the untwisted sum, its gluing class has a representative in "
                "the genus-two Torelli group after left multiplication by a "
                "factorization stabilizer element"
            ),
            "reason": [
                "free rank two forces rho(phi)L=L because L and rho(phi)L are primitive rank-two lattices",
                "rho(A_F)=Stab_Sp4Z(L)",
                "choose alpha in A_F with rho(alpha)=rho(phi), so alpha^-1 phi is Torelli",
            ],
            "not_proved": [
                "that the full pointed factorization stabilizer A_F has been computed",
                "that any two Torelli gluing classes yield isomorphic total fibrations",
                "that two native necks are inequivalent under arbitrary ambient diffeomorphisms",
            ],
        },
    }


def matsumoto_gluing_audit_data() -> dict[str, Any]:
    return json.loads(certificate_json(_audit_cached()))


def verify_matsumoto_gluing_audit(data: Mapping[str, Any]) -> None:
    try:
        supplied = json.loads(certificate_json(data))
    except (TypeError, ValueError) as exc:
        raise CertificateError("malformed Matsumoto gluing audit") from exc
    expected = matsumoto_gluing_audit_data()
    if supplied != expected:
        raise CertificateError("Matsumoto gluing audit failed exact regeneration")
