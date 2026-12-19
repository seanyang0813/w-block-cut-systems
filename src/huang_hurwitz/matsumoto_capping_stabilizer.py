"""Positive generation of the entire braid-model capping kernel.

This constructs free-group generation logs and stabilizer expressions,
not expanded Hurwitz replay logs. The geometric kernel identification
and the use of the existing Hurwitz stabilizers remain ordinary proofs.
"""

from copy import deepcopy
from functools import lru_cache

from .braid import ArtinBraidModel, BraidWord
from .certificate import certificate_json
from .free_group import FreeGroupAutomorphism, FreeWord, reduce_letters
from .matsumoto_boundary_kernel import even_schreier, quotient_image, sphere_action
from .matsumoto_graph import source_generators


SCHEMA = "huang-hurwitz/matsumoto-capping-stabilizer/v1"
RAW = ArtinBraidModel(6)
STANDARD = ((1, 1),) + tuple((i, -1) for i in range(2, 6)) + tuple((1, i) for i in range(2, 6))


def word(letters):
    return FreeWord.from_letters(letters)


@lru_cache(maxsize=1)
def sources():
    a, b, c, _, j = source_generators()
    return a, b, c, j, RAW.word(1, 5), RAW.word(2, 4), RAW.word(3)


@lru_cache(maxsize=None)
def source_action(letter):
    if type(letter) is not int or not 1 <= abs(letter) <= 7:
        raise ValueError("source alphabet is a,b,c,j,p,q,s")
    g = sources()[abs(letter)-1]
    return FreeGroupAutomorphism(sphere_action(g if letter > 0 else g.inverse()))


def action(source_word):
    value = FreeGroupAutomorphism.identity(5)
    for x in source_word:
        value = value.compose(source_action(x))
    return value


def inner_loop(value):
    candidates = []
    for i, image in enumerate(value.images, 1):
        w = image.letters
        if len(w) % 2:
            n = len(w)//2
            prefix = word(w[:n])
            if w[n] == i and word(w[n+1:]) == prefix.inverse():
                candidates.append(prefix)
    for g in sorted(candidates, key=lambda x: (-len(x.letters), x.letters)):
        if all(image == g*FreeWord.generator(i)*g.inverse()
               for i, image in enumerate(value.images, 1)):
            return g
    raise ValueError("action is not a sphere point push")


def even_rewrite(value):
    """Schreier rewrite in the nine STANDARD generators of P_even."""
    parity, out = 0, []
    for x in value:
        if type(x) is not int or not 1 <= abs(x) <= 5:
            raise ValueError("expected signed P=F5 letters")
        i = abs(x)
        if i == 1:
            z = (1 if x > 0 else 0) if parity else (0 if x > 0 else -1)
        else:
            z = (i+4 if parity else i) if x > 0 else (-i if parity else -i-4)
        if z:
            out.append(z)
        parity ^= 1
    if parity:
        raise ValueError("odd point push lifts to the hyperelliptic involution, not identity")
    return word(out)


@lru_cache(maxsize=1)
def kernel_generators():
    seeds = tuple(word((4, i, -4, -i)) for i in range(1, 4))
    candidates = [(f"[j,{name}]", w) for name, w in zip(("a", "b", "c"), seeds)]
    for name, w in zip(("a", "b", "c"), seeds):
        for h in (1, -1, 2, -2, 3, -3, 4):
            candidates.append((f"[j,{name}] conjugated by source {h}", word((h,))*w*word((-h,))))
    ka = word((5, 5, -7, -3, -2))
    kb = word((6,))*ka*word((-6,))
    kc = word((5,))*kb*word((-5,))
    kd = word((6,))*kb*word((-6,))
    extras = (kc.inverse()*ka.inverse()*kc.inverse()*kd,
              ka, kb.inverse()*kc, kc)
    candidates.extend((f"even Q-basis lift {i}", w) for i, w in enumerate(extras, 1))
    rows = []
    for name, w in candidates:
        g = inner_loop(action(w.letters))
        even_rewrite(g.letters)  # hard error if a candidate has the wrong cap parity
        rows.append((name, w, g))
    return tuple(rows)


