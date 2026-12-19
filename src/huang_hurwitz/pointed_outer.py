"""Independent exact outer-automorphism model for the pointed five-chain.

This derives the pointed genus-two action from the double branched cover,
rather than from a triangulation package.

Let ``x_1,...,x_6`` be order-two meridians in the orbifold fundamental group
of the six-cone-point disk.  The even subgroup is the fundamental group of
the branched cover ``Sigma_2^2``.  With ``a_i=x_i*x_6`` it is free of rank
five.  Capping the second lifted boundary imposes

    a_5 = a_1^-1 a_2 a_3^-1 a_4,

leaving a free rank-four group.  The braid action fixes its remaining
boundary word.  Finally, capping that boundary while retaining its centre as
a marked point passes from automorphisms to outer automorphisms.  The
Dehn--Nielsen--Baer theorem makes equality in this outer action faithful.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import product
from typing import Any, Iterable, Mapping

from .braid import BraidWord
from .free_group import FreeGroupAutomorphism, FreeWord


RANK = 4
BOUNDARY_WORD = FreeWord.from_letters((1, -2, 3, -4, -1, 2, -3, 4))
_CAPPED_GENERATOR = FreeWord.from_letters((-1, 2, -3, 4))
_CAPPING_SUBSTITUTION = tuple(
    FreeWord.generator(index) for index in range(1, RANK + 1)
) + (_CAPPED_GENERATOR,)


def _inverse_letters(letters: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-letter for letter in reversed(letters))


def _cyclic_conjugates(letters: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    return tuple(letters[index:] + letters[:index] for index in range(len(letters)))


@lru_cache(maxsize=1)
def _closed_surface_dehn_rules() -> tuple[
    tuple[tuple[int, ...], tuple[int, ...]], ...
]:
    """Return the symmetrized Dehn rules for the closed genus-two relator."""

    relator = BOUNDARY_WORD.letters
    symmetrized = _cyclic_conjugates(relator) + _cyclic_conjugates(
        _inverse_letters(relator)
    )
    rules = {
        (cyclic[:length], _inverse_letters(cyclic[length:]))
        for cyclic in symmetrized
        for length in range(len(relator) // 2 + 1, len(relator) + 1)
    }
    return tuple(sorted(rules, key=lambda rule: (-len(rule[0]), rule[0])))


def reduce_closed_surface_word(word: FreeWord) -> FreeWord:
    """Apply Dehn's exact word algorithm for ``pi_1(Sigma_2)``.

    ``BOUNDARY_WORD`` is the boundary of the standard genus-two polygon.
    After capping, a subword longer than half of a cyclic conjugate of that
    boundary relator can be replaced by the inverse complementary subword.
    Every replacement strictly shortens the freely reduced word.
    """

    if not isinstance(word, FreeWord):
        raise TypeError("expected a FreeWord")
    letters = word.letters
    rules = _closed_surface_dehn_rules()
    while True:
        replaced = False
        for position in range(len(letters)):
            for left, right in rules:
                if letters[position : position + len(left)] != left:
                    continue
                letters = FreeWord.from_letters(
                    letters[:position]
                    + right
                    + letters[position + len(left) :]
                ).letters
                replaced = True
                break
            if replaced:
                break
        if not replaced:
            return FreeWord(letters)


def closed_surface_words_equal(left: FreeWord, right: FreeWord) -> bool:
    """Decide equality in the closed genus-two surface group."""

    if not isinstance(left, FreeWord) or not isinstance(right, FreeWord):
        raise TypeError("expected FreeWord inputs")
    difference = left * right.inverse()
    return not reduce_closed_surface_word(difference).letters


def _orbifold_reduce(letters: tuple[int, ...]) -> tuple[int, ...]:
    """Reduce in the free product of six copies of ``C_2``."""

    stack: list[int] = []
    for letter in letters:
        generator = abs(letter)
        if generator < 1 or generator > 6:
            raise ValueError("orbifold letters use generators 1 through 6")
        if stack and stack[-1] == generator:
            stack.pop()
        else:
            stack.append(generator)
    return tuple(stack)


def _orbifold_substitute(
    word: tuple[int, ...], images: tuple[tuple[int, ...], ...]
) -> tuple[int, ...]:
    result: tuple[int, ...] = ()
    for letter in word:
        result = _orbifold_reduce(result + images[abs(letter) - 1])
    return result


def _rewrite_even_orbifold_word(word: tuple[int, ...]) -> FreeWord:
    """Reidemeister--Schreier rewrite using ``a_i=x_i*x_6``."""

    output: list[int] = []
    odd = False
    for generator in word:
        if generator < 6:
            output.append(-generator if odd else generator)
        odd = not odd
    if odd:
        raise ValueError("orbifold word is not in the even cover subgroup")
    return FreeWord.from_letters(output)


def lift_even_orbifold_word(letters: tuple[int, ...]) -> FreeWord:
    """Lift an even word in the six order-two meridians to the capped cover."""

    if any(
        not isinstance(letter, int)
        or isinstance(letter, bool)
        or abs(letter) < 1
        or abs(letter) > 6
        for letter in letters
    ):
        raise ValueError("orbifold letters use generators 1 through 6")
    normalized = tuple(abs(letter) for letter in letters)
    return _rewrite_even_orbifold_word(normalized).substitute(
        _CAPPING_SUBSTITUTION
    )


def _orbifold_artin_generator(
    index: int, sign: int
) -> tuple[tuple[int, ...], ...]:
    if index < 1 or index > 5:
        raise ValueError("B_6 generator index must lie from 1 through 5")
    if sign not in (-1, 1):
        raise ValueError("generator sign must be -1 or 1")
    images = [(generator,) for generator in range(1, 7)]
    if sign > 0:
        images[index - 1] = (index, index + 1, index)
        images[index] = (index,)
    else:
        images[index - 1] = (index + 1,)
        images[index] = (index + 1, index, index + 1)
    return tuple(images)


@lru_cache(maxsize=None)
def _generator_automorphism(index: int, sign: int) -> FreeGroupAutomorphism:
    orbifold_images = _orbifold_artin_generator(index, sign)
    cover_images = tuple(
        _rewrite_even_orbifold_word(
            _orbifold_substitute((generator, 6), orbifold_images)
        )
        for generator in range(1, 6)
    )
    return FreeGroupAutomorphism(
        tuple(
            image.substitute(_CAPPING_SUBSTITUTION)
            for image in cover_images[:RANK]
        )
    )


@lru_cache(maxsize=None)
def _evaluate(letters: tuple[int, ...]) -> FreeGroupAutomorphism:
    result = FreeGroupAutomorphism.identity(RANK)
    for letter in letters:
        result = result.compose(
            _generator_automorphism(
                abs(letter), 1 if letter > 0 else -1
            )
        )
    return result


def _inner_conjugator(
    automorphism: FreeGroupAutomorphism,
) -> tuple[int, ...] | None:
    """Return ``w`` if every generator maps to ``w*x_i*w^-1``."""

    candidates: list[tuple[int, ...]] = []
    for index, image in enumerate(automorphism.images, start=1):
        letters = image.letters
        if len(letters) % 2 == 0:
            continue
        middle = (len(letters) - 1) // 2
        prefix = letters[:middle]
        if letters[middle] != index:
            continue
        if letters[middle + 1 :] != tuple(
            -letter for letter in reversed(prefix)
        ):
            continue
        candidates.append(prefix)

    for candidate in sorted(candidates, key=len, reverse=True):
        conjugator = FreeWord(candidate)
        inverse = conjugator.inverse()
        if all(
            image
            == conjugator * FreeWord.generator(index) * inverse
            for index, image in enumerate(automorphism.images, start=1)
        ):
            return candidate
    return None


def _degree_two_magnus(
    word: FreeWord,
) -> tuple[tuple[int, ...], tuple[tuple[int, ...], ...]]:
    """Return the degree-one and degree-two truncated Magnus coefficients."""

    linear = [0] * RANK
    quadratic = [[0] * RANK for _ in range(RANK)]
    for letter in word.letters:
        index = abs(letter) - 1
        sign = 1 if letter > 0 else -1
        updated = [row[:] for row in quadratic]
        for left in range(RANK):
            updated[left][index] += linear[left] * sign
        if sign < 0:
            updated[index][index] += 1
        linear[index] += sign
        quadratic = updated
    return tuple(linear), tuple(tuple(row) for row in quadratic)


ClassTwoOuterState = tuple[int, ...]


def _class_two_state_from_automorphism(
    automorphism: FreeGroupAutomorphism, modulus: int
) -> ClassTwoOuterState:
    linear_parts: list[int] = []
    quadratic_parts: list[int] = []
    for image in automorphism.images:
        linear, quadratic = _degree_two_magnus(image)
        linear_parts.extend(coordinate % modulus for coordinate in linear)
        quadratic_parts.extend(
            coordinate % modulus for row in quadratic for coordinate in row
        )
    return tuple(linear_parts + quadratic_parts)


def _split_class_two_state(
    state: ClassTwoOuterState,
) -> tuple[
    tuple[tuple[int, ...], ...],
    tuple[tuple[int, ...], ...],
]:
    expected = RANK * RANK + RANK * RANK * RANK
    if len(state) != expected:
        raise ValueError(f"a class-two state must have length {expected}")
    linear = tuple(
        state[index * RANK : (index + 1) * RANK]
        for index in range(RANK)
    )
    offset = RANK * RANK
    quadratic = tuple(
        state[
            offset + index * RANK * RANK :
            offset + (index + 1) * RANK * RANK
        ]
        for index in range(RANK)
    )
    return linear, quadratic


def compose_class_two_outer_states(
    left: ClassTwoOuterState,
    right: ClassTwoOuterState,
    modulus: int,
) -> ClassTwoOuterState:
    """Compose degree-two Magnus automorphisms modulo ``modulus``.

    The result is ``left`` after ``right``, matching the mapping-class
    multiplication convention used by :class:`FreeGroupAutomorphism`.
    """

    if not isinstance(modulus, int) or isinstance(modulus, bool) or modulus < 2:
        raise ValueError("the modulus must be an integer at least two")
    left_linear, left_quadratic = _split_class_two_state(left)
    right_linear, right_quadratic = _split_class_two_state(right)
    output_linear: list[int] = []
    output_quadratic: list[int] = []

    for generator in range(RANK):
        right_vector = right_linear[generator]
        composed_vector = tuple(
            sum(
                right_vector[index] * left_linear[index][coordinate]
                for index in range(RANK)
            )
            % modulus
            for coordinate in range(RANK)
        )
        output_linear.extend(composed_vector)

        tensor = [0] * (RANK * RANK)
        for index, coefficient in enumerate(right_vector):
            if not coefficient:
                continue
            for coordinate, value in enumerate(left_quadratic[index]):
                tensor[coordinate] = (
                    tensor[coordinate] + coefficient * value
                ) % modulus

        right_tensor = right_quadratic[generator]
        for first in range(RANK):
            left_first = left_linear[first]
            for second in range(RANK):
                coefficient = right_tensor[first * RANK + second]
                if not coefficient:
                    continue
                left_second = left_linear[second]
                for row, first_value in enumerate(left_first):
                    if not first_value:
                        continue
                    for column, second_value in enumerate(left_second):
                        tensor[row * RANK + column] = (
                            tensor[row * RANK + column]
                            + coefficient * first_value * second_value
                        ) % modulus
        output_quadratic.extend(tensor)

    return tuple(output_linear + output_quadratic)


@lru_cache(maxsize=None)
def _class_two_inner_states(modulus: int) -> tuple[ClassTwoOuterState, ...]:
    if not isinstance(modulus, int) or isinstance(modulus, bool) or modulus < 2:
        raise ValueError("the modulus must be an integer at least two")
    states: list[ClassTwoOuterState] = []
    for vector in product(range(modulus), repeat=RANK):
        linear: list[int] = []
        quadratic: list[int] = []
        for generator in range(RANK):
            basis = tuple(
                1 if coordinate == generator else 0
                for coordinate in range(RANK)
            )
            linear.extend(basis)
            quadratic.extend(
                (
                    vector[row] * basis[column]
                    - basis[row] * vector[column]
                )
                % modulus
                for row in range(RANK)
                for column in range(RANK)
            )
        states.append(tuple(linear + quadratic))
    return tuple(states)


@lru_cache(maxsize=None)
def canonical_class_two_outer_state(
    state: ClassTwoOuterState, modulus: int
) -> ClassTwoOuterState:
    """Canonicalize a Magnus state modulo inner automorphisms.

    In nilpotency class two, conjugation by a word depends only on that
    word's homology vector.  Enumerating the finite set of such vectors gives
    an exact canonical representative in the outer quotient.
    """

    return min(
        compose_class_two_outer_states(inner, state, modulus)
        for inner in _class_two_inner_states(modulus)
    )


def generated_class_two_outer_subgroup(
    generators: Iterable[tuple[ClassTwoOuterState, ClassTwoOuterState]],
    modulus: int,
) -> frozenset[ClassTwoOuterState]:
    """Exhaust the finite outer subgroup generated by state/inverse pairs."""

    identity = canonical_class_two_outer_state(
        _class_two_state_from_automorphism(
            FreeGroupAutomorphism.identity(RANK), modulus
        ),
        modulus,
    )
    flattened = tuple(
        canonical_class_two_outer_state(state, modulus)
        for pair in generators
        for state in pair
    )
    seen = {identity}
    frontier = deque((identity,))
    while frontier:
        current = frontier.popleft()
        for generator in flattened:
            neighbor = canonical_class_two_outer_state(
                compose_class_two_outer_states(current, generator, modulus),
                modulus,
            )
            if neighbor in seen:
                continue
            seen.add(neighbor)
            frontier.append(neighbor)
    return frozenset(seen)


def _solve_unique_rational(
    rows: list[list[int]], right_hand_side: list[int]
) -> tuple[Fraction, ...] | None:
    if len(rows) != len(right_hand_side):
        raise ValueError("linear system dimensions disagree")
    if not rows:
        return ()
    column_count = len(rows[0])
    augmented = [
        [Fraction(value) for value in row] + [Fraction(target)]
        for row, target in zip(rows, right_hand_side, strict=True)
    ]
    pivot_columns: list[int] = []
    pivot_row = 0
    for column in range(column_count):
        selected = next(
            (
                row
                for row in range(pivot_row, len(augmented))
                if augmented[row][column]
            ),
            None,
        )
        if selected is None:
            continue
        augmented[pivot_row], augmented[selected] = (
            augmented[selected],
            augmented[pivot_row],
        )
        scale = augmented[pivot_row][column]
        augmented[pivot_row] = [value / scale for value in augmented[pivot_row]]
        for row in range(len(augmented)):
            if row == pivot_row or not augmented[row][column]:
                continue
            multiple = augmented[row][column]
            augmented[row] = [
                value - multiple * pivot
                for value, pivot in zip(
                    augmented[row], augmented[pivot_row], strict=True
                )
            ]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == len(augmented):
            break

    if any(
        all(not row[column] for column in range(column_count)) and row[-1]
        for row in augmented
    ):
        return None
    if len(pivot_columns) != column_count:
        return None
    solution = [Fraction(0) for _ in range(column_count)]
    for row, column in enumerate(pivot_columns):
        solution[column] = augmented[row][-1]
    return tuple(solution)


def _class_two_inner_homology(
    automorphism: FreeGroupAutomorphism,
) -> tuple[int, int, int, int] | None:
    """Recover the closed-surface inner conjugator in degree two.

    The remaining boundary is killed in the closed surface group.  Its
    degree-two Magnus tensor is therefore allowed independently in each
    generator image.  If the induced automorphism is conjugation by a loop
    ``gamma``, the first four unknowns below are ``[gamma]``.
    """

    _, boundary_tensor = _degree_two_magnus(BOUNDARY_WORD)
    difference_tensors: list[tuple[tuple[int, ...], ...]] = []
    for index, image in enumerate(automorphism.images, start=1):
        difference = image * FreeWord.generator(index).inverse()
        linear, quadratic = _degree_two_magnus(difference)
        if any(linear):
            return None
        difference_tensors.append(quadratic)

    # Unknowns are v_1,...,v_4 and one boundary-relator multiple for each
    # generator image.  The Magnus tensor of gamma*x_i*gamma^-1*x_i^-1 is
    # v tensor e_i - e_i tensor v.
    rows: list[list[int]] = []
    targets: list[int] = []
    for generator, tensor in enumerate(difference_tensors):
        for left in range(RANK):
            for right in range(RANK):
                row = [0] * (2 * RANK)
                for coordinate in range(RANK):
                    row[coordinate] = (
                        (1 if left == coordinate and right == generator else 0)
                        - (1 if left == generator and right == coordinate else 0)
                    )
                row[RANK + generator] = boundary_tensor[left][right]
                rows.append(row)
                targets.append(tensor[left][right])
    solution = _solve_unique_rational(rows, targets)
    if solution is None or any(value.denominator != 1 for value in solution[:RANK]):
        return None
    return tuple(int(value) for value in solution[:RANK])  # type: ignore[return-value]


@dataclass(frozen=True, slots=True)
class PointedOuterAutomorphismModel:
    """Faithful exact equality in the five-chain subgroup of ``Mod(S_2,p)``."""

    def identity(self) -> BraidWord:
        return BraidWord(())

    def multiply(self, left: BraidWord, right: BraidWord) -> BraidWord:
        self._validate(left)
        self._validate(right)
        return left.multiply(right)

    def inverse(self, element: BraidWord) -> BraidWord:
        self._validate(element)
        return element.inverse()

    def equal(self, left: BraidWord, right: BraidWord) -> bool:
        self._validate(left)
        self._validate(right)
        difference = left.multiply(right.inverse())
        return _inner_conjugator(_evaluate(difference.letters)) is not None

    def encode(self, element: BraidWord) -> Any:
        self._validate(element)
        return list(element.letters)

    def decode(self, data: Any) -> BraidWord:
        if not isinstance(data, list):
            raise ValueError("a pointed outer word must be a JSON list")
        if any(
            not isinstance(letter, int) or isinstance(letter, bool)
            for letter in data
        ):
            raise ValueError("pointed outer letters must be integers")
        word = BraidWord(tuple(data))
        self._validate(word)
        return word

    def format(self, element: BraidWord) -> str:
        self._validate(element)
        if not element.letters:
            return "1"
        return " ".join(
            str(letter) if letter > 0 else f"{abs(letter)}^-1"
            for letter in element.letters
        )

    def descriptor(self) -> Mapping[str, Any]:
        return {
            "kind": "pointed_genus2_outer_automorphism",
            "source": "B_6 standard five-chain",
            "cover_basis": ["a1=x1*x6", "a2=x2*x6", "a3=x3*x6", "a4=x4*x6"],
            "capped_generator": "a5=a1^-1*a2*a3^-1*a4",
            "boundary_word": list(BOUNDARY_WORD.letters),
            "action": "exact Aut(F_4) action modulo simultaneous inner conjugacy",
            "equality_basis": "Dehn-Nielsen-Baer for the once-punctured surface",
            "multiplication": "(left*right)(x)=left(right(x))",
        }

    def word(self, *letters: int) -> BraidWord:
        word = BraidWord.from_letters(letters)
        self._validate(word)
        return word

    def automorphism(self, element: BraidWord) -> FreeGroupAutomorphism:
        self._validate(element)
        return _evaluate(element.letters)

    def homology_matrix(
        self, element: BraidWord
    ) -> tuple[tuple[int, int, int, int], ...]:
        """Return the action on the abelianization of the cover basis."""

        automorphism = self.automorphism(element)
        columns: list[tuple[int, int, int, int]] = []
        for image in automorphism.images:
            vector = [0] * RANK
            for letter in image.letters:
                vector[abs(letter) - 1] += 1 if letter > 0 else -1
            columns.append(tuple(vector))  # type: ignore[arg-type]
        return tuple(
            tuple(columns[column][row] for column in range(RANK))
            for row in range(RANK)
        )  # type: ignore[return-value]

    def identity_inner_conjugator(
        self, element: BraidWord
    ) -> tuple[int, ...] | None:
        self._validate(element)
        return _inner_conjugator(_evaluate(element.letters))

    def closed_inner_conjugator_matches(
        self, element: BraidWord, conjugator: FreeWord
    ) -> bool:
        """Check an asserted point-pushing loop in the closed surface group.

        The element must induce conjugation by ``conjugator`` after the
        boundary relator is killed.  This method verifies all four generator
        images with the exact genus-two Dehn word algorithm.
        """

        self._validate(element)
        if not isinstance(conjugator, FreeWord):
            raise TypeError("the conjugator must be a FreeWord")
        inverse = conjugator.inverse()
        automorphism = _evaluate(element.letters)
        return all(
            closed_surface_words_equal(
                image,
                conjugator * FreeWord.generator(index) * inverse,
            )
            for index, image in enumerate(automorphism.images, start=1)
        )

    def class_two_outer_state(
        self, element: BraidWord, modulus: int
    ) -> ClassTwoOuterState:
        """Return the canonical degree-two Magnus outer state modulo ``m``."""

        self._validate(element)
        state = _class_two_state_from_automorphism(
            _evaluate(element.letters), modulus
        )
        return canonical_class_two_outer_state(state, modulus)

    def closed_point_push_homology(
        self, element: BraidWord
    ) -> tuple[int, int, int, int] | None:
        """Return the pushing loop's homology when the class-two test applies.

        Callers must separately prove that the element dies after forgetting
        the marked point.  Under that hypothesis the returned vector is the
        homology class of its Birman-kernel loop.
        """

        self._validate(element)
        return _class_two_inner_homology(_evaluate(element.letters))

    def is_identity(self, element: BraidWord) -> bool:
        return self.equal(element, self.identity())

    def calibration_report(self) -> Mapping[str, Any]:
        identity = FreeGroupAutomorphism.identity(RANK)
        positive = tuple(_generator_automorphism(index, 1) for index in range(1, 6))
        negative = tuple(_generator_automorphism(index, -1) for index in range(1, 6))
        inverse_checks = all(
            positive[index].compose(negative[index]).key() == identity.key()
            and negative[index].compose(positive[index]).key() == identity.key()
            for index in range(5)
        )
        boundary_checks = all(
            generator.apply(BOUNDARY_WORD) == BOUNDARY_WORD
            for generator in positive + negative
        )
        braid_checks = all(
            self.equal(
                self.word(index, index + 1, index),
                self.word(index + 1, index, index + 1),
            )
            for index in range(1, 5)
        )
        commutation_checks = all(
            self.equal(self.word(i, j), self.word(j, i))
            for i in range(1, 6)
            for j in range(i + 2, 6)
        )
        full_twist = self.word(1, 2, 3, 4, 5).power(6)
        palindrome = self.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
        centrality = self.multiply(
            self.multiply(
                self.multiply(palindrome, self.word(1)),
                self.inverse(palindrome),
            ),
            self.word(-1),
        )
        return {
            "rank": RANK,
            "generator_inverses": inverse_checks,
            "generators_fix_boundary_word": boundary_checks,
            "adjacent_braid_relations": braid_checks,
            "far_commutations": commutation_checks,
            "full_twist_is_inner_by_boundary": (
                self.identity_inner_conjugator(full_twist)
                == BOUNDARY_WORD.letters
            ),
            "palindrome_square_is_inner_by_boundary": (
                self.identity_inner_conjugator(palindrome.power(2))
                == BOUNDARY_WORD.letters
            ),
            "palindrome_is_nonidentity": not self.is_identity(palindrome),
            "closed_centrality_relator_survives": not self.is_identity(
                centrality
            ),
        }

    def _validate(self, element: BraidWord) -> None:
        if not isinstance(element, BraidWord):
            raise TypeError("expected a BraidWord")
        if any(abs(letter) > 5 for letter in element.letters):
            raise ValueError("pointed five-chain words use generators 1 through 5")
