"""Deterministic audit for the Matsumoto power-twist total spaces.

The mapping-class and free-group computations in this module support an
ordinary four-manifold argument.  They do *not* formalize round-handle
calculus.  The accompanying report states the geometric hypotheses and proves
the one-stable diffeomorphism theorem in conventional mathematical language.
"""

from __future__ import annotations

import copy
from fractions import Fraction
from itertools import combinations, product
from typing import Any, Iterable, Mapping

from .certificate import CertificateError
from .flipper_model import FlipperSphereBraidModel
from .free_group import FreeWord
from .matsumoto_gluing import (
    MODEL as MATSUMOTO_BRAID_MODEL,
    POINTED_OUTER_MODEL,
    VANISHING_CONJUGATORS,
    matsumoto_gluing_audit_data,
)
from .matsumoto_infinite import matsumoto_infinite_twist_audit_data
from .matsumoto_extension import matsumoto_extension_audit_data
from .pointed_outer import lift_even_orbifold_word


SCHEMA = "huang-hurwitz/matsumoto-total-space/v18"

# The exact quotient of the Matsumoto vanishing-cycle normal closure used by
# the source-locked free-group model.  Coordinates are in the ordered basis of
# the surviving Z^2.
QUOTIENT_GENERATOR_IMAGES: tuple[tuple[int, int], ...] = (
    (0, 0),
    (1, 0),
    (0, 1),
    (-2, 1),
)

# A based representative of the separating curve supporting
# d=(t_4 t_3)^6 in the repository's cover basis.  The geometric fact that d is
# a boundary twist comes from the two-chain relation; this word is used only
# for the independent quotient calculation below.
D_CURVE_WORD: tuple[int, ...] = (3, -4, -1, 2, -3, 4, -2, 1)
D_DOWNSTAIRS_ORBIFOLD_WORD: tuple[int, ...] = (3, 4, 5, 3, 4, 5)

# Polygon relator for the closed genus-two surface in the same free-cover
# basis.  In the standard handlebody of Sigma_2 x D^2 it is the attaching word
# of the product-framed (hence even-framed) surface 2-handle.
SURFACE_RELATOR_WORD: tuple[int, ...] = (1, -2, 3, -4, -1, 2, -3, 4)

# Laurent polynomials in Z[u^+/-1,v^+/-1] are represented internally by
# finite dictionaries (u_exponent, v_exponent) -> coefficient.  The public
# serialization below is a sorted list [u_exponent, v_exponent, coefficient].
Laurent = dict[tuple[int, int], int]
LaurentMatrix = tuple[tuple[Laurent, ...], ...]
IntegerMatrix = tuple[tuple[int, ...], ...]


def _matrix_transpose(matrix: IntegerMatrix) -> IntegerMatrix:
    if not matrix:
        return ()
    return tuple(tuple(row[index] for row in matrix) for index in range(len(matrix[0])))


def _matrix_multiply(left: IntegerMatrix, right: IntegerMatrix) -> IntegerMatrix:
    if not left or not right:
        return ()
    if len(left[0]) != len(right):
        raise ValueError("incompatible integer-matrix dimensions")
    right_transpose = _matrix_transpose(right)
    return tuple(
        tuple(sum(a * b for a, b in zip(row, column, strict=True)) for column in right_transpose)
        for row in left
    )


def _matrix_vector(matrix: IntegerMatrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    if matrix and len(matrix[0]) != len(vector):
        raise ValueError("incompatible integer matrix and vector")
    return tuple(
        sum(entry * coefficient for entry, coefficient in zip(row, vector, strict=True))
        for row in matrix
    )


def _integer_determinant(matrix: IntegerMatrix) -> int:
    """Compute an exact determinant by fraction-free Bareiss elimination."""

    size = len(matrix)
    if any(len(row) != size for row in matrix):
        raise ValueError("determinant requires a square matrix")
    if size == 0:
        return 1
    work = [list(row) for row in matrix]
    sign = 1
    previous = 1
    for pivot_index in range(size - 1):
        if work[pivot_index][pivot_index] == 0:
            swap_index = next(
                (
                    index
                    for index in range(pivot_index + 1, size)
                    if work[index][pivot_index] != 0
                ),
                None,
            )
            if swap_index is None:
                return 0
            work[pivot_index], work[swap_index] = (
                work[swap_index],
                work[pivot_index],
            )
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                numerator = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                )
                if numerator % previous:
                    raise AssertionError("Bareiss division stopped being exact")
                work[row][column] = numerator // previous
        previous = pivot
        for row in range(pivot_index + 1, size):
            work[row][pivot_index] = 0
        for column in range(pivot_index + 1, size):
            work[pivot_index][column] = 0
    return sign * work[-1][-1]


