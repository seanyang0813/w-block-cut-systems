"""The calibrated exact flipper adapter for the six-punctured sphere."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Mapping

import flipper

from .braid import BraidWord


@dataclass(frozen=True, slots=True)
class FlipperSphereBraidModel:
    """Standard adjacent braid words evaluated directly in ``Mod(S_0,n)``.

    flipper 0.15.6 documents ``encode_halftwist(+1)`` as a left half-twist.
    Positive letters in this adapter mean Huang's right half-twists, so they
    evaluate as flipper exponent ``-1``.
    """

    punctures: int = 6

    def __post_init__(self) -> None:
        if self.punctures < 4:
            raise ValueError("flipper SB_n requires at least four punctures")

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
        return _evaluate_flipper(self.punctures, left.letters) == _evaluate_flipper(
            self.punctures, right.letters
        )

    def encode(self, element: BraidWord) -> Any:
        self._validate(element)
        return list(element.letters)

    def decode(self, data: Any) -> BraidWord:
        if not isinstance(data, list):
            raise ValueError("a sphere braid must be encoded as a JSON list")
        if any(not isinstance(letter, int) or isinstance(letter, bool) for letter in data):
            raise ValueError("sphere-braid letters must be integers")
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
            "kind": "flipper_sphere_braid",
            "punctures": self.punctures,
            "surface": f"SB_{self.punctures}",
            "flipper_version": flipper.__version__,
            "positive_letter": "inverse of flipper encode_halftwist(+1)",
            "multiplication": "(left*right)(curve)=left(right(curve))",
            "equality": "flipper Encoding equality by key-curve images",
        }

    def word(self, *letters: int) -> BraidWord:
        word = BraidWord.from_letters(letters)
        self._validate(word)
        return word

    def canonical_key(self, element: BraidWord) -> tuple[int, ...]:
        self._validate(element)
        return tuple(_evaluate_flipper(self.punctures, element.letters).identify())

    def lamination_coordinates(self, name: str) -> tuple[int, ...]:
        """Return exact geometric coordinates for a named calibration curve."""

        surface = _surface(self.punctures)
        if name not in surface.laminations:
            raise ValueError(f"unknown SB_{self.punctures} lamination {name!r}")
        return tuple(surface.lamination(name).geometric)

    def image_lamination_coordinates(
        self, element: BraidWord, name: str
    ) -> tuple[int, ...]:
        """Return exact coordinates of the image of a named curve."""

        self._validate(element)
        surface = _surface(self.punctures)
        if name not in surface.laminations:
            raise ValueError(f"unknown SB_{self.punctures} lamination {name!r}")
        image = _evaluate_flipper(self.punctures, element.letters)(
            surface.lamination(name)
        )
        return tuple(image.geometric)

    def image_lamination_coordinates_from_coordinates(
        self,
        element: BraidWord,
        coordinates: tuple[int, ...],
    ) -> tuple[int, ...]:
        """Return the exact image of an arbitrary encoded lamination.

        This is the coordinate-witness analogue of
        :meth:`image_lamination_coordinates`.  It deliberately reconstructs
        the lamination from a complete normal-coordinate vector, so callers
        need not assign a repository-local name to a source-locked curve.
        """

        self._validate(element)
        surface = _surface(self.punctures)
        lamination = _lamination_from_coordinates(surface, coordinates)
        image = _evaluate_flipper(self.punctures, element.letters)(lamination)
        return tuple(image.geometric)

    def geometric_intersection_coordinates(
        self,
        left: tuple[int, ...],
        right: tuple[int, ...],
    ) -> int:
        """Return the exact intersection of two encoded laminations.

        This deliberately accepts only full normal-coordinate vectors.  It is
        useful when a curve is supplied as an independently checkable witness
        rather than inferred from a rendered figure.
        """

        surface = _surface(self.punctures)
        left_lamination = _lamination_from_coordinates(surface, left)
        right_lamination = _lamination_from_coordinates(surface, right)
        return int(left_lamination.geometric_intersection(right_lamination))

    def is_right_twist_about_coordinates(
        self,
        element: BraidWord,
        coordinates: tuple[int, ...],
        *,
        power: int = 1,
        half_twist: bool = False,
    ) -> bool:
        """Check an exact right twist or half-twist lamination witness."""

        self._validate(element)
        if not isinstance(power, int) or isinstance(power, bool):
            raise ValueError("twist power must be an integer")
        surface = _surface(self.punctures)
        lamination = _lamination_from_coordinates(surface, coordinates)
        encoder = (
            lamination.encode_halftwist
            if half_twist
            else lamination.encode_twist
        )
        try:
            right_twist = encoder(-1)
        except AssertionError as error:
            kind = "half-twist" if half_twist else "twist"
            raise ValueError(f"lamination is not {kind} encodable") from error
        return _evaluate_flipper(self.punctures, element.letters) == right_twist ** power

    def is_identity(self, element: BraidWord) -> bool:
        self._validate(element)
        return bool(_evaluate_flipper(self.punctures, element.letters).is_identity())

    def calibration_report(self) -> Mapping[str, bool | int | str]:
        surface = _surface(self.punctures)
        triangulation = surface.triangulation
        laminations = [surface.lamination(chr(ord("a") + i)) for i in range(self.punctures)]
        generators = [
            surface.mapping_class(f"s_{i}").inverse()
            for i in range(self.punctures - 1)
        ]
        composition_probe = laminations[min(2, self.punctures - 1)]
        composition_ok = (generators[0] * generators[1])(
            composition_probe
        ) == generators[0](generators[1](composition_probe))
        square_ok = all(
            generators[i] ** 2 == laminations[i].encode_twist(-1)
            for i in range(self.punctures - 1)
        )
        naturality_ok = all(
            generators[0]
            * generators[i]
            * generators[0].inverse()
            == generators[0](laminations[i]).encode_halftwist(-1)
            for i in range(self.punctures - 1)
        )
        braid_ok = all(
            generators[i] * generators[i + 1] * generators[i]
            == generators[i + 1] * generators[i] * generators[i + 1]
            for i in range(self.punctures - 2)
        )
        commute_ok = all(
            generators[i] * generators[j] == generators[j] * generators[i]
            for i in range(self.punctures - 1)
            for j in range(i + 2, self.punctures - 1)
        )
        sphere_relation = generators[0]
        for generator in generators[1:-1]:
            sphere_relation = sphere_relation * generator
        sphere_relation = sphere_relation * generators[-1] ** 2
        for generator in reversed(generators[:-1]):
            sphere_relation = sphere_relation * generator
        full_twist = generators[0]
        for generator in generators[1:]:
            full_twist = full_twist * generator
        return {
            "flipper_version": flipper.__version__,
            "genus": triangulation.genus,
            "punctures": len(triangulation.vertices),
            "lamination_coordinates": triangulation.zeta,
            "composition_left_after_right": composition_ok,
            "right_half_twist_square_is_right_dehn_twist": square_ok,
            "twist_naturality": naturality_ok,
            "adjacent_braid_relations": braid_ok,
            "far_commutations": commute_ok,
            "sphere_relation": sphere_relation.is_identity(),
            "full_twist_relation": (full_twist ** self.punctures).is_identity(),
        }

    def _validate(self, element: BraidWord) -> None:
        if not isinstance(element, BraidWord):
            raise TypeError("expected a BraidWord")
        if any(abs(letter) >= self.punctures for letter in element.letters):
            raise ValueError(
                f"standard SB_{self.punctures} words use generators 1 through "
                f"{self.punctures - 1}"
            )


@lru_cache(maxsize=None)
def _surface(punctures: int):
    return flipper.load(f"SB_{punctures}")


def _lamination_from_coordinates(surface, coordinates: tuple[int, ...]):
    if not isinstance(coordinates, tuple):
        raise ValueError("lamination coordinates must be a tuple")
    if len(coordinates) != surface.triangulation.zeta:
        raise ValueError("lamination coordinate vector has the wrong length")
    if any(
        not isinstance(entry, int) or isinstance(entry, bool) or entry < 0
        for entry in coordinates
    ):
        raise ValueError("lamination coordinates must be nonnegative integers")
    return surface.triangulation(coordinates)


@lru_cache(maxsize=None)
def _evaluate_flipper(punctures: int, letters: tuple[int, ...]):
    surface = _surface(punctures)
    result = surface.triangulation.id_encoding()
    for letter in letters:
        left_generator = surface.mapping_class(f"s_{abs(letter) - 1}")
        right_generator = left_generator.inverse()
        generator = right_generator if letter > 0 else right_generator.inverse()
        result = result * generator
    return result
