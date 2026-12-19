#!/usr/bin/env python3
"""Clean-room finite checks for the Matsumoto correctness audit.

No huang_hurwitz or matsumoto_verify imports. Replay uses bare signed tuples
and a fresh Artin evaluator updating only two generator images per letter.
Matrices use SymPy, mod-two subspaces use integer bitsets, and the sphere
model calls flipper directly. Geometric theorems are explicitly inputs.
"""

from __future__ import annotations

import argparse
from functools import lru_cache
import hashlib
import json
from pathlib import Path

import flipper
from sympy import Matrix, eye


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "search/matsumoto_gpt6_independent_check.json"


def inverse_word(word):
    return tuple(-i for i in reversed(word))


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def conjugate_word(g, h):
    return reduce_word(g + h + inverse_word(g))


WORDS = {
    "B0": conjugate_word((1, 2, 3, 4), (5,)),
    "B1": conjugate_word((1, 1, 2, 3), (4,)),
    "B2": conjugate_word((2, 1, 1, 2), (3,)),
    "c": (2, 1) * 6, "d": (4, 3) * 6,
    "A": (1, 5), "B": (2, 4), "C": (3,),
    "D": (1, 2, 3, 4, 5, 5, 4, 3, 2, 1),
}
WORDS["J"] = sum((WORDS[name] for name in ("B0", "B1", "B2", "c")), ())
WORDS["F"] = WORDS["J"] * 2


IDENTITY_AUT = tuple((i,) for i in range(1, 7))


@lru_cache(maxsize=8192)
def artin(word):
    """Multiply automorphisms on the right, updating only two generator images."""
    images = list(IDENTITY_AUT)
    for letter in word:
        i = abs(letter) - 1
        a, b = images[i:i+2]
        images[i:i+2] = (
            [reduce_word(a+b+inverse_word(a)), a] if letter > 0 else
            [b, reduce_word(inverse_word(b)+a+b)]
        )
    return tuple(images)


def element(word):
    assert all(type(i) is int and 1 <= abs(i) <= 5 for i in word)
    return reduce_word(word)


ONE = ()


def mul(a, b):
    return reduce_word(a+b)


def inv(a):
    return inverse_word(a)


def conj(g, a):
    return mul(mul(g, a), inv(g))


def product(factors):
    # Evaluate elementary generators directly; do not expand substitutions
    # between already long prefix automorphisms only to cancel them again.
    return artin(reduce_word(x for factor in factors for x in factor))


def sign_replay(n):
    f = [element(WORDS[k]) for k in ("B0", "B1", "B2", "c")] * 2
    d = element(WORDS["d"] * abs(n))
    if n < 0:
        d = inv(d)
    start = f + [conj(d, x) for x in f]
    current = [conj(inv(d), x) for x in start]
    assert current == [conj(inv(d), x) for x in f] + f
    target = f + [conj(inv(d), x) for x in f]
    # Direct central block exchange, independently derived: each factor of
    # the right block crosses all eight factors of the left block. This is
    # a different replay from the stored 120-step universal shuttle.
    total = product(current)
    moves = []
    for j in range(8):
        for i in range(j + 7, j - 1, -1):
            a, b = current[i:i+2]
            after = [conj(a, b), a]
            assert mul(a, b) == mul(*after)
            before_digest = hashlib.sha256(repr(current).encode()).hexdigest()
            current[i:i+2] = after
            assert product(current) == total
            moves.append({"position": i, "kind": "forward_hurwitz",
                          "before_sha256": before_digest,
                          "after_sha256": hashlib.sha256(repr(current).encode()).hexdigest(),
                          "pair_product_checked": True, "total_product_checked": True})
    assert all(artin(a) == artin(b) for a, b in zip(current, target, strict=True))
    return {"n": n, "moves": moves, "endpoint_checked": True,
            "scope": "independent replay audit; hashes are not a standalone state certificate"}


