"""Finite checks for a nonzero-Mess-profile collision, not a subgroup prover.

The exact subgroup-image and arbitrary-conjugation arguments are ordinary
proofs in reports/MATSUMOTO_EQUAL_NONZERO_PROFILE.md. Here formal variables
are separating Torelli elements with named Mess labels, not surface H_1.
"""

from __future__ import annotations

from typing import Any

from .free_group import FreeWord
from .genus2 import IDENTITY_4
from .matsumoto_nilpotent import encode_tensor, magnus
from .neighbors import (
    CLOSED_GENUS_TWO_MODEL as CLOSED,
    MATSUMOTO_BRAID_MODEL as BRAID,
    matsumoto_factorization,
)


def formal_pair_word(power: int, commutator_power: int) -> tuple[int, ...]:
    if type(power) is not int or type(commutator_power) is not int:
        raise ValueError("word powers must be integers")
    x, y = FreeWord.generator(1), FreeWord.generator(2)
    w = x * y * x.inverse() * y.inverse()
    prefix = x.letters if power >= 0 else x.inverse().letters
    tail = w.letters if commutator_power >= 0 else w.inverse().letters
    return FreeWord.from_letters(prefix*abs(power) + tail*abs(commutator_power)).letters


def homogeneous(expansion, degree: int):
    return {key: value for key, value in expansion.items() if len(key) == degree}


def mod_tensor(value, prime: int):
    return {key: coefficient % prime for key, coefficient in value.items()
            if coefficient % prime}


def shifted_difference(value, prime: int):
    result = dict(value)
    for key, coefficient in value.items():
        shifted = tuple(i+1 for i in key)
        result[shifted] = result.get(shifted, 0)-coefficient
    return mod_tensor(result, prime)


def equal_profile_audit() -> dict[str, Any]:
    f = matsumoto_factorization()
    b = f.factors[2]
    d = BRAID.word(4, 3).power(6)
    e = b.multiply(d).multiply(b.inverse())
    commutator = d.multiply(e).multiply(d.inverse()).multiply(e.inverse())
    rows = []
    u0 = d.power(3)
    u1 = u0.multiply(commutator)
    for q, u in ((0, u0), (1, u1)):
        formal = formal_pair_word(3, q)
        expansion = magnus(formal, 2)
        second_mod3 = mod_tensor(homogeneous(expansion, 2), 3)
        factors = f.factors + f.global_conjugate(u, BRAID).factors
        total = BRAID.identity()
        for factor in factors:
            total = BRAID.multiply(total, factor)
        if not BRAID.equal(total, BRAID.central_full_twist().power(2)):
            raise AssertionError("factorization product is not Delta^4")
        if CLOSED.homology_matrix(u) != IDENTITY_4:
            raise AssertionError("source conjugator is not Torelli")
        rows.append({
            "commutator_power": q,
            "formal_free_word_xy": list(formal),
            "raw_braid_word": list(u.letters),
            "factorization": [list(factor.letters) for factor in factors],
            "integer_degree_one": encode_tensor(homogeneous(expansion, 1)),
            "integer_degree_two": encode_tensor(homogeneous(expansion, 2)),
            "mod3_degree_two": encode_tensor(second_mod3),
            "mod3_R_difference": encode_tensor(shifted_difference(second_mod3, 3)),
            "Mess_polynomial_from_ordinary_proof": [3],
            "homology_identity": True,
            "raw_product_Delta4": True,
        })
    difference = u0.inverse().multiply(u1)
    if not BRAID.equal(difference, commutator) or CLOSED.is_identity(difference):
        raise AssertionError("actual closed commutator control failed")
    grid = []
    for prime in (3, 5, 7):
        for power in (-2*prime, -prime, prime, 2*prime):
            for q in (1, prime-1, prime, prime+1):
                expansion = magnus(formal_pair_word(power, q), 2)
                second = mod_tensor(homogeneous(expansion, 2), prime)
                grid.append({
                    "prime": prime, "power": power, "commutator_power": q,
                    "integer_degree_one": encode_tensor(homogeneous(expansion, 1)),
                    "mod_p_degree_two": encode_tensor(second),
                    "mod_p_R_difference": encode_tensor(shifted_difference(second, prime)),
                })
    return {
        "schema": "huang-hurwitz/matsumoto-equal-profile/v1",
        "coefficient_prime": 3,
        "source_words": {"b": list(b.letters), "d": list(d.letters), "e": list(e.letters)},
        "rows": rows,
        "arithmetic_grid": grid,
        "closed_control": {"conjugator_difference_is_nontrivial_commutator": True},
        "ordinary_proof_conclusion": "FF^(d^3) and FF^(d^3[d,e]) are not Hurwitz/global-conjugation equivalent",
        "claim_levels": {"finite_algebra": "exact_external", "inequivalence_proof": "exact_external",
                         "geometric_correspondence": "assumption", "novelty": "conjecture"},
        "not_computationally_discharged": [
            "the imported H and Mess structures and split base abelianization",
            "exact mod-p subgroup intersection and tensor-image equality",
            "naturality under every possible global conjugator",
            "geometric interpretation or arbitrary ambient neck equivalence",
        ],
        "scope": "Exact words, integer/formal mod-p tensors and representation controls; not a Hurwitz log or an enumeration of infinite subgroups.",
    }
