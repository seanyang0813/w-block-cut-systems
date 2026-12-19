"""Exact five-chain model after capping one Matsumoto section boundary.

The double branched cover of the six-punctured disk is ``Sigma_2^2``.
Capping one boundary component and then the other while retaining the second
cap centre produces a five-chain on the once-punctured genus-two surface.
This module evaluates that chain directly in flipper's exact ``S_2_1``
mapping-class model.

The marked point matters.  In this model the raw ``B_6`` full twist and the
square of the palindromic lift die, but the commutator which is killed after
forgetting the marked point survives.  Thus this is strictly finer than the
closed genus-two model used elsewhere in the project.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Mapping

import flipper

from .braid import BraidWord


POINTED_CHAIN_CURVES: tuple[str, ...] = ("f", "a", "b", "c", "d")


@dataclass(frozen=True, slots=True)
class PointedGenusTwoModel:
    """Words in the five-chain evaluated exactly in ``Mod(Sigma_2,p)``.

    flipper's named mapping classes are left Dehn twists.  Positive project
    letters denote right Dehn twists, so generator ``i`` is the inverse of
    flipper's twist about ``POINTED_CHAIN_CURVES[i-1]``.
    """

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
        return _evaluate(left.letters) == _evaluate(right.letters)

    def encode(self, element: BraidWord) -> Any:
        self._validate(element)
        return list(element.letters)

    def decode(self, data: Any) -> BraidWord:
        if not isinstance(data, list):
            raise ValueError("a pointed genus-two word must be a JSON list")
        if any(
            not isinstance(letter, int) or isinstance(letter, bool)
            for letter in data
        ):
            raise ValueError("pointed genus-two letters must be integers")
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
            "kind": "flipper_pointed_genus2_five_chain",
            "surface": "S_2_1",
            "genus": 2,
            "marked_points": 1,
            "flipper_version": flipper.__version__,
            "chain_curves": list(POINTED_CHAIN_CURVES),
            "positive_letter": "inverse of flipper encode_twist(+1)",
            "multiplication": "(left*right)(curve)=left(right(curve))",
            "equality": "flipper Encoding equality by key-curve images",
            "geometric_scope": (
                "five-chain subgroup after capping one of the two boundary "
                "components and retaining the other cap centre"
            ),
        }

    def word(self, *letters: int) -> BraidWord:
        word = BraidWord.from_letters(letters)
        self._validate(word)
        return word

    def canonical_key(self, element: BraidWord) -> tuple[int, ...]:
        self._validate(element)
        return tuple(_evaluate(element.letters).identify())

    def is_identity(self, element: BraidWord) -> bool:
        self._validate(element)
        return bool(_evaluate(element.letters).is_identity())

    def calibration_report(self) -> Mapping[str, Any]:
        surface = _surface()
        curves = [surface.lamination(name) for name in POINTED_CHAIN_CURVES]
        generators = list(_right_generators())
        intersections = [
            [left.geometric_intersection(right) for right in curves]
            for left in curves
        ]
        expected_intersections = [
            [1 if abs(i - j) == 1 else 0 for j in range(5)]
            for i in range(5)
        ]
        braid = all(
            generators[i] * generators[i + 1] * generators[i]
            == generators[i + 1] * generators[i] * generators[i + 1]
            for i in range(4)
        )
        commutation = all(
            generators[i] * generators[j] == generators[j] * generators[i]
            for i in range(5)
            for j in range(i + 2, 5)
        )
        right_assignment = all(
            generators[i] == curves[i].encode_twist(-1) for i in range(5)
        )

        full_twist = self.word(1, 2, 3, 4, 5).power(6)
        palindrome = self.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
        centrality_relator = self.multiply(
            self.multiply(
                self.multiply(palindrome, self.word(1)),
                self.inverse(palindrome),
            ),
            self.word(-1),
        )
        three_chain_relator = self.multiply(
            self.word(1, 2, 3).power(4), self.word(5).power(-2)
        )
        return {
            "flipper_version": flipper.__version__,
            "genus": surface.triangulation.genus,
            "marked_points": len(surface.triangulation.vertices),
            "chain_intersection_matrix": intersections,
            "chain_intersections_are_standard": intersections
            == expected_intersections,
            "right_twist_assignment": right_assignment,
            "adjacent_braid_relations": braid,
            "far_commutations": commutation,
            "b6_full_twist_is_identity": self.is_identity(full_twist),
            "palindrome_is_nonidentity": not self.is_identity(palindrome),
            "palindrome_square_is_identity": self.is_identity(
                palindrome.power(2)
            ),
            "closed_centrality_relator_survives": not self.is_identity(
                centrality_relator
            ),
            "closed_three_chain_relator_survives": not self.is_identity(
                three_chain_relator
            ),
        }

    def _validate(self, element: BraidWord) -> None:
        if not isinstance(element, BraidWord):
            raise TypeError("expected a BraidWord")
        if any(abs(letter) > 5 for letter in element.letters):
            raise ValueError("pointed genus-two chain words use generators 1 through 5")


@lru_cache(maxsize=1)
def _surface():
    return flipper.load("S_2_1")


@lru_cache(maxsize=1)
def _right_generators():
    surface = _surface()
    return tuple(
        surface.mapping_class(name).inverse() for name in POINTED_CHAIN_CURVES
    )


@lru_cache(maxsize=None)
def _evaluate(letters: tuple[int, ...]):
    result = _surface().triangulation.id_encoding()
    generators = _right_generators()
    for letter in letters:
        right_generator = generators[abs(letter) - 1]
        generator = right_generator if letter > 0 else right_generator.inverse()
        result = result * generator
    return result
