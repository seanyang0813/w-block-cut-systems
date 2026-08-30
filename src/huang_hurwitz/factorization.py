"""Ordered factorizations and the four structural certificate moves."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Iterable, TypeVar

from .group import GroupModel


ElementT = TypeVar("ElementT")


@dataclass(frozen=True, slots=True)
class Factorization(Generic[ElementT]):
    """An immutable, ordered list of group elements."""

    factors: tuple[ElementT, ...]

    @classmethod
    def from_iterable(cls, factors: Iterable[ElementT]) -> "Factorization[ElementT]":
        return cls(tuple(factors))

    def product(self, model: GroupModel[ElementT]) -> ElementT:
        result = model.identity()
        for factor in self.factors:
            result = model.multiply(result, factor)
        return result

    def forward_hurwitz(
        self, index: int, model: GroupModel[ElementT]
    ) -> "Factorization[ElementT]":
        self._check_adjacent_index(index)
        a = self.factors[index]
        b = self.factors[index + 1]
        conjugated = model.multiply(
            model.multiply(a, b), model.inverse(a)
        )
        updated = list(self.factors)
        updated[index : index + 2] = [conjugated, a]
        return Factorization(tuple(updated))

    def inverse_hurwitz(
        self, index: int, model: GroupModel[ElementT]
    ) -> "Factorization[ElementT]":
        self._check_adjacent_index(index)
        a = self.factors[index]
        b = self.factors[index + 1]
        conjugated = model.multiply(
            model.multiply(model.inverse(b), a), b
        )
        updated = list(self.factors)
        updated[index : index + 2] = [b, conjugated]
        return Factorization(tuple(updated))

    def global_conjugate(
        self, conjugator: ElementT, model: GroupModel[ElementT]
    ) -> "Factorization[ElementT]":
        conjugator_inverse = model.inverse(conjugator)
        return Factorization(
            tuple(
                model.multiply(
                    model.multiply(conjugator, factor), conjugator_inverse
                )
                for factor in self.factors
            )
        )

    def cyclic_left(self, amount: int) -> "Factorization[ElementT]":
        if not isinstance(amount, int) or isinstance(amount, bool):
            raise TypeError("cyclic amount must be an integer")
        if not self.factors:
            return self
        normalized = amount % len(self.factors)
        return Factorization(
            self.factors[normalized:] + self.factors[:normalized]
        )

    def replace(self, index: int, replacement: ElementT) -> "Factorization[ElementT]":
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("factor index must be an integer")
        if index < 0 or index >= len(self.factors):
            raise IndexError(
                f"factor index {index} is outside [0, {len(self.factors)})"
            )
        updated = list(self.factors)
        updated[index] = replacement
        return Factorization(tuple(updated))

    def equal(
        self, other: "Factorization[ElementT]", model: GroupModel[ElementT]
    ) -> bool:
        return len(self.factors) == len(other.factors) and all(
            model.equal(left, right)
            for left, right in zip(self.factors, other.factors, strict=True)
        )

    def _check_adjacent_index(self, index: int) -> None:
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("Hurwitz index must be an integer")
        if index < 0 or index + 1 >= len(self.factors):
            raise IndexError(
                f"Hurwitz index {index} needs two factors inside a list of "
                f"length {len(self.factors)}"
            )
