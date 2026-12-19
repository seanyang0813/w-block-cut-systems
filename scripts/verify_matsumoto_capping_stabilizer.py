#!/usr/bin/env python3
"""Independent positive F5 generation and stabilizer-expression replay.

No producer or project-model imports. Reuses only the previously independent
tuple Artin/free-word kernel. Does not run Nielsen discovery and does not
claim the expression witnesses are elementary Hurwitz replay logs.
"""

from functools import lru_cache
import json
from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]
PRIMITIVES = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_boundary_kernel.py"))
reduce, inverse, substitute, braid_action, compose, eq = (
    PRIMITIVES[x] for x in ("reduce", "inverse", "substitute", "action", "compose", "eq")
)
ID = tuple((i,) for i in range(1, 6))
STANDARD = ((1, 1),)+tuple((i, -1) for i in range(2, 6))+tuple((1, i) for i in range(2, 6))
conj = lambda x, y: reduce(x+y+inverse(x))


def decode(value, rank):
    if not isinstance(value, list) or any(type(x) is not int or not 1 <= abs(x) <= rank for x in value):
        raise ValueError("invalid exact free word")
    result = tuple(value)
    if reduce(result) != result:
        raise ValueError("nonreduced free word")
    return result


def sources():
    a = conj((1, 2, 3, 4), (5,))
    b1 = conj((1, 1, 2, 3), (4,))
    b = conj((2, 1, 1, 2), (3,))
    c = (2, 1)*6
    j = reduce(a+b1+b+c)
    return a, b, c, j, (1, 5), (2, 4), (3,)


@lru_cache(maxsize=None)
def source_action(letter):
    g = sources()[abs(letter)-1]
    return braid_action(g if letter > 0 else inverse(g))


def action(value):
    result = ID
    for x in value:
        result = compose(result, source_action(x))
    return result


