"""Exact Artin braid equality and central quotients used in the prototype."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Iterable, Mapping

from .free_group import FreeGroupAutomorphism, FreeWord, reduce_letters


@dataclass(frozen=True, slots=True)
class BraidWord:
    """A signed Artin-generator word with only free cancellation normalized."""

    letters: tuple[int, ...]

    def __post_init__(self) -> None:
        if reduce_letters(self.letters) != self.letters:
            raise ValueError("BraidWord input is not freely reduced")

    @classmethod
    def from_letters(cls, letters: Iterable[int]) -> "BraidWord":
        return cls(reduce_letters(letters))

    def multiply(self, other: "BraidWord") -> "BraidWord":
        return BraidWord.from_letters(self.letters + other.letters)

    def inverse(self) -> "BraidWord":
        return BraidWord(tuple(-letter for letter in reversed(self.letters)))

    def power(self, exponent: int) -> "BraidWord":
        if not isinstance(exponent, int) or isinstance(exponent, bool):
            raise TypeError("word exponent must be an integer")
        if exponent < 0:
            return self.inverse().power(-exponent)
        result = BraidWord(())
        base = self
        remaining = exponent
        while remaining:
            if remaining & 1:
                result = result.multiply(base)
            base = base.multiply(base)
            remaining >>= 1
        return result

    @property
    def exponent_sum(self) -> int:
        return sum(1 if letter > 0 else -1 for letter in self.letters)


@dataclass(frozen=True, slots=True)
class ArtinBraidModel:
    """The exact braid group ``B_strands`` via its faithful Artin action."""

    strands: int

    def __post_init__(self) -> None:
        if not isinstance(self.strands, int) or isinstance(self.strands, bool):
            raise TypeError("strand count must be an integer")
        if self.strands < 2:
            raise ValueError("an Artin braid model needs at least two strands")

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
        return self.canonical_key(left) == self.canonical_key(right)

    def encode(self, element: BraidWord) -> Any:
        self._validate(element)
        return list(element.letters)

    def decode(self, data: Any) -> BraidWord:
        if not isinstance(data, list):
            raise ValueError("a braid word must be encoded as a JSON list")
        if any(not isinstance(letter, int) or isinstance(letter, bool) for letter in data):
            raise ValueError("braid letters must be integers")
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
            "kind": "artin_braid",
            "strands": self.strands,
            "action": "x_i->x_i*x_(i+1)*x_i^-1,x_(i+1)->x_i",
            "multiplication": "(left*right)(x)=left(right(x))",
            "equality": "faithful Artin action on reduced free-group words",
        }

    def canonical_key(self, element: BraidWord) -> tuple[tuple[int, ...], ...]:
        self._validate(element)
        return _evaluate_artin(self.strands, element.letters).key()

    def automorphism(self, element: BraidWord) -> FreeGroupAutomorphism:
        self._validate(element)
        return _evaluate_artin(self.strands, element.letters)

    def word(self, *letters: int) -> BraidWord:
        word = BraidWord.from_letters(letters)
        self._validate(word)
        return word

    def central_full_twist(self) -> BraidWord:
        return self.word(*range(1, self.strands)).power(self.strands)

    def _validate(self, element: BraidWord) -> None:
        if not isinstance(element, BraidWord):
            raise TypeError("expected a BraidWord")
        if any(abs(letter) >= self.strands for letter in element.letters):
            raise ValueError(
                f"B_{self.strands} has generators 1 through {self.strands - 1}"
            )


@dataclass(frozen=True, slots=True)
class CentralQuotientBraidModel(ArtinBraidModel):
    """The quotient of ``B_n`` by a specified positive power of its center."""

    central_period: int = 1
    quotient_name: str = "central quotient"

    def __post_init__(self) -> None:
        ArtinBraidModel.__post_init__(self)
        if (
            not isinstance(self.central_period, int)
            or isinstance(self.central_period, bool)
            or self.central_period <= 0
        ):
            raise ValueError("central period must be a positive integer")

    def descriptor(self) -> Mapping[str, Any]:
        return {
            **ArtinBraidModel.descriptor(self),
            "kind": "central_quotient_artin_braid",
            "central_period": self.central_period,
            "quotient_name": self.quotient_name,
            "relation": f"Delta^2^{self.central_period}=1",
        }

    def canonical_key(
        self, element: BraidWord
    ) -> tuple[int, tuple[tuple[int, ...], ...]]:
        self._validate(element)
        center = self.central_full_twist()
        modulus = self.strands * (self.strands - 1) * self.central_period
        quotient, remainder = divmod(element.exponent_sum, modulus)
        adjustment = center.power(-self.central_period * quotient)
        normalized = element.multiply(adjustment)
        return remainder, _evaluate_artin(self.strands, normalized.letters).key()


def pointed_sphere_braid_model(punctures: int) -> CentralQuotientBraidModel:
    """Return ``B_(punctures-1)/<Delta^2>`` fixing the last sphere puncture."""

    if punctures < 4:
        raise ValueError("the pointed-sphere helper expects at least four punctures")
    return CentralQuotientBraidModel(
        strands=punctures - 1,
        central_period=1,
        quotient_name=f"Mod(S_0,{punctures}) fixing puncture {punctures}",
    )


def genus_two_chain_model() -> CentralQuotientBraidModel:
    """The standard four-chain chart ``B_5/<Delta_5^4>`` for Section 5.

    This model is conditional on Huang's standard-chain identification. It
    retains the lift of ``Delta_5^2`` as the hyperelliptic involution and kills
    its square, ``(1234)^10``.
    """

    return CentralQuotientBraidModel(
        strands=5,
        central_period=2,
        quotient_name="genus-2 standard four-chain quotient",
    )


@lru_cache(maxsize=None)
def _artin_generator(
    strands: int, index: int, sign: int
) -> FreeGroupAutomorphism:
    if index <= 0 or index >= strands:
        raise ValueError(f"invalid generator {index} for B_{strands}")
    images = [FreeWord.generator(i) for i in range(1, strands + 1)]
    xi = FreeWord.generator(index)
    xnext = FreeWord.generator(index + 1)
    if sign > 0:
        images[index - 1] = xi * xnext * xi.inverse()
        images[index] = xi
    else:
        images[index - 1] = xnext
        images[index] = xnext.inverse() * xi * xnext
    return FreeGroupAutomorphism(tuple(images))


@lru_cache(maxsize=64)
def _evaluate_artin(
    strands: int, letters: tuple[int, ...]
) -> FreeGroupAutomorphism:
    # Right multiplication by an Artin generator changes only two images.
    # Generic automorphism composition needlessly copies/reduces all images
    # at every letter. Work on already reduced tuples and cancel only at a
    # concatenation boundary; final FreeWord construction validates the result.
    # A bounded cache matters for conjugated twists: even a 93-letter braid
    # here can have a million letters across its six free-group images.
    images = [(i,) for i in range(1, strands + 1)]

    def multiply(left, right):
        cut = 0
        while cut < min(len(left), len(right)) and left[-cut-1] == -right[cut]:
            cut += 1
        return left[:len(left)-cut] + right[cut:]

    for letter in letters:
        i = abs(letter)-1
        a,b = images[i:i+2]
        if letter > 0:
            ai = tuple(-x for x in reversed(a))
            images[i:i+2] = [multiply(multiply(a,b),ai),a]
        else:
            bi = tuple(-x for x in reversed(b))
            images[i:i+2] = [b,multiply(multiply(bi,a),b)]
    return FreeGroupAutomorphism(tuple(FreeWord(image) for image in images))
