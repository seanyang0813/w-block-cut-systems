"""Exact finite algebra for the zero-Mess-profile Matsumoto tower.

The formal Magnus variables stand for two named Torelli elements, not the
standard homology generators of the genus-two surface. All-parameter depth
and subgroup-intersection arguments are ordinary proofs in the report.
"""

from __future__ import annotations

from math import gcd
from typing import Any

from .free_group import FreeWord
from .genus2 import IDENTITY_4
from .neighbors import (
    CLOSED_GENUS_TWO_MODEL as CLOSED,
    MATSUMOTO_BRAID_MODEL as BRAID,
    matsumoto_factorization,
)


def positive_integer(n: int, name: str) -> None:
    if type(n) is not int or n < 1:
        raise ValueError(f"{name} must be a positive integer")


def formal_word(degree: int) -> tuple[int, ...]:
    positive_integer(degree, "degree")
    u = FreeWord.generator(1)
    y = FreeWord.generator(2)
    for _ in range(degree - 1):
        u = u * y * u.inverse() * y.inverse()
    return u.letters


def braid_word(degree: int):
    positive_integer(degree, "degree")
    b = matsumoto_factorization().factors[2]
    d = BRAID.word(4, 3).power(6)
    e = b.multiply(d).multiply(b.inverse())
    u = d
    for _ in range(degree - 1):
        u = u.multiply(e).multiply(u.inverse()).multiply(e.inverse())
    return u


def multiply_series(left, right, limit: int):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            if len(a) + len(b) <= limit:
                key = a + b
                result[key] = result.get(key, 0) + x*y
    return {key: value for key, value in result.items() if value}


def magnus(word: tuple[int, ...], limit: int):
    """Direct truncated expansion x_i -> 1+X_i over integer tensors."""
    positive_integer(limit, "limit")
    if any(type(a) is not int or abs(a) not in (1, 2) for a in word):
        raise ValueError("formal words use generators 1 and 2")
    value = {(): 1}
    for letter in word:
        i = abs(letter)-1
        generator = ({(): 1, (i,): 1} if letter > 0 else
                     {(i,)*j: (-1)**j for j in range(limit+1)})
        value = multiply_series(value, generator, limit)
    return value


def encode_tensor(value):
    return [{"indices": list(key), "coefficient": value[key]} for key in sorted(value)]


def nilpotent_audit() -> dict[str, Any]:
    f = matsumoto_factorization()
    b = f.factors[2]
    d = BRAID.word(4, 3).power(6)
    e = b.multiply(d).multiply(b.inverse())
    j = f.factors[0].multiply(f.factors[1]).multiply(b).multiply(f.factors[3])
    rows = []
    for degree in range(1, 7):
        word = formal_word(degree)
        expansion = magnus(word, degree)
        leading = {key: value for key, value in expansion.items() if len(key) == degree}
        if any(key and len(key) < degree for key in expansion):
            raise AssertionError("an allegedly deep commutator has a lower term")
        shifted = {tuple(a+1 for a in key): value for key, value in leading.items()}
        difference = dict(leading)
        for key, value in shifted.items():
            difference[key] = difference.get(key, 0)-value
        difference = {key: value for key, value in difference.items() if value}
        content = gcd(*difference.values())
        if content != 1 or difference.get((0,)+(1,)*(degree-1)) != 1:
            raise AssertionError("the degree witness lost its primitive coordinate")
        u = braid_word(degree)
        if CLOSED.homology_matrix(u) != IDENTITY_4:
            raise AssertionError("tower word is not Torelli")
        rows.append({
            "k": degree, "formal_free_word_xy": list(word),
            "raw_braid_word": list(u.letters),
            "leading_tensor": encode_tensor(leading),
            "R_difference_tensor": encode_tensor(difference),
            "lower_positive_degrees_zero": True,
            "witness_coordinate": [0]+[1]*(degree-1),
            "witness_coefficient": 1, "difference_content": content,
            "homology_identity": True,
            "powers": [{"n": n, "scaled_content": abs(n)*content} for n in range(-3, 4)],
            "surface_Johnson_bound_from_ordinary_proof": 2*degree,
        })
    u2 = braid_word(2)
    commutator_j = u2.multiply(j).multiply(u2.inverse()).multiply(j.inverse())
    if CLOSED.is_identity(u2) or CLOSED.is_identity(commutator_j):
        raise AssertionError("closed-model zero-profile negative control failed")
    return {
        "schema": "huang-hurwitz/matsumoto-nilpotent/v1",
        "source_words": {"b": list(b.letters), "d": list(d.letters),
                         "e": list(e.letters), "J": list(j.letters)},
        "definition": "v_1=d; v_(k+1)=[v_k,e]; e=B2 d B2^-1",
        "rows": rows,
        "closed_negative_control": {"v2_nonidentity": True, "v2_does_not_commute_with_J": True},
        "proof_inputs_not_computationally_discharged": [
            "Mess free-group theorem and existing source-locked H structure",
            "free basis and all-degree strict intersection N intersect gamma_k(I)=gamma_k(N)",
            "all-parameter tensor-image equality and normalizer equivariance",
            "surface Johnson centrality and boundary/closed lift conventions",
            "geometric monodromy correspondence and ambient equivalence category",
        ],
        "claim_levels": {"finite_algebra": "exact_external",
                         "all_degree_classification": "exact_external",
                         "geometric_correspondence": "assumption",
                         "arbitrary_ambient_inequivalence": "conjecture",
                         "novelty": "conjecture"},
        "scope": "Finite symbolic Magnus checks and exact chain words; not a Hurwitz or isotopy log.",
    }
