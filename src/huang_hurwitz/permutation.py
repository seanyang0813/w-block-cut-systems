"""A dependency-free exact finite group used in kernel tests and examples."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping


@dataclass(frozen=True, slots=True)
class Permutation:
    """A zero-based permutation, stored by images."""

    images: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class PermutationModel:
    """The symmetric group with function-composition multiplication."""

    degree: int

    def __post_init__(self) -> None:
        if not isinstance(self.degree, int) or isinstance(self.degree, bool):
            raise TypeError("permutation degree must be an integer")
        if self.degree < 0:
            raise ValueError("permutation degree must be nonnegative")

    def identity(self) -> Permutation:
        return Permutation(tuple(range(self.degree)))

    def multiply(self, left: Permutation, right: Permutation) -> Permutation:
        self._validate(left)
        self._validate(right)
        return Permutation(tuple(left.images[right.images[i]] for i in range(self.degree)))

    def inverse(self, element: Permutation) -> Permutation:
        self._validate(element)
        images = [0] * self.degree
        for source, target in enumerate(element.images):
            images[target] = source
        return Permutation(tuple(images))

    def equal(self, left: Permutation, right: Permutation) -> bool:
        self._validate(left)
        self._validate(right)
        return left.images == right.images

    def encode(self, element: Permutation) -> Any:
        self._validate(element)
        return list(element.images)

    def decode(self, data: Any) -> Permutation:
        if not isinstance(data, list):
            raise ValueError("a permutation must be encoded as a JSON list")
        if any(not isinstance(value, int) or isinstance(value, bool) for value in data):
            raise ValueError("permutation images must be integers")
        element = Permutation(tuple(data))
        self._validate(element)
        return element

    def format(self, element: Permutation) -> str:
        self._validate(element)
        return "[" + " ".join(str(image) for image in element.images) + "]"

    def descriptor(self) -> Mapping[str, Any]:
        return {
            "kind": "permutation",
            "degree": self.degree,
            "multiplication": "(left*right)(i)=left(right(i))",
        }

    def _validate(self, element: Permutation) -> None:
        if not isinstance(element, Permutation):
            raise TypeError("expected a Permutation")
        if len(element.images) != self.degree:
            raise ValueError(
                f"permutation has degree {len(element.images)}, expected {self.degree}"
            )
        if sorted(element.images) != list(range(self.degree)):
            raise ValueError("permutation images are not a bijection")

