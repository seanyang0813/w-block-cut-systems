"""Exact closed normal form on the proved subgroup <B0,B2,c,d,J>.

Abstract signed letters 1,2,3,4,5 mean a,b,c,d,j, NOT chain twists.
Faithfulness in Gamma_2 uses the ordinary proof in the graph-product report.
The normal form deliberately forgets boundary lifts; it is not a Hurwitz
certificate, a global ambient conjugacy solver, or a raw B_6 equality test.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Iterable

from .braid import BraidWord
from .free_group import reduce_letters
from .neighbors import MATSUMOTO_BRAID_MODEL as BRAID, matsumoto_factorization


def signed_word(word: Iterable[int], rank: int = 5) -> tuple[int, ...]:
    result = tuple(word)
    if any(type(a) is not int or not 1 <= abs(a) <= rank for a in result):
        raise ValueError("malformed signed word")
    return result


@dataclass(frozen=True, slots=True)
class Syllable:
    kind: str
    a_power: int
    word: tuple[int, ...]

    def __post_init__(self):
        if self.kind not in ("bc", "ad") or type(self.a_power) is not int:
            raise ValueError("malformed free-product syllable")
        word = signed_word(self.word, 2)
        if word != self.word or reduce_letters(word) != word:
            raise ValueError("syllable word must be a reduced tuple")
        if self.kind == "bc" and (self.a_power or not word):
            raise ValueError("bc syllable is a nonempty free word")
        if self.kind == "ad" and not self.a_power and not word:
            raise ValueError("identity syllable is not canonical")

    def as_dict(self):
        return {"kind": self.kind, "a_power": self.a_power, "word": list(self.word)}


@dataclass(frozen=True, slots=True)
class GraphNormalForm:
    syllables: tuple[Syllable, ...] = ()
    j_parity: int = 0

    def __post_init__(self):
        if type(self.j_parity) is not int or self.j_parity not in (0,1):
            raise ValueError("j parity must be integer zero or one")
        if not isinstance(self.syllables, tuple) or any(not isinstance(s, Syllable) for s in self.syllables):
            raise ValueError("syllables must be a tuple of Syllable")
        if any(a.kind == b.kind for a,b in zip(self.syllables, self.syllables[1:])):
            raise ValueError("free-product factors must alternate")

    def as_dict(self) -> dict[str, Any]:
        return {"syllables": [s.as_dict() for s in self.syllables], "j_parity": self.j_parity}

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict) or set(data) != {"syllables","j_parity"} or not isinstance(data["syllables"], list):
            raise ValueError("malformed normal form")
        values = []
        for row in data["syllables"]:
            if not isinstance(row, dict) or set(row) != {"kind","a_power","word"} or not isinstance(row["word"], list):
                raise ValueError("malformed syllable row")
            values.append(Syllable(row["kind"],row["a_power"],tuple(row["word"])))
        return cls(tuple(values), data["j_parity"])

    def key(self):
        return self.j_parity, tuple((s.kind,s.a_power,s.word) for s in self.syllables)

    def to_word(self) -> tuple[int, ...]:
        letters = []
        for s in self.syllables:
            if s.kind == "bc":
                letters.extend((1 if a > 0 else -1)*(abs(a)+1) for a in s.word)
            else:
                letters.extend((1 if s.a_power > 0 else -1,) * abs(s.a_power))
                for a in s.word:
                    sign = 1 if a > 0 else -1
                    letters.extend((sign*4,) if abs(a) == 1 else (5,sign*4,-5))
        if self.j_parity:
            letters.append(5)
        return tuple(letters)

    def multiply(self, other: "GraphNormalForm") -> "GraphNormalForm":
        if not isinstance(other, GraphNormalForm):
            raise TypeError("expected GraphNormalForm")
        stack = list(self.syllables)
        for s in other.syllables:
            part = swap_syllable(s) if self.j_parity else s
            push_syllable(stack,part.kind,part.a_power,part.word)
        return GraphNormalForm(tuple(stack),self.j_parity ^ other.j_parity)

    def inverse(self) -> "GraphNormalForm":
        values = tuple(Syllable(s.kind,-s.a_power,tuple(-a for a in reversed(s.word)))
                       for s in reversed(self.syllables))
        if self.j_parity:
            values = tuple(swap_syllable(s) for s in values)
        return GraphNormalForm(values,self.j_parity)

    def is_in_H(self) -> bool:
        return all(s.kind == "bc" or not s.word for s in self.syllables)


def swap_syllable(s: Syllable) -> Syllable:
    if s.kind == "bc":
        return s
    return Syllable("ad",s.a_power,tuple((1 if a > 0 else -1)*(3-abs(a)) for a in s.word))


def push_syllable(stack: list[Syllable], kind: str, power: int, free: tuple[int, ...]):
    if stack and stack[-1].kind == kind:
        previous = stack.pop()
        power += previous.a_power
        free = reduce_letters(previous.word + free)
    if power or free:
        stack.append(Syllable(kind,power,free))


def normal_form(word: Iterable[int]) -> GraphNormalForm:
    letters = signed_word(word)
    stack: list[Syllable] = []
    parity = 0

    for a in letters:
        sign, index = (1 if a > 0 else -1), abs(a)
        if index == 5:
            parity ^= 1
        elif index == 1:
            push_syllable(stack,"ad",sign,())
        elif index in (2,3):
            push_syllable(stack,"bc",0,(sign*(index-1),))
        else:
            push_syllable(stack,"ad",0,(sign*(parity+1),))
    return GraphNormalForm(tuple(stack),parity)


@lru_cache(maxsize=1)
def source_generators() -> tuple[BraidWord, ...]:
    f = matsumoto_factorization()
    j = f.factors[0].multiply(f.factors[1]).multiply(f.factors[2]).multiply(f.factors[3])
    return f.factors[0], f.factors[2], f.factors[3], BRAID.word(4,3).power(6), j


def to_chain_word(word: Iterable[int]) -> BraidWord:
    generators = source_generators()
    result = BRAID.identity()
    for a in signed_word(word):
        g = generators[abs(a)-1]
        result = result.multiply(g if a > 0 else g.inverse())
    return result


def involution_conjugator(value: GraphNormalForm) -> GraphNormalForm:
    """For a nonidentity involution s, return g with s=g j g^-1 in S."""
    if value.j_parity != 1 or value.multiply(value) != GraphNormalForm():
        raise ValueError("not a nonidentity involution")
    if not value.syllables:
        return GraphNormalForm()
    count = len(value.syllables)
    if count % 2 != 1:
        raise AssertionError("twisted involution has even syllable length")
    middle = value.syllables[count//2]
    if middle.kind != "ad" or middle.a_power or len(middle.word) % 2:
        raise AssertionError("twisted involution has invalid middle syllable")
    first = value.syllables[:count//2]
    half = middle.word[:len(middle.word)//2]
    candidate = GraphNormalForm(first + ((Syllable("ad",0,half),) if half else ()),0)
    j = normal_form((5,))
    if candidate.multiply(j).multiply(candidate.inverse()) != value:
        raise AssertionError("involution conjugator failed exact replay")
    return candidate
