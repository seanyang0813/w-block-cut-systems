"""An exact factor-subgroup obstruction, NOT a sectioned Hurwitz classifier.

The based sphere Artin action has a coinvariant quotient F(X,Y)*C2(t)
on which the raw Matsumoto factor group acts trivially.  A particular
closed-trivial gluing acts by a nontrivial inner automorphism there.
"""

from copy import deepcopy
from functools import lru_cache

from .boundary_lift import _inner_conjugator, _sphere_word
from .braid import ArtinBraidModel
from .certificate import certificate_json
from .free_group import FreeWord
from .matsumoto_graph import source_generators
from .neighbors import CLOSED_GENUS_TWO_MODEL


SCHEMA = "huang-hurwitz/matsumoto-boundary-kernel/v1"
PSI = ((1,), (2,), (-2, -1, 3), (3, -2, -1), (1, 2, -1))
RAW = ArtinBraidModel(6)


def quotient_reduce(word):
    """Unique letter normal form in <X,Y,t | t^2=1>."""
    stack = []
    for x in word:
        if type(x) is not int or not 1 <= abs(x) <= 3:
            raise ValueError("quotient letters must be signed integers 1..3")
        x = 3 if abs(x) == 3 else x
        if stack and (stack[-1] == -x or stack[-1] == x == 3):
            stack.pop()
        else:
            stack.append(x)
    return tuple(stack)


def quotient_image(word):
    result = []
    for x in word:
        if type(x) is not int or not 1 <= abs(x) <= 5:
            raise ValueError("sphere letters must be signed integers 1..5")
        image = PSI[abs(x)-1]
        result.extend(image if x > 0 else (-a for a in reversed(image)))
    return quotient_reduce(result)


def sphere_action(word):
    return tuple(_sphere_word(x) for x in RAW.automorphism(word).images[:5])


def commutator(x, y):
    return x.multiply(y).multiply(x.inverse()).multiply(y.inverse())


def even_schreier(word):
    """Rewrite an even Q word in X^2,XY,YX^-1,tX^-1, using {1,X}."""
    parity, result = 0, []
    for x in quotient_reduce(word):
        if x == 1:
            image = 1 if parity else 0
        elif x == -1:
            image = 0 if parity else -1
        elif x == 2:
            image = 2 if parity else 3
        elif x == -2:
            image = -3 if parity else -2
        else:
            image = -4 if parity else 4
        if image:
            result.append(image)
        parity ^= 1
    if parity:
        raise ValueError("Schreier rewriting requires even total parity")
    return FreeWord.from_letters(result)


def stabilizer_controls(gamma_u, g):
    _, b, c, _, _ = source_generators()
    p, q, s = RAW.word(1, 5), RAW.word(2, 4), RAW.word(3)
    rows = []
    for name, word in (("p", p), ("q", q), ("s", s)):
        images = sphere_action(word)
        rows.append({"name": name, "braid_word": list(word.letters),
                     "quotient_X_Y_t": [list(quotient_image(FreeWord(x).substitute(images).letters))
                                        for x in ((1,), (2,), (1, 2, 3))]})
    k = p.power(2).multiply(s.inverse()).multiply(c.inverse()).multiply(b.inverse())
    if not CLOSED_GENUS_TWO_MODEL.is_identity(k):
        raise AssertionError("the known-stabilizer kernel lift escaped the capping kernel")
    ga = FreeWord(_inner_conjugator(k))
    gb = ga.substitute(sphere_action(q))
    gc = gb.substitute(sphere_action(p))
    gd = gb.substitute(sphere_action(q))
    # Lifts of a free basis of the even subgroup of F2*C2.
    loops = (gc.inverse()*ga.inverse()*gc.inverse()*gd,
             ga, gb.inverse()*gc, gc)
    basis = ((1, 1), (1, 2), (2, -1), (3, -1))
    if tuple(quotient_image(w.letters) for w in loops) != basis:
        raise AssertionError("known stabilizers no longer realize the even inner basis")
    word = even_schreier(g)
    loop = word.substitute(loops)
    if quotient_image(loop.letters) != g:
        raise AssertionError("the known-stabilizer action does not match u")
    residual = loop.inverse()*gamma_u
    if quotient_image(residual.letters):
        raise AssertionError("the matched residual is not Q-neutral")
    return {"generators": rows, "k_braid_word": list(k.letters),
            "k_closed_identity": True, "k_point_loop": list(ga.letters),
            "even_inner_basis": [{"point_loop": list(w.letters), "quotient_loop": list(v)}
                                 for w, v in zip(loops, basis, strict=True)],
            "target_matching_word_in_even_basis": list(word.letters),
            "target_matching_point_loop": list(loop.letters),
            "Q_neutral_residual_point_loop": list(residual.letters),
            "quotient_action_can_be_matched_by_known_stabilizers": True,
            "scope": "The residual need not be identity or a factor word; its stabilizer membership is not proved."}


