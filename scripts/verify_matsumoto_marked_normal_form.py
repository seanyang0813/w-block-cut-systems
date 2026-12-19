#!/usr/bin/env python3
"""Independent stdlib finite-preimage/action audit, not a Hurwitz log.

No project/producer imports. Source conjugation is evaluated directly in
the faithful based sphere action; its separate central charge gives B6.
The all-word presentation proof is ordinary mathematics, not this census.
"""
from functools import lru_cache
from hashlib import sha256
import argparse
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
V = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_capping_stabilizer.py"))
E = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_elliptic_factor_centralizer.py"))
P = V["PRIMITIVES"]
red, inv, sub, comp = (P[k] for k in ("reduce", "inverse", "substitute", "compose"))
conj = lambda g, h: red(g + h + inv(g))
ID5 = tuple((i,) for i in range(1, 6))
ARTIFACT = ROOT / "search/matsumoto_marked_normal_form.json"


def product_form(w, rank):
    """Syllable implementation, unlike the project's signed-letter stack."""
    out = []
    for x in w:
        if type(x) is not int or not 1 <= abs(x) <= rank:
            raise ValueError("invalid free-product letter")
        tag = abs(x) if abs(x) <= 2 else 0
        value = () if tag else (x,)
        if out and out[-1][0] == tag:
            previous = out.pop()[1]
            if tag:
                continue
            value = red(previous + value)
        if tag or value:
            out.append((tag, value))
    return tuple(x for tag, value in out for x in ((tag,) if tag else value))


def map_word(w, images, rank):
    return product_form(sub(w, images), rank)


PW = ((3,), (-3, 4, 3), (-3, -4, 1, 2), (2, -3, -4, 1), (1, 4, 1))
EW = ((1,), (2, 1, 2), (3, 2), (2, 3), (4, 2), (2, 4))


def to_e(w):
    # Enumerate all Reidemeister--Schreier terms t g t'^{-1}; the
    # lookup is computed from their actual W free-product forms.
    reps = ((), (2,))
    table = {(): 0}
    for i, value in enumerate(EW, 1):
        table[product_form(value, 4)] = i
        table[product_form(inv(value), 4)] = i if i <= 2 else -i
    parity, result = 0, []
    for x in product_form(w, 4):
        new = parity ^ int(abs(x) != 1)
        term = product_form(reps[parity] + (x,) + inv(reps[new]), 4)
        if term not in table:
            raise ValueError("unregistered Schreier term")
        if table[term]:
            result.append(table[term])
        parity = new
    if parity:
        raise ValueError("outside E")
    return product_form(result, 6)


def projection(w):
    return red((1 if x > 0 else -1)*(abs(x)-2) for x in w if abs(x) > 2)


def split_core(w):
    prefix, stack = (), []
    for x in product_form(w, 6):
        if abs(x) > 2:
            prefix = red(prefix + ((1 if x > 0 else -1)*(abs(x)-2),))
        else:
            factor = (prefix, x-1)
            if stack and stack[-1] == factor:
                stack.pop()
            else:
                stack.append(factor)
    return tuple(stack), prefix


def right_sweep(w, actions):
    # Independent algorithm: process from RIGHT to LEFT, moving source
    # letters past the entire accumulated E word, not prefixing j images.
    e, f = (), ()
    for x in reversed(w):
        if abs(x) == 4:
            e = product_form((1,) + e, 6)
        else:
            e = map_word(e, actions[x], 6)
            f = red((x,) + f)
    return e, f


def encoded(w, actions):
    e, f = right_sweep(w, actions)
    core, tail = split_core(e)
    if tail:
        raise ValueError("factor word has nonzero free quotient")
    charges = (1, 1, 12, 15)
    value = sum((1 if x > 0 else -1)*charges[abs(x)-1] for x in w)
    representative = 15*len(core) + sum((1 if x > 0 else -1)*charges[abs(x)-1] for x in f)
    power, rem = divmod(value-representative, 30)
    if rem:
        raise ValueError("inconsistent central square")
    return {"core": [[list(index), epsilon] for index, epsilon in core],
            "free": list(f), "central_power": power}


