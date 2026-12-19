"""Boundary-fiber homology obstruction for actual second-boundary pushes.

This is ordinary H1(Sigma_2^2), not capped H1 or relative homology.
Only negative Hurwitz conclusions are drawn from the finite representation.
The geometric disk-push shear is an explicitly stated ordinary proof input.
"""

from copy import deepcopy
from functools import lru_cache
from itertools import product

import sympy as sp

from .certificate import certificate_json
from .free_group import FreeWord
from .pointed_outer import BOUNDARY_WORD, _orbifold_artin_generator, _orbifold_substitute, _rewrite_even_orbifold_word


SCHEMA = "huang-hurwitz/matsumoto-two-boundary-homology/v1"
REGISTRY = "matsumoto-boundary-homology/v1"
CAP = sp.eye(4).row_join(sp.Matrix([-1, 1, -1, 1]))
DELTA_MINUS = sp.Matrix([-1, 1, -1, 1, -1])
LAMBDA = sp.Matrix([[0, 1, 1, -1], [0, 0, 1, 1]])


def packed(matrix):
    return sum((int(matrix[i, j])%2) << (5*i+j) for i in range(5) for j in range(5))


def multiply(left, right):
    return sum((sum(((left >> (5*i+k)) & 1)*((right >> (5*k+j)) & 1) for k in range(5))%2) << (5*i+j)
               for i in range(5) for j in range(5))


IDENTITY = packed(sp.eye(5))


def finite_group(generators):
    """Exact complete closure in GL(5,F2), no state cap or heuristic."""
    seen, queue = {IDENTITY}, [IDENTITY]
    for state in queue:
        for g in generators:
            target = multiply(state, g)
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return tuple(sorted(seen))


@lru_cache(maxsize=None)
def generator_matrix(letter):
    if type(letter) is not int or not 1 <= abs(letter) <= 5:
        raise ValueError("expected a signed chain generator")
    orb = _orbifold_artin_generator(abs(letter), 1 if letter > 0 else -1)
    images = [_rewrite_even_orbifold_word(_orbifold_substitute((i, 6), orb)) for i in range(1, 6)]
    return sp.ImmutableMatrix(5, 5, lambda i, j: sum(1 if x > 0 else -1 for x in images[j].letters if abs(x) == i+1))


def source_matrix(value):
    result = sp.eye(5)
    for x in value:
        result = result*generator_matrix(x)
    return result


def intersection():
    first, omega = [0]*4, sp.zeros(4)
    for x in BOUNDARY_WORD.letters:
        j, sign = abs(x)-1, 1 if x > 0 else -1
        for i in range(4):
            omega[i, j] += first[i]*sign
        if sign < 0:
            omega[j, j] += 1
        first[j] += sign
    if first != [0]*4 or omega.T != -omega or omega.det() != 1:
        raise AssertionError("invalid closed boundary tensor")
    return -omega.inv()


@lru_cache(maxsize=1)
def _audit_cached():
    w = FreeWord.from_letters
    conj = lambda a, b: (w(a)*w(b)*w(a).inverse()).letters
    source = (conj((1, 2, 3, 4), (5,)), conj((1, 1, 2, 3), (4,)),
              conj((2, 1, 1, 2), (3,)), (2, 1)*6)
    J4 = intersection()
    J5 = CAP.T*J4*CAP
    for i in range(1, 6):
        M, N = generator_matrix(i), generator_matrix(-i)
        if M*N != sp.eye(5) or M.T*J5*M != J5:
            raise AssertionError("rank-five cover action calibration failed")
    matrices = [source_matrix(x) for x in source]
    if matrices[0]*matrices[1]*matrices[2]*matrices[3]*matrices[0]*matrices[1]*matrices[2]*matrices[3] != sp.eye(5):
        raise AssertionError("the boundary multitwist has nontrivial H1 action")
    base = [packed(M) for M in matrices]
    H = finite_group(base)
    if len(H) != 8:
        raise AssertionError("wrong source finite monodromy group")
    rows = []
    for gamma in product((0, 1), repeat=4):
        g = sp.Matrix(gamma)
        shear = sp.eye(5)+DELTA_MINUS*(g.T*J4*CAP)
        if CAP*shear != CAP or shear.T*J5*shear != J5:
            raise AssertionError("disk-push shear failed its structural checks")
        P = packed(shear)
        if multiply(P, P) != IDENTITY:
            raise AssertionError("mod-two shear is not its own inverse")
        conjugated = [multiply(multiply(P, M), P) for M in base]
        joined = finite_group(base+conjugated)
        translated = [int(x)%2 for x in LAMBDA*g]
        detected = any(translated)
        if len(joined) != (32 if detected else 8):
            raise AssertionError("the all-vector obstruction formula was falsified")
        rows.append({"push_loop_homology_mod2": list(gamma), "elliptic_image_mod2": translated,
                     "chosen_integral_shear": [list(map(int, shear.row(i))) for i in range(5)],
                     "push_matrix_mod2": P, "conjugated_generators_mod2": conjugated,
                     "normalizes_source_image": all(x in H for x in conjugated),
                     "joined_group": list(joined), "joined_order": len(joined),
                     "two_section_inequivalence_detected": detected})
    return {
        "schema": SCHEMA, "relation_registry": REGISTRY,
        "representation": {"domain": "ordinary H1(Sigma_2^2;F2), dimension 5", "basis": "ai=xi*x6, 1<=i<=5",
                           "encoding": "matrix bit at 5*row+column", "finite_closure": "all right-generator products; exact packed states; no pruning or state cap"},
        "geometry": {"capping_matrix": [list(map(int, CAP.row(i))) for i in range(4)],
                     "intersection_capped": [list(map(int, J4.row(i))) for i in range(4)],
                     "intersection_boundary": [list(map(int, J5.row(i))) for i in range(5)],
                     "delta_minus": list(map(int, DELTA_MINUS)), "elliptic_projection": [list(map(int, LAMBDA.row(i))) for i in range(2)],
                     "push_formula": "I + delta_minus*(gamma^T J4 cap); reversing push convention changes the integral sign, not the mod-two obstruction",
                     "framing": "Any tangent framing; extra boundary twists act trivially on H1"},
        "source": [{"name": n, "chain_word": list(v), "integral_matrix": [list(map(int, M.row(i))) for i in range(5)], "mod2_matrix": k}
                   for n, v, M, k in zip(("B0", "B1", "B2", "c"), source, matrices, base)],
        "base_group": list(H), "base_order": len(H), "rows": rows,
        "claim_levels": {"finite_groups": "exact_external", "two_section_obstruction": "exact_external"},
        "proof_reference": "reports/MATSUMOTO_TWO_SECTION_OBSTRUCTION.md",
        "not_claimed": ["equivalence when the obstruction vanishes", "a complete two-boundary stabilizer classification",
                        "an elementary Hurwitz replay", "a different underlying unsectioned fibration",
                        "inequivalence under arbitrary ambient diffeomorphisms", "a complete Lean formalization or novelty claim"],
        "scope": "Finite actual boundary-homology images obstruct generalized Hurwitz equivalence. Realization of the shear by boundary pushing and the sectioned geometric deduction are ordinary proofs.",
    }


def audit():
    return deepcopy(_audit_cached())


def verify(data):
    if certificate_json(data) != certificate_json(_audit_cached()):
        raise ValueError("two-boundary homology audit mismatch")