def inner(value):
    for row in sorted(value, key=len, reverse=True):
        if not len(row) % 2:
            continue
        g = row[:len(row)//2]
        if value == tuple(conj(g, x) for x in ID):
            return g
    raise ValueError("not an exact inner action")


def schreier(value):
    lookup = {(): 0}
    for i, w in enumerate(STANDARD, 1):
        lookup[w], lookup[inverse(w)] = i, -i
    parity, result = 0, []
    for x in value:
        term = reduce(((1,) if parity else ())+ (x,) + ((-1,) if not parity else ()))
        if term not in lookup:
            raise ValueError("invalid Schreier term")
        if lookup[term]:
            result.append(lookup[term])
        parity ^= 1
    if parity:
        raise ValueError("odd loop is not in the closed capping kernel")
    return reduce(result)


def source_charge(w):
    charges = tuple(sum(1 if x > 0 else -1 for x in g) for g in sources())
    return sum((1 if x > 0 else -1)*charges[abs(x)-1] for x in w)


def source_stabilizers():
    a, b, c, j, p, q, s = sources()
    b1 = conj((1, 1, 2, 3), (4,))
    f = (a, b1, b, c)*2
    # Existing 2/2/4-move stabilizers, independently checked in the faithful
    # based-Artin plus exponent representation of raw B6.
    def key(w):
        return sum(1 if x > 0 else -1 for x in w), braid_action(w)
    if key(reduce(j+j)) != key((1, 2, 3, 4, 5)*6):
        raise ValueError("the half product squared is not the raw full twist")
    for g, positions in ((p, (4, 0)), (q, (1, 5)), (s, (6, 2, 2, 6))):
        state = list(f)
        for i in positions:
            x, y = state[i:i+2]
            state[i:i+2] = y, conj(inverse(y), x)
        if tuple(key(x) for x in state) != tuple(key(conj(g, x)) for x in f):
            raise ValueError("a claimed raw pure-Hurwitz stabilizer failed")


def expected_kernel_words():
    seeds = tuple((4, i, -4, -i) for i in range(1, 4))
    result = [(f"[j,{name}]", w) for name, w in zip(("a", "b", "c"), seeds)]
    for name, w in zip(("a", "b", "c"), seeds):
        for h in (1, -1, 2, -2, 3, -3, 4):
            result.append((f"[j,{name}] conjugated by source {h}", conj((h,), w)))
    a = (5, 5, -7, -3, -2)
    b, c = conj((6,), a), conj((5, 6), a)
    d = conj((6, 6), a)
    extras = (reduce(inverse(c)+inverse(a)+inverse(c)+d), a, reduce(inverse(b)+c), c)
    result.extend((f"even Q-basis lift {i}", w) for i, w in enumerate(extras, 1))
    return result


def verify(data):
    if not isinstance(data, dict) or set(data) != {
        "schema", "registry", "sources", "kernel_generators", "generation_certificates",
        "discovery", "controls", "split_quotient", "claim_levels", "proof_reference", "not_claimed"
    }:
        raise ValueError("unknown capping-stabilizer fields")
    eq(data["schema"], "huang-hurwitz/matsumoto-capping-stabilizer/v1")
    eq(data["registry"], {"id": "free-group-generation/v1", "rank": 5,
                          "operations": ["free_group_multiply"], "normalization": "adjacent inverse cancellation only"})
    eq(data["sources"], [{"name": name, "braid_word": list(w)}
                         for name, w in zip(("a", "b", "c", "j", "p", "q", "s"), sources())])
    source_stabilizers()
    words, loops, expected = [], [], []
    for name, w in expected_kernel_words():
        g = inner(action(w))
        schreier(g)
        words.append(w)
        loops.append(g)
        expected.append({"name": name, "stabilizer_source_word": list(w), "point_loop": list(g)})
    eq(data["kernel_generators"], expected)
    certs = data["generation_certificates"]
    if not isinstance(certs, list) or len(certs) != 9:
        raise ValueError("missing Schreier basis certificate")
    lifts, total = [], 0
    for i, cert in enumerate(certs):
        if not isinstance(cert, dict) or set(cert) != {"basis_index", "expression", "initial", "target", "final", "steps"}:
            raise ValueError("unknown generation-certificate fields")
        eq(cert["basis_index"], i)
        expression = decode(cert["expression"], 28)
        eq(cert["initial"], [])
        eq(cert["target"], list(STANDARD[i]))
        steps = cert["steps"]
        if not isinstance(steps, list) or len(steps) != len(expression):
            raise ValueError("incorrect replay length")
        current = ()
        for position, (x, step) in enumerate(zip(expression, steps)):
            operand = loops[abs(x)-1] if x > 0 else inverse(loops[abs(x)-1])
            after = reduce(current+operand)
            eq(step, {"operation": "free_group_multiply", "position": position,
                      "signed_generator": x, "before": list(current), "operand": list(operand),
                      "after": list(after), "verified": True})
            current = after
        if current != STANDARD[i]:
            raise ValueError("the replay does not reach its standard basis loop")
        eq(cert["final"], list(current))
        lifts.append(substitute(expression, tuple(words)))
        total += len(steps)
    # Discovery metadata is not evidence. Only its scope is checked.
    discovery = data["discovery"]
    if not isinstance(discovery, dict) or set(discovery) != {"method", "reductions"}:
        raise ValueError("invalid discovery metadata")
    eq(discovery["method"], "strict length-decreasing Nielsen reduction, not used by the independent verifier")
    if type(discovery["reductions"]) is not int or discovery["reductions"] < 0:
        raise ValueError("invalid discovery counter")
    _, _, c, j, _, _, _ = sources()
    d = (4, 3)*6
    r = reduce(j+c+inverse(j)+inverse(c))
    u = conj(d, r)
    sphere = (1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    pointed_k = reduce(sphere+(1,)+inverse(sphere)+(-1,))
    controls = []
    for target in (r, u, inverse(u), pointed_k, reduce(j+j)):
        g = inner(braid_action(target))
        rs = schreier(g)
        w = substitute(rs, tuple(lifts))
        if substitute(rs, STANDARD) != g or action(w) != tuple(conj(g, x) for x in ID):
            raise ValueError("incorrect exact stabilizer expression")
        difference = sum(1 if x > 0 else -1 for x in target)-source_charge(w)
        if difference % 30:
            raise ValueError("nonintegral remaining central charge")
        controls.append({"braid_word": list(target), "point_loop": list(g), "schreier_word": list(rs),
                         "stabilizer_source_word": list(w), "central_full_twist_power": difference//30,
                         "ordered_identity": "input = Delta6^(2*central_full_twist_power) * stabilizer_source_word",
                         "scope": "An exact stabilizer expression, not an expanded Hurwitz replay log."})
    eq(data["controls"], controls)
    qb = ((1, 1), (1, 2), (2, -1), (3, -1))
    q_reduce, q_project = PRIMITIVES["quotient"], PRIMITIVES["project"]
    def q_schreier(w):
        lookup = {(): 0}
        for i, b in enumerate(qb, 1):
            lookup[q_reduce(b)], lookup[q_reduce(inverse(b))] = i, -i
        parity, result = 0, []
        for x in w:
            term = q_reduce(((1,) if parity else ())+(x,)+((-1,) if not parity else ()))
            if term not in lookup:
                raise ValueError("invalid Q-even Schreier term")
            if lookup[term]:
                result.append(lookup[term])
            parity ^= 1
        if parity:
            raise ValueError("not an even Q word")
        return reduce(result)
    actions = [tuple(q_schreier(q_project(substitute(g, source_action(i)))) for g in loops[-4:]) for i in (5, 6)]
    pa, qa = actions
    if compose(compose(pa, qa), pa) != compose(compose(qa, pa), qa):
        raise ValueError("invalid quotient braid action")
    value = tuple((i,) for i in range(1, 5))
    for _ in range(6):
        value = compose(compose(value, pa), qa)
    if value != tuple((i,) for i in range(1, 5)):
        raise ValueError("invalid quotient sixth power")
    left, right = (5, 6)*6, (3, 4, 3, -4)
    if action(left) != action(right) or source_charge(left) != source_charge(right):
        raise ValueError("invalid raw section relation")
    eq(data["split_quotient"], {
        "description": "A_tilde/H_tilde = F4 semidirect SL(2,Z)",
        "even_kernel_basis": [list(x) for x in qb], "section_generators": ["p", "q"],
        "raw_section_relation": {"left_source_word": list(left), "right_source_word": list(right), "exponent_sum": source_charge(left)},
        "action_on_free_rank_four": {name: [list(w) for w in phi] for name, phi in zip(("p", "q"), actions)},
        "scope": "The quotient identification and splitting use the ordinary kernel/normalizer proof; these are exact relation and action controls."})
    eq(data["claim_levels"], {"finite_generation_certificate": "exact_external", "capping_kernel_in_pure_stabilizer": "exact_external"})
    eq(data["proof_reference"], "reports/MATSUMOTO_CAPPING_KERNEL_STABILIZER.md")
    eq(data["not_claimed"], ["an expanded elementary Hurwitz log for the new controls",
                             "all boundary mapping classes are braids",
                             "all arbitrary section lifts have been classified",
                             "a complete Lean formalization or total-space classification"])
    return len(loops), len(certs), total


if __name__ == "__main__":
    with (ROOT/"certificates/matsumoto_capping_kernel_generation.json").open() as handle:
        print("PASS independent kernel generators, basis replays and stabilizer expressions:", verify(json.load(handle)))
    print("Scope: exact free-group/central-charge certificates plus existing raw stabilizers; geometric implications remain ordinary proofs.")