def canonical(data):
    return json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n"


@lru_cache(maxsize=1)
def _baseline():
    a, b, c, j, *_ = V["sources"]()
    source = (a, b, c, j)
    theta = P["action"](j)
    y, d = (1, 2, -1), (1, 2, 3)
    basis = ((1,), sub((1,), theta), y, sub(y, theta), d)
    back = ((1,), (-1, 3, 1), (-1, -3, 5), (-5, -2, -4), (4,))
    if tuple(sub(w, basis) for w in back) != ID5 or tuple(sub(w, back) for w in basis) != ID5:
        raise ValueError("P canonical basis has no literal inverse")
    if tuple(sub(w, theta) for w in basis) != (basis[1], basis[0], basis[3], basis[2], inv(d)):
        raise ValueError("actual involution is not the claimed swap/swap/invert")
    rows = []
    def record(name, before, after):
        rows.append({"position": len(rows), "operation": name, "input": before,
                     "output": after, "checker": True})
    record("canonical-free-basis-and-actual-involution", {"basis": basis, "inverse": back},
           {"two_sided_free_inverse": True, "swap_swap_invert": True, "P_in_W": PW})
    R = (1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    meridians = tuple(conj(tuple(-x for x in range(i-1, 0, -1)), R) for i in (1, 2, 3))
    if tuple(V["inner"](P["action"](w)) for w in meridians) != ((1,), (2,), (3,)):
        raise ValueError("literal raw point meridians failed")
    D = red(sum(meridians, ()))
    S = red(inv(D) + j)
    Y = conj(meridians[0], meridians[1])
    lifts = (j, conj(S, j), red(meridians[0]+S), red(S+meridians[0]), red(Y+S), red(S+Y))
    actual = tuple(P["action"](w) for w in lifts)
    if actual[1] != P["action"](conj(inv(c), j)) or sum(1 if x > 0 else -1 for x in lifts[1]) != 15:
        raise ValueError("second core involution is not c-inverse conjugation")
    for i, ew in enumerate(EW, 1):
        if to_e(ew) != (i,):
            raise ValueError("E Schreier inverse failed")
    record("literal-elliptic-preimage-generators", {"meridian_lifts": meridians, "s_lift": S},
           {"E_in_W": EW, "raw_E_lifts": lifts, "j1_equals_c_inverse_j_c": True,
            "raw_E_charges": [sum(1 if x > 0 else -1 for x in w) for w in lifts]})
    loops = (red((1,)+inv(d)), red(inv(d)+basis[1]), red(y+inv(d)), red(inv(d)+basis[3]))
    quotient = tuple(E["q_even"](w) for w in loops)
    inverse_basis = ((1, 2), (3, 2), (-2, 4), (-1,))
    I4 = tuple((i,) for i in range(1, 5))
    if tuple(sub(w, quotient) for w in inverse_basis) != I4 or tuple(sub(w, inverse_basis) for w in quotient) != I4:
        raise ValueError("E free quotient is not a literal free basis")
    record("free-complement-quotient-basis", {"point_loops": loops},
           {"quotient_images": quotient, "inverse_basis": inverse_basis, "two_sided_inverse": True})
    actions = {}
    for letter in (1, 2, 3, -1, -2, -3):
        h = source[abs(letter)-1]
        if letter < 0:
            h = inv(h)
        loops, images = [], []
        for lift in lifts:
            # Independent direct conjugation of EACH raw E generator.
            g = V["inner"](P["action"](red(h+lift+inv(h)+inv(j))))
            if len(g) % 2:
                raise ValueError("direct source conjugation has odd lift")
            loops.append(g)
            images.append(to_e(product_form(sub(g, PW)+(1,), 4)))
        images = tuple(images)
        if tuple(projection(w) for w in images) != ((), (), (1,), (2,), (3,), (4,)):
            raise ValueError("factor action moves free quotient")
        if any(product_form(w+w, 6) for w in images[:2]):
            raise ValueError("factor action breaks involution relations")
        actions[letter] = images
        record("direct-raw-conjugation-action", {"source_letter": letter, "raw_word": h},
               {"E_images": images, "even_point_loops_after_j_inverse": loops, "fixes_free_quotient": True})
    for letter, images in actions.items():
        if tuple(map_word(w, actions[-letter], 6) for w in images) != tuple((i,) for i in range(1, 7)):
            raise ValueError("inverse source actions fail in actual E normal form")
    record("six-two-sided-action-inverses", {}, {"verified": True})

    source_actions = {i: P["action"](w) for i, w in enumerate(source, 1)}
    source_actions.update({-i: P["action"](inv(w)) for i, w in enumerate(source, 1)})
    def evaluate(w, images):
        value = ID5
        for x in w:
            value = comp(value, images[x])
        return value
    actual_signed = {i: value for i, value in enumerate(actual, 1)}
    actual_signed.update({-i: P["action"](inv(w)) for i, w in enumerate(lifts, 1)})
    by_state, by_normal, digest = {}, {}, sha256()
    layer = [()]
    counts = []
    for depth in range(5):
        counts.append(len(layer))
        for w in layer:
            e, f = right_sweep(w, actions)
            nf = (e, f)
            state = evaluate(w, source_actions)
            reconstructed = comp(evaluate(e, actual_signed), evaluate(f, source_actions))
            if reconstructed != state:
                raise ValueError("normal form does not replay in faithful pointed action")
            if by_state.setdefault(state, nf) != nf or by_normal.setdefault(nf, state) != state:
                raise ValueError("finite normal-form collision")
            digest.update(canonical({"word": w, "normal_form": encoded(w, actions)}).encode())
        if depth < 4:
            layer = [w+(x,) for w in layer for x in (1, -1, 2, -2, 3, -3, 4)
                     if not w or (x != -w[-1] and not x == w[-1] == 4)]
    record("complete-source-input-census-through-four", {"alphabet": [1, -1, 2, -2, 3, -3, 4],
           "no_adjacent_inverse_or_j_square": True}, {"layer_counts": counts,
           "input_count": sum(counts), "actual_marked_states": len(by_state),
           "normal_form_states": len(by_normal), "ordered_rows_sha256": digest.hexdigest(),
           "all_faithful_actions_replayed": True, "exhaustive_Hurwitz_search": False})
    w = (-3, -2, 3, 2, 3)
    mirror = conj((4,), w)
    missing = red(w+mirror+inv(w)+inv(mirror))
    examples = ((), (4, 4), (-4,), (1, 4, -1, -4),
                (3, 4, 3, -4, -3, 4, -3, -4), missing, (1, 4, 2, -4, -1, 3, 4, -2))
    for w in examples:
        record("exact-marked-and-central-normal-form", {"source_word": w}, encoded(w, actions))
    return {"schema": "huang-hurwitz/marked-factor-normal-form-audit/v1",
            "relation_registry": "marked-factor-normal-form-controls/v1",
            "scope": {"actual_based_sphere_action": True, "raw_central_charge": True,
                      "all_word_presentation_formalized": False, "Hurwitz_classifier": False,
                      "arbitrary_braid_membership_test": False, "new_Hurwitz_log": False},
            "steps": rows}


def expected():
    return json.loads(canonical(_baseline()))


def verify(data):
    if canonical(data) != canonical(_baseline()):
        raise ValueError("marked normal-form audit mismatch")
    return len(data["steps"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        ARTIFACT.write_text(canonical(expected()))
    count = verify(json.loads(ARTIFACT.read_text()))
    print(f"PASS independent marked-factor normal form: {count} operations, all source inputs through length4")
    print("Scope: exact finite replay and finite action formulas; all-word presentation faithfulness remains an ordinary proof, not a Hurwitz classifier.")


if __name__ == "__main__":
    main()
