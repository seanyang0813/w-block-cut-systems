#!/usr/bin/env python3
"""Independent rank-five cover matrices and square-zero finite-group proof.

No producer/model imports, SymPy, or flipper. Free/orbifold word primitives
are reused from the earlier independent peripheral checker. Finite groups
are verified by additive matrix spans, not the producer's Cayley closure.
"""

from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]
K = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_peripheral.py"))
red, inv, cover, orbi_red = (K[k] for k in ("red", "inv", "cover", "orbi_red"))
same = K["same"]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(x) for x in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def plus(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def inverse(a):
    n = len(a)
    rows = [list(map(Fraction, r))+list(map(Fraction, e)) for r, e in zip(a, eye(n))]
    for i in range(n):
        pivot = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        c = rows[i][i]
        rows[i] = [x/c for x in rows[i]]
        for j in range(n):
            if j != i:
                c = rows[j][i]
                rows[j] = [x-c*y for x, y in zip(rows[j], rows[i])]
    if any(x.denominator != 1 for r in rows for x in r[n:]):
        raise ValueError("nonintegral inverse")
    return [[int(x) for x in r[n:]] for r in rows]


def packed(a):
    return sum((a[i][j]%2) << (5*i+j) for i in range(5) for j in range(5))


def unpack(value):
    return [[(value >> (5*i+j)) & 1 for j in range(5)] for i in range(5)]


ID = packed(eye(5))


def matrix_group_by_square_zero_span(generators):
    nil = [g ^ ID for g in generators]
    for a in nil:
        for b in nil:
            if packed(mul(unpack(a), unpack(b))):
                raise ValueError("the claimed square-zero span is not a group")
    span = {0}
    for x in nil:
        span |= {y ^ x for y in span}
    return sorted(x ^ ID for x in span)


def generator(x):
    i = abs(x)
    images = [(j,) for j in range(1, 7)]
    images[i-1], images[i] = ((i, i+1, i), (i,)) if x > 0 else ((i+1,), (i+1, i, i+1))
    columns = [cover(orbi_red(images[j]+images[5])) for j in range(5)]
    return [[sum(1 if a > 0 else -1 for a in columns[j] if abs(a) == i+1) for j in range(5)] for i in range(5)]


def action(word):
    out = eye(5)
    for x in word:
        out = mul(out, generator(x))
    return out


def verify(data):
    B = K["B"]
    omega = [[0]*4 for _ in range(4)]
    for i, a in enumerate(B):
        if a < 0:
            omega[-a-1][-a-1] += 1
        for b in B[i+1:]:
            omega[abs(a)-1][abs(b)-1] += (1 if a > 0 else -1)*(1 if b > 0 else -1)
    J4 = [[-x for x in row] for row in inverse(omega)]
    cap = [[int(i == j) for j in range(4)]+[(-1, 1, -1, 1)[i]] for i in range(4)]
    J5 = mul(mul(transpose(cap), J4), cap)
    r = [-1, 1, -1, 1, -1]
    lam = [[0, 1, 1, -1], [0, 0, 1, 1]]
    for i in range(1, 6):
        M = generator(i)
        same(mul(M, generator(-i)), eye(5))
        same(mul(mul(transpose(M), J5), M), J5)
    conj = lambda a, b: red(a+b+inv(a))
    words = (conj((1, 2, 3, 4), (5,)), conj((1, 1, 2, 3), (4,)), conj((2, 1, 1, 2), (3,)), (2, 1)*6)
    matrices = [action(w) for w in words]
    base = [packed(M) for M in matrices]
    H = matrix_group_by_square_zero_span(base)
    if len(H) != 8:
        raise ValueError("wrong original monodromy image")
    half = eye(5)
    for M in matrices:
        half = mul(half, M)
    same(mul(half, half), eye(5))
    rows = []
    for g in product((0, 1), repeat=4):
        shear = plus(eye(5), mul([[x] for x in r], mul(mul([list(g)], J4), cap)))
        same(mul(cap, shear), cap)
        same(mul(mul(transpose(shear), J5), shear), J5)
        P = [[x%2 for x in row] for row in shear]
        same([[x%2 for x in row] for row in mul(P, P)], eye(5))
        conjugated = [packed(mul(mul(P, M), P)) for M in matrices]
        joined = matrix_group_by_square_zero_span(base+conjugated)
        translated = [x[0]%2 for x in mul(lam, [[x] for x in g])]
        detected = any(translated)
        if len(joined) != (32 if detected else 8):
            raise ValueError("universal mod-two formula falsified")
        rows.append({"push_loop_homology_mod2": list(g), "elliptic_image_mod2": translated,
                     "chosen_integral_shear": shear, "push_matrix_mod2": packed(shear),
                     "conjugated_generators_mod2": conjugated, "normalizes_source_image": all(x in H for x in conjugated),
                     "joined_group": joined, "joined_order": len(joined), "two_section_inequivalence_detected": detected})
    expected = {
        "schema": "huang-hurwitz/matsumoto-two-boundary-homology/v1", "relation_registry": "matsumoto-boundary-homology/v1",
        "representation": {"domain": "ordinary H1(Sigma_2^2;F2), dimension 5", "basis": "ai=xi*x6, 1<=i<=5",
                           "encoding": "matrix bit at 5*row+column", "finite_closure": "all right-generator products; exact packed states; no pruning or state cap"},
        "geometry": {"capping_matrix": cap, "intersection_capped": J4, "intersection_boundary": J5, "delta_minus": r,
                     "elliptic_projection": lam, "push_formula": "I + delta_minus*(gamma^T J4 cap); reversing push convention changes the integral sign, not the mod-two obstruction",
                     "framing": "Any tangent framing; extra boundary twists act trivially on H1"},
        "source": [{"name": n, "chain_word": list(w), "integral_matrix": M, "mod2_matrix": k}
                   for n, w, M, k in zip(("B0", "B1", "B2", "c"), words, matrices, base)],
        "base_group": H, "base_order": 8, "rows": rows,
        "claim_levels": {"finite_groups": "exact_external", "two_section_obstruction": "exact_external"},
        "proof_reference": "reports/MATSUMOTO_TWO_SECTION_OBSTRUCTION.md",
        "not_claimed": ["equivalence when the obstruction vanishes", "a complete two-boundary stabilizer classification",
                        "an elementary Hurwitz replay", "a different underlying unsectioned fibration",
                        "inequivalence under arbitrary ambient diffeomorphisms", "a complete Lean formalization or novelty claim"],
        "scope": "Finite actual boundary-homology images obstruct generalized Hurwitz equivalence. Realization of the shear by boundary pushing and the sectioned geometric deduction are ordinary proofs.",
    }
    same(data, expected)
    return len(rows), len(H), sorted({r["joined_order"] for r in rows})


if __name__ == "__main__":
    with (ROOT/"search/matsumoto_two_boundary_homology.json").open() as handle:
        print("PASS independent boundary homology and full finite monodromy images:", verify(json.load(handle)))
    print("Scope: an exact obstruction, not equivalence when it vanishes or an ambient four-manifold theorem.")