def _symmetric_inertia(matrix: IntegerMatrix) -> tuple[int, int, int]:
    """Return the exact positive, negative, and zero inertia over ``Q``.

    The elimination uses rational congruences.  A nonzero diagonal pivot
    contributes its sign.  If every remaining diagonal entry is zero, a
    nonzero off-diagonal entry supplies a hyperbolic two-plane.  This avoids
    any floating-point eigenvalue calculation.
    """

    if any(len(row) != len(matrix) for row in matrix):
        raise ValueError("inertia requires a square matrix")
    if any(
        matrix[row][column] != matrix[column][row]
        for row in range(len(matrix))
        for column in range(len(matrix))
    ):
        raise ValueError("inertia requires a symmetric matrix")
    work = [[Fraction(entry) for entry in row] for row in matrix]
    positive = 0
    negative = 0
    zero = 0
    while work:
        size = len(work)
        diagonal_index = next(
            (index for index in range(size) if work[index][index]),
            None,
        )
        if diagonal_index is not None:
            if diagonal_index:
                work[0], work[diagonal_index] = (
                    work[diagonal_index],
                    work[0],
                )
                for row in work:
                    row[0], row[diagonal_index] = (
                        row[diagonal_index],
                        row[0],
                    )
            pivot = work[0][0]
            if pivot > 0:
                positive += 1
            else:
                negative += 1
            work = [
                [
                    work[row][column]
                    - work[row][0] * work[0][column] / pivot
                    for column in range(1, size)
                ]
                for row in range(1, size)
            ]
            continue

        off_diagonal = next(
            (
                (row, column)
                for row in range(size)
                for column in range(row + 1, size)
                if work[row][column]
            ),
            None,
        )
        if off_diagonal is None:
            zero += size
            break
        first, second = off_diagonal
        order = [
            first,
            second,
            *(index for index in range(size) if index not in (first, second)),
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


def _block_diagonal(*blocks: IntegerMatrix) -> IntegerMatrix:
    total = sum(len(block) for block in blocks)
    result = [[0] * total for _ in range(total)]
    offset = 0
    for block in blocks:
        if any(len(row) != len(block) for row in block):
            raise ValueError("block diagonal requires square blocks")
        for row, entries in enumerate(block):
            for column, value in enumerate(entries):
                result[offset + row][offset + column] = value
        offset += len(block)
    return tuple(tuple(row) for row in result)


def _columns_to_matrix(columns: tuple[tuple[int, ...], ...]) -> IntegerMatrix:
    return _matrix_transpose(columns)


def _laurent_clean(polynomial: Mapping[tuple[int, int], int]) -> Laurent:
    return {
        exponent: coefficient
        for exponent, coefficient in polynomial.items()
        if coefficient
    }


def _laurent_add(left: Mapping[tuple[int, int], int], right: Mapping[tuple[int, int], int]) -> Laurent:
    result = dict(left)
    for exponent, coefficient in right.items():
        result[exponent] = result.get(exponent, 0) + coefficient
    return _laurent_clean(result)


def _laurent_negate(polynomial: Mapping[tuple[int, int], int]) -> Laurent:
    return {exponent: -coefficient for exponent, coefficient in polynomial.items()}


def _laurent_scale(
    polynomial: Mapping[tuple[int, int], int],
    coefficient: int,
) -> Laurent:
    return _laurent_clean(
        {
            exponent: coefficient * value
            for exponent, value in polynomial.items()
        }
    )


def _laurent_multiply(
    left: Mapping[tuple[int, int], int],
    right: Mapping[tuple[int, int], int],
) -> Laurent:
    result: Laurent = {}
    for (left_u, left_v), left_coefficient in left.items():
        for (right_u, right_v), right_coefficient in right.items():
            exponent = left_u + right_u, left_v + right_v
            result[exponent] = (
                result.get(exponent, 0)
                + left_coefficient * right_coefficient
            )
    return _laurent_clean(result)


def _laurent_monomial(
    u_exponent: int,
    v_exponent: int,
    coefficient: int = 1,
) -> Laurent:
    return _laurent_clean({(u_exponent, v_exponent): coefficient})


def _serialize_laurent(polynomial: Mapping[tuple[int, int], int]) -> list[list[int]]:
    return [
        [u_exponent, v_exponent, coefficient]
        for (u_exponent, v_exponent), coefficient in sorted(polynomial.items())
    ]


def _laurent_augmentation(polynomial: Mapping[tuple[int, int], int]) -> int:
    """Apply the augmentation Z[Z^2] -> Z."""

    return sum(polynomial.values())


def _laurent_involution(polynomial: Mapping[tuple[int, int], int]) -> Laurent:
    """Apply the group-ring involution ``u->u^-1, v->v^-1``."""

    return {
        (-u_exponent, -v_exponent): coefficient
        for (u_exponent, v_exponent), coefficient in polynomial.items()
    }


def _laurent_matrix_transpose(matrix: LaurentMatrix) -> LaurentMatrix:
    if not matrix:
        return ()
    return tuple(
        tuple(dict(matrix[row][column]) for row in range(len(matrix)))
        for column in range(len(matrix[0]))
    )


def _laurent_matrix_involution(matrix: LaurentMatrix) -> LaurentMatrix:
    """Apply the Laurent involution entrywise."""

    return tuple(
        tuple(_laurent_involution(entry) for entry in row)
        for row in matrix
    )


def _laurent_matrix_star(matrix: LaurentMatrix) -> LaurentMatrix:
    """Return conjugate transpose for the Laurent involution."""

    return _laurent_matrix_transpose(_laurent_matrix_involution(matrix))


def _laurent_outer_product(
    column: tuple[Laurent, ...],
    row: tuple[Laurent, ...],
) -> LaurentMatrix:
    return tuple(
        tuple(_laurent_multiply(left, right) for right in row)
        for left in column
    )


def _laurent_matrix_multiply(
    left: LaurentMatrix,
    right: LaurentMatrix,
) -> LaurentMatrix:
    if not left or not right:
        return ()
    if len(left[0]) != len(right):
        raise ValueError("incompatible Laurent-matrix dimensions")
    right_transpose = _laurent_matrix_transpose(right)
    return tuple(
        tuple(
            _laurent_sum_products(row, column)
            for column in right_transpose
        )
        for row in left
    )


def _laurent_matrix_add(
    left: LaurentMatrix,
    right: LaurentMatrix,
) -> LaurentMatrix:
    """Add two Laurent matrices with identical dimensions."""

    if len(left) != len(right) or any(
        len(left_row) != len(right_row)
        for left_row, right_row in zip(left, right, strict=True)
    ):
        raise ValueError("Laurent-matrix addition requires equal dimensions")
    return tuple(
        tuple(
            _laurent_add(left_entry, right_entry)
            for left_entry, right_entry in zip(
                left_row,
                right_row,
                strict=True,
            )
        )
        for left_row, right_row in zip(left, right, strict=True)
    )


def _laurent_matrix_scale(
    matrix: LaurentMatrix,
    coefficient: int,
) -> LaurentMatrix:
    """Multiply every Laurent-matrix entry by an integer."""

    return tuple(
        tuple(_laurent_scale(entry, coefficient) for entry in row)
        for row in matrix
    )


def _laurent_identity_matrix(size: int) -> LaurentMatrix:
    one = _laurent_monomial(0, 0)
    return tuple(
        tuple(dict(one) if row == column else {} for column in range(size))
        for row in range(size)
    )


def _laurent_zero_matrix(rows: int, columns: int) -> LaurentMatrix:
    return tuple(tuple({} for _ in range(columns)) for _ in range(rows))


def _laurent_sum_products(
    left: Iterable[Mapping[tuple[int, int], int]],
    right: Iterable[Mapping[tuple[int, int], int]],
) -> Laurent:
    result: Laurent = {}
    for left_entry, right_entry in zip(left, right, strict=True):
        result = _laurent_add(
            result,
            _laurent_multiply(left_entry, right_entry),
        )
    return result


def _laurent_divide_exact(
    numerator: Mapping[tuple[int, int], int],
    denominator: Mapping[tuple[int, int], int],
) -> Laurent:
    """Divide two Laurent polynomials when the quotient is exact.

    Lexicographic leading-term division is sufficient for the exact Bareiss
    pivots used below.  The final multiplication check is the certificate;
    nonexact division is a hard error.
    """

    if not denominator:
        raise ZeroDivisionError("cannot divide by the zero Laurent polynomial")
    if not numerator:
        return {}
    denominator_lead = max(denominator)
    denominator_coefficient = denominator[denominator_lead]
    remainder = dict(numerator)
    quotient: Laurent = {}
    steps = 0
    while remainder:
        remainder_lead = max(remainder)
        remainder_coefficient = remainder[remainder_lead]
        if remainder_coefficient % denominator_coefficient:
            raise ArithmeticError("Laurent division stopped being integral")
        quotient_exponent = (
            remainder_lead[0] - denominator_lead[0],
            remainder_lead[1] - denominator_lead[1],
        )
        quotient_coefficient = (
            remainder_coefficient // denominator_coefficient
        )
        quotient[quotient_exponent] = (
            quotient.get(quotient_exponent, 0) + quotient_coefficient
        )
        remainder = _laurent_add(
            remainder,
            _laurent_negate(
                _laurent_multiply(
                    {quotient_exponent: quotient_coefficient},
                    denominator,
                )
            ),
        )
        steps += 1
        if steps > 100_000:
            raise ArithmeticError("Laurent exact division did not terminate")
    quotient = _laurent_clean(quotient)
    if _laurent_multiply(quotient, denominator) != _laurent_clean(numerator):
        raise ArithmeticError("Laurent quotient failed multiplication replay")
    return quotient


def _laurent_determinant(matrix: LaurentMatrix) -> Laurent:
    """Compute an exact Laurent determinant by Bareiss elimination."""

    size = len(matrix)
    if any(len(row) != size for row in matrix):
        raise ValueError("determinant requires a square Laurent matrix")
    if size == 0:
        return _laurent_monomial(0, 0)
    work = [[dict(entry) for entry in row] for row in matrix]
    sign = 1
    previous = _laurent_monomial(0, 0)
    for pivot_index in range(size - 1):
        if not work[pivot_index][pivot_index]:
            swap_index = next(
                (
                    index
                    for index in range(pivot_index + 1, size)
                    if work[index][pivot_index]
                ),
                None,
            )
            if swap_index is None:
                return {}
            work[pivot_index], work[swap_index] = (
                work[swap_index],
                work[pivot_index],
            )
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                numerator = _laurent_add(
                    _laurent_multiply(work[row][column], pivot),
                    _laurent_negate(
                        _laurent_multiply(
                            work[row][pivot_index],
                            work[pivot_index][column],
                        )
                    ),
                )
                work[row][column] = _laurent_divide_exact(
                    numerator,
                    previous,
                )
        previous = pivot
        for row in range(pivot_index + 1, size):
            work[row][pivot_index] = {}
        for column in range(pivot_index + 1, size):
            work[pivot_index][column] = {}
    determinant = work[-1][-1]
    return determinant if sign > 0 else _laurent_negate(determinant)


def _fox_row_and_image_in_ZZ2(
    word: tuple[int, ...],
) -> tuple[tuple[Laurent, ...], tuple[int, int]]:
    """Return the left Fox row and endpoint in the fixed quotient."""

    derivatives: list[Laurent] = [{}, {}, {}, {}]
    prefix = (0, 0)
    for letter in word:
        if letter == 0 or abs(letter) > len(QUOTIENT_GENERATOR_IMAGES):
            raise ValueError("free-word letters must lie in +/-{1,2,3,4}")
        generator = abs(letter) - 1
        image = QUOTIENT_GENERATOR_IMAGES[generator]
        if letter > 0:
            derivatives[generator] = _laurent_add(
                derivatives[generator],
                _laurent_monomial(*prefix),
            )
            prefix = prefix[0] + image[0], prefix[1] + image[1]
        else:
            prefix = prefix[0] - image[0], prefix[1] - image[1]
            derivatives[generator] = _laurent_add(
                derivatives[generator],
                _laurent_monomial(*prefix, coefficient=-1),
            )
    return tuple(derivatives), prefix


def fox_row_in_ZZ2(word: tuple[int, ...]) -> tuple[Laurent, ...]:
    """Evaluate the four Fox derivatives in Z[Z^2].

    The quotient variables are ``u=(1,0)`` and ``v=(0,1)`` in the basis fixed
    by ``QUOTIENT_GENERATOR_IMAGES``.  This is a linearized relation-module
    calculation; it is not a framed Kirby-calculus computation.
    """

    derivatives, prefix = _fox_row_and_image_in_ZZ2(word)
    if prefix != (0, 0):
        raise ValueError("Fox row is only audited for relators killed in Z^2")
    return derivatives


def right_fox_row_in_ZZ2(word: tuple[int, ...]) -> tuple[Laurent, ...]:
    """Evaluate the four right Fox derivatives in ``Z[Z^2]``."""

    derivatives, suffix = _right_fox_row_and_image_in_ZZ2(word)
    if suffix != (0, 0):
        raise ValueError("right Fox row is only audited for relators in Z^2")
    return derivatives


def _right_fox_row_and_image_in_ZZ2(
    word: tuple[int, ...],
) -> tuple[tuple[Laurent, ...], tuple[int, int]]:
    """Return the right Fox row and endpoint in the fixed quotient."""

    derivatives: list[Laurent] = [{}, {}, {}, {}]
    suffix = (0, 0)
    for letter in reversed(word):
        if letter == 0 or abs(letter) > len(QUOTIENT_GENERATOR_IMAGES):
            raise ValueError("free-word letters must lie in +/-{1,2,3,4}")
        generator = abs(letter) - 1
        image = QUOTIENT_GENERATOR_IMAGES[generator]
        if letter > 0:
            derivatives[generator] = _laurent_add(
                derivatives[generator],
                _laurent_monomial(*suffix),
            )
            suffix = suffix[0] + image[0], suffix[1] + image[1]
        else:
            suffix = suffix[0] - image[0], suffix[1] - image[1]
            derivatives[generator] = _laurent_add(
                derivatives[generator],
                _laurent_monomial(*suffix, coefficient=-1),
            )
    return tuple(derivatives), suffix


def _laurent_row_combination(
    coefficients: Iterable[Mapping[tuple[int, int], int]],
    rows: Iterable[tuple[Laurent, ...]],
) -> tuple[Laurent, ...]:
    result: list[Laurent] = [{}, {}, {}, {}]
    for coefficient, row in zip(coefficients, rows, strict=True):
        for index, entry in enumerate(row):
            result[index] = _laurent_add(
                result[index],
                _laurent_multiply(coefficient, entry),
            )
    return tuple(result)


def _homotopy_intersection_matrix_ZZ2() -> LaurentMatrix:
    """Return the quotient homotopy-intersection matrix in the cover basis."""

    zero: Laurent = {}
    one = _laurent_monomial(0, 0)
    minus_one = _laurent_monomial(0, 0, coefficient=-1)
    u = _laurent_monomial(1, 0)
    v = _laurent_monomial(0, 1)
    v_over_u_squared = _laurent_monomial(-2, 1)
    return (
        (zero, u, v, v_over_u_squared),
        (
            minus_one,
            _laurent_add(u, minus_one),
            _laurent_add(_laurent_add(u, v), minus_one),
            _laurent_add(
                _laurent_add(u, minus_one),
                v_over_u_squared,
            ),
        ),
        (
            minus_one,
            minus_one,
            _laurent_add(v, minus_one),
            _laurent_add(
                _laurent_add(v, minus_one),
                v_over_u_squared,
            ),
        ),
        (
            minus_one,
            minus_one,
            minus_one,
            _laurent_add(minus_one, v_over_u_squared),
        ),
    )


def homotopy_intersection_in_ZZ2(
    left_word: tuple[int, ...],
    right_word: tuple[int, ...],
) -> Laurent:
    """Evaluate the surface homotopy-intersection pairing in ``Z[Z^2]``."""

    left_row = fox_row_in_ZZ2(left_word)
    right_row = right_fox_row_in_ZZ2(right_word)
    matrix = _homotopy_intersection_matrix_ZZ2()
    return _laurent_sum_products(
        left_row,
        (
            _laurent_sum_products(row, right_row)
            for row in matrix
        ),
    )


def _d_transition_generator() -> LaurentMatrix:
    """Return ``M`` for the unipotent boundary transition ``T_n=I+nM``."""

    return (
        ({}, {}, {}),
        (
            {(0, 1): -1, (0, 0): -1, (-2, 1): 1, (-2, 0): 1},
            {(2, 0): 1, (0, 1): 1, (0, 0): -1, (-2, 1): -1},
            {(2, 0): -1, (1, 0): -1, (0, 0): 1, (-1, 0): 1},
        ),
        (
            {
                (0, 1): -1,
                (0, 0): -1,
                (-1, 1): 1,
                (-1, 0): 1,
                (-2, 2): -1,
                (-2, 1): -1,
                (-3, 2): 1,
                (-3, 1): 1,
            },
            {
                (2, 0): 1,
                (1, 0): -1,
                (0, 1): 2,
                (-1, 1): -2,
                (-2, 2): 1,
                (-3, 2): -1,
            },
            {(2, 0): -1, (0, 1): -1, (0, 0): 1, (-2, 1): 1},
        ),
    )


def _section_completed_equivariant_form(
    exponent: int,
    vanishing_words: Mapping[str, tuple[int, ...]],
    transition_generator: LaurentMatrix,
) -> dict[str, Any]:
    """Build the section-completed equivariant form for ``W_n``.

    The common-whisker handle basis is the equivariant lift of the standard
    Lefschetz handle decomposition.  The report gives the separate geometric
    argument identifying its unit block with the actual reduced form.
    """

    labels = ("B_0", "B_1", "B_2", "c")
    one = _laurent_monomial(0, 0)
    minus_one = _laurent_monomial(0, 0, coefficient=-1)
    identity_three: LaurentMatrix = tuple(
        tuple(dict(one) if row == column else {} for column in range(3))
        for row in range(3)
    )
    transition_three: LaurentMatrix = tuple(
        tuple(
            _laurent_add(
                identity_three[row][column],
                _laurent_scale(transition_generator[row][column], exponent),
            )
            for column in range(3)
        )
        for row in range(3)
    )
    inverse_transition_three: LaurentMatrix = tuple(
        tuple(
            _laurent_add(
                identity_three[row][column],
                _laurent_scale(transition_generator[row][column], -exponent),
            )
            for column in range(3)
        )
        for row in range(3)
    )
    if (
        _laurent_matrix_multiply(
            transition_three,
            inverse_transition_three,
        )
        != identity_three
    ):
        raise AssertionError("the d-power boundary transition stopped being invertible")

    # Fox(c)=(v/u)Fox(B_0)-(v/u)Fox(B_1)+Fox(B_2).  Adding the
    # corresponding kernel row makes the four-handle transition unimodular.
    c_coefficients = (
        _laurent_monomial(-1, 1),
        _laurent_monomial(-1, 1, coefficient=-1),
        one,
    )
    transition_four_rows: list[list[Laurent]] = [
        [{} for _ in range(4)] for _ in range(4)
    ]
    for row in range(3):
        for column in range(3):
            transition_four_rows[row][column] = dict(
                transition_three[row][column]
            )
    for column in range(3):
        for row in range(3):
            transition_four_rows[3][column] = _laurent_add(
                transition_four_rows[3][column],
                _laurent_multiply(
                    c_coefficients[row],
                    _laurent_scale(
                        transition_generator[row][column],
                        exponent,
                    ),
                ),
            )
    transition_four_rows[3][3] = dict(one)
    transition_four: LaurentMatrix = tuple(
        tuple(row) for row in transition_four_rows
    )

    d_power = MATSUMOTO_BRAID_MODEL.word(4, 3).power(6 * exponent)
    automorphism = POINTED_OUTER_MODEL.automorphism(d_power)
    conjugated_words = {
        label: automorphism.apply(FreeWord(vanishing_words[label])).letters
        for label in labels
    }
    ordered_words = tuple(
        vanishing_words[label] for _ in range(2) for label in labels
    ) + tuple(
        conjugated_words[label] for _ in range(2) for label in labels
    )
    if any(quotient_image(word) != (0, 0) for word in ordered_words):
        raise AssertionError("a d-power vanishing curve survived the Z^2 quotient")

    handle_count = 18
    handle_pairing_rows: list[list[Laurent]] = [
        [{} for _ in range(handle_count)] for _ in range(handle_count)
    ]
    for left, left_word in enumerate(ordered_words):
        handle_pairing_rows[left][left] = dict(minus_one)
        for right in range(left + 1, 16):
            handle_pairing_rows[left][right] = (
                homotopy_intersection_in_ZZ2(
                    left_word,
                    ordered_words[right],
                )
            )
    handle_pairing_rows[16][17] = dict(one)
    handle_pairing_rows[17][16] = dict(one)
    handle_pairing_rows[17][17] = _laurent_monomial(
        0,
        0,
        coefficient=-2,
    )
    handle_pairing: LaurentMatrix = tuple(
        tuple(row) for row in handle_pairing_rows
    )

    cycle_basis: dict[str, tuple[Laurent, ...]] = {}
    identity_four: LaurentMatrix = tuple(
        tuple(dict(one) if row == column else {} for column in range(4))
        for row in range(4)
    )
    for block in (1, 2, 3):
        transition = identity_four if block == 1 else transition_four
        for factor, label in enumerate(labels):
            vector = [{} for _ in range(handle_count)]
            vector[4 * block + factor] = dict(one)
            for source_factor in range(4):
                vector[source_factor] = _laurent_negate(
                    transition[factor][source_factor]
                )
            cycle_basis[f"{label}_block_{block}_transport"] = tuple(vector)
    c_syzygy = (
        _laurent_monomial(-1, 1, coefficient=-1),
        _laurent_monomial(-1, 1),
        dict(minus_one),
        dict(one),
    )
    vector = [{} for _ in range(handle_count)]
    for index, coefficient in enumerate(c_syzygy):
        vector[index] = coefficient
    cycle_basis["c_syzygy"] = tuple(vector)
    surface_syzygy = (
        {(0, 0): -1, (-1, 1): -1},
        {(1, 0): 1, (-1, 1): 1},
        {(1, 0): -1, (0, 0): -1},
        {},
        dict(one),
    )
    vector = [{} for _ in range(handle_count)]
    for index, coefficient in enumerate(surface_syzygy):
        vector[index if index < 4 else 16] = coefficient
    cycle_basis["surface_syzygy"] = tuple(vector)
    vector = [{} for _ in range(handle_count)]
    vector[17] = dict(one)
    cycle_basis["section_S"] = tuple(vector)

    boundary_rows = tuple(
        fox_row_in_ZZ2(word) for word in ordered_words
    ) + (fox_row_in_ZZ2(SURFACE_RELATOR_WORD), ({}, {}, {}, {}))
    if any(
        _laurent_row_combination(vector, boundary_rows) != ({}, {}, {}, {})
        for vector in cycle_basis.values()
    ):
        raise AssertionError("a transported section-completed cycle acquired boundary")

    cycle_columns = tuple(cycle_basis.values())
    cycle_matrix: LaurentMatrix = tuple(
        tuple(column[row] for column in cycle_columns)
        for row in range(handle_count)
    )
    conjugate_cycle_matrix: LaurentMatrix = tuple(
        tuple(_laurent_involution(entry) for entry in row)
        for row in cycle_matrix
    )
    cycle_form = _laurent_matrix_multiply(
        _laurent_matrix_multiply(
            _laurent_matrix_transpose(cycle_matrix),
            handle_pairing,
        ),
        conjugate_cycle_matrix,
    )
    if any(
        _laurent_add(
            cycle_form[row][column],
            _laurent_negate(
                _laurent_involution(cycle_form[column][row])
            ),
        )
        for row in range(15)
        for column in range(15)
    ):
        raise AssertionError("a section-completed cycle form is not Hermitian")
    reduced_indices = (0, 1, 2, 3, 4, 5, 6, 7, 8, 12, 13, 14)
    reduced_form: LaurentMatrix = tuple(
        tuple(cycle_form[row][column] for column in reduced_indices)
        for row in reduced_indices
    )
    reduced_determinant = _laurent_determinant(reduced_form)
    if reduced_determinant != one:
        raise AssertionError("the section-completed reduced minor stopped being unimodular")
    return {
        "exponent": exponent,
        "ordered_words": ordered_words,
        "transition_three": transition_three,
        "transition_four": transition_four,
        "handle_pairing": handle_pairing,
        "cycle_basis": cycle_basis,
        "cycle_matrix": cycle_matrix,
        "cycle_form": cycle_form,
        "reduced_indices": reduced_indices,
        "reduced_form": reduced_form,
        "reduced_determinant": reduced_determinant,
    }


def _free_reduce(word: Iterable[int]) -> tuple[int, ...]:
    reduced: list[int] = []
    for letter in word:
        if letter == 0:
            raise ValueError("zero is not a free-group letter")
        if reduced and reduced[-1] == -letter:
            reduced.pop()
        else:
            reduced.append(letter)
    return tuple(reduced)


def _substitute_free_word(
    word: Iterable[int],
    images: Mapping[int, tuple[int, ...]],
) -> tuple[int, ...]:
    expanded: list[int] = []
    for letter in word:
        image = images[abs(letter)]
        if letter < 0:
            image = tuple(-item for item in reversed(image))
        expanded.extend(image)
    return _free_reduce(expanded)


def quotient_image(word: tuple[int, ...]) -> tuple[int, int]:
    """Evaluate a free word in the exact Matsumoto quotient Z^2."""

    total = [0, 0]
    for letter in word:
        if letter == 0 or abs(letter) > len(QUOTIENT_GENERATOR_IMAGES):
            raise ValueError("free-word letters must lie in +/-{1,2,3,4}")
        vector = QUOTIENT_GENERATOR_IMAGES[abs(letter) - 1]
        sign = 1 if letter > 0 else -1
        total[0] += sign * vector[0]
        total[1] += sign * vector[1]
    return total[0], total[1]


def _total_space_arithmetic() -> dict[str, Any]:
    nonseparating = 12
    separating = 4
    singular = nonseparating + separating
    euler = 4 - 4 * 2 + singular
    signature_numerator = -3 * nonseparating - separating
    if signature_numerator % 5:
        raise AssertionError("genus-two hyperelliptic signature stopped being integral")
    signature = signature_numerator // 5
    b1 = 2
    b2 = euler - 2 + 2 * b1
    b_plus = (b2 + signature) // 2
    b_minus = (b2 - signature) // 2
    c1_square = 2 * euler + 3 * signature
    holomorphic_euler = (euler + signature) // 4
    expected = (12, -8, 14, 3, 11, 0, 1)
    actual = (
        euler,
        signature,
        b2,
        b_plus,
        b_minus,
        c1_square,
        holomorphic_euler,
    )
    if actual != expected:
        raise AssertionError("Matsumoto double arithmetic changed")
    return {
        "vanishing_cycle_type": [nonseparating, separating],
        "singular_fibers": singular,
        "euler_characteristic": euler,
        "signature": signature,
        "pi_1": "Z^2",
        "b_1": b1,
        "b_2": b2,
        "b_2_plus": b_plus,
        "b_2_minus": b_minus,
        "c_1_squared": c1_square,
        "chi_h": holomorphic_euler,
    }


def _identity_sum_w2_audit() -> dict[str, Any]:
    """Audit the ordinary ``w_2`` type of the untwisted identity sum.

    The geometric basis is source-locked in the accompanying report.  This
    function checks only the resulting integral lattice, classifying-map
    degrees, and the exact ``-E_8`` quotient.  It deliberately does not infer
    that the equivariant intersection form over ``Z[Z^2]`` is extended from
    this ordinary calculation.
    """

    star_labels = (
        "Sigma",
        "G",
        "R_1",
        "R_2",
        "R_3",
        "R_4",
        "S_1",
        "S_2",
        "S_3",
        "S_4",
    )
    neck_labels = ("R_a", "Sigma_b", "R_b", "Sigma_a")
    basis_labels = (*star_labels, *neck_labels)

    # Sigma.G=1, Sigma.R_i=Sigma.S_j=1, and every R_i,S_j has
    # square -1.  The four rim/dual classes form two hyperbolic pairs.
    star_form: IntegerMatrix = (
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (1, 0, 0, 0, 0, 0, 0, 0, 0, 0),
        (1, 0, -1, 0, 0, 0, 0, 0, 0, 0),
        (1, 0, 0, -1, 0, 0, 0, 0, 0, 0),
        (1, 0, 0, 0, -1, 0, 0, 0, 0, 0),
        (1, 0, 0, 0, 0, -1, 0, 0, 0, 0),
        (1, 0, 0, 0, 0, 0, -1, 0, 0, 0),
        (1, 0, 0, 0, 0, 0, 0, -1, 0, 0),
        (1, 0, 0, 0, 0, 0, 0, 0, -1, 0),
        (1, 0, 0, 0, 0, 0, 0, 0, 0, -1),
    )
    hyperbolic_form: IntegerMatrix = ((0, 1), (1, 0))
    intersection_form = _block_diagonal(
        star_form,
        hyperbolic_form,
        hyperbolic_form,
    )
    degree_vector = (2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0)
    if _integer_determinant(star_form) != -1:
        raise AssertionError("the identity-sum star lattice stopped being unimodular")
    if _integer_determinant(intersection_form) != -1:
        raise AssertionError("the identity-sum ordinary form stopped being unimodular")
    if tuple(
        intersection_form[index][index] % 2
        for index in range(len(intersection_form))
    ) != tuple(degree % 2 for degree in degree_vector):
        raise AssertionError("the identity-sum characteristic congruence changed")

    # An explicit integral diagonalization of the ten-dimensional star block.
    # Columns are h=Sigma+R_1, e_1=Sigma-G+R_1, e_2=R_1, and
    # e_j=G-L_(j-1) for j=3,...,9, where
    # (L_1,...,L_8)=(R_1,...,R_4,S_1,...,S_4).
    h = (1, 0, 1, 0, 0, 0, 0, 0, 0, 0)
    e_1 = (1, -1, 1, 0, 0, 0, 0, 0, 0, 0)
    e_2 = (0, 0, 1, 0, 0, 0, 0, 0, 0, 0)
    remaining_e = tuple(
        tuple(
            1 if index == 1 else -1 if index == leaf else 0
            for index in range(10)
        )
        for leaf in range(3, 10)
    )
    diagonalizing_columns = (h, e_1, e_2, *remaining_e)
    diagonalizing_matrix = _columns_to_matrix(diagonalizing_columns)
    diagonal_form: IntegerMatrix = _block_diagonal(
        ((1,),),
        tuple(
            tuple(-1 if row == column else 0 for column in range(9))
            for row in range(9)
        ),
    )
    transformed_form = _matrix_multiply(
        _matrix_multiply(_matrix_transpose(diagonalizing_matrix), star_form),
        diagonalizing_matrix,
    )
    if _integer_determinant(diagonalizing_matrix) not in (-1, 1):
        raise AssertionError("the star-lattice basis change stopped being integral")
    if transformed_form != diagonal_form:
        raise AssertionError("the identity-sum star diagonalization changed")
    diagonal_degrees = _matrix_vector(
        _matrix_transpose(diagonalizing_matrix),
        degree_vector[:10],
    )
    if diagonal_degrees != (3, 1, 1, 1, 1, 1, 1, 1, 1, 1):
        raise AssertionError("the diagonal-basis degree vector changed")

    # K is the Poincare dual of the pulled-back fundamental class of T^2:
    # QK=degree.  In the diagonal basis it is the standard primitive
    # characteristic isotropic vector 3h-e_1-...-e_9.
    characteristic_vector = (2, -6, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0)
    diagonal_characteristic = (3, -1, -1, -1, -1, -1, -1, -1, -1, -1)
    if _matrix_vector(intersection_form, characteristic_vector) != degree_vector:
        raise AssertionError("the identity-sum characteristic vector changed")
    if _matrix_vector(
        diagonalizing_matrix,
        diagonal_characteristic,
    ) != characteristic_vector[:10]:
        raise AssertionError("the diagonal characteristic vector changed")
    if sum(
        coordinate * degree
        for coordinate, degree in zip(
            characteristic_vector,
            degree_vector,
            strict=True,
        )
    ) != 0:
        raise AssertionError("the identity-sum characteristic vector stopped being isotropic")

    # The standard E_8 roots in K^perp.  Their Gram matrix is negative E_8.
    root_columns: list[tuple[int, ...]] = []
    for index in range(1, 8):
        root = [0] * 10
        root[index] = 1
        root[index + 1] = -1
        root_columns.append(tuple(root))
    final_root = [0] * 10
    final_root[0] = 1
    final_root[1] = -1
    final_root[2] = -1
    final_root[3] = -1
    root_columns.append(tuple(final_root))
    root_matrix = _columns_to_matrix(tuple(root_columns))
    root_gram = _matrix_multiply(
        _matrix_multiply(_matrix_transpose(root_matrix), diagonal_form),
        root_matrix,
    )
    expected_root_gram: IntegerMatrix = (
        (-2, 1, 0, 0, 0, 0, 0, 0),
        (1, -2, 1, 0, 0, 0, 0, 0),
        (0, 1, -2, 1, 0, 0, 0, 1),
        (0, 0, 1, -2, 1, 0, 0, 0),
        (0, 0, 0, 1, -2, 1, 0, 0),
        (0, 0, 0, 0, 1, -2, 1, 0),
        (0, 0, 0, 0, 0, 1, -2, 0),
        (0, 0, 1, 0, 0, 0, 0, -2),
    )
    if root_gram != expected_root_gram or _integer_determinant(root_gram) != 1:
        raise AssertionError("the negative-E_8 quotient calculation changed")
    if any(
        sum(
            degree * coordinate
            for degree, coordinate in zip(
                diagonal_degrees,
                root,
                strict=True,
            )
        )
        for root in root_columns
    ):
        raise AssertionError("an E_8 root left the degree kernel")

    # K, the eight roots, and e_9 form a unimodular basis of Z^10.  Since
    # e_9 has degree one, K plus the roots are exactly a basis of the degree
    # kernel.  Quotienting by K therefore leaves -E_8, and the two neck
    # hyperbolic pairs survive unchanged.
    degree_one_complement = tuple(1 if index == 9 else 0 for index in range(10))
    kernel_completion = _columns_to_matrix(
        (diagonal_characteristic, *root_columns, degree_one_complement)
    )
    if abs(_integer_determinant(kernel_completion)) != 1:
        raise AssertionError("the degree-kernel basis stopped being primitive")
    if sum(
        degree * coordinate
        for degree, coordinate in zip(
            diagonal_degrees,
            degree_one_complement,
            strict=True,
        )
    ) != 1:
        raise AssertionError("the degree-one kernel complement changed")
    reduced_form = _block_diagonal(
        root_gram,
        hyperbolic_form,
        hyperbolic_form,
    )
    if _integer_determinant(reduced_form) != 1:
        raise AssertionError("the reduced ordinary quotient stopped being unimodular")

    return {
        "source_model": (
            "the identity fiber sum of two copies of "
            "(S^2 x T^2)#4 CPbar^2 along the resolved genus-two surface"
        ),
        "classifying_space": "B pi_1(X_0)=T^2",
        "geometric_basis": list(basis_labels),
        "basis_construction": {
            "Sigma_class_in_each_piece": "2A+B-E_1-E_2-E_3-E_4",
            "A": "{point} x T^2, of classifying-map degree 1",
            "B": "S^2 x {point}, of classifying-map degree 0",
            "G": "A#A'",
            "R_i": "E_i#A' for i=1,...,4",
            "S_j": "A#E'_j for j=1,...,4",
            "neck_pairs": ["(R_a,Sigma_b)", "(R_b,Sigma_a)"],
        },
        "intersection_form": [list(row) for row in intersection_form],
        "intersection_form_determinant": _integer_determinant(intersection_form),
        "signature": -8,
        "positive_negative_ranks": [3, 11],
        "classifying_map_degree_vector": list(degree_vector),
        "diagonal_mod_2_equals_degree_mod_2": True,
        "w2_identity": "w_2(X_0)=c^*(omega), omega generator of H^2(T^2;Z/2)",
        "characteristic_vector_PD_c_star_omega": list(characteristic_vector),
        "characteristic_square": 0,
        "characteristic_degree": 0,
        "type": "III (nonspin with spin universal cover)",
        "type_reason": (
            "c^*(omega) is nonzero on every R_i and S_j, while its pullback "
            "to the universal cover vanishes"
        ),
        "diagonalizing_basis": ["h", *[f"e_{index}" for index in range(1, 10)]],
        "diagonalizing_columns_in_star_basis": [
            list(column) for column in diagonalizing_columns
        ],
        "diagonal_form": [list(row) for row in diagonal_form],
        "characteristic_in_diagonal_basis": list(diagonal_characteristic),
        "negative_E8_root_columns_in_diagonal_basis": [
            list(root) for root in root_columns
        ],
        "negative_E8_gram": [list(row) for row in root_gram],
        "negative_E8_gram_determinant": _integer_determinant(root_gram),
        "degree_kernel_completion_determinant": _integer_determinant(
            kernel_completion
        ),
        "ordinary_reduced_quotient": (
            "ker(c_*:H_2(X_0)->H_2(T^2))/<PD(c^*omega)> "
            "is -E_8 direct-sum 2H"
        ),
        "ordinary_reduced_form": [list(row) for row in reduced_form],
        "equivariant_scope": (
            "this is the augmentation-level target lattice only; it does "
            "not prove that the reduced Z[Z^2]-equivariant intersection "
            "form is extended from the integers or independent of n"
        ),
    }


def _seiberg_witten_basic_class_audit() -> dict[str, Any]:
    """Replay the finite adjunction calculation for the power-twist family.

    Geometry is deliberately kept outside this arithmetic helper.  The report
    source-locks the ten persistent internal-sum surfaces, the primitive
    Lagrangian rim-torus summand, symplectic minimality, and Taubes's strict
    inequality.  Once adjunction to the rim tori removes the two algebraic
    dual coordinates, the remaining coefficient calculation is exactly the
    Akhmedov--Baykur--Park eight-leaf calculation replayed below.
    """

    leaf_labels = (
        "r_1",
        "r_2",
        "r_3",
        "r_4",
        "s_1",
        "s_2",
        "s_3",
        "s_4",
    )
    solutions: list[dict[str, Any]] = []

    # Adjunction and characteristic parity give a in {-2,0,2},
    # B=beta.Sigma in {-2,0,2}, and odd leaf coefficients l satisfying
    # |a-l|<=1.  Here b=B-sum(l), while simple type is
    # 0=2*a*B-sum(l^2).  This is the complete finite domain, not a search
    # truncation.
    for a in (-2, 0, 2):
        allowed_leaves = tuple(
            value
            for value in range(a - 1, a + 2)
            if value % 2 and abs(a - value) <= 1
        )
        for leaves in product(allowed_leaves, repeat=len(leaf_labels)):
            leaf_sum = sum(leaves)
            leaf_square_sum = sum(value * value for value in leaves)
            for fiber_pairing in (-2, 0, 2):
                b = fiber_pairing - leaf_sum
                if b % 2:
                    continue
                square = 2 * a * fiber_pairing - leaf_square_sum
                if square:
                    continue
                solutions.append(
                    {
                        "a": a,
                        "b": b,
                        "leaf_coefficients": {
                            label: value
                            for label, value in zip(
                                leaf_labels,
                                leaves,
                                strict=True,
                            )
                        },
                        "beta_dot_Sigma": fiber_pairing,
                        "beta_square": square,
                    }
                )

    expected = [
        {
            "a": -2,
            "b": 6,
            "leaf_coefficients": {label: -1 for label in leaf_labels},
            "beta_dot_Sigma": -2,
            "beta_square": 0,
        },
        {
            "a": 2,
            "b": -6,
            "leaf_coefficients": {label: 1 for label in leaf_labels},
            "beta_dot_Sigma": 2,
            "beta_square": 0,
        },
    ]
    if solutions != expected:
        raise AssertionError("the Matsumoto basic-class coefficient audit changed")

    positive_star_vector = (2, -6, 1, 1, 1, 1, 1, 1, 1, 1)
    return {
        "ordered_star_basis": [
            "Sigma",
            "G",
            "R_1",
            "R_2",
            "R_3",
            "R_4",
            "S_1",
            "S_2",
            "S_3",
            "S_4",
        ],
        "coefficient_notation": (
            "beta=a*Sigma+b*G+sum(r_i*R_i)+sum(s_j*S_j)+rim terms; "
            "adjunction to the two rim tori removes the algebraic-dual terms"
        ),
        "complete_finite_constraints": {
            "characteristic_parity": "a,b even; every r_i,s_j odd",
            "adjunction": [
                "|a|<=2",
                "|b+sum(r_i)+sum(s_j)|<=2",
                "|a-r_i|<=1",
                "|a-s_j|<=1",
            ],
            "simple_type": (
                "0=2*a*(b+sum(r_i)+sum(s_j))"
                "-sum(r_i^2)-sum(s_j^2)"
            ),
            "enumerated_a_values": [-2, 0, 2],
            "enumerated_beta_dot_Sigma_values": [-2, 0, 2],
            "exhaustive_not_bounded_search": True,
        },
        "solutions_modulo_rim_tori": solutions,
        "positive_star_vector": list(positive_star_vector),
        "negative_star_vector": [-value for value in positive_star_vector],
        "pre_Taubes_conclusion": (
            "every basic class lies in one of the two affine rim-torus "
            "cosets K_star+Rim or -K_star+Rim"
        ),
        "taubes_step": (
            "the actual symplectic canonical class K_n lies in the positive "
            "coset; every difference within that coset is a Lagrangian rim "
            "class of zero symplectic area, so Taubes's strict inequality "
            "excludes every translate except K_n; conjugation gives -K_n"
        ),
        "theorem": (
            "for every n in Z, the ordinary Seiberg-Witten basic-class set "
            "of X_n is exactly {K_n,-K_n}"
        ),
        "values_with_symplectic_homology_orientation": {
            "SW(K_n)": 1,
            "SW(-K_n)": -1,
            "sign_reason": "(e+sigma)/4=(12-8)/4=1",
        },
        "marked_ordinary_lattice_orbit": {
            "ordinary_intersection_lattice": "I_(3,11)",
            "canonical_class_properties": {
                "characteristic": True,
                "square": 0,
                "primitive": True,
                "primitivity_reason": (
                    "each persistent symplectic genus-one surface R_i of "
                    "square -1 satisfies K_n.R_i=1 by adjunction"
                ),
            },
            "elementary_splitting": [
                "choose y with K_n.y=1 by unimodularity and primitivity",
                "K_n characteristic implies y^2 is odd",
                "replace y by y+((1-y^2)/2)K_n so that y^2=1",
                "the span of y and K_n-y is I_(1,1), with K_n=y+(K_n-y)",
                "its orthogonal complement is even unimodular of signature (2,10), hence -E_8+2H",
            ],
            "wall_hypothesis": (
                "rank(I_(3,11))-|signature(I_(3,11))|=14-8=6>=4"
            ),
            "conclusion": (
                "all primitive characteristic square-zero vectors in "
                "I_(3,11) lie in one integral isometry orbit; therefore "
                "the marked ordinary Seiberg-Witten lattice packages "
                "(H_2,Q,{+/-K_n},SW) are pairwise isomorphic"
            ),
            "orientation_note": (
                "the isometry can be adjusted on a positive square-two "
                "vector in the even complement to preserve the chosen "
                "orientation of a maximal positive subspace"
            ),
        },
        "geometric_inputs_not_formalized_here": [
            "the ten ABP internal-sum surfaces persist under d^n gluing",
            "the rank-two rim subgroup is primitive and represented by Lagrangian square-zero tori",
            "d is Torelli, so the Mayer-Vietoris homology decomposition is independent of n",
            "every X_n is minimal symplectic with b_2^+=3",
            "generalized adjunction and Taubes's strict symplectic-area inequality",
        ],
        "correction_retained": (
            "the proof does not assume that the identity-gluing rim-dual "
            "tori remain embedded tori after the nontransversal d^n gluing"
        ),
        "scope": (
            "this closes ordinary Seiberg-Witten invariants as a smooth "
            "distinguishing mechanism; it proves neither diffeomorphism nor "
            "nondiffeomorphism of any unstabilized pair"
        ),
    }


def _canonical_classifying_class_audit(
    identity_sum_w2: Mapping[str, Any],
    seiberg_witten: Mapping[str, Any],
) -> dict[str, Any]:
    """Record the exact collapse of the canonical/classifying-class pair.

    The arithmetic check below identifies the two classes in the untwisted
    sum.  The passage between adjacent Luttinger surgeries is an ordinary
    relative-cohomology argument, source-locked in the report; it is not
    represented here as a formal proof of four-manifold topology.
    """

    form: IntegerMatrix = tuple(
        tuple(int(entry) for entry in row)
        for row in identity_sum_w2["intersection_form"]
    )
    degree = tuple(
        int(entry)
        for entry in identity_sum_w2["classifying_map_degree_vector"]
    )
    classifying_pd = tuple(
        int(entry)
        for entry in identity_sum_w2[
            "characteristic_vector_PD_c_star_omega"
        ]
    )
    canonical_star = tuple(
        int(entry) for entry in seiberg_witten["positive_star_vector"]
    )
    canonical_base = (*canonical_star, 0, 0, 0, 0)
    if classifying_pd != canonical_base:
        raise AssertionError(
            "the identity canonical and classifying vectors stopped agreeing"
        )
    if _matrix_vector(form, canonical_base) != degree:
        raise AssertionError(
            "the identity canonical vector stopped realizing the degree functional"
        )

    return {
        "notation": {
            "classifying_map": "c_n:X_n->B pi_1(X_n)=T^2",
            "generator": "eta in H^2(T^2;Z), chosen so K_0=c_0^*(eta)",
            "class": "u_n=c_n^*(eta), or its Poincare dual in H_2(X_n;Z)",
            "sign": (
                "changing the orientation of pi_1(X_n)=Z^2 changes eta and "
                "u_n by sign, so the intrinsic datum is {+/-u_n}"
            ),
        },
        "identity_sum": {
            "ordered_basis": identity_sum_w2["geometric_basis"],
            "canonical_pairing_vector_from_adjunction": list(degree),
            "PD_c_0_star_eta_vector": list(classifying_pd),
            "canonical_vector": list(canonical_base),
            "proof": [
                "symplectic adjunction gives pairings 2,2,1,...,1 on Sigma,G,R_i,S_j",
                "adjunction to the two rim tori and their square-zero dual tori gives four zero pairings",
                "the displayed ordinary intersection form is unimodular",
                "therefore K_0 and c_0^*(eta) have the same pairing with an integral basis and are equal",
            ],
            "conclusion": "K_0=c_0^*(eta), equivalently PD(K_0)=u_0",
        },
        "adjacent_common_complement": {
            "notation": "C_n=X_n\\int(nu T_n)=X_(n+1)\\int(nu T'_n)",
            "nullhomology": [
                "[T_n]=0 in H_2(X_n;Z)",
                "[T'_n]=0 in H_2(X_(n+1);Z)",
            ],
            "restriction_injectivity": (
                "the pair sequence and Thom isomorphism identify the kernel "
                "of H^2(X;Z)->H^2(C_n;Z) with the image of the Thom class "
                "PD[T]; nullhomology makes this image zero on both fillings"
            ),
            "fundamental_group_identification": (
                "the two filling kernels in pi_1(C_n) are <<mu_T>> and "
                "<<mu_T^(+/-1)d>>; since d=1 in pi_1(C_n), they agree"
            ),
            "classifying_restriction": (
                "under that common quotient pi_1(C_n)->Z^2, the restrictions "
                "of c_n^*(eta) and c_(n+1)^*(eta) agree"
            ),
            "canonical_restriction": (
                "the Luttinger-surgery symplectic structures and canonical-"
                "bundle trivializations agree on C_n, so K_n and K_(n+1) "
                "have the same restriction"
            ),
            "induction": (
                "injectivity on the upper filling transports K_n=c_n^*(eta) "
                "to K_(n+1)=c_(n+1)^*(eta); inverse surgery gives all n in Z"
            ),
        },
        "theorem": (
            "after compatible choices of the generator eta, K_n=c_n^*(eta) "
            "for every n in Z; intrinsically {+/-K_n}={+/-c_n^*(eta)}"
        ),
        "seiberg_witten_reformulation": (
            "Basic(X_n)={+/-c_n^*(eta)}, with unit coefficients"
        ),
        "invariant_consequence": (
            "marking ordinary Seiberg-Witten theory by the canonical "
            "classifying-space class supplies no stronger smooth invariant "
            "for this family"
        ),
        "scope": (
            "this is a negative result about one candidate smooth invariant; "
            "it neither constructs an unstabilized diffeomorphism nor proves "
            "that any two X_n are nondiffeomorphic"
        ),
    }


def _mms_zero_surgery_audit() -> dict[str, Any]:
    """Audit what ordinary MMS surgery formulas can still detect.

    The local gluing calculation and the Morgan--Mrowka--Szabo formula are
    source-locked geometric inputs.  The finite arithmetic below checks the
    consequence of the already established complete basic-class theorem: the
    coefficient of the common zero-surgery orbit sum is forced to vanish.
    It deliberately does not infer termwise vanishing in the zero-surgery
    manifold.
    """

    coefficients = tuple(range(-8, 9))
    meridian_slopes = tuple((1, coefficient) for coefficient in coefficients)
    if any(
        (left[0] + right[0], left[1] + right[1]) != (2, left_n + right_n)
        for left_n, left in zip(coefficients, meridian_slopes, strict=True)
        for right_n, right in zip(coefficients, meridian_slopes, strict=True)
    ):
        # This is merely a guard against accidentally changing the serialized
        # slope convention.  The actual composition is checked immediately
        # below on the shear parameter, not by adding primitive slopes.
        raise AssertionError("the fixed-complement slope serialization changed")

    # The ADK boundary shear phi_n acts by mu |-> mu+n*d and satisfies
    # phi_m phi_n=phi_(m+n).  Store its action on the ordered (mu,d) basis.
    shears: dict[int, IntegerMatrix] = {
        coefficient: ((1, 0), (coefficient, 1))
        for coefficient in coefficients
    }
    for left in coefficients:
        for right in coefficients:
            total = left + right
            if total not in shears:
                continue
            if _matrix_multiply(shears[left], shears[right]) != shears[total]:
                raise AssertionError("the Luttinger boundary shears stopped adding")

    # For a fixed relative characteristic class, MMS reads
    # SW(X_n)=SW(X_0)+n*S_Z.  The common-complement homology orientation need
    # not have been identified a priori with every symplectic homology
    # orientation.  For a canonical class we therefore use only |SW|=1.
    # Evaluating at n=+1 and n=-1 forces S_Z=0 regardless of those signs.  For
    # every other correspondence all three values are literally zero.
    arithmetic_rows: list[dict[str, Any]] = []
    for base_value in (-1, 1):
        candidates = [
            orbit_sum
            for orbit_sum in range(-4, 5)
            if all(abs(base_value + coefficient * orbit_sum) == 1 for coefficient in (-1, 1))
        ]
        if candidates != [0]:
            raise AssertionError("canonical MMS orbit-sum uniqueness changed")
        arithmetic_rows.append(
            {
                "case": "canonical up to the common homology-orientation sign",
                "SW_X_0": base_value,
                "tested_surgery_coefficients": [-1, 1],
                "required_absolute_filled_values": [1, 1],
                "allowed_zero_surgery_orbit_sums": candidates,
            }
        )
    nonbasic_candidates = [
        orbit_sum
        for orbit_sum in range(-4, 5)
        if all(coefficient * orbit_sum == 0 for coefficient in (-1, 1))
    ]
    if nonbasic_candidates != [0]:
        raise AssertionError("nonbasic MMS orbit-sum uniqueness changed")
    arithmetic_rows.append(
        {
            "case": "every noncanonical correspondence",
            "SW_X_0": 0,
            "tested_surgery_coefficients": [-1, 1],
            "required_filled_values": [0, 0],
            "allowed_zero_surgery_orbit_sums": nonbasic_candidates,
        }
    )

    return {
        "fixed_complement_family": {
            "base": "X_0 (zero exponent, not the zero-surgery filling)",
            "torus": "T=d x gamma in X_0",
            "surgery_curve": "d",
            "ADK_notation": "X_n=X_0(T,d,n)",
            "Dehn_surgery_notation": "X_n=(X_0)_(T,d)(1/n)",
            "boundary_slope": "mu_T+n*d",
            "zero_exponent_convention": (
                "n=0 is the original filling with meridian mu_T"
            ),
            "boundary_shear_matrices_on_mu_d": {
                str(coefficient): [list(row) for row in shears[coefficient]]
                for coefficient in coefficients
            },
            "composition_law": "phi_m composed with phi_n equals phi_(m+n)",
            "factorization_effect": (
                "the coefficient-n fibered Luttinger surgery partially "
                "conjugates the second Matsumoto block by d^n"
            ),
        },
        "zero_surgery": {
            "notation": "Z=(X_0)_(T,d)(0)",
            "filled_slope": "d",
            "homology": {
                "euler_characteristic": 12,
                "signature": -8,
                "b_1": 3,
                "b_2": 16,
                "b_2_plus": 4,
                "b_2_minus": 12,
            },
            "homology_reason": (
                "d is already nullhomologous in the complement, so zero "
                "surgery does not kill the meridional H_1 generator; torus "
                "surgery preserves e and signature"
            ),
            "core_torus": (
                "the zero-surgery core is homologically essential and its "
                "Poincare dual generates the ambiguity among extensions of "
                "one relative characteristic class"
            ),
        },
        "MMS_formula": (
            "SW_X_n(k_n)=SW_X_0(k)+n*sum_i SW_Z(k_Z+2i*PD[T_Z])"
        ),
        "complete_input_values": {
            "canonical_correspondence": {
                "absolute_SW_X_0(K_0)": 1,
                "absolute_SW_X_n(K_n)": 1,
            },
            "negative_canonical_correspondence": {
                "absolute_SW_X_0(-K_0)": 1,
                "absolute_SW_X_n(-K_n)": 1,
            },
            "every_other_correspondence": {
                "SW_X_0": 0,
                "SW_X_n": 0,
            },
            "completeness_reason": (
                "every integral filling X_n has basic-class set exactly "
                "{K_n,-K_n}, and the relative canonical class identifies "
                "the positive and negative canonical correspondences"
            ),
            "homology_orientation_note": (
                "MMS uses homology orientations induced from the common "
                "complement; using both coefficients +1 and -1 forces the "
                "orbit sum to vanish even if their signs relative to the "
                "symplectic homology orientations were not fixed in advance"
            ),
        },
        "arithmetic_replay": arithmetic_rows,
        "theorem": (
            "for every relative characteristic correspondence class, the "
            "MMS orbit sum sum_i SW_Z(k_Z+2i*PD[T_Z]) is zero"
        ),
        "strongest_consequence": (
            "the entire ordinary Morgan--Mrowka--Szabo contribution of the "
            "common zero surgery vanishes after summing along each core-"
            "torus orbit; therefore it cannot distinguish any X_n"
        ),
        "not_proved": [
            "the individual Seiberg-Witten invariants of Z vanish",
            "the Seiberg-Witten formal series of Z is zero",
            "nonzero terms cannot cancel within a core-torus orbit",
            "a relative Floer-theoretic invariant of the marked complement is constant",
        ],
        "scope": (
            "this closes the ordinary MMS orbit-sum route only; it proves "
            "neither diffeomorphism nor nondiffeomorphism of the X_n"
        ),
    }


def _audit() -> dict[str, Any]:
    gluing = matsumoto_gluing_audit_data()
    infinite = matsumoto_infinite_twist_audit_data()
    extension = matsumoto_extension_audit_data()
    if (
        extension["classification"] != "PROVED_E_EQUALS_Z"
        or extension["problem"]["proved_extension_subgroup"] != "E=Z"
    ):
        raise AssertionError("the Matsumoto pair-extension theorem disappeared")
    identity_sum_w2 = _identity_sum_w2_audit()
    seiberg_witten = _seiberg_witten_basic_class_audit()
    canonical_classifying = _canonical_classifying_class_audit(
        identity_sum_w2,
        seiberg_witten,
    )
    mms_zero_surgery = _mms_zero_surgery_audit()

    # Exclude a tempting but incorrect identification with the standard
    # Fintushel--Stern/Yun capped-page twisted double.  In that model the
    # separating boundary of the supported punctured-torus page is preserved
    # by the half-monodromy involution, so its Dehn twist commutes with that
    # involution.  The source-locked Matsumoto factors all commute with
    # J=B_0 B_1 B_2 c, but the actual conjugator d does not.  The independent
    # six-branch-point calculation also puts c and d in the two different
    # matching-normalizer orbits.  This only rules out the standard
    # fibration-preserving page identification; it says nothing about an
    # unknown ordinary diffeomorphism of the disk piece.
    centralizer_screen = gluing["torelli_stabilizer"][
        "factorwise_centralizer_invariant"
    ]
    source_centralizer_pattern = centralizer_screen["source_pattern"]
    if source_centralizer_pattern != [True] * 8:
        raise AssertionError("a Matsumoto source factor stopped commuting with J")
    separating_orbits = gluing["separating_curve_orbits"]
    source_c_orbit = separating_orbits["source_c"]["orbit"]
    targeted_d_orbit = separating_orbits["targeted_d"]["orbit"]
    if (source_c_orbit, targeted_d_orbit) != (
        "transversal",
        "nontransversal",
    ):
        raise AssertionError("the c/d separating-curve orbit distinction changed")
    exact_closed_checks = gluing["global_conjugation_obstruction"][
        "exact_closed_checks"
    ]
    d_commutes_with_half_monodromy = exact_closed_checks["d_commutes_with_J"]
    if d_commutes_with_half_monodromy:
        raise AssertionError("d started commuting with the Matsumoto half monodromy")

    quotient_map = gluing["torelli_stabilizer"]["fundamental_group_screen"][
        "quotient_map_to_Z2"
    ]
    regenerated_map = {
        f"x_{index + 1}": list(vector)
        for index, vector in enumerate(QUOTIENT_GENERATOR_IMAGES)
    }
    if quotient_map != regenerated_map:
        raise AssertionError("Matsumoto quotient map changed")

    vanishing_words = gluing["torelli_stabilizer"]["fundamental_group_screen"][
        "vanishing_curve_words"
    ]
    if any(quotient_image(tuple(word)) != (0, 0) for word in vanishing_words.values()):
        raise AssertionError("a Matsumoto vanishing curve survived in Z^2")
    d_image = quotient_image(D_CURVE_WORD)
    if d_image != (0, 0):
        raise AssertionError("the separating surgery slope survived in Z^2")
    lifted_d_curve = lift_even_orbifold_word(D_DOWNSTAIRS_ORBIFOLD_WORD)
    if lifted_d_curve.letters != D_CURVE_WORD:
        raise AssertionError("the separating surgery curve lift changed")
    pointed_total_is_identity = gluing["pointed_capping"]["factorization"][
        "pointed_total_is_identity"
    ]
    if not pointed_total_is_identity:
        raise AssertionError(
            "the capped Matsumoto block stopped being pointed-trivial"
        )

    # A sharper exact word identity isolates the only currently plausible
    # fixed-piece handle mechanism.  Put g=x_1 x_2^-1.  Then d is a conjugate
    # of the product-handle relator R followed by a conjugated negative B_0
    # relator and a positive B_0 relator.  This is a free-group identity only:
    # it does not assert that the corresponding bands form an embedded disk.
    g_word = (1, -2)
    conjugated_surface_relator = _free_reduce(
        (2, -1, *SURFACE_RELATOR_WORD, *g_word)
    )
    conjugated_negative_B0 = (2, -1, -2)
    positive_B0 = (1,)
    d_from_surface_and_B0 = _free_reduce(
        (
            *conjugated_surface_relator,
            *conjugated_negative_B0,
            *positive_B0,
        )
    )
    if d_from_surface_and_B0 != D_CURVE_WORD:
        raise AssertionError("the exact d/R/B_0 word identity changed")

    # Give the support of d and the three nonseparating Matsumoto factors as
    # exact laminations in the calibrated six-branch-point model.  Upstairs
    # d is a separating twist, so it descends to the square of the twist about
    # delta.  The cube (w_4 w_3)^3 is the single downstairs twist.
    sphere_model = FlipperSphereBraidModel(6)
    d_support_coordinates = (
        0,
        1,
        1,
        1,
        1,
        1,
        1,
        0,
        1,
        0,
        0,
        1,
    )
    source_c_support_coordinates = (
        0,
        0,
        1,
        1,
        0,
        1,
        1,
        1,
        0,
        1,
        0,
        0,
    )
    d_downstairs_single_twist = sphere_model.word(4, 3).power(3)
    d_downstairs_square = sphere_model.word(4, 3).power(6)
    source_c_downstairs_single_twist = sphere_model.word(2, 1).power(3)
    if not sphere_model.is_right_twist_about_coordinates(
        d_downstairs_single_twist,
        d_support_coordinates,
    ):
        raise AssertionError("the downstairs d support twist witness changed")
    if not sphere_model.is_right_twist_about_coordinates(
        d_downstairs_square,
        d_support_coordinates,
        power=2,
    ):
        raise AssertionError("the downstairs square representing d changed")
    if not sphere_model.is_right_twist_about_coordinates(
        source_c_downstairs_single_twist,
        source_c_support_coordinates,
    ):
        raise AssertionError("the downstairs source-c support witness changed")

    nonseparating_arc_coordinates: dict[str, tuple[int, ...]] = {}
    nonseparating_arc_intersections: dict[str, int] = {}
    for label, (conjugator, central_generator) in zip(
        ("B_0", "B_1", "B_2"),
        VANISHING_CONJUGATORS,
        strict=True,
    ):
        base_name = chr(ord("a") + central_generator - 1)
        conjugator_word = sphere_model.word(*conjugator)
        coordinates = sphere_model.image_lamination_coordinates(
            conjugator_word,
            base_name,
        )
        factor_word = sphere_model.word(
            *conjugator,
            central_generator,
            *(-letter for letter in reversed(conjugator)),
        )
        if not sphere_model.is_right_twist_about_coordinates(
            factor_word,
            coordinates,
            half_twist=True,
        ):
            raise AssertionError(f"the downstairs {label} arc witness changed")
        nonseparating_arc_coordinates[label] = coordinates
        nonseparating_arc_intersections[label] = (
            sphere_model.geometric_intersection_coordinates(
                coordinates,
                d_support_coordinates,
            )
        )
    if nonseparating_arc_intersections != {"B_0": 0, "B_1": 2, "B_2": 4}:
        raise AssertionError("the exact B_i/d intersection pattern changed")
    source_c_d_intersection = sphere_model.geometric_intersection_coordinates(
        source_c_support_coordinates,
        d_support_coordinates,
    )
    if source_c_d_intersection != 2:
        raise AssertionError("the exact c/d intersection changed")

    # The untwisted identity double carries a second, elliptic-surface
    # description.  The deck involution of the source double cover is the
    # Matsumoto half-monodromy J.  Its exact image of the d-support gives a
    # compact obstruction to patching that source involution across a
    # nonzero d-power gluing: the two downstairs supports intersect twice.
    # Hence they are distinct, and equality of nonzero Dehn-twist powers
    # cannot occur.  This is an obstruction to the *piecewise source deck
    # action*, not to an unrelated involution or elliptic fibration on the
    # resulting unmarked four-manifold.
    source_centralizer_elements = exact_closed_checks[
        "source_centralizer_elements"
    ]
    j_word_data = next(
        row["word"]
        for row in source_centralizer_elements
        if row["name"] == "J"
    )
    j_word = sphere_model.decode(j_word_data)
    j_d_support_coordinates = (
        sphere_model.image_lamination_coordinates_from_coordinates(
            j_word,
            d_support_coordinates,
        )
    )
    j_d_support_intersection = sphere_model.geometric_intersection_coordinates(
        d_support_coordinates,
        j_d_support_coordinates,
    )
    if j_d_support_intersection != 2:
        raise AssertionError("the exact d/J(d) support intersection changed")
    if j_d_support_coordinates == d_support_coordinates:
        raise AssertionError("J unexpectedly started preserving the d support")

    identity_sum_elliptic_model = {
        "source_model": {
            "name": "M(1,1)",
            "resolved_total_space": "(S^2 x T^2)#4 CPbar^2",
            "quotient": "T^2 x S^2",
            "branch_components": {
                "horizontal_T2": 2,
                "vertical_S2": 2,
                "normal_crossings": 4,
            },
            "horizontal_fiber": (
                "the genus-two double cover of T^2 branched at two points"
            ),
            "deck_involution": "J=B_0 B_1 B_2 c",
        },
        "identity_double": {
            "construction": (
                "glue the two quotient S^2-disks fiberwise while pairing "
                "the two vertical branch components; the two horizontal "
                "branch pairs concatenate to four components"
            ),
            "quotient": "T^2 x S^2",
            "branch_components": {
                "horizontal_T2": 4,
                "vertical_S2": 2,
                "normal_crossings": 8,
            },
            "generic_fiber": (
                "double cover of S^2 branched at four points, hence T^2"
            ),
            "singular_fibers": {"Kodaira_type_I0_star": 2},
            "resolved_total_space": "E(1,1)",
            "invariants": {
                "euler_characteristic": 12,
                "signature": -8,
                "fundamental_group": "Z^2",
                "holomorphic_euler_characteristic": 1,
            },
            "conclusion": (
                "X_0 is diffeomorphic to the standard relatively minimal "
                "elliptic surface E(1,1) over T^2"
            ),
        },
        "nonzero_power_patch_obstruction": {
            "d_support_lamination_coordinates": list(d_support_coordinates),
            "J_d_support_lamination_coordinates": list(
                j_d_support_coordinates
            ),
            "downstairs_geometric_intersection": j_d_support_intersection,
            "all_nonzero_powers": (
                "if d^k commuted with J for k nonzero, then the nonzero "
                "powers of the twists about delta and J(delta) would be "
                "equal; equality of nonzero twist powers forces equal "
                "support curves, contradicted by intersection two"
            ),
            "piecewise_deck_candidates": {
                "full_source_monodromy_centralizer": ["1", "J", "D", "J D"],
                "elliptic_involutions_with_torus_quotient": ["J", "J D"],
                "central_hyperelliptic_involution_with_sphere_quotient": "D",
                "homology_traces": {"J": 0, "D": -4, "J D": 0},
            },
            "full_piecewise_deck_scope": (
                "C_Gamma2(H)={1,J,D,JD}; J and JD are the two elliptic "
                "involutions and D is central hyperelliptic. Since d is "
                "Torelli, homology also prevents conjugating J to JD. "
                "Thus no elliptic deck involutions of the two standard "
                "Matsumoto pieces patch across d^k for k nonzero"
            ),
            "proved_conclusion": (
                "the source elliptic double-cover structure patches for "
                "the literal d^k gluing exactly when k=0"
            ),
            "not_proved": [
                "X_k admits no other genus-one fibration",
                "X_k admits no unrelated smooth involution",
                "X_k is not diffeomorphic to E(1,1)",
                "the unstabilized X_k are mutually nondiffeomorphic",
            ],
        },
    }

    # The most obvious full-pair obstruction from the extendible-mapping-class
    # literature is unavailable for two independent reasons.  In the ruled
    # model Y=(S^2 x T^2)#4 CPbar^2, use the ordered mod-two basis
    # (A,B,E_1,...,E_4), where A={pt}xT^2 and B=S^2x{pt}.  The product is spin,
    # so PD(w_2(Y)) is the sum of the four exceptional classes, whereas the
    # Matsumoto fiber is 2A+B-E_1-...-E_4.  Their difference is B mod two.
    # Moreover H_1(Y;Z_2) has rank two.  Thus the characteristic/H_1=0
    # hypotheses used to define the Lawande--Saha Rokhlin form do not hold.
    # Even on an embedding for which such a homological quadratic refinement
    # is available, the separating twist d acts trivially on H_1(Sigma_2;Z_2),
    # so that refinement cannot detect its powers.
    ruled_pair_basis = ("A", "B", "E_1", "E_2", "E_3", "E_4")
    ruled_pair_intersection_form = (
        (0, 1, 0, 0, 0, 0),
        (1, 0, 0, 0, 0, 0),
        (0, 0, -1, 0, 0, 0),
        (0, 0, 0, -1, 0, 0),
        (0, 0, 0, 0, -1, 0),
        (0, 0, 0, 0, 0, -1),
    )
    matsumoto_fiber_class = (2, 1, -1, -1, -1, -1)
    matsumoto_fiber_mod_two = tuple(
        coefficient % 2 for coefficient in matsumoto_fiber_class
    )
    ruled_pair_w2_dual_mod_two = (0, 0, 1, 1, 1, 1)
    if matsumoto_fiber_mod_two != (0, 1, 1, 1, 1, 1):
        raise AssertionError("the Matsumoto fiber mod-two class changed")
    if tuple(
        sum(
            ruled_pair_intersection_form[row][column]
            * ruled_pair_w2_dual_mod_two[column]
            for column in range(len(ruled_pair_basis))
        )
        % 2
        for row in range(len(ruled_pair_basis))
    ) != tuple(
        ruled_pair_intersection_form[row][row] % 2
        for row in range(len(ruled_pair_basis))
    ):
        raise AssertionError("the ruled-pair w_2 characteristic vector changed")
    if matsumoto_fiber_mod_two == ruled_pair_w2_dual_mod_two:
        raise AssertionError("the Matsumoto fiber unexpectedly became characteristic")
    full_pair_extension_literature_screen = {
        "ambient_pair": {
            "manifold": "Y=(S^2 x T^2)#4 CPbar^2",
            "ordered_H2_basis": list(ruled_pair_basis),
            "intersection_form": [list(row) for row in ruled_pair_intersection_form],
            "fiber_class": list(matsumoto_fiber_class),
            "fiber_class_mod_two": list(matsumoto_fiber_mod_two),
            "PD_w2_mod_two": list(ruled_pair_w2_dual_mod_two),
            "witness_to_noncharacteristic": (
                "[Sigma].A=1 mod 2 while A.A=0 mod 2"
            ),
            "H1_mod_two_rank": 2,
        },
        "lawande_saha_hypothesis_audit": {
            "required_for_the_Rokhlin_form_used_there": [
                "the surface embedding is characteristic",
                "H_1(Y;Z_2)=0",
            ],
            "observed": [
                "[Sigma] differs from PD(w_2(Y)) by B mod 2",
                "H_1(Y;Z_2)=(Z_2)^2",
            ],
            "conclusion": (
                "the paper's Rokhlin-quadratic-form obstruction cannot be "
                "applied to this closed Matsumoto fiber embedding"
            ),
        },
        "independent_torelli_limit": {
            "support_type": "d is a separating Dehn twist",
            "homology_action": "d^n acts identically on H_1(Sigma_2;Z_2)",
            "conclusion": (
                "a quadratic refinement whose obstruction only records the "
                "mod-two homology action cannot distinguish any d^n"
            ),
        },
        "exterior_group_peripheral_screen": {
            "exterior": "Y^circ=Y\\nu(Sigma)",
            "fundamental_group": "Z^2",
            "surface_generator_images": [
                list(image) for image in QUOTIENT_GENERATOR_IMAGES
            ],
            "fiber_meridian_image": [0, 0],
            "fiber_meridian_reason": (
                "a (-1)-section becomes a properly embedded disk in the "
                "fiber exterior and bounds the normal meridian"
            ),
            "d_induced_surface_generator_images": [
                list(image) for image in QUOTIENT_GENERATOR_IMAGES
            ],
            "conclusion": (
                "precomposition of the boundary inclusion by d^n leaves "
                "the full peripheral homomorphism to pi_1(Y^circ)=Z^2 "
                "unchanged for every n"
            ),
            "scope": (
                "the exterior group and its peripheral inclusion therefore "
                "give no extension obstruction; this does not construct an "
                "ambient extension and does not exhaust smooth peripheral "
                "data"
            ),
        },
        "relative_laurent_chain_screen": {
            "coefficient_ring": "Z[u^+/-1,v^+/-1]",
            "d_Fox_power_law": (
                "J_left(d^n)=I+n*N_left and "
                "J_right(d^n)=I+n*N_right for every n in Z"
            ),
            "nilpotence": "N_left^2=N_right^2=0",
            "homotopy_intersection_identity": (
                "J_left(d^n)*H*transpose(J_right(d^n))=H"
            ),
            "Matsumoto_relator_transition": (
                "A*J_left(d^n)=(I+n*M)*A with M^2=0"
            ),
            "algebraic_conclusion": (
                "d^n preserves the encoded Z[Z^2] surface homotopy-"
                "intersection pairing and carries the Matsumoto relator "
                "module to itself by a Laurent-unimodular transition"
            ),
            "smooth_gap": (
                "the fixed-handlebody framing-parity theorem prevents "
                "promoting this particular chain equivalence to a sequence "
                "of framed 2-handle slides; no ambient diffeomorphism follows"
            ),
        },
        "scope": (
            "This closes only the Rokhlin-quadratic-form obstruction route. "
            "It neither proves nor disproves that d^n extends over the full "
            "ruled pair (Y,Sigma), and it does not decide the unstabilized "
            "diffeomorphism type of X_n."
        ),
    }

    adjacent_twisted_self_sum_comparison = {
        "ozbagci_stipsicz_family": {
            "factorization_shape": "F F^(h^n)",
            "conjugator": "h=D(a_2), a nonseparating Dehn twist",
            "fundamental_group": "Z direct_sum Z_n",
            "source_result": (
                "the source presentation reduces to "
                "<a_2,b_2 | [a_2,b_2],a_2^n>"
            ),
        },
        "present_family": {
            "factorization_shape": "F F^(d^n)",
            "conjugator": "d is a separating Torelli Dehn twist",
            "fundamental_group": "Z^2 for every n",
        },
        "conclusion": (
            "the Ozbagci--Stipsicz noncomplex twisted self-sums are not "
            "members of the present fixed-pi_1 Torelli family, so their "
            "complex-surface obstruction does not decide X_n"
        ),
    }

    fox_rows = {
        label: fox_row_in_ZZ2(tuple(word))
        for label, word in vanishing_words.items()
    }
    fox_rows["d"] = fox_row_in_ZZ2(D_CURVE_WORD)
    fox_rows["surface_R"] = fox_row_in_ZZ2(SURFACE_RELATOR_WORD)
    relation_rows = (fox_rows["B_0"], fox_rows["B_1"], fox_rows["B_2"])
    c_coefficients = (
        _laurent_monomial(-1, 1),
        _laurent_monomial(-1, 1, coefficient=-1),
        _laurent_monomial(0, 0),
    )
    d_coefficients = (
        _laurent_add(_laurent_monomial(0, 1), _laurent_monomial(0, 0)),
        _laurent_add(
            _laurent_monomial(2, 0, coefficient=-1),
            _laurent_monomial(0, 1, coefficient=-1),
        ),
        _laurent_add(_laurent_monomial(2, 0), _laurent_monomial(1, 0)),
    )
    if _laurent_row_combination(c_coefficients, relation_rows) != fox_rows["c"]:
        raise AssertionError("the exact c Fox-row identity changed")
    if _laurent_row_combination(d_coefficients, relation_rows) != fox_rows["d"]:
        raise AssertionError("the exact d Fox-row identity changed")

    c_augmentations = tuple(_laurent_augmentation(item) for item in c_coefficients)
    d_augmentations = tuple(_laurent_augmentation(item) for item in d_coefficients)
    if c_augmentations != (1, -1, 1):
        raise AssertionError("the c relation-module augmentation changed")
    if d_augmentations != (2, -2, 2):
        raise AssertionError("the d relation-module augmentation changed")

    # To turn the existing c-handle into the displayed d candidate, subtract
    # the c coefficients from the d coefficients and retain the c-core once.
    # All four source handles are Lefschetz handles, with odd (-1 relative
    # surface) framing.  Modulo two, the square of a handle combination is the
    # sum of its core coefficients because every cross term occurs twice.
    # This audits only this explicit candidate, not every possible framed disk
    # or ordinary diffeomorphism extension.
    d_from_c_core_coefficients = (
        *(
            d_value - c_value
            for d_value, c_value in zip(
                d_augmentations, c_augmentations, strict=True
            )
        ),
        1,
    )
    d_from_c_framing_parity = sum(d_from_c_core_coefficients) % 2
    if d_from_c_core_coefficients != (1, -1, 1, 1):
        raise AssertionError("the d-from-c handle-core vector changed")
    if d_from_c_framing_parity != 0:
        raise AssertionError("the d-from-c framing parity changed")

    # Close the entire fixed-1-handlebody relation-module branch.  A
    # Matsumoto disk piece has two copies of each vanishing handle and the
    # even product-framed surface-relation handle R.  First work with one copy
    # of each label.  A different whisker can multiply a duplicate Fox column
    # by a Laurent group unit, but absorbing that unit into its coefficient
    # does not change augmentation parity.
    one = _laurent_monomial(0, 0)
    u = _laurent_monomial(1, 0)
    v = _laurent_monomial(0, 1)
    v_over_u = _laurent_monomial(-1, 1)
    unique_disk_piece_rows = (
        fox_rows["B_0"],
        fox_rows["B_1"],
        fox_rows["B_2"],
        fox_rows["c"],
        fox_rows["surface_R"],
    )
    c_syzygy = (
        _laurent_negate(v_over_u),
        v_over_u,
        _laurent_monomial(0, 0, coefficient=-1),
        one,
        {},
    )
    surface_syzygy = (
        _laurent_negate(_laurent_add(one, v_over_u)),
        _laurent_add(u, v_over_u),
        _laurent_negate(_laurent_add(u, one)),
        {},
        one,
    )
    zero_fox_row: tuple[Laurent, ...] = ({}, {}, {}, {})
    if (
        _laurent_row_combination(c_syzygy, unique_disk_piece_rows)
        != zero_fox_row
    ):
        raise AssertionError("the c Fox syzygy changed")
    if (
        _laurent_row_combination(surface_syzygy, unique_disk_piece_rows)
        != zero_fox_row
    ):
        raise AssertionError("the surface-relator Fox syzygy changed")

    # The (rows 0,1,3) minor of the B_0,B_1,B_2 columns is 1-v^-1,
    # which is nonzero in the Laurent domain.  Hence those three columns are
    # independent over its fraction field.  Since the displayed syzygies have
    # unit c- and R-coordinates, respectively, they generate the full kernel
    # already over the Laurent ring.
    independence_minor = _laurent_add(
        _laurent_multiply(fox_rows["B_1"][1], fox_rows["B_2"][3]),
        _laurent_negate(
            _laurent_multiply(fox_rows["B_2"][1], fox_rows["B_1"][3])
        ),
    )
    expected_independence_minor = _laurent_add(
        one,
        _laurent_monomial(0, -1, coefficient=-1),
    )
    if independence_minor != expected_independence_minor:
        raise AssertionError("the disk-piece independence minor changed")

    # A particularly small solution of boundary(a)=Fox(d) uses only B_0 and
    # the surface handle: Fox(d)=(1-u)Fox(B_0)+u Fox(R).
    d_disk_piece_particular = (
        _laurent_add(one, _laurent_monomial(1, 0, coefficient=-1)),
        {},
        {},
        {},
        u,
    )
    if (
        _laurent_row_combination(
            d_disk_piece_particular,
            unique_disk_piece_rows,
        )
        != fox_rows["d"]
    ):
        raise AssertionError("the full disk-piece d solution changed")

    # The first four handles are odd Lefschetz handles; R is even.  The
    # particular solution and both full-kernel generators have even parity.
    # Therefore every solution, including one using all eight duplicate
    # Lefschetz handles, has even framing parity.
    disk_piece_parity_functionals = tuple(
        sum(_laurent_augmentation(coefficient) for coefficient in vector[:4])
        for vector in (
            d_disk_piece_particular,
            c_syzygy,
            surface_syzygy,
        )
    )
    if tuple(value % 2 for value in disk_piece_parity_functionals) != (0, 0, 0):
        raise AssertionError("the full disk-piece parity obstruction changed")

    # Keep the two occurrences of every Matsumoto vanishing handle instead of
    # aggregating them.  With common whiskers the full C_2 -> C_1 boundary has
    # the nine columns below.  Four duplicate-difference cycles, together
    # with the two lifted syzygies above, give an explicit six-element basis
    # of its kernel.
    full_disk_piece_rows = (
        fox_rows["B_0"],
        fox_rows["B_1"],
        fox_rows["B_2"],
        fox_rows["c"],
        fox_rows["B_0"],
        fox_rows["B_1"],
        fox_rows["B_2"],
        fox_rows["c"],
        fox_rows["surface_R"],
    )
    minus_one = _laurent_monomial(0, 0, coefficient=-1)
    duplicate_syzygies: dict[str, tuple[Laurent, ...]] = {
        "B_0_difference": (one, {}, {}, {}, minus_one, {}, {}, {}, {}),
        "B_1_difference": ({}, one, {}, {}, {}, minus_one, {}, {}, {}),
        "B_2_difference": ({}, {}, one, {}, {}, {}, minus_one, {}, {}),
        "c_difference": ({}, {}, {}, one, {}, {}, {}, minus_one, {}),
    }
    lifted_c_syzygy = (*c_syzygy[:4], {}, {}, {}, {}, {})
    lifted_surface_syzygy = (
        *surface_syzygy[:4],
        {},
        {},
        {},
        {},
        surface_syzygy[4],
    )
    full_disk_piece_kernel_basis = {
        **duplicate_syzygies,
        "c_syzygy": lifted_c_syzygy,
        "surface_syzygy": lifted_surface_syzygy,
    }
    if any(
        _laurent_row_combination(vector, full_disk_piece_rows) != zero_fox_row
        for vector in full_disk_piece_kernel_basis.values()
    ):
        raise AssertionError("a full disk-piece kernel generator changed")

    # Completeness and freeness do not require a Gröbner-basis inference.
    # The three coordinate vectors on the first B_0,B_1,B_2 handles, followed
    # by the six displayed cycles, form a Laurent-module basis of C_2.  Indeed
    # the four second-copy coordinates recover the duplicate coefficients,
    # the R coordinate recovers the surface-syzygy coefficient, and the sum
    # of the two c coordinates recovers the c-syzygy coefficient.  The three
    # remaining coefficients are then recovered in the first B coordinates.
    # In this basis the boundary is [Fox(B_0) Fox(B_1) Fox(B_2) 0 ... 0].
    # The same nonzero minor used above proves those first three columns are
    # independent, hence the displayed six cycles are the entire kernel.
    if tuple(len(vector) for vector in full_disk_piece_kernel_basis.values()) != (
        9,
    ) * 6:
        raise AssertionError("the full disk-piece kernel basis dimensions changed")
    if tuple(
        _laurent_augmentation(full_disk_piece_kernel_basis[label][index])
        for label, index in (
            ("B_0_difference", 4),
            ("B_1_difference", 5),
            ("B_2_difference", 6),
            ("c_difference", 7),
            ("surface_syzygy", 8),
            ("c_syzygy", 3),
        )
    ) != (-1, -1, -1, -1, 1, 1):
        raise AssertionError("the full disk-piece basis pivots changed")

    # Compute the exact formal equivariant thimble sublattice for the
    # identity self-sum.  Massuyeau--Turaev's homotopy-intersection pairing
    # supplies the deck labels for intersections of lifted vanishing curves;
    # the ordered upper-triangular thimble convention is Auroux's.  The
    # product-framed surface handle R has zero diagonal and pairs trivially
    # with every vanishing curve here.
    ordered_thimble_labels = ("B_0", "B_1", "B_2", "c") * 4
    ordered_thimble_words = tuple(
        tuple(vanishing_words[label]) for label in ordered_thimble_labels
    )
    for left_word in ordered_thimble_words:
        for right_word in ordered_thimble_words:
            weak_skew_sum = _laurent_add(
                homotopy_intersection_in_ZZ2(left_word, right_word),
                _laurent_involution(
                    homotopy_intersection_in_ZZ2(right_word, left_word)
                ),
            )
            if weak_skew_sum:
                raise AssertionError(
                    "the quotient homotopy pairing stopped being skew-Hermitian"
                )
    if any(
        homotopy_intersection_in_ZZ2(SURFACE_RELATOR_WORD, word)
        or homotopy_intersection_in_ZZ2(word, SURFACE_RELATOR_WORD)
        for word in ordered_thimble_words
    ):
        raise AssertionError("the surface handle acquired a thimble pairing")

    formal_handle_count = 17
    thimble_pairing_rows: list[list[Laurent]] = [
        [{} for _ in range(formal_handle_count)]
        for _ in range(formal_handle_count)
    ]
    for left_index, left_word in enumerate(ordered_thimble_words):
        thimble_pairing_rows[left_index][left_index] = minus_one
        for right_index in range(left_index + 1, len(ordered_thimble_words)):
            thimble_pairing_rows[left_index][right_index] = (
                homotopy_intersection_in_ZZ2(
                    left_word,
                    ordered_thimble_words[right_index],
                )
            )
    thimble_pairing: LaurentMatrix = tuple(
        tuple(row) for row in thimble_pairing_rows
    )
    first_block_ordered_thimble_form = tuple(
        tuple(
            _laurent_augmentation(thimble_pairing[row][column])
            for column in range(4)
        )
        for row in range(4)
    )
    expected_first_block_ordered_thimble_form = (
        (-1, -2, -2, 0),
        (0, -1, -2, 0),
        (0, 0, -1, 0),
        (0, 0, 0, -1),
    )
    if (
        first_block_ordered_thimble_form
        != expected_first_block_ordered_thimble_form
    ):
        raise AssertionError("the first-block ordered thimble form changed")
    displayed_d_core_self_value = sum(
        d_from_c_core_coefficients[row]
        * first_block_ordered_thimble_form[row][column]
        * d_from_c_core_coefficients[column]
        for row in range(4)
        for column in range(4)
    )
    if displayed_d_core_self_value != -2:
        raise AssertionError("the displayed d-core self-value changed")

    def relative_thimble_pairing(
        left: tuple[Laurent, ...],
        right: tuple[Laurent, ...],
    ) -> Laurent:
        if len(left) != formal_handle_count or len(right) != formal_handle_count:
            raise ValueError("relative thimble vector has the wrong length")
        value: Laurent = {}
        for row, left_coefficient in enumerate(left):
            if not left_coefficient:
                continue
            for column, right_coefficient in enumerate(right):
                if not right_coefficient or not thimble_pairing[row][column]:
                    continue
                value = _laurent_add(
                    value,
                    _laurent_multiply(
                        _laurent_multiply(
                            left_coefficient,
                            thimble_pairing[row][column],
                        ),
                        _laurent_involution(right_coefficient),
                    ),
                )
        return value

    def add_scaled_relative_vector(
        base: tuple[Laurent, ...],
        coefficient: Laurent,
        vector: tuple[Laurent, ...],
    ) -> tuple[Laurent, ...]:
        return tuple(
            _laurent_add(entry, _laurent_multiply(coefficient, adjustment))
            for entry, adjustment in zip(base, vector, strict=True)
        )

    # Split the particular solution (1-u)B_0+uR across the two actual B_0
    # handles.  Subtracting their duplicate-difference sphere makes its
    # ordinary augmentation square zero, but the full equivariant self-value
    # remains -2+u+u^-1.  Thus the apparent ordinary zero is cancellation
    # between deck translates, not an embedded planar-disk certificate.
    split_d_particular_list: list[Laurent] = [
        {} for _ in range(formal_handle_count)
    ]
    split_d_particular_list[0] = one
    split_d_particular_list[4] = _laurent_negate(u)
    split_d_particular_list[16] = u
    split_d_particular = tuple(split_d_particular_list)

    embedded_disk_piece_kernel: dict[str, tuple[Laurent, ...]] = {}
    for label, vector in full_disk_piece_kernel_basis.items():
        lifted = [{} for _ in range(formal_handle_count)]
        for index in range(8):
            lifted[index] = vector[index]
        lifted[16] = vector[8]
        embedded_disk_piece_kernel[label] = tuple(lifted)

    relative_boundary_rows = (
        *(fox_rows[label] for label in ordered_thimble_labels),
        fox_rows["surface_R"],
    )
    if (
        _laurent_row_combination(split_d_particular, relative_boundary_rows)
        != fox_rows["d"]
    ):
        raise AssertionError("the split d particular solution changed")
    split_d_self_pairing = relative_thimble_pairing(
        split_d_particular,
        split_d_particular,
    )
    if split_d_self_pairing != {(0, 0): -2}:
        raise AssertionError("the split d particular self-pairing changed")
    planar_candidate = add_scaled_relative_vector(
        split_d_particular,
        minus_one,
        embedded_disk_piece_kernel["B_0_difference"],
    )
    planar_candidate_self_pairing = relative_thimble_pairing(
        planar_candidate,
        planar_candidate,
    )
    expected_planar_candidate_self_pairing = {
        (-1, 0): 1,
        (0, 0): -2,
        (1, 0): 1,
    }
    if planar_candidate_self_pairing != expected_planar_candidate_self_pairing:
        raise AssertionError("the equivariant planar-candidate screen changed")
    if _laurent_augmentation(planar_candidate_self_pairing) != 0:
        raise AssertionError("the planar candidate stopped having ordinary square zero")

    kernel_labels = tuple(embedded_disk_piece_kernel)
    kernel_vectors = tuple(
        embedded_disk_piece_kernel[label] for label in kernel_labels
    )
    search_vectors = (split_d_particular, *kernel_vectors)
    search_gram = tuple(
        tuple(relative_thimble_pairing(left, right) for right in search_vectors)
        for left in search_vectors
    )

    # The six closed-cycle generators carry more exact information than the
    # bounded affine searches below.  Their Hermitian form has rank four over
    # the Laurent fraction field and is negative semidefinite at every unitary
    # character.  This makes every exactly isotropic Laurent vector radical.
    # The first-order mod-two equations at (u,v)=(1,1) then force even
    # augmentation on the B_0 duplicate coefficient.  Geometrically, this is
    # a fixed-handlebody obstruction to a square-zero cuff using one primitive
    # B_0 matching pair; it is not a theorem about arbitrary embedded cuffs.
    kernel_gram: LaurentMatrix = tuple(
        tuple(search_gram[row][column] for column in range(1, 7))
        for row in range(1, 7)
    )

    u_inverse = _laurent_monomial(-1, 0)
    u_minus_one = _laurent_add(u, minus_one)
    u_minus_v = _laurent_add(u, _laurent_negate(v))
    u_squared = _laurent_multiply(u, u)
    v_plus_one = _laurent_add(v, one)
    u_plus_v = _laurent_add(u, v)
    radical_vector_1: tuple[Laurent, ...] = (
        _laurent_multiply(u, u_minus_v),
        _laurent_add(v, _laurent_negate(u_squared)),
        _laurent_multiply(v, u_minus_one),
        {},
        {},
        {},
    )
    radical_vector_2: tuple[Laurent, ...] = (
        _laurent_negate(_laurent_multiply(u, v_plus_one)),
        u_plus_v,
        {},
        _laurent_multiply(v, u_minus_one),
        {},
        {},
    )

    def kernel_gram_action(vector: tuple[Laurent, ...]) -> tuple[Laurent, ...]:
        if len(vector) != 6:
            raise ValueError("kernel Gram vectors must have length six")
        return tuple(
            _laurent_sum_products(kernel_gram[row], vector)
            for row in range(6)
        )

    if kernel_gram_action(radical_vector_1) != ({},) * 6:
        raise AssertionError("the first exact kernel-form radical changed")
    if kernel_gram_action(radical_vector_2) != ({},) * 6:
        raise AssertionError("the second exact kernel-form radical changed")

    # The rows 2 and 3 of these two vectors have determinant
    # v^2 (u-1)^2, proving independence over the fraction field.
    radical_independence_minor = _laurent_multiply(
        _laurent_multiply(v, v),
        _laurent_multiply(u_minus_one, u_minus_one),
    )
    actual_radical_independence_minor = _laurent_add(
        _laurent_multiply(radical_vector_1[2], radical_vector_2[3]),
        _laurent_negate(
            _laurent_multiply(radical_vector_1[3], radical_vector_2[2])
        ),
    )
    if actual_radical_independence_minor != radical_independence_minor:
        raise AssertionError("the radical independence minor changed")

    # Generic rank four implies that every 5-by-5 minor vanishes.  Check this
    # directly so specialization cannot silently acquire rank five.
    five_subsets = tuple(combinations(range(6), 5))
    if any(
        _laurent_determinant(
            tuple(
                tuple(kernel_gram[row][column] for column in columns)
                for row in rows
            )
        )
        for rows in five_subsets
        for columns in five_subsets
    ):
        raise AssertionError("a five-by-five kernel-form minor became nonzero")

    unitary_minus_minor = _laurent_add(
        _laurent_add(
            _laurent_monomial(0, 0, coefficient=2),
            _laurent_negate(u),
        ),
        _laurent_negate(u_inverse),
    )
    unitary_plus_minor = _laurent_add(
        _laurent_add(
            _laurent_monomial(0, 0, coefficient=2),
            u,
        ),
        u_inverse,
    )

    def principal_determinants(indices: tuple[int, ...]) -> tuple[Laurent, ...]:
        return tuple(
            _laurent_determinant(
                tuple(
                    tuple(kernel_gram[row][column] for column in indices[:size])
                    for row in indices[:size]
                )
            )
            for size in range(1, len(indices) + 1)
        )

    negative_block_away_from_u_one = principal_determinants((0, 1, 4, 5))
    negative_block_at_u_one = principal_determinants((2, 3, 4, 5))
    if negative_block_away_from_u_one != (
        _laurent_monomial(0, 0, coefficient=-2),
        unitary_minus_minor,
        _laurent_negate(unitary_minus_minor),
        unitary_minus_minor,
    ):
        raise AssertionError("the first unitary negativity block changed")
    if negative_block_at_u_one != (
        _laurent_monomial(0, 0, coefficient=-2),
        unitary_plus_minor,
        _laurent_negate(unitary_plus_minor),
        unitary_plus_minor,
    ):
        raise AssertionError("the second unitary negativity block changed")

    def gram_self(coefficients: tuple[Laurent, ...]) -> Laurent:
        value: Laurent = {}
        for row, left_coefficient in enumerate(coefficients):
            if not left_coefficient:
                continue
            for column, right_coefficient in enumerate(coefficients):
                if not right_coefficient or not search_gram[row][column]:
                    continue
                value = _laurent_add(
                    value,
                    _laurent_multiply(
                        _laurent_multiply(
                            left_coefficient,
                            search_gram[row][column],
                        ),
                        _laurent_involution(right_coefficient),
                    ),
                )
        return value

    constant_adjustments_checked = 0
    constant_zero_witnesses = 0
    for integer_coefficients in product(range(-2, 3), repeat=len(kernel_vectors)):
        coefficients = (
            one,
            *(
                _laurent_monomial(0, 0, coefficient=value) if value else {}
                for value in integer_coefficients
            ),
        )
        constant_adjustments_checked += 1
        if not gram_self(coefficients):
            constant_zero_witnesses += 1
    if (constant_adjustments_checked, constant_zero_witnesses) != (15625, 0):
        raise AssertionError("the bounded constant-kernel screen changed")

    one_monomial_adjustments_checked = 0
    one_monomial_zero_witnesses = 0
    for kernel_index in range(len(kernel_vectors)):
        for u_exponent in range(-6, 7):
            for v_exponent in range(-6, 7):
                for sign in (-1, 1):
                    coefficients_list: list[Laurent] = [
                        one,
                        *({} for _ in kernel_vectors),
                    ]
                    coefficients_list[kernel_index + 1] = _laurent_monomial(
                        u_exponent,
                        v_exponent,
                        coefficient=sign,
                    )
                    one_monomial_adjustments_checked += 1
                    if not gram_self(tuple(coefficients_list)):
                        one_monomial_zero_witnesses += 1
    if (one_monomial_adjustments_checked, one_monomial_zero_witnesses) != (
        2028,
        0,
    ):
        raise AssertionError("the bounded one-monomial kernel screen changed")

    monomial_options: tuple[tuple[int, int, int] | None, ...] = (
        None,
        *(
            (u_exponent, v_exponent, sign)
            for u_exponent in range(-2, 3)
            for v_exponent in range(-2, 3)
            for sign in (-1, 1)
        ),
    )
    ordinary_zero_duplicate_adjustments_checked = 0
    equivariant_zero_witnesses = 0
    for options in product(monomial_options, repeat=3):
        if sum(0 if option is None else option[2] for option in options) != -1:
            continue
        coefficients_list = [one, *({} for _ in kernel_vectors)]
        for kernel_index, option in enumerate(options):
            if option is not None:
                coefficients_list[kernel_index + 1] = _laurent_monomial(
                    option[0],
                    option[1],
                    coefficient=option[2],
                )
        ordinary_zero_duplicate_adjustments_checked += 1
        if not gram_self(tuple(coefficients_list)):
            equivariant_zero_witnesses += 1
    if (
        ordinary_zero_duplicate_adjustments_checked,
        equivariant_zero_witnesses,
    ) != (46950, 0):
        raise AssertionError("the bounded duplicate-monomial screen changed")

    formal_cycle_basis: dict[str, tuple[Laurent, ...]] = {}
    for block in range(1, 4):
        for factor_index, label in enumerate(("B_0", "B_1", "B_2", "c")):
            vector = [{} for _ in range(formal_handle_count)]
            vector[factor_index] = one
            vector[4 * block + factor_index] = minus_one
            formal_cycle_basis[f"{label}_block_{block}_difference"] = tuple(vector)
    formal_c_syzygy = [{} for _ in range(formal_handle_count)]
    formal_surface_syzygy = [{} for _ in range(formal_handle_count)]
    for index, coefficient in enumerate(c_syzygy[:4]):
        formal_c_syzygy[index] = coefficient
    for index, coefficient in enumerate(surface_syzygy[:4]):
        formal_surface_syzygy[index] = coefficient
    formal_surface_syzygy[16] = surface_syzygy[4]
    formal_cycle_basis["c_syzygy"] = tuple(formal_c_syzygy)
    formal_cycle_basis["surface_syzygy"] = tuple(formal_surface_syzygy)

    full_identity_rows = (
        *(fox_rows[label] for label in ordered_thimble_labels),
        fox_rows["surface_R"],
    )
    if any(
        _laurent_row_combination(vector, full_identity_rows) != zero_fox_row
        for vector in formal_cycle_basis.values()
    ):
        raise AssertionError("a formal identity-sum cycle acquired boundary")

    cycle_columns = tuple(formal_cycle_basis.values())
    cycle_matrix: LaurentMatrix = tuple(
        tuple(column[row] for column in cycle_columns)
        for row in range(formal_handle_count)
    )
    conjugate_cycle_matrix: LaurentMatrix = tuple(
        tuple(_laurent_involution(entry) for entry in row)
        for row in cycle_matrix
    )
    formal_thimble_form = _laurent_matrix_multiply(
        _laurent_matrix_multiply(
            _laurent_matrix_transpose(cycle_matrix),
            thimble_pairing,
        ),
        conjugate_cycle_matrix,
    )
    if any(
        _laurent_add(
            formal_thimble_form[row][column],
            _laurent_negate(
                _laurent_involution(formal_thimble_form[column][row])
            ),
        )
        for row in range(len(formal_thimble_form))
        for column in range(len(formal_thimble_form))
    ):
        raise AssertionError("the formal thimble form is not Hermitian")

    # These two Laurent vectors give an exact upper bound of twelve on the
    # fraction-field rank.  The nonzero twelve-by-twelve minor below gives
    # the matching lower bound.  We do not claim that these vectors form a
    # saturated basis of the integral Laurent radical.
    first_radical_block = (
        _laurent_add(_laurent_monomial(1, -1), minus_one),
        _laurent_add(
            _laurent_monomial(1, -1, coefficient=-1),
            _laurent_monomial(-1, 0),
        ),
        _laurent_add(one, _laurent_monomial(-1, 0, coefficient=-1)),
        {},
    )
    second_radical_block = (
        _laurent_add(minus_one, _laurent_monomial(0, -1, coefficient=-1)),
        _laurent_add(_laurent_monomial(-1, 0), _laurent_monomial(0, -1)),
        {},
        _laurent_add(one, _laurent_monomial(-1, 0, coefficient=-1)),
    )
    formal_radical_basis = (
        (
            *first_radical_block,
            *(_laurent_negate(entry) for entry in first_radical_block),
            *first_radical_block,
            {},
            {},
        ),
        (
            *second_radical_block,
            *(_laurent_negate(entry) for entry in second_radical_block),
            *second_radical_block,
            {},
            {},
        ),
    )
    if any(
        any(_laurent_sum_products(row, vector) for row in formal_thimble_form)
        for vector in formal_radical_basis
    ):
        raise AssertionError("a formal Laurent radical vector stopped vanishing")
    if not _laurent_multiply(
        formal_radical_basis[0][2],
        formal_radical_basis[1][0],
    ):
        raise AssertionError("the formal Laurent radical vectors became dependent")

    thimble_minor_indices = tuple(range(2, 14))
    thimble_minor: LaurentMatrix = tuple(
        tuple(formal_thimble_form[row][column] for column in thimble_minor_indices)
        for row in thimble_minor_indices
    )
    thimble_minor_determinant = _laurent_determinant(thimble_minor)
    expected_thimble_determinant = {
        (-1, 0): 1,
        (0, 0): 2,
        (1, 0): 1,
    }
    if thimble_minor_determinant != expected_thimble_determinant:
        raise AssertionError("the formal thimble determinant changed")

    augmented_thimble_form: IntegerMatrix = tuple(
        tuple(_laurent_augmentation(entry) for entry in row)
        for row in formal_thimble_form
    )
    augmented_radical_basis = (
        (-1, 1, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0),
        (-1, 0, 1, 0, 1, 0, -1, 0, -1, 0, 1, 0, 0, 0),
    )
    if any(
        any(_matrix_vector(augmented_thimble_form, vector))
        for vector in augmented_radical_basis
    ):
        raise AssertionError("the augmented thimble radical changed")
    augmented_thimble_minor = tuple(
        tuple(augmented_thimble_form[row][column] for column in thimble_minor_indices)
        for row in thimble_minor_indices
    )
    if _integer_determinant(augmented_thimble_minor) != 4:
        raise AssertionError("the augmented thimble index defect changed")

    # Complete the *ordinary* handle lattice by retaining the closing section
    # handle.  At augmentation the first three vanishing-handle boundaries
    # satisfy B_1=B_0+B_2, so
    #
    #     q=-B_0+B_1-B_2
    #
    # is the integral cycle missing from the Laurent kernel.  The identity
    # self-sum has a section S of square -2.  In the standard sectioned
    # Lefschetz handle decomposition S is disjoint from the vanishing
    # thimbles, the product-framed fiber handle R has R.S=1, and S.S=-2.
    # This is an augmentation-level calculation only: q has no claimed lift
    # to the Laurent kernel, and no equivariant section-handle basing is
    # inferred from the ordinary completion.
    ordinary_handle_count = 18
    ordinary_boundary_columns = tuple(
        tuple(_laurent_augmentation(entry) for entry in row)
        for row in full_identity_rows
    ) + ((0, 0, 0, 0),)
    ordinary_cycle_basis = {
        label: tuple(_laurent_augmentation(entry) for entry in vector) + (0,)
        for label, vector in formal_cycle_basis.items()
    }
    ordinary_q_cycle = (-1, 1, -1, 0, *((0,) * 14))
    ordinary_section_cycle = (*((0,) * 17), 1)
    ordinary_cycle_basis["augmentation_only_q"] = ordinary_q_cycle
    ordinary_cycle_basis["section_S"] = ordinary_section_cycle
    if tuple(len(vector) for vector in ordinary_cycle_basis.values()) != (
        ordinary_handle_count,
    ) * 16:
        raise AssertionError("the ordinary cap-cycle dimensions changed")
    if any(
        any(
            sum(
                coefficient * ordinary_boundary_columns[handle][generator]
                for handle, coefficient in enumerate(vector)
            )
            for generator in range(4)
        )
        for vector in ordinary_cycle_basis.values()
    ):
        raise AssertionError("an ordinary cap-completion cycle acquired boundary")

    ordinary_cycle_columns = tuple(ordinary_cycle_basis.values())
    ordinary_handle_complement = (
        tuple(1 if index == 0 else 0 for index in range(ordinary_handle_count)),
        tuple(1 if index == 1 else 0 for index in range(ordinary_handle_count)),
    )
    ordinary_kernel_completion = _columns_to_matrix(
        (*ordinary_handle_complement, *ordinary_cycle_columns)
    )
    if _integer_determinant(ordinary_kernel_completion) != -1:
        raise AssertionError("the ordinary cycle-kernel completion changed")

    ordinary_handle_pairing_rows = [
        [0] * ordinary_handle_count for _ in range(ordinary_handle_count)
    ]
    for row in range(formal_handle_count):
        for column in range(formal_handle_count):
            ordinary_handle_pairing_rows[row][column] = _laurent_augmentation(
                thimble_pairing[row][column]
            )
    ordinary_handle_pairing_rows[16][17] = 1
    ordinary_handle_pairing_rows[17][16] = 1
    ordinary_handle_pairing_rows[17][17] = -2
    ordinary_handle_pairing: IntegerMatrix = tuple(
        tuple(row) for row in ordinary_handle_pairing_rows
    )
    ordinary_cycle_matrix = _columns_to_matrix(ordinary_cycle_columns)
    ordinary_cycle_form = _matrix_multiply(
        _matrix_multiply(
            _matrix_transpose(ordinary_cycle_matrix),
            ordinary_handle_pairing,
        ),
        ordinary_cycle_matrix,
    )
    if ordinary_cycle_form != _matrix_transpose(ordinary_cycle_form):
        raise AssertionError("the completed ordinary cycle form is not symmetric")

    ordinary_radical_basis = (
        (-1, 1, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0),
        (-1, 0, 1, 0, 1, 0, -1, 0, -1, 0, 1, 0, 0, 0, 0, 0),
    )
    if any(
        any(_matrix_vector(ordinary_cycle_form, vector))
        for vector in ordinary_radical_basis
    ):
        raise AssertionError("the completed ordinary radical changed")
    ordinary_quotient_indices = tuple(range(2, 16))
    ordinary_quotient_form = tuple(
        tuple(
            ordinary_cycle_form[row][column]
            for column in ordinary_quotient_indices
        )
        for row in ordinary_quotient_indices
    )
    if _integer_determinant(ordinary_quotient_form) != -1:
        raise AssertionError("the completed ordinary quotient stopped being unimodular")
    ordinary_coordinate_complement = tuple(
        tuple(1 if coordinate == index else 0 for coordinate in range(16))
        for index in ordinary_quotient_indices
    )
    ordinary_radical_completion = _columns_to_matrix(
        (*ordinary_coordinate_complement, *ordinary_radical_basis)
    )
    if _integer_determinant(ordinary_radical_completion) != 1:
        raise AssertionError("the ordinary radical stopped being primitive")
    if _symmetric_inertia(ordinary_cycle_form) != (3, 11, 2):
        raise AssertionError("the completed ordinary cycle inertia changed")
    if _symmetric_inertia(ordinary_quotient_form) != (3, 11, 0):
        raise AssertionError("the completed ordinary quotient inertia changed")

    # Add the section handle over Lambda in the same common-whisker model and
    # follow the d^n-conjugated half of W_n exactly.  The d action is
    # unipotent on both left and right Fox chains.  Because it acts trivially
    # on the Z^2 quotient, the Fox chain rule turns powers into I+nN.  The two
    # nilpotence and pairing identities below certify this for every integer
    # n; finite exponent samples are used only as implementation checks.
    identity_four = _laurent_identity_matrix(4)
    zero_four = _laurent_zero_matrix(4, 4)
    d_automorphism = POINTED_OUTER_MODEL.automorphism(
        MATSUMOTO_BRAID_MODEL.word(4, 3).power(6)
    )
    left_jacobian_rows: list[tuple[Laurent, ...]] = []
    right_jacobian_rows: list[tuple[Laurent, ...]] = []
    d_generator_endpoints: list[tuple[int, int]] = []
    for image in d_automorphism.images:
        left_row, left_endpoint = _fox_row_and_image_in_ZZ2(image.letters)
        right_row, right_endpoint = _right_fox_row_and_image_in_ZZ2(
            image.letters
        )
        if left_endpoint != right_endpoint:
            raise AssertionError("left and right d-Jacobian endpoints disagree")
        left_jacobian_rows.append(left_row)
        right_jacobian_rows.append(right_row)
        d_generator_endpoints.append(left_endpoint)
    if tuple(d_generator_endpoints) != QUOTIENT_GENERATOR_IMAGES:
        raise AssertionError("d stopped acting trivially on the Z^2 quotient")
    left_jacobian: LaurentMatrix = tuple(left_jacobian_rows)
    right_jacobian: LaurentMatrix = tuple(right_jacobian_rows)
    left_nilpotent = _laurent_matrix_add(
        left_jacobian,
        _laurent_matrix_scale(identity_four, -1),
    )
    right_nilpotent = _laurent_matrix_add(
        right_jacobian,
        _laurent_matrix_scale(identity_four, -1),
    )
    if _laurent_matrix_multiply(left_nilpotent, left_nilpotent) != zero_four:
        raise AssertionError("the left d-Fox Jacobian stopped being square-zero")
    if _laurent_matrix_multiply(right_nilpotent, right_nilpotent) != zero_four:
        raise AssertionError("the right d-Fox Jacobian stopped being square-zero")
    homotopy_generator_matrix = _homotopy_intersection_matrix_ZZ2()
    pairing_linear_coefficient = _laurent_matrix_add(
        _laurent_matrix_multiply(left_nilpotent, homotopy_generator_matrix),
        _laurent_matrix_multiply(
            homotopy_generator_matrix,
            _laurent_matrix_transpose(right_nilpotent),
        ),
    )
    pairing_quadratic_coefficient = _laurent_matrix_multiply(
        _laurent_matrix_multiply(
            left_nilpotent,
            homotopy_generator_matrix,
        ),
        _laurent_matrix_transpose(right_nilpotent),
    )
    if pairing_linear_coefficient != zero_four:
        raise AssertionError("the d action stopped preserving the linear pairing term")
    if pairing_quadratic_coefficient != zero_four:
        raise AssertionError("the d action acquired a quadratic pairing term")

    transition_generator = _d_transition_generator()
    identity_three = _laurent_identity_matrix(3)
    zero_three = _laurent_zero_matrix(3, 3)
    if (
        _laurent_matrix_multiply(
            transition_generator,
            transition_generator,
        )
        != zero_three
    ):
        raise AssertionError("the B-boundary transition stopped being square-zero")
    first_transition = _laurent_matrix_add(
        identity_three,
        transition_generator,
    )
    if _laurent_matrix_multiply(relation_rows, left_jacobian) != (
        _laurent_matrix_multiply(first_transition, relation_rows)
    ):
        raise AssertionError("the exact B-boundary transition identity changed")

    family_sample_exponents = (-1, 0, 1, 2, 3)
    section_completed_forms = {
        exponent: _section_completed_equivariant_form(
            exponent,
            {
                label: tuple(word)
                for label, word in vanishing_words.items()
            },
            transition_generator,
        )
        for exponent in family_sample_exponents
    }
    family_cycle_labels = tuple(section_completed_forms[0]["cycle_basis"])
    if len(family_cycle_labels) != 15:
        raise AssertionError("the section-completed Laurent cycle rank changed")
    boundary_coordinate_complement = []
    for index in range(3):
        vector = [{} for _ in range(18)]
        vector[index] = dict(one)
        boundary_coordinate_complement.append(tuple(vector))
    cycle_kernel_completion_determinants: dict[int, Laurent] = {}
    for exponent, form_data in section_completed_forms.items():
        completed_columns = (
            *boundary_coordinate_complement,
            *form_data["cycle_basis"].values(),
        )
        completed_matrix: LaurentMatrix = tuple(
            tuple(column[row] for column in completed_columns)
            for row in range(18)
        )
        completion_determinant = _laurent_determinant(completed_matrix)
        if completion_determinant != one:
            raise AssertionError(
                "the section-completed Laurent cycle basis stopped being complete"
            )
        cycle_kernel_completion_determinants[exponent] = completion_determinant

    # Q_n and K_n are linear in n.  This follows for all n from the Fox
    # chain rule, the square-zero Jacobians, the exact pairing identities,
    # and the explicit T_n=I+nM cycle construction.  Check the implemented
    # matrices at independent positive and negative exponents.
    base_handle_pairing = section_completed_forms[0]["handle_pairing"]
    handle_pairing_difference = _laurent_matrix_add(
        section_completed_forms[1]["handle_pairing"],
        _laurent_matrix_scale(base_handle_pairing, -1),
    )
    base_cycle_matrix = section_completed_forms[0]["cycle_matrix"]
    cycle_matrix_difference = _laurent_matrix_add(
        section_completed_forms[1]["cycle_matrix"],
        _laurent_matrix_scale(base_cycle_matrix, -1),
    )
    for exponent in family_sample_exponents:
        expected_pairing = _laurent_matrix_add(
            base_handle_pairing,
            _laurent_matrix_scale(handle_pairing_difference, exponent),
        )
        expected_cycles = _laurent_matrix_add(
            base_cycle_matrix,
            _laurent_matrix_scale(cycle_matrix_difference, exponent),
        )
        if section_completed_forms[exponent]["handle_pairing"] != expected_pairing:
            raise AssertionError("the sampled thimble pairing stopped being linear")
        if section_completed_forms[exponent]["cycle_matrix"] != expected_cycles:
            raise AssertionError("the sampled cycle matrix stopped being linear")

    # Therefore H_n=K_n^T Q_n conjugate(K_n) has degree at most three in n.
    # Its exact third forward difference vanishes, so it is in fact quadratic.
    family_cycle_forms = {
        exponent: form_data["cycle_form"]
        for exponent, form_data in section_completed_forms.items()
    }
    third_forward_difference = _laurent_matrix_add(
        _laurent_matrix_add(
            family_cycle_forms[3],
            _laurent_matrix_scale(family_cycle_forms[2], -3),
        ),
        _laurent_matrix_add(
            _laurent_matrix_scale(family_cycle_forms[1], 3),
            _laurent_matrix_scale(family_cycle_forms[0], -1),
        ),
    )
    if third_forward_difference != _laurent_zero_matrix(15, 15):
        raise AssertionError("the formal family cycle form stopped being quadratic")

    family_reduced_forms = {
        exponent: form_data["reduced_form"]
        for exponent, form_data in section_completed_forms.items()
    }
    reduced_base = family_reduced_forms[0]
    reduced_first_difference = _laurent_matrix_add(
        family_reduced_forms[1],
        _laurent_matrix_scale(reduced_base, -1),
    )
    reduced_second_difference = _laurent_matrix_add(
        _laurent_matrix_add(
            family_reduced_forms[2],
            _laurent_matrix_scale(family_reduced_forms[1], -2),
        ),
        reduced_base,
    )
    if any(
        coefficient % 2
        for row in reduced_second_difference
        for entry in row
        for coefficient in entry.values()
    ):
        raise AssertionError("the reduced quadratic coefficient stopped being integral")
    reduced_quadratic_coefficient: LaurentMatrix = tuple(
        tuple(
            {
                exponent: coefficient // 2
                for exponent, coefficient in entry.items()
            }
            for entry in row
        )
        for row in reduced_second_difference
    )
    reduced_linear_coefficient = _laurent_matrix_add(
        reduced_first_difference,
        _laurent_matrix_scale(reduced_quadratic_coefficient, -1),
    )

    # The low-rank deformation admits an exact Laurent congruence, not merely
    # a determinant identity.  In the vectors below, r is a row and x,z are
    # columns.  Put A=xr, alpha=1-u^2, and B=alpha*z*r.  The coefficient
    # identities prove for every n that
    #
    #   U_n=I+nA+n^2B,       U_n^* P_0 U_n=P_n.
    #
    # All products among A and B vanish, so the displayed U_n has the
    # explicit inverse I-nA-n^2B.  The project's cycle-form convention is
    # V^T P conjugate(V); its actual basis change is V_n=conjugate(U_n).
    congruence_row_r: tuple[Laurent, ...] = (
        {},
        {},
        {},
        {},
        {},
        {(0, 0): 1, (1, 0): 1},
        {(0, 0): 1, (2, -1): 1},
        {(0, 0): 1, (1, -1): -1},
        {},
        {},
        {},
        {},
    )
    congruence_column_x: tuple[Laurent, ...] = (
        {(-1, 0): 1, (1, 0): -1},
        {(-1, 0): 1, (1, 0): -1},
        {(-2, 1): -1, (0, 1): 1},
        {(-2, 1): 1, (0, 1): -1},
        {(-1, 0): 1, (1, 0): -1},
        {(-2, 0): -1, (-1, 0): -1, (0, 0): 1, (1, 0): 1},
        {
            (-2, 0): 1,
            (-1, 0): 1,
            (-1, 1): 1,
            (0, 0): -2,
            (0, 1): -1,
        },
        {
            (-1, 0): 1,
            (-1, 1): -1,
            (0, 0): 1,
            (0, 1): 1,
            (1, 0): -2,
        },
        {(-1, 0): 1, (1, 0): -1},
        {
            (-1, 0): 3,
            (-1, 1): -1,
            (0, 0): 1,
            (0, 1): 1,
            (1, 0): -4,
        },
        {(-1, 0): -4, (1, 0): 4},
        {(-1, 0): -2, (1, 0): 2},
    )
    congruence_column_z: tuple[Laurent, ...] = (
        {},
        {(-1, 0): -1, (0, 0): -1},
        {(-1, 0): 1, (-1, 1): 1},
        {(-1, 1): -1, (0, 0): 1},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
    )
    congruence_alpha = {(0, 0): 1, (2, 0): -1}
    congruence_A = _laurent_outer_product(
        congruence_column_x,
        congruence_row_r,
    )
    congruence_B = _laurent_outer_product(
        tuple(
            _laurent_multiply(congruence_alpha, entry)
            for entry in congruence_column_z
        ),
        congruence_row_r,
    )
    zero_twelve = _laurent_zero_matrix(12, 12)
    row_r_matrix: LaurentMatrix = (congruence_row_r,)
    column_x_matrix: LaurentMatrix = tuple(
        (entry,) for entry in congruence_column_x
    )
    column_z_matrix: LaurentMatrix = tuple(
        (entry,) for entry in congruence_column_z
    )
    if _laurent_matrix_multiply(row_r_matrix, column_x_matrix) != (({},),):
        raise AssertionError("the congruence row stopped killing x")
    if _laurent_matrix_multiply(row_r_matrix, column_z_matrix) != (({},),):
        raise AssertionError("the congruence row stopped killing z")
    if _laurent_matrix_multiply(reduced_base, column_z_matrix) != (
        _laurent_matrix_star(row_r_matrix)
    ):
        raise AssertionError("z stopped being the P_0-dual of r")
    if _laurent_matrix_multiply(
        _laurent_matrix_multiply(
            _laurent_matrix_star(column_z_matrix),
            reduced_base,
        ),
        column_z_matrix,
    ) != (({},),):
        raise AssertionError("the exact congruence dual z stopped being isotropic")
    if _laurent_matrix_multiply(
        _laurent_matrix_multiply(
            _laurent_matrix_star(column_x_matrix),
            reduced_base,
        ),
        column_z_matrix,
    ) != (({},),):
        raise AssertionError("the exact congruence vectors x,z stopped being orthogonal")
    if any(
        _laurent_matrix_multiply(left, right) != zero_twelve
        for left, right in (
            (congruence_A, congruence_A),
            (congruence_A, congruence_B),
            (congruence_B, congruence_A),
            (congruence_B, congruence_B),
        )
    ):
        raise AssertionError("the exact congruence nilpotence identities changed")
    congruence_linear = _laurent_matrix_add(
        _laurent_matrix_multiply(
            _laurent_matrix_star(congruence_A),
            reduced_base,
        ),
        _laurent_matrix_multiply(reduced_base, congruence_A),
    )
    if congruence_linear != reduced_linear_coefficient:
        raise AssertionError("the exact Laurent congruence linear term changed")
    congruence_quadratic = _laurent_matrix_add(
        _laurent_matrix_multiply(
            _laurent_matrix_multiply(
                _laurent_matrix_star(congruence_A),
                reduced_base,
            ),
            congruence_A,
        ),
        _laurent_matrix_add(
            _laurent_matrix_multiply(
                _laurent_matrix_star(congruence_B),
                reduced_base,
            ),
            _laurent_matrix_multiply(reduced_base, congruence_B),
        ),
    )
    if congruence_quadratic != reduced_quadratic_coefficient:
        raise AssertionError("the exact Laurent congruence quadratic term changed")
    congruence_cubic = _laurent_matrix_add(
        _laurent_matrix_multiply(
            _laurent_matrix_multiply(
                _laurent_matrix_star(congruence_A),
                reduced_base,
            ),
            congruence_B,
        ),
        _laurent_matrix_multiply(
            _laurent_matrix_multiply(
                _laurent_matrix_star(congruence_B),
                reduced_base,
            ),
            congruence_A,
        ),
    )
    if congruence_cubic != zero_twelve:
        raise AssertionError("the exact Laurent congruence acquired a cubic term")
    if _laurent_matrix_multiply(
        _laurent_matrix_multiply(
            _laurent_matrix_star(congruence_B),
            reduced_base,
        ),
        congruence_B,
    ) != zero_twelve:
        raise AssertionError("the exact Laurent congruence acquired a quartic term")

    def predicted_reduced_form(exponent: int) -> LaurentMatrix:
        return _laurent_matrix_add(
            _laurent_matrix_add(
                reduced_base,
                _laurent_matrix_scale(reduced_first_difference, exponent),
            ),
            _laurent_matrix_scale(
                reduced_second_difference,
                exponent * (exponent - 1) // 2,
            ),
        )

    congruence_identity = _laurent_identity_matrix(12)

    def congruence_u(exponent: int) -> LaurentMatrix:
        return _laurent_matrix_add(
            _laurent_matrix_add(
                congruence_identity,
                _laurent_matrix_scale(congruence_A, exponent),
            ),
            _laurent_matrix_scale(congruence_B, exponent * exponent),
        )

    def congruence_u_inverse(exponent: int) -> LaurentMatrix:
        return _laurent_matrix_add(
            _laurent_matrix_add(
                congruence_identity,
                _laurent_matrix_scale(congruence_A, -exponent),
            ),
            _laurent_matrix_scale(congruence_B, -(exponent * exponent)),
        )

    congruence_sample_exponents = tuple(range(-3, 4))
    for exponent in congruence_sample_exponents:
        u_matrix = congruence_u(exponent)
        u_inverse = congruence_u_inverse(exponent)
        if (
            _laurent_matrix_multiply(u_matrix, u_inverse)
            != congruence_identity
            or _laurent_matrix_multiply(u_inverse, u_matrix)
            != congruence_identity
        ):
            raise AssertionError("the exact Laurent basis change lost its inverse")
        if _laurent_matrix_multiply(
            _laurent_matrix_multiply(
                _laurent_matrix_star(u_matrix),
                reduced_base,
            ),
            u_matrix,
        ) != predicted_reduced_form(exponent):
            raise AssertionError("the exact all-n Laurent congruence changed")
        # The cycle matrices in this module use V^T P conjugate(V), whereas
        # the conventional Hermitian congruence above uses U^* P U.  Taking
        # V=conjugate(U) identifies the two conventions exactly.
        v_matrix = _laurent_matrix_involution(u_matrix)
        if _laurent_matrix_multiply(
            _laurent_matrix_multiply(
                _laurent_matrix_transpose(v_matrix),
                reduced_base,
            ),
            _laurent_matrix_involution(v_matrix),
        ) != predicted_reduced_form(exponent):
            raise AssertionError("the project-convention Laurent congruence changed")

    if any(
        predicted_reduced_form(exponent) != family_reduced_forms[exponent]
        for exponent in family_sample_exponents
    ):
        raise AssertionError("the exact reduced-form interpolation changed")

    # Mark the fibered-Luttinger torus in the universal cover.  Both circle
    # directions have trivial pi_1 image: d bounds in a Matsumoto disk piece,
    # and the gamma direction is homotopic through the pointed product
    # trivialization to the section loop, which bounds in the global section.
    # The block-2 transport cycle obtained from a conjugated B_i thimble and
    # the certified finite Laurent combination of source thimbles meets a
    # chosen lift of d x gamma by the deck-labelled surface intersection
    # eta(B_i,d).  At n=0 this is a literal two-thimble matching sphere; at a
    # general exponent it is a compact 2-cycle, not necessarily one sphere.
    # The nonzero B_1 value detects the lifted torus even though every
    # displayed polynomial has augmentation zero.
    rim_curve_labels = ("B_0", "B_1", "B_2", "c")
    rim_curve_intersections = {
        label: homotopy_intersection_in_ZZ2(
            tuple(vanishing_words[label]),
            D_CURVE_WORD,
        )
        for label in rim_curve_labels
    }
    expected_rim_curve_intersections = {
        "B_0": {},
        "B_1": {(0, 0): 1, (-2, 0): -1},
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
    if rim_curve_intersections != expected_rim_curve_intersections:
        raise AssertionError("the lifted rim-torus detector pairings changed")
    if any(
        _laurent_augmentation(pairing)
        for pairing in rim_curve_intersections.values()
    ):
        raise AssertionError("a rim-torus detector survived augmentation")
    if (
        d_automorphism.apply(FreeWord(D_CURVE_WORD)).letters
        != D_CURVE_WORD
    ):
        raise AssertionError("the d action stopped fixing its support curve")

    sample_rim_curve_intersections: dict[int, dict[str, Laurent]] = {}
    for exponent, form_data in section_completed_forms.items():
        conjugated_source_words = form_data["ordered_words"][8:12]
        sample_pairings = {
            label: homotopy_intersection_in_ZZ2(word, D_CURVE_WORD)
            for label, word in zip(
                rim_curve_labels,
                conjugated_source_words,
                strict=True,
            )
        }
        if sample_pairings != rim_curve_intersections:
            raise AssertionError(
                "a sampled d-power changed the lifted rim-torus pairings"
            )
        sample_rim_curve_intersections[exponent] = sample_pairings

    # In the certified reduced basis for every X_n, the same marked class has
    # coordinate (1-u^-1)z.  Multiplication by P_0 reproduces the four
    # transport-cycle pairings in the block-2 coordinates.  The linear and
    # quadratic deformation terms kill this column, so the pairing vector is
    # unchanged for all n.  This is an independent matrix-level consistency
    # check on the geometric marking; the neck/transport-cycle argument above
    # is what identifies the class.
    rim_scalar_rho = {(0, 0): 1, (-1, 0): -1}
    rim_reduced_class = tuple(
        _laurent_multiply(rim_scalar_rho, entry)
        for entry in congruence_column_z
    )
    if not any(rim_reduced_class):
        raise AssertionError("the lifted rim-torus reduced coordinate vanished")
    if any(_laurent_augmentation(entry) for entry in rim_reduced_class):
        raise AssertionError("the lifted rim-torus coordinate survived augmentation")
    if _laurent_matrix_multiply(
        row_r_matrix,
        tuple((entry,) for entry in rim_reduced_class),
    ) != (({},),):
        raise AssertionError("the congruence row stopped killing the rim class")
    rim_pairing_column = _laurent_matrix_multiply(
        reduced_base,
        tuple((entry,) for entry in rim_reduced_class),
    )
    if _laurent_matrix_multiply(
        reduced_linear_coefficient,
        tuple((entry,) for entry in rim_reduced_class),
    ) != tuple(({},) for _ in range(12)):
        raise AssertionError("the rim-torus class acquired a linear deformation")
    if _laurent_matrix_multiply(
        reduced_quadratic_coefficient,
        tuple((entry,) for entry in rim_reduced_class),
    ) != tuple(({},) for _ in range(12)):
        raise AssertionError("the rim-torus class acquired a quadratic deformation")
    rim_pairing_vector = tuple(row[0] for row in rim_pairing_column)
    expected_rim_pairing_vector: tuple[Laurent, ...] = (
        {},
        {},
        {},
        {},
        {},
        dict(rim_curve_intersections["B_1"]),
        dict(rim_curve_intersections["B_2"]),
        dict(rim_curve_intersections["c"]),
        {},
        {},
        {},
        {},
    )
    if rim_pairing_vector != expected_rim_pairing_vector:
        raise AssertionError(
            "the reduced rim-torus coordinate stopped matching thimble transport"
        )

    # A 12-by-12 determinant of entrywise degree at most two has degree at
    # most 24 in n.  Evaluating det(P_n)-1 at 25 distinct integers is thus an
    # exact polynomial-identity certificate over the Laurent domain.
    determinant_degree_bound = 24
    determinant_evaluation_points = tuple(range(-12, 13))
    reduced_determinants = {
        exponent: _laurent_determinant(predicted_reduced_form(exponent))
        for exponent in determinant_evaluation_points
    }
    if any(determinant != one for determinant in reduced_determinants.values()):
        raise AssertionError("a formal family reduced determinant stopped being one")

    augmented_reduced_form: IntegerMatrix = tuple(
        tuple(_laurent_augmentation(entry) for entry in row)
        for row in reduced_base
    )
    if any(
        tuple(
            tuple(_laurent_augmentation(entry) for entry in row)
            for row in family_reduced_forms[exponent]
        )
        != augmented_reduced_form
        for exponent in family_sample_exponents
    ):
        raise AssertionError("the section-completed augmentation began depending on n")
    if _integer_determinant(augmented_reduced_form) != 1:
        raise AssertionError("the section-completed augmentation stopped being unimodular")
    if any(
        augmented_reduced_form[index][index] % 2
        for index in range(len(augmented_reduced_form))
    ):
        raise AssertionError("the section-completed augmentation stopped being even")
    if _symmetric_inertia(augmented_reduced_form) != (2, 10, 0):
        raise AssertionError("the section-completed augmentation inertia changed")

    # Tietze eliminate x_1 using B_0 and then x_3 using B_1.  In the remaining
    # rank-two free group write b=x_2 and z=x_4.  The substitution is
    # x_3=z*b^2, and both B_2 and c reduce to q=b^-1*z*b*z^-1.
    tietze_images = {1: (), 2: (1,), 3: (2, 1, 1), 4: (2,)}
    reduced_relators = {
        label: _substitute_free_word(tuple(word), tietze_images)
        for label, word in vanishing_words.items()
    }
    reduced_relators["d"] = _substitute_free_word(D_CURVE_WORD, tietze_images)
    q = (-1, 2, 1, -2)
    expected_d = (2, 1, 1, -2, -1, -1)
    if reduced_relators != {
        "B_0": (),
        "B_1": (),
        "B_2": q,
        "c": q,
        "d": expected_d,
    }:
        raise AssertionError("the exact two-generator Tietze reduction changed")
    first_conjugate = _free_reduce((1, *q, -1))
    second_conjugate = _free_reduce((1, 1, *q, -1, -1))
    if _free_reduce((*first_conjugate, *second_conjugate)) != expected_d:
        raise AssertionError("the unframed Andrews--Curtis candidate changed")

    source_c_twist = infinite["source_lock"]["literal_words"]["c"]
    if source_c_twist != [2, 1] * 6:
        raise AssertionError("the source separating-twist word changed")
    d_twist = infinite["source_lock"]["literal_words"]["d=(t_4_t_3)^6"]
    if d_twist != [4, 3] * 6:
        raise AssertionError("the power-twist word changed")

    return {
        "schema": SCHEMA,
        "claim_levels": {
            "adjacent_fibered_Luttinger_surgery": "exact_external",
            "surgery_slope_nullhomotopy": "exact_external",
            "surgery_torus_nullhomology": "exact_external",
            "complement_H1": "exact_external",
            "one_stable_diffeomorphism": "exact_external",
            "displayed_unframed_candidate_has_even_framing_parity": (
                "exact_external"
            ),
            "displayed_d_core_ordered_self_value_minus_two": "formal",
            "exact_d_surface_B0_word_identity": "formal",
            "downstairs_d_support_geometry": "exact_external",
            "simple_planar_candidate_adjustment_search": "bounded_search",
            "fixed_handlebody_B0_cuff_isotropic_obstruction": "formal",
            "fixed_disk_piece_two_handle_slide_obstruction": "exact_external",
            "standard_FS_page_boundary_shortcut_for_d": "exact_external",
            "monden_yabuguchi_changed_handlebody_shortcut_for_d": (
                "exact_external"
            ),
            "identity_sum_is_elliptic_surface_E_1_1": "exact_external",
            "nonzero_d_power_piecewise_elliptic_deck_obstruction": (
                "exact_external"
            ),
            "full_pair_Rokhlin_quadratic_obstruction_inapplicable": (
                "exact_external"
            ),
            "full_pair_exterior_group_peripheral_data_constant": (
                "exact_external"
            ),
            "full_pair_relative_Laurent_chain_data_constant": "formal",
            "Ozbagci_Stipsicz_twisted_sum_is_a_different_family": (
                "exact_external"
            ),
            "all_total_spaces_have_w2_type_III": "exact_external",
            "identity_sum_ordinary_reduced_quotient": "exact_external",
            "all_total_spaces_have_exactly_two_SW_basic_classes": (
                "exact_external"
            ),
            "ordinary_SW_marked_lattice_orbit_constant": "exact_external",
            "canonical_equals_classifying_space_class_for_all_n": (
                "exact_external"
            ),
            "fixed_complement_one_over_n_surgery_family": "exact_external",
            "MMS_zero_surgery_orbit_sums_vanish": "exact_external",
            "identity_sum_ordinary_cap_completion": "exact_external",
            "disk_piece_universal_chain_kernel": "exact_external",
            "identity_sum_formal_equivariant_thimble_lattice": (
                "formal"
            ),
            "section_completed_equivariant_family": "exact_external",
            "reduced_equivariant_family_congruence": "exact_external",
            "lifted_surgery_torus_reduced_class_nonzero": "exact_external",
            "canonical_middle_spheres_not_homotopic": "exact_external",
            "equivariant_form_extended_from_integers": "conjecture",
            "unstabilized_equivariant_form_isometry": "exact_external",
            "unstabilized_homeomorphism": "exact_external",
            "unstabilized_diffeomorphism": "exact_external",
            "Matsumoto_pair_extension_E_equals_Z": "exact_external",
        },
        "source_lock": {
            "section_completed_pair_extension": {
                "audit": "search/matsumoto_extension_subgroup.json",
                "classification": extension["classification"],
                "proved_extension_subgroup": extension["problem"][
                    "proved_extension_subgroup"
                ],
                "primary_sources": [
                    "Hamada arXiv:1610.08458",
                    "Baykur arXiv:1511.05951",
                    "Baykur--Hamada arXiv:2010.11916",
                    "Niu thesis, Proposition 2.6",
                ],
                "role": (
                    "construct a ruling-changing pair diffeomorphism "
                    "restricting to d"
                ),
            },
            "baykur_korkmaz": {
                "citation": (
                    "Baykur--Korkmaz, Small Lefschetz fibrations and exotic "
                    "4-manifolds, Section 2 (fibered Luttinger surgery)"
                ),
                "local_source": (
                    "tmp/stabilization_sources/baykur_korkmaz_2017/"
                    "SmallLFandExotic2.tex:315-322"
                ),
                "source_archive_sha256": (
                    "676d5906286dc7e453a3c2e792d9236b9b2553da4d103ec5a616aeee3b73cd39"
                ),
                "role": (
                    "partial conjugation by one Dehn twist is integral "
                    "fibered Luttinger surgery"
                ),
            },
            "bais_torres_zuddas": {
                "citation": (
                    "Bais--Torres--Zuddas, Exotic 4-manifolds with "
                    "non-trivial abelian fundamental group, torus-surgery "
                    "and round-handle sections"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/"
                    "bais_torres_zuddas_2024/main.tex:384-451,911-934"
                ),
                "source_archive_sha256": (
                    "2c6342713f560f1d071115b6662e6cdab02494faf741b1b269a04d0f3eff3bb0"
                ),
                "role": (
                    "torus-surgery pi_1 relation, inverse surgery, and the "
                    "round-2-handle stabilization argument"
                ),
            },
            "akhmedov_baykur_park": {
                "citation": (
                    "Akhmedov--Baykur--Park, Constructing infinitely many "
                    "smooth structures on small 4-manifolds"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/"
                    "akhmedov_baykur_park_2008/akhmedov-baykur-park.tex:"
                    "217-252,437-440,488-516"
                ),
                "source_archive_sha256": (
                    "51bc31a3c4323fc155fa7c15c8b296846ecd9403ada59a68276503fb84077977"
                ),
                "role": (
                    "resolved-surface model of a Matsumoto fiber and the "
                    "untwisted identity sum's Z^2 fundamental group, "
                    "internal-sum surfaces, intersection bookkeeping, and "
                    "the eight-leaf adjunction calculation"
                ),
            },
            "munoz": {
                "citation": (
                    "Munoz, Constraints for Seiberg--Witten basic classes "
                    "of glued manifolds"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/munoz_1995/"
                    "munoz.tex:622-627,910-921"
                ),
                "source_archive_sha256": (
                    "40bcdcf835acc9a001b83dded0151838607149b91f73b014b07241a7bc066f3e"
                ),
                "role": (
                    "basic classes pair trivially with rim tori, and "
                    "Taubes's strict symplectic-area inequality excludes "
                    "nonzero canonical rim translates"
                ),
            },
            "lee_servan": {
                "citation": (
                    "Lee--Servan, Infinitely many Lefschetz pencils on "
                    "ruled surfaces, Remark 1.4, Questions 1.13--1.14, "
                    "and Proposition 5.2"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/"
                    "lefschetz_teichmuller_2026/lefschetz_ruled.pdf"
                ),
                "source_sha256": (
                    "1ea96247711bd5f3c96c8fa0a24c88ec31f8d8fd889c62de38f102b180ac0e0b"
                ),
                "role": (
                    "adjacent total-space constancy result for fiber genus "
                    "at least four using c_1^2<0 and Liu's theorem; its "
                    "argument does not cover the genus-two c_1^2=0 family"
                ),
            },
            "fintushel_stern": {
                "citation": (
                    "Fintushel--Stern, Families of simply connected "
                    "4-manifolds with the same Seiberg--Witten invariants, "
                    "Section 7"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/"
                    "fintushel_stern_2004/Examples.tex:1062-1088,"
                    "1132-1140,1198-1268"
                ),
                "source_archive_sha256": (
                    "7d13bd30ffc2db87c0b7068cd6c69bb722bd7c127ceed5bcb9151db2345beb0e"
                ),
                "role": (
                    "branched-cover models for E(n) and M(n,g), the two "
                    "transverse fibrations on M(n,g), and the standard "
                    "twisted-double gluing supported on one punctured-"
                    "torus summand"
                ),
            },
            "monden_yabuguchi": {
                "citation": (
                    "Monden--Yabuguchi, Knot surgered elliptic surfaces "
                    "without 1- and 3-handles for a (2,2h+1)-torus knot, "
                    "Theorem 4.1 and Section 5"
                ),
                "url": "https://doi.org/10.1007/s10711-026-01079-w",
                "local_source": (
                    "tmp/matsumoto_total_space_sources/"
                    "monden_yabuguchi_2026/monden_yabuguchi_2026.pdf:7-17"
                ),
                "source_sha256": (
                    "dd52c9a39a41c52386bb07644555de9f464cb0d8491c00f69f8bbd91a2647b2a"
                ),
                "role": (
                    "source-locked comparison with the standard aligned "
                    "punctured-torus knot-surgery page and its Kirby "
                    "1-handle cancellations"
                ),
            },
            "ozbagci_stipsicz_1998": {
                "citation": (
                    "Burak Ozbagci and Andras Stipsicz, Noncomplex smooth "
                    "4-manifolds with genus-2 Lefschetz fibrations"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/"
                    "ozbagci_stipsicz_1998/bur.tex:99-164"
                ),
                "source_archive_sha256": (
                    "670646a47656824f8e0a3adb4e17147bc30b8fde9f247321c7031f5d7d2ba6de"
                ),
                "role": (
                    "their twisted Matsumoto double uses a nonseparating "
                    "a_2-twist and has pi_1=Z direct_sum Z_n, separating "
                    "it from the present Torelli power family"
                ),
            },
            "massuyeau_turaev": {
                "citation": (
                    "Massuyeau--Turaev, Fox pairings and generalized "
                    "Dehn twists, Sections 5 and 7"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/"
                    "massuyeau_turaev_2012/GwenaelVladimir9.tex:"
                    "500-518,1579-1645,1809-1816"
                ),
                "source_archive_sha256": (
                    "6b6d86645e57f626242fc6ef58b5071f45fbf89eae66d87c3d9a96a72145896c"
                ),
                "role": (
                    "Fox-coordinate formula and homotopy-intersection "
                    "pairing carrying Reidemeister deck labels"
                ),
            },
            "auroux_thimbles": {
                "citation": (
                    "Auroux, A stable classification of Lefschetz "
                    "fibrations, ordered-thimble signature calculation"
                ),
                "local_source": (
                    "tmp/stabilization_sources/auroux_2005/"
                    "2005-6.tex:821-842"
                ),
                "source_archive_sha256": (
                    "689b88de73b76a1f0cf737a6c5da951d589a6fd03023dd6480399c0f5ba5a561"
                ),
                "role": (
                    "upper-triangular ordered Lefschetz-thimble pairing "
                    "and its ordinary specialization"
                ),
            },
            "hamada_hayano_handles": {
                "citation": (
                    "Hamada--Hayano, Topology of holomorphic Lefschetz "
                    "pencils on the four-torus, Appendix A"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/"
                    "agt_2018_sections.pdf:1567-1569"
                ),
                "source_pdf_sha256": (
                    "f69f79d77332286cdf9f9087b6e873cbeaf2ce13808d5726e60d47bc533f3109"
                ),
                "role": (
                    "standard Lefschetz handle decomposition with the "
                    "fiber handle, section handles, and closing three-handles"
                ),
            },
            "baykur_hayano_sections": {
                "citation": (
                    "Baykur--Hayano, Multisections of Lefschetz "
                    "fibrations and topology of symplectic 4-manifolds"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/baykur_hayano_2016/"
                    "Multisections3.tex:118-132,267-272,655-667"
                ),
                "source_archive_sha256": (
                    "baeb8f56cb6c3129e934ff9f93487f362e8d8ab38d026ea5d14fb782771ae7b8"
                ),
                "role": (
                    "boundary-twist exponents encode the self-intersection "
                    "of the distinguished section"
                ),
            },
            "hambleton_kreck_teichner": {
                "citation": (
                    "Hambleton--Kreck--Teichner, Topological 4-manifolds "
                    "with geometrically 2-dimensional fundamental groups"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/hkt_2009/"
                    "hkt_revision.tex:153-184,215-247,508-513"
                ),
                "source_archive_sha256": (
                    "d1ea4605b5d0b1ec77c095816b36dbe50749af965ed09886db1cd6fa76822626"
                ),
                "role": (
                    "for pi_1=Z^2, an actual isometry of reduced equivariant "
                    "intersection forms realizes a homeomorphism; stable "
                    "isometry alone is not the stated hypothesis"
                ),
            },
            "wall_1962": {
                "citation": (
                    "C. T. C. Wall, On the orthogonal groups of unimodular "
                    "quadratic forms, Math. Ann. 147 (1962), 328-338"
                ),
                "doi": "10.1007/BF01440955",
                "role": (
                    "the integral orthogonal group is transitive on "
                    "primitive vectors of fixed square, divisibility, and "
                    "type in the present indefinite stable range"
                ),
            },
            "lawande_saha_2025": {
                "citation": (
                    "Shital Lawande and Kuldeep Saha, Surfaces in "
                    "4-manifolds and extendible mapping classes"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/lawande_saha_2025/"
                    "LS1arxiv1.tex:284-338,580-636"
                ),
                "source_archive_sha256": (
                    "433963a89c1181daf4a74b38e7b07fa3e937c74b3e986ccab6ab7f9fddb11a61"
                ),
                "role": (
                    "the definition of extendibility, the characteristic/"
                    "H_1=0 hypotheses for the Rokhlin quadratic form, and "
                    "the Hopf-annulus and planar-annulus tube-trick "
                    "extension hypotheses"
                ),
            },
            "hirose_2005": {
                "citation": (
                    "Susumu Hirose, Surfaces in the complex projective "
                    "plane and their mapping class groups"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/hirose_2005/"
                    "agt-5-25.tex:119-133"
                ),
                "source_archive_sha256": (
                    "a131c2f0cf5bdfd1dd974970c149226c0f6b5be3fd88a6b26dcdc25eae61846b"
                ),
                "role": (
                    "the original local deformation inducing a square "
                    "Dehn twist starts from the standard planar annulus; "
                    "it does not state an arbitrary-even-framing theorem"
                ),
            },
            "auroux_donaldson_katzarkov_2002": {
                "citation": (
                    "Auroux--Donaldson--Katzarkov, Luttinger surgery along "
                    "Lagrangian tori and non-isotopy for singular "
                    "symplectic plane curves, Section 2.2"
                ),
                "local_source": (
                    "tmp/matsumoto_total_space_sources/"
                    "auroux_donaldson_katzarkov_2002.eprint "
                    "(gzip-compressed lagrsurg.tex), source lines 266-318"
                ),
                "source_archive_sha256": (
                    "d2612b906ee33e9517a6f03887f9626a1bc58a8b4f3cbc0c44b6cd1a7ae5cdc7"
                ),
                "role": (
                    "the canonical classes before and after Luttinger "
                    "surgery are images of one relative canonical class, "
                    "and their canonical-bundle trivializations agree on "
                    "the common complement"
                ),
            },
            "morgan_mrowka_szabo_1997": {
                "citation": (
                    "Morgan--Mrowka--Szabo, Product formulas along T^3 for "
                    "Seiberg--Witten invariants, Theorem 1.1"
                ),
                "doi": "10.4310/MRL.1997.v4.n6.a11",
                "local_source": (
                    "tmp/matsumoto_total_space_sources/"
                    "morgan_mrowka_szabo_1997.pdf:915-917"
                ),
                "source_sha256": (
                    "074cf1d8432c6336f59aa6f9dfeb1f14d2c74cbe580d63e19fc9f480c9591715"
                ),
                "role": (
                    "the linear filling formula for orbit sums of "
                    "Seiberg--Witten invariants over one fixed T^3 boundary"
                ),
            },
        },
        "family": {
            "factorization": "W_n=F F^(d^n)",
            "d_notation": "d=(t_4 t_3)^6=t_partial_N(c_3 union c_4)",
            "d_twist_word": d_twist,
            "adjacent_relation": (
                "W_(n+1) is obtained from W_n by partial conjugation of "
                "the second block by the single Dehn twist d"
            ),
            "surgery_statement": (
                "X_(n+1) is obtained from X_n by one integral +/-1 "
                "fibered Luttinger surgery; the sign depends on the local "
                "gluing convention and is irrelevant to stabilization"
            ),
        },
        "exact_group_screen": {
            "cover_basis": ["x_1", "x_2", "x_3", "x_4"],
            "quotient_generator_images": regenerated_map,
            "vanishing_curve_words": vanishing_words,
            "all_vanishing_curve_images_zero": True,
            "d_curve_word": list(D_CURVE_WORD),
            "d_downstairs_orbifold_word": list(D_DOWNSTAIRS_ORBIFOLD_WORD),
            "d_curve_lift_checked": True,
            "d_curve_image": list(d_image),
            "exact_d_surface_B0_identity": {
                "g_word": list(g_word),
                "surface_relator_R": list(SURFACE_RELATOR_WORD),
                "conjugated_surface_relator": list(conjugated_surface_relator),
                "conjugated_negative_B0": list(conjugated_negative_B0),
                "positive_B0": list(positive_B0),
                "freely_reduced_product": list(d_from_surface_and_B0),
                "formula": (
                    "d=(g^-1 R g)*(x_2 x_1^-1 x_2^-1)*x_1, "
                    "where g=x_1 x_2^-1 and B_0=x_1"
                ),
                "scope": (
                    "exact free-group identity and chain-level handle lead; "
                    "not an embedded band, framed disk, or Kirby-slide "
                    "certificate"
                ),
            },
            "downstairs_d_support_geometry": {
                "model": sphere_model.descriptor(),
                "d_support_lamination_coordinates": list(d_support_coordinates),
                "source_c_support_lamination_coordinates": list(
                    source_c_support_coordinates
                ),
                "twist_checks": {
                    "(w_4 w_3)^3=t_delta": True,
                    "(w_4 w_3)^6=t_delta^2": True,
                    "(w_2 w_1)^3=t_source_c_support": True,
                },
                "nonseparating_arc_coordinates": {
                    label: list(coordinates)
                    for label, coordinates in nonseparating_arc_coordinates.items()
                },
                "downstairs_geometric_intersections_with_delta": {
                    **nonseparating_arc_intersections,
                    "source_c_support": source_c_d_intersection,
                },
                "interpretation": (
                    "B_0 is exactly disjoint from the support of d; B_1, "
                    "B_2, and the source separating support are not. The "
                    "numbers are downstairs lamination intersections and "
                    "are not disk-framing data"
                ),
            },
            "conclusion": (
                "a parallel push-off of the surgery slope d is "
                "nullhomotopic in a Matsumoto disk-piece, hence in the "
                "torus complement"
            ),
        },
        "fintushel_stern_page_boundary_screen": {
            "source_model": (
                "M(1,1)#_Phi M(1,1), with Phi supported on the first "
                "punctured-torus summand of Sigma_2"
            ),
            "necessary_page_boundary_property": (
                "the separating page boundary is preserved by the "
                "half-monodromy involution, so its Dehn twist commutes "
                "with that involution"
            ),
            "matsumoto_half_monodromy": "J=B_0 B_1 B_2 c",
            "all_source_factors_commute_with_J": all(
                source_centralizer_pattern
            ),
            "source_c_separating_orbit": source_c_orbit,
            "targeted_d_separating_orbit": targeted_d_orbit,
            "d_commutes_with_J": d_commutes_with_half_monodromy,
            "conclusion": (
                "the actual d cannot be the boundary twist of the standard "
                "Fintushel--Stern punctured-torus page under the "
                "source-locked Matsumoto fibration identification"
            ),
            "scope": (
                "this refutes only the direct capped-page/knot-surgery "
                "shortcut; it does not rule out a non-fibration-preserving "
                "diffeomorphism of the Matsumoto disk piece or decide the "
                "unstabilized total spaces"
            ),
        },
        "monden_yabuguchi_changed_handlebody_screen": {
            "published_factorization_pattern": "Phi(W)^2 * W^2",
            "genus_two_half_word": "W=D_0 D_1 D_2 c_1",
            "aligned_trefoil_monodromy": (
                "Phi=t_(a_2)^-1 t_(a_1)^-1 on one punctured torus"
            ),
            "two_chain_specialization": (
                "Phi^-6=(t_(a_1)t_(a_2))^6=t_(page boundary)"
            ),
            "source_locked_page_boundary": {
                "name": "c",
                "word": source_c_twist,
                "formula": "c=(t_2 t_1)^6",
            },
            "target_transverse_boundary": {
                "name": "d",
                "word": d_twist,
                "formula": "d=(t_4 t_3)^6",
            },
            "exact_page_boundary_intersection": source_c_d_intersection,
            "half_monodromy_test": {
                "aligned_page_boundary_twist_commutes_with_J": True,
                "target_d_commutes_with_J": d_commutes_with_half_monodromy,
            },
            "kirby_proof_scope": {
                "proved_in_source": (
                    "the knot-surgered elliptic surface admits a handle "
                    "decomposition without 1- and 3-handles"
                ),
                "framings_tracked": False,
                "unused_two_handles_tracked": False,
                "source_statement": (
                    "Section 3.2 explicitly omits the framings and every "
                    "2-handle not used in a 1-handle cancellation"
                ),
            },
            "conclusion": (
                "the published changed-handlebody cancellation concerns the "
                "aligned c-page, not the transverse d-page, and does not "
                "supply a framed relative boundary extension even in its "
                "aligned setting"
            ),
            "scope": (
                "this closes only the direct Monden--Yabuguchi adaptation; "
                "it neither proves nor disproves an unrelated Kirby "
                "extension or an unstabilized diffeomorphism among the X_n"
            ),
        },
        "identity_sum_elliptic_model": identity_sum_elliptic_model,
        "full_pair_extension_literature_screen": (
            full_pair_extension_literature_screen
        ),
        "adjacent_twisted_self_sum_comparison": (
            adjacent_twisted_self_sum_comparison
        ),
        "identity_sum_w2_screen": {
            **identity_sum_w2,
            "all_X_n_type": "III",
            "transport_to_all_n": (
                "the one-stable orientation-preserving diffeomorphism "
                "preserves spin/nonspin type because S^2 x S^2 is spin"
            ),
        },
        "seiberg_witten_basic_class_screen": seiberg_witten,
        "canonical_classifying_class_screen": canonical_classifying,
        "MMS_zero_surgery_screen": mms_zero_surgery,
        "identity_sum_ordinary_cap_completion": {
            "coefficient_ring": "Z (augmentation u=v=1 only)",
            "ordered_two_handle_labels": [
                *ordered_thimble_labels,
                "fiber_R",
                "section_S",
            ],
            "handle_counts": {
                "one_handles": 4,
                "two_handles": 18,
                "three_handles": 4,
                "four_handles": 1,
            },
            "two_handle_boundary_columns": [
                list(column) for column in ordinary_boundary_columns
            ],
            "cycle_basis": {
                label: list(vector)
                for label, vector in ordinary_cycle_basis.items()
            },
            "augmentation_only_cycle": (
                "q=-B_0+B_1-B_2; it exists because "
                "boundary(B_1)=boundary(B_0)+boundary(B_2) after augmentation"
            ),
            "section_pairing": {
                "fiber_R_dot_section_S": 1,
                "section_S_squared": -2,
                "section_S_dot_vanishing_thimbles": 0,
            },
            "ordinary_handle_pairing": [
                list(row) for row in ordinary_handle_pairing
            ],
            "cycle_kernel_completion_handles": [0, 1],
            "cycle_kernel_completion_determinant": _integer_determinant(
                ordinary_kernel_completion
            ),
            "completed_cycle_form": [
                list(row) for row in ordinary_cycle_form
            ],
            "cycle_form_inertia": [3, 11, 2],
            "radical_basis": [
                list(vector) for vector in ordinary_radical_basis
            ],
            "radical_completion_indices": list(ordinary_quotient_indices),
            "radical_completion_determinant": _integer_determinant(
                ordinary_radical_completion
            ),
            "quotient_form": [
                list(row) for row in ordinary_quotient_form
            ],
            "quotient_form_determinant": _integer_determinant(
                ordinary_quotient_form
            ),
            "quotient_form_inertia": [3, 11, 0],
            "three_handle_identification": (
                "the four closing three-handles have image rank two because "
                "b_3=b_1=2; their image lies in the pairing radical. The "
                "recorded radical is primitive of rank two, while H_2 is "
                "torsion-free, so the three-handle image equals this radical."
            ),
            "conclusion": (
                "the completed ordinary cycle lattice modulo the closing "
                "three-handle image is a unimodular rank-14 lattice of "
                "signature -8, matching the ordinary H_2(X_0) calculation"
            ),
            "scope": (
                "this exactly closes the augmentation-level cap defect. It "
                "does not lift q or the section handle over Z[Z^2], does not "
                "compute the reduced equivariant form, and does not prove "
                "unstabilized homeomorphism or diffeomorphism of the X_n"
            ),
        },
        "section_completed_equivariant_family": {
            "coefficient_ring": "Z[u^+/-1,v^+/-1]",
            "family": "W_n=F F^(d^n), n in Z",
            "d_action_on_quotient": "identity on Z^2",
            "left_fox_jacobian": [
                [_serialize_laurent(entry) for entry in row]
                for row in left_jacobian
            ],
            "right_fox_jacobian": [
                [_serialize_laurent(entry) for entry in row]
                for row in right_jacobian
            ],
            "left_nilpotent_generator": [
                [_serialize_laurent(entry) for entry in row]
                for row in left_nilpotent
            ],
            "right_nilpotent_generator": [
                [_serialize_laurent(entry) for entry in row]
                for row in right_nilpotent
            ],
            "fox_power_law": (
                "J_left(d^n)=I+n*N_left and "
                "J_right(d^n)=I+n*N_right for every n in Z"
            ),
            "nilpotence_checks": {
                "N_left_squared_zero": True,
                "N_right_squared_zero": True,
                "pairing_linear_coefficient_zero": True,
                "pairing_quadratic_coefficient_zero": True,
            },
            "B_boundary_transition_generator_M": [
                [_serialize_laurent(entry) for entry in row]
                for row in transition_generator
            ],
            "B_boundary_transition": "T_n=I+n*M",
            "B_boundary_transition_checks": {
                "M_squared_zero": True,
                "A_times_J_d_equals_T_1_times_A": True,
                "A_row_labels": ["B_0", "B_1", "B_2"],
            },
            "ordered_two_handle_labels": [
                *(["B_0", "B_1", "B_2", "c"] * 4),
                "fiber_R",
                "section_S",
            ],
            "cycle_labels": list(family_cycle_labels),
            "cycle_rank": 15,
            "cycle_kernel_basis_reason": (
                "the first three B-handle coordinate vectors followed by "
                "the fifteen displayed cycles form a Laurent-module basis "
                "of the eighteen two-handle generators"
            ),
            "sample_exponents_reconstructed_from_source_words": list(
                family_sample_exponents
            ),
            "sample_cycle_kernel_completion_determinants": {
                str(exponent): _serialize_laurent(determinant)
                for exponent, determinant in (
                    cycle_kernel_completion_determinants.items()
                )
            },
            "selected_nonsingular_indices": list(
                section_completed_forms[0]["reduced_indices"]
            ),
            "selected_nonsingular_rank": 12,
            "base_matrix_P_0": [
                [_serialize_laurent(entry) for entry in row]
                for row in reduced_base
            ],
            "first_forward_difference": [
                [_serialize_laurent(entry) for entry in row]
                for row in reduced_first_difference
            ],
            "second_forward_difference": [
                [_serialize_laurent(entry) for entry in row]
                for row in reduced_second_difference
            ],
            "linear_coefficient_L": [
                [_serialize_laurent(entry) for entry in row]
                for row in reduced_linear_coefficient
            ],
            "quadratic_coefficient_Q": [
                [_serialize_laurent(entry) for entry in row]
                for row in reduced_quadratic_coefficient
            ],
            "quadratic_formula": (
                "P_n=P_0+n*Delta_1+binomial(n,2)*Delta_2"
            ),
            "quadratic_proof": (
                "the exact Fox identities make Q_n and K_n linear in n, "
                "so H_n has degree at most three; its exact third forward "
                "difference is zero"
            ),
            "determinant_identity": {
                "statement": "det(P_n)=1 for every n in Z",
                "entry_degree_bound": 2,
                "determinant_degree_bound": determinant_degree_bound,
                "evaluation_points": list(determinant_evaluation_points),
                "evaluations": {
                    str(exponent): _serialize_laurent(determinant)
                    for exponent, determinant in reduced_determinants.items()
                },
                "certificate_reason": (
                    "det(P_n)-1 has degree at most 24 in n over the Laurent "
                    "domain and vanishes at 25 distinct integers"
                ),
            },
            "augmentation": {
                "independent_of_n": True,
                "matrix": [list(row) for row in augmented_reduced_form],
                "even": True,
                "determinant": 1,
                "inertia": [2, 10, 0],
                "ordinary_isometry_type": "-E_8 direct-sum 2H",
            },
            "localized_rank_reason": (
                "over Q(u,v), the cellular Poincare complex has b_0=b_1="
                "b_3=b_4=0 and Euler characteristic 12, so the cycle pairing "
                "has rank at most 12; the unit P_n minor gives rank exactly 12"
            ),
            "geometric_identification": {
                "handle_decomposition": (
                    "Hamada--Hayano Appendix A gives the standard Lefschetz "
                    "handle decomposition with sixteen vanishing handles, "
                    "the fiber handle R, the section handle S, four closing "
                    "three-handles, and one four-handle"
                ),
                "ordered_thimble_pairing": (
                    "Auroux's upper-triangular ordered-thimble form lifts "
                    "equivariantly by replacing ordinary curve intersection "
                    "with the Massuyeau--Turaev homotopy-intersection Fox "
                    "pairing; this is exactly the matrix reconstructed here"
                ),
                "section_basing": (
                    "choose the section-handle core in the cap and its lift "
                    "through the common basepoint. It has zero boundary, is "
                    "disjoint from every vanishing thimble, pairs once with "
                    "R at the identity deck element, and has square -2; a "
                    "different lift only multiplies its basis vector by a "
                    "Laurent unit"
                ),
                "reduced_form_argument": (
                    "ker(d_2) is the certified free rank-15 cycle module. "
                    "The unit P_n block splits it as P_n plus its rank-3 "
                    "orthogonal complement. Over Q(u,v), Poincare duality "
                    "and Euler characteristic give H_2 rank 12, so that "
                    "complement is exactly the cycle-pairing radical. The "
                    "image of d_3 lies in this radical; hence quotienting by "
                    "d_3 and then by the radical leaves precisely P_n"
                ),
                "claim_level": "exact_external",
            },
            "interpretation": (
                "P_n is the actual nonsingular reduced rank-12 equivariant "
                "intersection form of X_n, and the explicit U_n below makes "
                "all reduced forms mutually Laurent-isometric"
            ),
            "exact_all_n_congruence": {
                "row_r": [
                    _serialize_laurent(entry) for entry in congruence_row_r
                ],
                "column_x": [
                    _serialize_laurent(entry) for entry in congruence_column_x
                ],
                "column_z": [
                    _serialize_laurent(entry) for entry in congruence_column_z
                ],
                "alpha": _serialize_laurent(congruence_alpha),
                "definitions": [
                    "A=x*r",
                    "B=alpha*z*r",
                    "U_n=I+n*A+n^2*B",
                    "U_n_inverse=I-n*A-n^2*B",
                ],
                "coefficient_identities": {
                    "r_x_zero": True,
                    "r_z_zero": True,
                    "A_squared_zero": True,
                    "A_B_zero": True,
                    "B_A_zero": True,
                    "B_squared_zero": True,
                    "L=A^*P_0+P_0A": True,
                    "Q=A^*P_0A+B^*P_0+P_0B": True,
                    "A^*P_0B+B^*P_0A=0": True,
                    "B^*P_0B=0": True,
                },
                "theorem": (
                    "U_n^* P_0 U_n=P_n for every n in Z; hence "
                    "U_m^(-1) U_n gives a Laurent-unimodular isometry "
                    "between P_n and P_m"
                ),
                "project_cycle_convention": (
                    "V_n=conjugate(U_n) satisfies "
                    "V_n^T P_0 conjugate(V_n)=P_n"
                ),
                "sample_exponents_checked_directly": list(
                    congruence_sample_exponents
                ),
                "all_n_reason": (
                    "expansion has degrees zero through four; the displayed "
                    "coefficient identities match P_0+nL+n^2Q and kill the "
                    "cubic and quartic terms, while A^2=AB=BA=B^2=0 gives "
                    "the explicit inverse"
                ),
            },
            "lifted_rim_torus_class": {
                "torus": "T_n=d x gamma",
                "lift_to_universal_cover": {
                    "exists_as_compact_torus": True,
                    "d_direction": (
                        "trivial in pi_1(X_n): d bounds in a Matsumoto "
                        "disk piece"
                    ),
                    "gamma_direction": (
                        "trivial in pi_1(X_n): the capped Matsumoto block is "
                        "the identity relative to the section point, so the "
                        "fibered gamma loop is homotopic to the section loop, "
                        "which bounds in the global section"
                    ),
                    "pointed_total_is_identity": pointed_total_is_identity,
                },
                "detector_cycles": {
                    "construction": (
                        "use the certified block-2 transport cycle: one "
                        "conjugated a-thimble corrected by the finite Laurent "
                        "combination of source thimbles prescribed by the "
                        "boundary transition matrix; "
                        "at n=0 it is the literal two-thimble matching sphere"
                    ),
                    "equivariant_intersection_rule": (
                        "Z_(a,n) dot T_n = eta(a,d), up to simultaneous "
                        "choice of lift and orientation"
                    ),
                    "source_pairings": {
                        label: _serialize_laurent(pairing)
                        for label, pairing in rim_curve_intersections.items()
                    },
                    "B_1_detector": "eta(B_1,d)=1-u^-2 != 0",
                    "all_augmentations_zero": True,
                    "sample_exponents_checked": {
                        str(exponent): {
                            label: _serialize_laurent(pairing)
                            for label, pairing in pairings.items()
                        }
                        for exponent, pairings in (
                            sample_rim_curve_intersections.items()
                        )
                    },
                    "all_n_reason": (
                        "d fixes its support curve and acts trivially on the "
                        "Z^2 quotient; the exact square-zero Fox-Jacobian "
                        "identities prove that every d^n preserves eta"
                    ),
                },
                "reduced_right_pairing_coordinate_all_n": {
                    "basis": (
                        "the selected 12-cycle basis used for base_matrix_P_0"
                    ),
                    "rho": _serialize_laurent(rim_scalar_rho),
                    "formula": (
                        "tau_n=(1-u^-1)z for every n in Z, where "
                        "P_n*tau_n is the column of pairings with T_n"
                    ),
                    "coordinate": [
                        _serialize_laurent(entry) for entry in rim_reduced_class
                    ],
                    "P_0_times_coordinate": [
                        _serialize_laurent(entry) for entry in rim_pairing_vector
                    ],
                    "deformation_annihilation": {
                        "L_times_coordinate_zero": True,
                        "Q_times_coordinate_zero": True,
                        "consequence": "P_n times coordinate is independent of n",
                    },
                    "marked_congruence": {
                        "r_times_coordinate_zero": True,
                        "U_n_times_tau_n_equals_tau_n": True,
                        "project_convention": (
                            "V_n=conjugate(U_n) fixes conjugate(tau_n), the "
                            "left-cycle class coordinate"
                        ),
                        "consequence": (
                            "the certified all-n reduced-form isometries also "
                            "identify the marked lifted rim-torus classes"
                        ),
                    },
                    "augmentation_is_zero": True,
                    "interpretation": (
                        "tau_n is the right-pairing coordinate after the stated "
                        "lift and orientation choices; in the left-cycle "
                        "coefficient convention the class coordinate is its "
                        "Laurent involution. No claim about an omitted radical "
                        "component is needed"
                    ),
                },
                "conclusion": (
                    "every chosen lift of T_n represents a nonzero class in "
                    "H_2(tilde X_n), detected already by the B_1 matching "
                    "sphere"
                ),
                "middle_level_consequence": (
                    "in the lower 2-handle cobordism, B_n bounds the cocore "
                    "while A_n maps to the lifted T_n class; injectivity of "
                    "H_2(tilde X_n)->H_2(tilde W_-) therefore proves that "
                    "A_n and B_n are not homotopic"
                ),
                "scope": (
                    "this closes only the canonical direct Gabai light-bulb "
                    "route. It proves neither diffeomorphism nor "
                    "nondiffeomorphism of X_n and X_(n+1)"
                ),
            },
            "former_remaining_problem": (
                "the unstabilized smooth type was resolved by the separate "
                "section-completed pair extension E=Z"
            ),
            "congruence_status": (
                "proved for every integer n for the actual reduced "
                "equivariant forms by the explicit Laurent-unimodular U_n"
            ),
            "scope": (
                "the encoded algebra plus the cited standard handle geometry "
                "prove reduced-form isometry and, by HKT, orientation-"
                "preserving homeomorphism of all X_n. This algebraic package "
                "does not itself prove the unstabilized diffeomorphism; the "
                "separate pair-extension theorem does"
            ),
        },
        "identity_sum_formal_thimble_screen": {
            "coefficient_ring": "Z[u^+/-1,v^+/-1]",
            "ordered_two_handle_labels": [
                *ordered_thimble_labels,
                "surface_R",
            ],
            "homotopy_intersection_generator_matrix": [
                [_serialize_laurent(entry) for entry in row]
                for row in _homotopy_intersection_matrix_ZZ2()
            ],
            "right_fox_rows": {
                label: [
                    _serialize_laurent(entry)
                    for entry in right_fox_row_in_ZZ2(tuple(word))
                ]
                for label, word in {
                    **vanishing_words,
                    "surface_R": SURFACE_RELATOR_WORD,
                }.items()
            },
            "formal_cycle_basis": {
                label: [_serialize_laurent(entry) for entry in vector]
                for label, vector in formal_cycle_basis.items()
            },
            "formal_hermitian_form": [
                [_serialize_laurent(entry) for entry in row]
                for row in formal_thimble_form
            ],
            "hermitian_checked": True,
            "fraction_field_rank": 12,
            "fraction_field_radical_basis": [
                [_serialize_laurent(entry) for entry in vector]
                for vector in formal_radical_basis
            ],
            "radical_scope": (
                "the two displayed Laurent vectors span the radical after "
                "passing to Q(u,v); no saturated integral-radical claim is "
                "made"
            ),
            "nondegenerate_minor_indices": list(thimble_minor_indices),
            "nondegenerate_minor_determinant": _serialize_laurent(
                thimble_minor_determinant
            ),
            "determinant_factorization": (
                "u+2+u^-1=(u+1)^2/u=(u+1)*(u^-1+1)"
            ),
            "augmentation": {
                "rank": 12,
                "radical_basis": [list(vector) for vector in augmented_radical_basis],
                "same_minor_determinant": 4,
                "interpretation": (
                    "the displayed ordinary thimble lattice is an index-two "
                    "shadow of the unimodular reduced lattice"
                ),
            },
            "conclusion": (
                "the exact formal equivariant two-skeleton thimble form has "
                "a norm-(u+1) determinant defect; equivariant lifts of the "
                "ordinary cap and three-handle data must supply any "
                "saturation to the full reduced equivariant form"
            ),
            "scope": (
                "this is the relative two-skeleton/thimble lattice, not the "
                "full equivariant intersection form of X_0; quotienting its "
                "fraction-field radical or adjoining 1/(u+1) without the "
                "closing-handle image is not justified"
            ),
        },
        "relation_module_screen": {
            "coefficient_ring": "Z[u^+/-1,v^+/-1]",
            "fox_row_serialization": "[u_exponent,v_exponent,coefficient]",
            "fox_rows": {
                label: [_serialize_laurent(entry) for entry in row]
                for label, row in fox_rows.items()
            },
            "exact_span_identities": {
                "c": "Fox(c)=(v/u)Fox(B_0)-(v/u)Fox(B_1)+Fox(B_2)",
                "d": (
                    "Fox(d)=(v+1)Fox(B_0)-(u^2+v)Fox(B_1)"
                    "+(u^2+u)Fox(B_2)"
                ),
            },
            "tietze_elimination": {
                "eliminated_generators": ["x_1 via B_0", "x_3 via B_1"],
                "remaining_generators": {"b": "x_2", "z": "x_4"},
                "substitution": "x_3=z*b^2",
                "reduced_relators": {
                    label: list(word) for label, word in reduced_relators.items()
                },
                "q_notation": "q=b^-1*z*b*z^-1",
                "d_identity": (
                    "d=(b*q*b^-1)*(b^2*q*b^-2) in the reduced free group"
                ),
            },
            "augmentation_and_framing_parity": {
                "ordered_source_handles": ["B_0", "B_1", "B_2", "c"],
                "c_coefficients_over_B_handles": list(c_augmentations),
                "d_coefficients_over_B_handles": list(d_augmentations),
                "d_from_c_core_coefficients": list(d_from_c_core_coefficients),
                "source_handle_framing_parities": [1, 1, 1, 1],
                "candidate_framing_parity": d_from_c_framing_parity,
                "positive_lefschetz_handle_framing_parity": 1,
                "conclusion": (
                    "the displayed relation-module/Andrews--Curtis candidate "
                    "cannot itself be a positive Lefschetz-framed d-handle"
                ),
                "scope": (
                    "this parity calculation audits only the displayed "
                    "handle-core class; it does not classify all framed "
                    "disks or all ordinary diffeomorphism extensions"
                ),
            },
            "framed_annulus_extension_screen": {
                "candidate_coefficients": list(d_from_c_core_coefficients),
                "ordered_source_handles": ["B_0", "B_1", "B_2", "c"],
                "first_block_ordered_thimble_form": [
                    list(row) for row in first_block_ordered_thimble_form
                ],
                "candidate_ordered_self_value": displayed_d_core_self_value,
                "split_d_particular": [
                    _serialize_laurent(entry) for entry in split_d_particular
                ],
                "split_d_particular_self_pairing": _serialize_laurent(
                    split_d_self_pairing
                ),
                "ordinary_zero_adjustment": {
                    "operation": (
                        "subtract the B_0 duplicate-difference cycle from "
                        "the split particular solution"
                    ),
                    "relative_vector": [
                        _serialize_laurent(entry) for entry in planar_candidate
                    ],
                    "ordinary_self_value": _laurent_augmentation(
                        planar_candidate_self_pairing
                    ),
                    "full_equivariant_self_pairing": _serialize_laurent(
                        planar_candidate_self_pairing
                    ),
                    "conclusion": (
                        "ordinary square zero is caused by cancellation "
                        "between deck translates; the full value is "
                        "-2+u+u^-1 and is not a planar-disk certificate"
                    ),
                },
                "affine_adjustment_gram": {
                    "basis_labels": [
                        "split_d_particular",
                        *kernel_labels,
                    ],
                    "matrix": [
                        [
                            _serialize_laurent(search_gram[row][column])
                            for column in range(len(search_gram))
                        ]
                        for row in range(len(search_gram))
                    ],
                    "coefficient_constraint": (
                        "the split_d_particular coefficient is fixed to 1; "
                        "the other six coefficients range over the Laurent ring"
                    ),
                },
                "duplicate_cycle_gram_B0_B1_B2": [
                    [
                        _serialize_laurent(search_gram[row][column])
                        for column in range(1, 4)
                    ]
                    for row in range(1, 4)
                ],
                "closed_kernel_isotropic_screen": {
                    "claim_status": "formal",
                    "kernel_basis": list(kernel_labels),
                    "fraction_field_rank": 4,
                    "radical_generators_over_fraction_field": [
                        [
                            _serialize_laurent(entry)
                            for entry in radical_vector
                        ]
                        for radical_vector in (
                            radical_vector_1,
                            radical_vector_2,
                        )
                    ],
                    "radical_independence_minor": _serialize_laurent(
                        radical_independence_minor
                    ),
                    "all_5_by_5_minors_zero": True,
                    "unitary_principal_minor_blocks": {
                        "indices_0_1_4_5": [
                            _serialize_laurent(value)
                            for value in negative_block_away_from_u_one
                        ],
                        "indices_2_3_4_5": [
                            _serialize_laurent(value)
                            for value in negative_block_at_u_one
                        ],
                        "interpretation": (
                            "on |u|=1 the respective second minors are "
                            "2-u-u^-1=4 sin^2(theta/2) and "
                            "2+u+u^-1=4 cos^2(theta/2); at least one is "
                            "positive, and the leading signs are -,+,-,+"
                        ),
                    },
                    "unitary_signature": "four negative and two zero",
                    "isotropic_implies_radical": (
                        "an identically zero Laurent self-pairing evaluates "
                        "to zero in a negative-semidefinite Hermitian form "
                        "at every unitary character; hence the evaluated "
                        "vector is radical everywhere and polynomial "
                        "density gives Hx=0"
                    ),
                    "right_radical_equations": [
                        "x_4=x_5=0",
                        "x_0+x_1+x_2+x_3=0",
                        "(u+v)x_0+u(v+1)x_1+u(u+1)x_2=0",
                    ],
                    "mod_2_first_order_equations_at_augmentation": [
                        "epsilon(x_0)=epsilon(x_2) mod 2",
                        "epsilon(x_0)=epsilon(x_1) mod 2",
                        "epsilon(x_0)+epsilon(x_1)+epsilon(x_2)=0 mod 2",
                    ],
                    "certified_parity_consequence": (
                        "every exactly isotropic closed-kernel vector has "
                        "even augmentation on its B_0_difference "
                        "coefficient"
                    ),
                    "fixed_handlebody_conclusion": (
                        "no exact equivariantly square-zero thimble chain in "
                        "the fixed common-whisker handlebody can use a "
                        "primitive odd B_0 matching-pair coefficient"
                    ),
                    "scope": (
                        "an exact algebraic obstruction in the displayed "
                        "ordered-thimble model; it does not classify embedded "
                        "cuffs after adding canceling handles or changing the "
                        "handlebody"
                    ),
                },
                "bounded_zero_pairing_searches": {
                    "constant_all_six_kernel_coefficients": {
                        "coefficient_box": [-2, 2],
                        "cases_checked": constant_adjustments_checked,
                        "zero_pairing_witnesses": constant_zero_witnesses,
                    },
                    "one_signed_monomial_on_one_kernel_generator": {
                        "kernel_generators": list(kernel_labels),
                        "u_exponent_box": [-6, 6],
                        "v_exponent_box": [-6, 6],
                        "cases_checked": one_monomial_adjustments_checked,
                        "zero_pairing_witnesses": one_monomial_zero_witnesses,
                    },
                    "three_signed_duplicate_monomials_with_ordinary_square_zero": {
                        "kernel_generators": [
                            "B_0_difference",
                            "B_1_difference",
                            "B_2_difference",
                        ],
                        "u_exponent_box": [-2, 2],
                        "v_exponent_box": [-2, 2],
                        "augmentation_coefficient_sum": -1,
                        "cases_checked": (
                            ordinary_zero_duplicate_adjustments_checked
                        ),
                        "zero_pairing_witnesses": equivariant_zero_witnesses,
                    },
                    "scope": (
                        "finite falsification screens only; absence of a "
                        "witness in these sets is not nonexistence of an "
                        "embedded planar disk or of a smooth extension"
                    ),
                },
                "source_theorems": {
                    "Hopf_annulus_trick": (
                        "a relative +/-1 Hopf annulus makes one Dehn twist "
                        "extendible"
                    ),
                    "tube_trick": (
                        "a planar relative-zero annulus makes the square of "
                        "the Dehn twist extendible"
                    ),
                },
                "separating_curve_check": (
                    "d is separating, so no closed curve meets it once; "
                    "the once-intersection propagation criteria do not "
                    "directly turn a source vanishing thimble into an "
                    "extension of t_d"
                ),
                "conclusion": (
                    "the displayed ordered-thimble candidate has self-value "
                    "-2, so neither the Hopf-annulus nor the planar-annulus "
                    "tube-trick hypothesis is presently met"
                ),
                "scope": (
                    "the ordered self-value is an exact algebraic screen, "
                    "not proof that the candidate is represented by an "
                    "embedded disk; it neither proves nor disproves that "
                    "t_d^2 extends by different framed geometry"
                ),
            },
            "full_disk_piece_slide_obstruction": {
                "surface_relator_word": list(SURFACE_RELATOR_WORD),
                "aggregated_column_order": [
                    "B_0",
                    "B_1",
                    "B_2",
                    "c",
                    "surface_R",
                ],
                "actual_handle_inventory": [
                    "B_0^(1)",
                    "B_1^(1)",
                    "B_2^(1)",
                    "c^(1)",
                    "B_0^(2)",
                    "B_1^(2)",
                    "B_2^(2)",
                    "c^(2)",
                    "surface_R",
                ],
                "duplicate_basing_rule": (
                    "duplicate based Fox columns differ at most by Laurent "
                    "group units; absorb those units into the coefficients, "
                    "whose augmentations are unchanged"
                ),
                "handle_framing_parities": [1, 1, 1, 1, 1, 1, 1, 1, 0],
                "independence_minor_rows_0_1_3": _serialize_laurent(
                    independence_minor
                ),
                "kernel_generators": {
                    "c_syzygy": [
                        _serialize_laurent(coefficient)
                        for coefficient in c_syzygy
                    ],
                    "surface_syzygy": [
                        _serialize_laurent(coefficient)
                        for coefficient in surface_syzygy
                    ],
                },
                "kernel_completeness_reason": (
                    "B_0,B_1,B_2 are independent over the Laurent fraction "
                    "field by the nonzero minor; the two syzygies have unit "
                    "c and surface_R coordinates, so they generate the full "
                    "Laurent-module kernel"
                ),
                "full_nine_column_kernel": {
                    "common_whisker_column_order": [
                        "B_0^(1)",
                        "B_1^(1)",
                        "B_2^(1)",
                        "c^(1)",
                        "B_0^(2)",
                        "B_1^(2)",
                        "B_2^(2)",
                        "c^(2)",
                        "surface_R",
                    ],
                    "basis": {
                        label: [
                            _serialize_laurent(coefficient)
                            for coefficient in vector
                        ]
                        for label, vector in full_disk_piece_kernel_basis.items()
                    },
                    "rank": 6,
                    "basis_completion": [
                        "coordinate vector B_0^(1)",
                        "coordinate vector B_1^(1)",
                        "coordinate vector B_2^(1)",
                        *full_disk_piece_kernel_basis.keys(),
                    ],
                    "basis_recovery": (
                        "the four second-copy coordinates recover the four "
                        "duplicate-difference coefficients; the surface_R "
                        "coordinate recovers the surface syzygy; the sum of "
                        "the two c coordinates recovers the c syzygy; the "
                        "first three coordinates then recover the complement"
                    ),
                    "boundary_in_completed_basis": [
                        "Fox(B_0)",
                        "Fox(B_1)",
                        "Fox(B_2)",
                        "0",
                        "0",
                        "0",
                        "0",
                        "0",
                        "0",
                    ],
                    "conclusion": (
                        "the universal-cover two-handle chain kernel of one "
                        "Matsumoto disk piece is a free Laurent module of "
                        "rank six in this common-whisker handle model"
                    ),
                    "scope": (
                        "this computes the module and an explicit basis but "
                        "not its equivariant intersection pairing; handle "
                        "order, framings, and equivariant linking remain "
                        "additional data"
                    ),
                },
                "d_particular_solution": [
                    _serialize_laurent(coefficient)
                    for coefficient in d_disk_piece_particular
                ],
                "solution_and_kernel_odd_handle_augmentations": list(
                    disk_piece_parity_functionals
                ),
                "all_solution_framing_parity": 0,
                "conclusion": (
                    "with the one-handlebody fixed, no sequence of slides "
                    "among the eight Lefschetz 2-handles and the surface "
                    "2-handle can produce a positive Lefschetz-framed "
                    "d-handle"
                ),
                "scope": (
                    "this does not rule out Kirby moves involving new "
                    "canceling handle pairs, a different handlebody, or an "
                    "ordinary diffeomorphism extension not represented by "
                    "such fixed-handlebody 2-handle slides"
                ),
            },
            "interpretation": (
                "B_2 and c reduce to two copies of q, giving an exact "
                "unframed Andrews--Curtis candidate for replacing the c "
                "copy by d"
            ),
            "limitation": (
                "all fixed-handlebody two-handle-slide candidates have "
                "certified even framing parity, but the calculation does not "
                "classify all framed disks or extensions of t_d; no "
                "unstabilized diffeomorphism follows from this calculation alone"
            ),
        },
        "unstabilized_diffeomorphism_theorem": {
            "statement": (
                "For every m,n in Z, X_m and X_n are orientation-preservingly "
                "diffeomorphic as unmarked smooth four-manifolds."
            ),
            "pair_extension_subgroup": extension["problem"][
                "proved_extension_subgroup"
            ],
            "mechanism": (
                "the section-completed Niu barbell extends d over one "
                "Matsumoto pair; absorb d^(n-m) into that summand of the "
                "fiber sum"
            ),
            "preserves_displayed_fibration_or_neck": False,
            "scope": (
                "unmarked orientation-preserving diffeomorphism; no claim "
                "that the chosen fibrations, sections, or fiber-sum necks "
                "are equivalent"
            ),
            "geometric_proof_source": (
                "reports/MATSUMOTO_EXTENSION_SUBGROUP.md, Theorem 5.1"
            ),
        },
        "topology": {
            **_total_space_arithmetic(),
            "minimal_symplectic": True,
            "symplectic_Kodaira_dimension": 1,
            "surgery_torus": "T=d x gamma",
            "surgery_torus_homology_class": 0,
            "nullhomology_reason": (
                "d bounds a once-punctured torus S in the fiber and the "
                "Matsumoto block has identity boundary monodromy, so "
                "T is the boundary of S x gamma"
            ),
            "complement_H1": "Z^3",
            "complement_H1_exact_sequence": (
                "0 -> Z<mu_T> -> H_1(X_n\\nu T) -> Z^2 -> 0"
            ),
            "published_pi1_isomorphism_hypothesis_holds": False,
            "nonspin_complement_witness": (
                "a square-minus-one genus-one component of a reducible "
                "Matsumoto singular fiber, disjoint from T"
            ),
        },
        "stable_theorem": {
            "statement": (
                "For every m,n in Z, X_m#(S^2 x S^2) is orientation-"
                "preservingly diffeomorphic to X_n#(S^2 x S^2)."
            ),
            "adjacent_step": [
                "split the integral torus-surgery trace into a five-dimensional 2-handle and 3-handle",
                "the lower attaching circle is d, nullhomotopic in the common complement",
                "the upper attaching circle is the old meridian mu_T",
                "the +/-1 filling relation mu_T^(+/-1) d=1 makes mu_T nullhomotopic upstairs",
                "the common complement is nonspin, removing the twisted-versus-untwisted stabilization ambiguity",
            ],
            "iteration": "compose the adjacent one-stable diffeomorphisms",
            "uses_published_proposition_verbatim": False,
            "reason_for_separate_proof": (
                "the published sufficient hypothesis pi_1(complement)->pi_1(X) "
                "is an isomorphism fails because the nullhomologous torus has "
                "an extra meridional H_1 class"
            ),
        },
        "unstabilized_homeomorphism_theorem": {
            "statement": (
                "For every m,n in Z, X_m and X_n are orientation-preservingly "
                "homeomorphic."
            ),
            "reduced_equivariant_form": (
                "the actual reduced form of X_n is the rank-12 Laurent "
                "Hermitian matrix P_n"
            ),
            "isometry": (
                "U_n^* P_0 U_n=P_n and U_m^(-1)U_n gives the pairwise "
                "isometry, with the identity automorphism of pi_1=Z^2"
            ),
            "classification_input": (
                "Hambleton--Kreck--Teichner Theorem A for B(1)=Z^2"
            ),
            "matching_data": [
                "pi_1=Z^2 with the identity isomorphism",
                "w_2-type III for every X_n",
                "Kirby--Siebenmann invariant zero because every X_n is smooth",
            ],
            "scope": (
                "topological only; neither HKT nor the Laurent congruence "
                "supplies an unstabilized diffeomorphism. The separate "
                "pair-extension theorem supplies it"
            ),
        },
        "evidence_boundary": {
            "proved": [
                "the exact adjacent integral fibered-Luttinger model",
                "nullhomology of the surgery torus and H_1=Z^3 for its complement",
                "nullhomotopy of both loop-surgery attaching circles in each adjacent trace",
                "one-stable diffeomorphism of every pair of total spaces",
                (
                    "the exact ordinary cap/section completion of the "
                    "identity-sum thimble lattice and its primitive "
                    "rank-two closing-handle radical"
                ),
                (
                    "the exact section-completed equivariant handle model, "
                    "the identification of P_n with the actual reduced form, "
                    "and its explicit all-n Laurent congruence"
                ),
                "orientation-preserving homeomorphism of every pair X_m,X_n",
                (
                    "the identity member X_0 is the standard elliptic "
                    "surface E(1,1), while for every nonzero exponent the "
                    "literal gluing does not patch any elliptic deck "
                    "involution of the two standard Matsumoto pieces"
                ),
                (
                    "the closed Matsumoto fiber in the ruled summand is "
                    "non-characteristic and H_1(Y;Z_2) has rank two, so "
                    "the standard Lawande--Saha Rokhlin-form obstruction "
                    "does not apply; the Torelli action supplies an "
                    "independent homological-collapse check"
                ),
                (
                    "for every n, the ordinary Seiberg--Witten basic-class "
                    "set is exactly {K_n,-K_n}, with unit coefficients"
                ),
                (
                    "after compatible orientation choices for pi_1=Z^2, "
                    "K_n equals c_n^*(eta) for every n; hence the canonical/"
                    "classifying-space marked package is also constant"
                ),
                (
                    "all X_n are the 1/n fillings of one fixed torus "
                    "complement, and every common zero-surgery MMS orbit "
                    "sum is forced to vanish"
                ),
                (
                    "the lifted surgery torus has nonzero reduced universal-"
                    "cover class, detected by eta(B_1,d)=1-u^-2, and the two "
                    "canonical middle-level sphere cores are not homotopic"
                ),
                (
                    "the section-completed Niu barbell proves E=Z and hence "
                    "all X_m,X_n are orientation-preservingly diffeomorphic "
                    "as unmarked smooth four-manifolds"
                ),
            ],
            "formal": [
                (
                    "the earlier section-free identity-sum thimble screen, "
                    "retained only as a diagnostic of its saturation defect"
                ),
            ],
            "not_proved": [
                (
                    "the individual zero-surgery Seiberg--Witten terms; "
                    "only every core-torus orbit sum is proved zero"
                ),
                (
                    "whether the unstabilized diffeomorphisms identify any "
                    "chosen fibrations, sections, or fiber-sum necks"
                ),
            ],
        },
    }


_AUDIT = _audit()


def matsumoto_total_space_audit_data() -> dict[str, Any]:
    """Return a detached deterministic copy of the total-space audit."""

    return copy.deepcopy(_AUDIT)


def verify_matsumoto_total_space_audit(data: Mapping[str, Any]) -> None:
    """Reject malformed, stale, or altered total-space audit data."""

    if data.get("schema") != SCHEMA:
        raise CertificateError("unsupported Matsumoto total-space audit schema")
    if data != _AUDIT:
        raise CertificateError("Matsumoto total-space audit does not match regeneration")