OMEGA = Matrix([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
CHAIN = [Matrix(v) for v in ((1,0,0,0),(0,1,0,0),(-1,0,1,0),(0,0,0,1),(0,0,-1,0))]


def matrix(word):
    result = eye(4)
    for i in word:
        v = CHAIN[abs(i)-1]
        result *= eye(4) + (1 if i > 0 else -1) * v * v.T * OMEGA
    assert result.T * OMEGA * result == OMEGA
    return result


def bits(v):
    return sum((int(x) % 2) << i for i, x in enumerate(v))


def span(*vectors):
    result = {0}
    for v in vectors:
        result |= {x ^ v for x in result.copy()}
    return result


def pairing(x, y):
    return (((x&1)*((y>>1)&1) + ((x>>1)&1)*(y&1)
             + ((x>>2)&1)*((y>>3)&1) + ((x>>3)&1)*((y>>2)&1)) % 2)


def profile(plane, lattice):
    orth = {v for v in range(16) if all(pairing(v, w) == 0 for w in plane)}
    return sorted([(len(plane & lattice)).bit_length()-1,
                   (len(orth & lattice)).bit_length()-1])


def audit():
    print("checking source words, homology, and splitting profiles", flush=True)
    matrices = {k: matrix(w) for k, w in WORDS.items()}
    assert matrices["c"] == matrices["d"] == matrices["F"] == eye(4)
    change = Matrix.hstack(Matrix([1,0,1,0]), Matrix([0,1,0,1]),
                           Matrix([1,0,-1,0]), Matrix([0,1,0,-1]))
    blocks = {k: change.inv()*matrices[k]*change for k in WORDS}
    assert blocks["J"] == Matrix.diag(-1, -1, 1, 1)
    fix = (matrices["B0"]-eye(4)).col_join(matrices["B2"]-eye(4)).nullspace()
    assert len(fix) == 2 and Matrix.hstack(*fix, *[change[:, i] for i in (2,3)]).rank() == 2
    lattice = span(5, 10)
    profiles = {"c": profile(span(bits(CHAIN[0]), bits(CHAIN[1])), lattice),
                "d": profile(span(bits(CHAIN[2]), bits(CHAIN[3])), lattice)}
    assert profiles == {"c": [0, 0], "d": [1, 1]}
    pd = Matrix.hstack(CHAIN[2], CHAIN[3])
    moved = matrices["B2"] * pd
    orth = (pd.T * OMEGA).nullspace()
    assert pd.row_join(moved).rank() > 2
    assert Matrix.hstack(*orth).row_join(moved).rank() > 2
    # Two distinct basis indices give a primitive difference in Z[S].
    coefficients = [{"n": n, "two_coordinates": [n, -n], "content": abs(n)}
                    for n in range(-8, 9)]

    surface = flipper.load("SB_6")
    generators = [surface.mapping_class(f"s_{i}").inverse() for i in range(5)]

    def sphere(word):
        result = surface.triangulation.id_encoding()
        for i in word:
            result = result * generators[abs(i)-1] ** (1 if i > 0 else -1)
        return result

    def equal_closed(left, right):
        return sphere(left) == sphere(right) and matrix(left) == matrix(right)

    assert all(generators[i]**2 == surface.lamination(chr(97+i)).encode_twist(-1)
               for i in range(5))
    delta = tuple(i for top in range(5, 0, -1) for i in range(1, top+1))
    assert artin(WORDS["J"]) == artin(delta)
    assert equal_closed(WORDS["F"], ())
    assert sphere(WORDS["D"]).is_identity() and matrices["D"] == -eye(4)
    assert not equal_closed(WORDS["d"], ())
    ab = WORDS["A"] + WORDS["B"]
    identities = {
        "CA^-2=c^-1B2^-1": equal_closed(WORDS["C"]+inverse_word(WORDS["A"])*2,
                                        inverse_word(WORDS["c"])+inverse_word(WORDS["B2"])),
        "D(AB)^-3=c^-1": equal_closed(WORDS["D"]+inverse_word(ab)*3, inverse_word(WORDS["c"])),
        "(AB)^6=c^2": equal_closed(ab*6, WORDS["c"]*2),
        "(BAC)^3=J": equal_closed((WORDS["B"]+WORDS["A"]+WORDS["C"])*3, WORDS["J"]),
        "dB0=B0d": equal_closed(WORDS["d"]+WORDS["B0"], WORDS["B0"]+WORDS["d"]),
    }
    assert all(identities.values())
    transported = conjugate_word(inverse_word(WORDS["B1"]+WORDS["B2"]+WORDS["c"]), WORDS["B0"])
    assert artin(transported) != artin(WORDS["B0"])
    assert equal_closed(transported, WORDS["B0"])

    # New obstruction, sourced from Budney--Gabai Lemma 5.5. The geometry
    # is NOT inferred from this matrix: it is an explicit external input.
    variation = Matrix([[0, -1], [1, 0]])
    assert variation.det() == 1
    cocores = [Matrix([1, 0]), Matrix([-1, 0]), Matrix([0, 1]), Matrix([0, -1])]
    assert all(variation*v != Matrix.zeros(2, 1) for v in cocores)
    beta = eye(4)
    beta[0:2, 2:4] = variation
    assert (beta-eye(4))**2 == Matrix.zeros(4)
    variation_powers = []
    for n in range(-8, 9):
        assert beta**n == eye(4)+n*(beta-eye(4))
        variation_powers.append({"n": n, "variation": (n*variation).tolist()})
    replays = []
    for n in (-1, 0, 1):
        print(f"independent Artin replay for n={n}", flush=True)
        replays.append(sign_replay(n))
    return {
        "schema": "matsumoto-gpt6-independent/v1",
        "audit_verdict": "D. FATAL_ERROR",
        "current_claim_status": {
            "closed_monodromy_classification": "survives ordinary proof audit with stated external inputs",
            "submitted_barbell_extension": "withdrawn: false fixed-proper-disk requirement",
            "all_integer_unstabilized_diffeomorphism": "not established by the submitted proof",
            "existence_of_another_extension": "open in this audit",
            "site_gate": "closed",
            "legacy_PROVED_E_EQUALS_Z_labels": "superseded historical assertions, not geometric verification",
        },
        "source_words": WORDS,
        "matrices": {k: v.tolist() for k,v in matrices.items()},
        "blocks": {k: v.tolist() for k,v in blocks.items()},
        "splitting_profiles": profiles,
        "moved_splitting_differs_from_both_sides": True,
        "mess_coefficients_from_symbolic_formula": coefficients,
        "closed_identities": identities,
        "partial_cap_unequal_full_cap_equal": True,
        "sign_replays": replays,
        "conditional_framing_arithmetic": {"hemispheres": [-1-1+2]*2,
                                            "closed_square": -2-1-1+2+2},
        "conditional_surface_cancellation": [1, -1+1, -1+1],
        "gluing_arithmetic": [{"n": n, "source": [n,-1], "g0_after_Phi_n": [n,-1]}
                              for n in range(-8,9)],
        "barbell_variation": {"source": "Budney--Gabai, Knotted 3-balls in S4, Lemma 5.5",
                               "matrix": variation.tolist(), "determinant": 1,
                               "proper_transverse_disk_fixed": False,
                               "powers": variation_powers},
        "scope": {"fresh_implementations": ["Artin action and Hurwitz replay", "SymPy homology", "bitset splitting profiles"],
                  "shared_external_library": "flipper 0.15.6, called directly; not an independent implementation of flipper",
                  "not_verified_by_code": ["covering source identification", "Mess theorem", "embedded geometry", "existence of Phi"],
                  "geometric_arithmetic_is_conditional": True},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = audit()
    text = json.dumps(data, indent=2, sort_keys=True, default=int) + "\n"
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != text:
            raise SystemExit("independent-check artifact missing or stale")
    else:
        OUTPUT.write_text(text)
    print("PASS independent algebra checks; NONZERO cocore variation forbids the claimed fixed proper disks")


if __name__ == "__main__":
    main()