@lru_cache(maxsize=1)
def _audit_cached():
    a, b, c, d, j = source_generators()
    r = commutator(j, c)
    u = d.multiply(r).multiply(d.inverse())
    rows = []
    for name, word in zip(("a", "b", "c", "j"), (a, b, c, j), strict=True):
        images = sphere_action(word)
        projected = tuple(quotient_image(x.letters) for x in images)
        if projected != PSI:
            raise AssertionError("a source generator does not act trivially on Q")
        rows.append({"name": name, "braid_word": list(word.letters),
                     "sphere_images": [list(x.letters) for x in images],
                     "quotient_images": [list(x) for x in projected]})
    gamma_r = FreeWord(_inner_conjugator(r))
    if gamma_r.letters != (-3, -2, -1) * 2:
        raise AssertionError("separating point-push loop changed")
    d_images = sphere_action(d)
    gamma = gamma_r.substitute(d_images)
    # Use naturality of inner automorphisms, not a word-ball search or the
    # extremely expanded six-generator action of additional commutators.
    v = quotient_image(FreeWord((1, 2, 3)).substitute(d_images).letters)
    g = quotient_image(gamma.letters)
    if g != quotient_reduce(tuple(-x for x in reversed(v)) * 2):
        raise AssertionError("the exact quotient loop is not v^-2")
    if not g or quotient_reduce(g + g) != g + g:
        raise AssertionError("the all-power reduced-word witness failed")
    if not CLOSED_GENUS_TWO_MODEL.is_identity(u):
        raise AssertionError("the control escaped the closed capping kernel")
    # In this quotient the images of both target/source tuples are identity:
    # conjugating the identity action cannot give a subgroup obstruction.
    powers = []
    for n in range(-3, 4):
        raw = g * n if n >= 0 else tuple(-x for x in reversed(g)) * (-n)
        value = quotient_reduce(raw)
        if len(value) != 26 * abs(n):
            raise AssertionError("power normal form length failed")
        powers.append({"n": n, "quotient_loop": list(value), "length": len(value)})
    return {"schema": SCHEMA, "relation_registry": "matsumoto-boundary-coinvariants/v1",
            "claim_levels": {"factor_subgroup_nonmembership": "exact_external",
                             "factor_double_cosets": "exact_external",
                             "finite_word_checks": "exact_external"},
            "quotient": {"presentation": "<X,Y,t | t^2=1> = F(X,Y)*C2(t)",
                         "sphere_generator_images": [list(x) for x in PSI],
                         "origin": "coinvariants of the based sphere action of j"},
            "generators": rows,
            "d": {"braid_word": list(d.letters),
                  "sphere_images": [list(x.letters) for x in d_images]},
            "control": {"r": list(r.letters), "u": list(u.letters),
                        "r_point_loop": list(gamma_r.letters),
                        "u_point_loop": list(gamma.letters),
                        "v": list(v), "quotient_loop": list(g),
                        "closed_identity": True, "exponent_sum": u.exponent_sum,
                        "nonzero_powers_outside_raw_factor_subgroup": True,
                        "integer_powers_have_distinct_factor_double_cosets": True,
                        "same_based_sphere_coinvariant_quotient": True},
            "power_controls": powers,
            "known_stabilizers": stabilizer_controls(gamma, g),
            "proof_reference": "reports/MATSUMOTO_BOUNDARY_KERNEL_OBSTRUCTION.md",
            "not_checked": ["membership in the full pure-Hurwitz stabilizer",
                            "two-boundary Hurwitz equivalence of FF^u and FF",
                            "section-preserving isomorphism or inequivalence",
                            "ambient conjugacy of the generated monodromy subgroups",
                            "factor-subgroup or stabilizer membership of the Q-neutral residual"],
            "scope": "Raw factor-subgroup/double-coset obstruction only. Both factor tuples act trivially on Q; this is not a Hurwitz-inequivalence certificate."}


def audit():
    return deepcopy(_audit_cached())


def verify(data):
    # Strict deterministic validation, including JSON bool/int distinctions.
    if certificate_json(data) != certificate_json(audit()):
        raise ValueError("boundary-kernel audit does not match the exact calculation")

