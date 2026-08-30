"""Exact reduced words and automorphisms of a finitely generated free group."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence


def reduce_letters(letters: Iterable[int]) -> tuple[int, ...]:
    stack: list[int] = []
    for letter in letters:
        if not isinstance(letter, int) or isinstance(letter, bool) or letter == 0:
            raise ValueError("free-group letters must be nonzero integers")
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


@dataclass(frozen=True, slots=True)
class FreeWord:
    """A freely reduced word; positive integers are generators."""

    letters: tuple[int, ...]

    def __post_init__(self) -> None:
        if reduce_letters(self.letters) != self.letters:
            raise ValueError("FreeWord input is not freely reduced")

    @classmethod
    def from_letters(cls, letters: Iterable[int]) -> "FreeWord":
        return cls(reduce_letters(letters))

    @classmethod
    def generator(cls, index: int) -> "FreeWord":
        if not isinstance(index, int) or isinstance(index, bool) or index <= 0:
            raise ValueError("generator index must be a positive integer")
        return cls((index,))

    def __mul__(self, other: "FreeWord") -> "FreeWord":
        if not isinstance(other, FreeWord):
            return NotImplemented
        return FreeWord.from_letters(self.letters + other.letters)

    def inverse(self) -> "FreeWord":
        return FreeWord(tuple(-letter for letter in reversed(self.letters)))

    def substitute(self, images: Sequence["FreeWord"]) -> "FreeWord":
        result = FreeWord(())
        for letter in self.letters:
            index = abs(letter) - 1
            if index >= len(images):
                raise ValueError(
                    f"generator {abs(letter)} has no substitution image"
                )
            image = images[index] if letter > 0 else images[index].inverse()
            result = result * image
        return result


@dataclass(frozen=True, slots=True)
class FreeGroupAutomorphism:
    """An automorphism represented by exact images of ordered generators."""

    images: tuple[FreeWord, ...]

    @classmethod
    def identity(cls, rank: int) -> "FreeGroupAutomorphism":
        if not isinstance(rank, int) or isinstance(rank, bool) or rank < 0:
            raise ValueError("free-group rank must be a nonnegative integer")
        return cls(tuple(FreeWord.generator(index) for index in range(1, rank + 1)))

    @property
    def rank(self) -> int:
        return len(self.images)

    def apply(self, word: FreeWord) -> FreeWord:
        return word.substitute(self.images)

    def compose(
        self, right: "FreeGroupAutomorphism"
    ) -> "FreeGroupAutomorphism":
        """Return ``self * right``, meaning self after right."""

        if self.rank != right.rank:
            raise ValueError("cannot compose automorphisms of different ranks")
        return FreeGroupAutomorphism(
            tuple(self.apply(image) for image in right.images)
        )

    def key(self) -> tuple[tuple[int, ...], ...]:
        return tuple(image.letters for image in self.images)