@lru_cache(maxsize=1)
def preimages():
    """Discovery only: length-decreasing Nielsen moves retain expressions.

    Verification trusts none of these moves; it substitutes the final
    positive witnesses directly in F5. Total tuple length strictly drops.
    """
    rows = [(even_rewrite(g.letters), word((i,)))
            for i, (_, _, g) in enumerate(kernel_generators(), 1)]
    count = 0
    while True:
        rows = sorted((r for r in rows if r[0].letters),
                      key=lambda r: (len(r[0].letters), r[0].letters))
        changed = False
        for i, (w, e) in enumerate(rows):
            for j, (v, d) in enumerate(rows):
                if i == j:
                    continue
                for value, expr in ((v*w, d*e), (v.inverse()*w, d.inverse()*e),
                                    (w*v, e*d), (w*v.inverse(), e*d.inverse())):
                    if len(value.letters) < len(w.letters):
                        rows[i] = value, expr
                        changed = True
                        count += 1
                        break
                if changed:
                    break
            if changed:
                break
        if not changed:
            break
    if len(rows) != 9 or any(len(w.letters) != 1 for w, _ in rows):
        raise AssertionError("positive kernel generation has not been discharged")
    result = {}
    for w, e in rows:
        x = w.letters[0]
        result[abs(x)] = e if x > 0 else e.inverse()
    if set(result) != set(range(1, 10)):
        raise AssertionError("missing Schreier basis preimage")
    return tuple(result[i] for i in range(1, 10)), count


def source_charge(value):
    return sum((1 if x > 0 else -1)*sources()[abs(x)-1].exponent_sum for x in value)


@lru_cache(maxsize=1)
def basis_lifts():
    expressions, _ = preimages()
    rows = kernel_generators()
    return tuple(e.substitute(tuple(w for _, w, _ in rows)) for e in expressions)


def kernel_expression(braid):
    """Return a known-stabilizer word and the exact missing central power."""
    if not isinstance(braid, BraidWord):
        raise ValueError("expected a literal braid word")
    RAW._validate(braid)
    # This is used only on the small explicit controls here. The generation
    # certificate itself never expands a long raw Artin action.
    g = inner_loop(FreeGroupAutomorphism(sphere_action(braid)))
    rs = even_rewrite(g.letters)
    w = rs.substitute(basis_lifts())
    if action(w.letters) != FreeGroupAutomorphism(tuple(g*FreeWord.generator(i)*g.inverse() for i in range(1, 6))):
        raise AssertionError("the stabilizer expression has the wrong based action")
    difference = braid.exponent_sum-source_charge(w.letters)
    if difference % 30:
        raise AssertionError("the remaining based-action kernel is not an integral full twist")
    return {"braid_word": list(braid.letters), "point_loop": list(g.letters),
            "schreier_word": list(rs.letters), "stabilizer_source_word": list(w.letters),
            "central_full_twist_power": difference//30,
            "ordered_identity": "input = Delta6^(2*central_full_twist_power) * stabilizer_source_word",
            "scope": "An exact stabilizer expression, not an expanded Hurwitz replay log."}


def factor_kernel_membership(braid):
    """Exact H_tilde membership ONLY for braids in the closed capping kernel.

    The iff is supplied by the normality/free-quotient argument in the
    report, not by a finite failed subgroup search.
    """
    if not isinstance(braid, BraidWord):
        raise ValueError("expected a literal braid word")
    RAW._validate(braid)
    g = inner_loop(FreeGroupAutomorphism(sphere_action(braid)))
    return factor_kernel_loop_membership(g.letters)


def factor_kernel_loop_membership(loop):
    """Membership of a point-push class in (H_tilde intersect N)/<z>."""
    g = word(loop)
    even_rewrite(g.letters)
    return not quotient_image(g.letters)


