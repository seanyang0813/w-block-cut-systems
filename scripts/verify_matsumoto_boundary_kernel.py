#!/usr/bin/env python3
"""Independent based-sphere/coinvariant replay, without producer imports.

This uses only the standard library.  It does not check ambient conjugacy,
the complete Hurwitz stabilizer, or a two-section geometric classification.
"""

from functools import lru_cache
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PSI = ((1,), (2,), (-2, -1, 3), (3, -2, -1), (1, 2, -1))
IDENTITY = tuple((i,) for i in range(1, 6))


def reduce(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def inverse(w):
    return tuple(-x for x in reversed(w))


def substitute(w, images):
    return reduce(x for a in w for x in (images[a-1] if a > 0 else inverse(images[-a-1])))


def quotient(w):
    # Free-product syllable implementation, independent of the producer's
    # signed-letter reducer. t syllables have order two; free syllables
    # carry reduced words on X,Y.
    stack = []
    for a in w:
        if abs(a) == 3:
            if stack and stack[-1] is None:
                stack.pop()
            else:
                stack.append(None)
        elif stack and stack[-1] is not None:
            p = reduce(stack.pop() + (a,))
            if p:
                stack.append(p)
        else:
            stack.append((a,))
    return tuple(x for s in stack for x in ((3,) if s is None else s))


def project(w):
    return quotient(substitute(w, PSI))


def eq(value, expected):
    if json.dumps(value, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError("boundary-kernel witness mismatch")


def decode(value):
    if not isinstance(value, list) or any(type(x) is not int or not 1 <= abs(x) <= 5 for x in value):
        raise ValueError("invalid exact word")
    if reduce(value) != tuple(value):
        raise ValueError("word is not freely reduced")
    return tuple(value)


def compose(left, right):
    return tuple(substitute(x, left) for x in right)


@lru_cache(maxsize=None)
def action(word):
    value = IDENTITY
    for x in word:
        i = abs(x)
        images = list(IDENTITY)
        if i < 5:
            if x > 0:
                images[i-1], images[i] = (i, i+1, -i), (i,)
            else:
                images[i-1], images[i] = (i+1,), (-i-1, i, i+1)
        else:
            # Eliminate x6=(x1 x2 x3 x4 x5)^-1 before evaluating.
            images[4] = (-4, -3, -2, -1, -5) if x > 0 else (-5, -4, -3, -2, -1)
        value = compose(value, tuple(images))
    return value


def verify(data):
    if not isinstance(data, dict) or set(data) != {
        "schema", "relation_registry", "claim_levels", "quotient", "generators",
        "d", "control", "power_controls", "known_stabilizers", "proof_reference", "not_checked", "scope"
    }:
        raise ValueError("unknown boundary-kernel fields")
    eq(data.get("schema"), "huang-hurwitz/matsumoto-boundary-kernel/v1")
    eq(data.get("relation_registry"), "matsumoto-boundary-coinvariants/v1")
    eq(data.get("claim_levels"), {"factor_subgroup_nonmembership": "exact_external", "factor_double_cosets": "exact_external", "finite_word_checks": "exact_external"})
    eq(data.get("quotient"), {"presentation": "<X,Y,t | t^2=1> = F(X,Y)*C2(t)",
                              "sphere_generator_images": [list(x) for x in PSI],
                              "origin": "coinvariants of the based sphere action of j"})
    for i in range(1, 6):
        if compose(action((i,)), action((-i,))) != IDENTITY:
            raise ValueError("based Artin inverse calibration failed")
    if action((1, 2, 3, 4, 5)*6) != IDENTITY:
        raise ValueError("based sphere central-kernel calibration failed")
    conjugate = lambda u, w: reduce(u + w + inverse(u))
    a = conjugate((1, 2, 3, 4), (5,))
    b1 = conjugate((1, 1, 2, 3), (4,))
    b = conjugate((2, 1, 1, 2), (3,))
    c, d = (2, 1)*6, (4, 3)*6
    j = reduce(a + b1 + b + c)
    if action(j+j) != IDENTITY:
        raise ValueError("the based half product does not square to identity")
    expected = []
    for name, word in zip(("a", "b", "c", "j"), (a, b, c, j)):
        images = action(word)
        projected = tuple(project(w) for w in images)
        if projected != PSI:
            raise ValueError("a source generator does not fix the quotient map")
        expected.append({"name": name, "braid_word": list(word),
                         "sphere_images": [list(w) for w in images],
                         "quotient_images": [list(w) for w in projected]})
    eq(data.get("generators"), expected)
    di = action(d)
    eq(data.get("d"), {"braid_word": list(d), "sphere_images": [list(w) for w in di]})
    r = reduce(j+c+inverse(j)+inverse(c))
    u = reduce(d+r+inverse(d))
    gr = inverse((1, 2, 3))*2
    gu = substitute(gr, di)
    for word, gamma in ((r, gr), (u, gu)):
        if action(word) != tuple(conjugate(gamma, x) for x in IDENTITY):
            raise ValueError("the stated loop does not induce the exact inner action")
    v, g = project(substitute((1, 2, 3), di)), project(gu)
    if len(g) != 26 or quotient(g+g) != g+g or g != quotient(inverse(v)*2):
        raise ValueError("all-power noncancellation witness failed")
    eq(data.get("control"), {"r": list(r), "u": list(u),
                            "r_point_loop": list(gr), "u_point_loop": list(gu),
                            "v": list(v), "quotient_loop": list(g),
                            "closed_identity": True, "exponent_sum": 0,
                            "nonzero_powers_outside_raw_factor_subgroup": True,
                            "integer_powers_have_distinct_factor_double_cosets": True,
                            "same_based_sphere_coinvariant_quotient": True})
    powers = []
    for n in range(-3, 4):
        word = quotient(g*n if n >= 0 else inverse(g)*(-n))
        if len(word) != 26*abs(n):
            raise ValueError("power control failed")
        powers.append({"n": n, "quotient_loop": list(word), "length": len(word)})
    eq(data.get("power_controls"), powers)
    # Independently check the known larger stabilizer's action, including
    # a Schreier lift neutralizing this quotient obstruction.
    p, q, s = (1, 5), (2, 4), (3,)
    known = []
    for name, w in (("p", p), ("q", q), ("s", s)):
        images = action(w)
        known.append({"name": name, "braid_word": list(w),
                      "quotient_X_Y_t": [list(project(substitute(x, images)))
                                         for x in ((1,), (2,), (1, 2, 3))]})
    k = reduce(p+p+inverse(s)+inverse(c)+inverse(b))
    ga = (-4, -3, -2, -1)
    if action(k) != tuple(conjugate(ga, x) for x in IDENTITY):
        raise ValueError("known kernel lift action failed")
    gb = substitute(ga, action(q))
    gc, gd = substitute(gb, action(p)), substitute(gb, action(q))
    loops = (reduce(inverse(gc)+inverse(ga)+inverse(gc)+gd),
             ga, reduce(inverse(gb)+gc), gc)
    basis = ((1, 1), (1, 2), (2, -1), (3, -1))
    if tuple(project(w) for w in loops) != basis:
        raise ValueError("even-inner free basis images failed")
    # Direct coset-transversal rewriting, rather than the producer's table.
    parity, rs = 0, []
    for x in g:
        term = quotient(((1,) if parity else ()) + (x,) + ((-1,) if not parity else ()))
        choices = {(): 0}
        for i, w in enumerate(basis, 1):
            choices[quotient(w)], choices[quotient(inverse(w))] = i, -i
        if term not in choices:
            raise ValueError("unknown Schreier factor")
        if choices[term]:
            rs.append(choices[term])
        parity ^= 1
    if parity:
        raise ValueError("target has odd point-push parity")
    rs = reduce(rs)
    matched = substitute(rs, loops)
    residual = reduce(inverse(matched)+gu)
    if project(matched) != g or project(residual):
        raise ValueError("the known stabilizer action did not neutralize Q")
    eq(data.get("known_stabilizers"), {
        "generators": known, "k_braid_word": list(k), "k_closed_identity": True,
        "k_point_loop": list(ga),
        "even_inner_basis": [{"point_loop": list(w), "quotient_loop": list(v)} for w, v in zip(loops, basis)],
        "target_matching_word_in_even_basis": list(rs), "target_matching_point_loop": list(matched),
        "Q_neutral_residual_point_loop": list(residual),
        "quotient_action_can_be_matched_by_known_stabilizers": True,
        "scope": "The residual need not be identity or a factor word; its stabilizer membership is not proved."})
    eq(data.get("proof_reference"), "reports/MATSUMOTO_BOUNDARY_KERNEL_OBSTRUCTION.md")
    eq(data.get("not_checked"), ["membership in the full pure-Hurwitz stabilizer",
                                 "two-boundary Hurwitz equivalence of FF^u and FF",
                                 "section-preserving isomorphism or inequivalence",
                                 "ambient conjugacy of the generated monodromy subgroups",
                                 "factor-subgroup or stabilizer membership of the Q-neutral residual"])
    eq(data.get("scope"), "Raw factor-subgroup/double-coset obstruction only. Both factor tuples act trivially on Q; this is not a Hurwitz-inequivalence certificate.")
    return len(expected), len(powers)


if __name__ == "__main__":
    with (ROOT / "search/matsumoto_boundary_kernel.json").open() as f:
        print("PASS independent coinvariant action and all-power witness:", verify(json.load(f)))
    print("Scope: factor-subgroup nonmembership; not a marked Hurwitz classification or geometric proof.")