def split_quotient_controls():
    q_basis = ((1, 1), (1, 2), (2, -1), (3, -1))
    loops = tuple(g for _, _, g in kernel_generators()[-4:])
    actions = []
    for letter in (5, 6):
        phi = source_action(letter)
        actions.append(FreeGroupAutomorphism(tuple(
            even_schreier(quotient_image(phi.apply(w).letters)) for w in loops)))
    p, q = actions
    if p.compose(q).compose(p) != q.compose(p).compose(q):
        raise AssertionError("the SL2Z braid action failed")
    value = FreeGroupAutomorphism.identity(4)
    for _ in range(6):
        value = value.compose(p).compose(q)
    if value != FreeGroupAutomorphism.identity(4):
        raise AssertionError("the SL2Z sixth-power action failed")
    left, right = (5, 6)*6, (3, 4, 3, -4)
    if action(left) != action(right) or source_charge(left) != source_charge(right):
        raise AssertionError("the section relation is not an actual raw B6 identity")
    return {"description": "A_tilde/H_tilde = F4 semidirect SL(2,Z)",
            "even_kernel_basis": [list(x) for x in q_basis],
            "section_generators": ["p", "q"],
            "raw_section_relation": {"left_source_word": list(left), "right_source_word": list(right),
                                     "exponent_sum": source_charge(left)},
            "action_on_free_rank_four": {name: [list(w.letters) for w in phi.images]
                                          for name, phi in zip(("p", "q"), actions, strict=True)},
            "scope": "The quotient identification and splitting use the ordinary kernel/normalizer proof; these are exact relation and action controls."}


@lru_cache(maxsize=1)
def _audit_cached():
    generators = kernel_generators()
    expressions, moves = preimages()
    certificates = []
    for index, (target, expression) in enumerate(zip(STANDARD, expressions, strict=True)):
        current, steps = word(()), []
        for position, x in enumerate(expression.letters):
            loop = generators[abs(x)-1][2]
            operand = loop if x > 0 else loop.inverse()
            after = current*operand
            steps.append({"operation": "free_group_multiply", "position": position,
                          "signed_generator": x, "before": list(current.letters),
                          "operand": list(operand.letters), "after": list(after.letters), "verified": True})
            current = after
        if current.letters != target:
            raise AssertionError("a positive Schreier-basis witness failed")
        certificates.append({"basis_index": index, "expression": list(expression.letters),
                             "initial": [], "target": list(target), "final": list(current.letters),
                             "steps": steps})
    _, _, c, d, j = source_generators()
    r = j.multiply(c).multiply(j.inverse()).multiply(c.inverse())
    u = d.multiply(r).multiply(d.inverse())
    sphere = RAW.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    pointed_k = sphere.multiply(RAW.word(1)).multiply(sphere.inverse()).multiply(RAW.word(-1))
    return {"schema": SCHEMA,
            "registry": {"id": "free-group-generation/v1", "rank": 5,
                         "operations": ["free_group_multiply"], "normalization": "adjacent inverse cancellation only"},
            "sources": [{"name": name, "braid_word": list(g.letters)}
                        for name, g in zip(("a", "b", "c", "j", "p", "q", "s"), sources(), strict=True)],
            "kernel_generators": [{"name": name, "stabilizer_source_word": list(w.letters),
                                   "point_loop": list(g.letters)} for name, w, g in generators],
            "generation_certificates": certificates,
            "discovery": {"method": "strict length-decreasing Nielsen reduction, not used by the independent verifier",
                          "reductions": moves},
            "controls": [kernel_expression(x) for x in (r, u, u.inverse(), pointed_k, j.power(2))],
            "split_quotient": split_quotient_controls(),
            "claim_levels": {"finite_generation_certificate": "exact_external",
                             "capping_kernel_in_pure_stabilizer": "exact_external"},
            "proof_reference": "reports/MATSUMOTO_CAPPING_KERNEL_STABILIZER.md",
            "not_claimed": ["an expanded elementary Hurwitz log for the new controls",
                            "all boundary mapping classes are braids",
                            "all arbitrary section lifts have been classified",
                            "a complete Lean formalization or total-space classification"]}


def audit():
    return deepcopy(_audit_cached())


def verify(data):
    if certificate_json(data) != certificate_json(audit()):
        raise ValueError("capping-stabilizer artifact does not match the exact certificate")
