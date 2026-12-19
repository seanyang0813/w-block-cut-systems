#!/usr/bin/env python3
"""Replay integral cubic witnesses with stdlib sparse Magnus arithmetic.

No producer, group-model, SymPy, HNF or Smith imports. Actual word origins
justify realization; two integer containments justify each basis change.
The ordinary presentation proof supplies kernel completeness separately.
"""
from functools import lru_cache
from copy import deepcopy
from hashlib import sha256
from itertools import combinations, product
from math import prod
from pathlib import Path
import json
import runpy

ROOT = Path(__file__).resolve().parents[1]
SOURCE = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_source_presentation.py"))
I = SOURCE["I"]
FRAMED = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_framed_collision.py"))
MONOMIALS = I["MONOMIALS"][30:]
NORMAL = ((1,), (3, 1, 2, -1, -3), (1, 2, 1, 2, 3, 3, 3), (4,))
SIGNED = tuple(x for i in range(1, 9) for x in (i, -i))
NAMES = ("matsumoto_degree_three.json", "matsumoto_framed_collision.json",
         "matsumoto_source_presentation.json", "matsumoto_class_two_collision.json")


def exact(actual, expected, message):
    if json.dumps(actual, sort_keys=True, allow_nan=False) != json.dumps(expected, sort_keys=True, allow_nan=False):
        raise ValueError(message)


def fields(value, expected):
    if type(value) is not dict or set(value) != set(expected):
        raise ValueError("invalid witness fields")


def integer(value, lower=None, upper=None):
    if type(value) is not int or (lower is not None and value < lower) or (upper is not None and value > upper):
        raise ValueError("invalid witness integer")
    return value


def matrix(value, n, m):
    if type(value) is not list or len(value) != n:
        raise ValueError("invalid integer matrix height")
    for row in value:
        if type(row) is not list or len(row) != m:
            raise ValueError("invalid integer matrix width")
        for x in row:
            integer(x)
    return value


def word(value, rank):
    if type(value) is not list or any(type(x) is not int or not 1 <= abs(x) <= rank for x in value):
        raise ValueError("invalid signed word")
    return tuple(value)


def invword(w):
    return tuple(-x for x in reversed(w))


def commword(a, b):
    return a + b + invword(a) + invword(b)


def conj(g, h):
    return I["compose"](I["compose"](g, h), I["inverse"](g))


def comm(a, b):
    return I["compose"](conj(a, b), I["inverse"](b))


def powers(states, coefficients):
    if len(states) != len(coefficients):
        raise ValueError("wrong power-vector dimension")
    out = I["IDENTITY"]
    for s, n in zip(states, coefficients):
        integer(n)
        if n:
            out = I["compose"](out, SOURCE["power"](s, n))
    return out


def top(s):
    for j in (0, 1):
        for p, e in zip(s[j], I["GEN"]):
            if any(p.get(m, 0) != e.get(m, 0) for m in ((),) + I["MONOMIALS"][:30]):
                raise ValueError("not trivial through degree two")
    if any(s[2].get(m, 0) != int(not m) for m in ((),) + I["MONOMIALS"][:30]):
        raise ValueError("connecting arc is not cubic")
    if any(a.get(m, 0) != -b.get(m, 0) for a, b in zip(s[0], s[1]) for m in MONOMIALS):
        raise ValueError("cubic inverse image is inconsistent")
    return tuple(p.get(m, 0) for p in s[0] + (s[2],) for m in MONOMIALS)


def combination(vectors, coefficients):
    if len(vectors) != len(coefficients):
        raise ValueError("wrong lattice coefficient dimension")
    out = [0] * 750
    for v, c in zip(vectors, coefficients):
        integer(c)
        if c:
            for i, x in enumerate(v):
                if x:
                    out[i] += c*x
    return tuple(out)


def columns(a):
    return tuple(tuple(row[j] for row in a) for j in range(len(a[0])))


@lru_cache(maxsize=64)
def tensor_columns(linear):
    """Integral L tensor L tensor L, using only the linear action."""
    result = []
    for i, j, k in product(range(5), repeat=3):
        result.append(tuple((25*a+5*b+c, x*y*z)
            for a in range(5) for x in (linear[a][i],) if x
            for b in range(5) for y in (linear[b][j],) if y
            for c in range(5) for z in (linear[c][k],) if z))
    return tuple(result)


def top_action(g, vector):
    """Conjugation: C'=L^3 C L^-1; arc'=L^3 arc-C' arc_hom(g).

    The producer uses full groupoid composition, not this tensor formula.
    Every input vector's actual realization is supplied by origin witnesses.
    """
    linear = tuple(tuple(p.get((i,), 0) for p in g[0]) for i in range(1, 6))
    inverse = tuple(tuple(p.get((i,), 0) for p in g[1]) for i in range(1, 6))
    if any(sum(linear[i][k]*inverse[k][j] for k in range(5)) != int(i == j)
           for i in range(5) for j in range(5)):
        raise ValueError("invalid inverse linear action")
    table = tensor_columns(linear)
    def apply(v):
        out = [0] * 125
        for x, col in zip(v, table):
            if x:
                for i, y in col:
                    out[i] += x*y
        return out
    acted = [apply(vector[125*i:125*(i+1)]) for i in range(6)]
    based = [[sum(acted[i][k]*inverse[i][j] for i in range(5)) for k in range(125)] for j in range(5)]
    arc = [acted[5][k]-sum(based[j][k]*g[2].get((j+1,), 0) for j in range(5)) for k in range(125)]
    return tuple(x for col in based + [arc] for x in col)


@lru_cache(maxsize=1)
def setup():
    data = {name: json.loads((ROOT / "search" / name).read_text()) for name in NAMES}
    I["verify"](data[NAMES[0]])
    FRAMED["verify"](data[NAMES[1]])
    SOURCE["verify"](data[NAMES[2]])
    d = data[NAMES[0]]
    source = tuple(SOURCE["from_dict"](s) for s in d["source_states"])
    primitives = tuple(SOURCE["from_dict"](r["state"]) for r in d["primitives"])
    p = primitives[5]
    r = I["fold"]((6, 7, -6, -7), primitives)
    us = (p, I["compose"](p, r))
    generators = tuple(source + tuple(conj(u, s) for s in source) for u in us)
    return data, source, primitives, us, generators


@lru_cache(maxsize=2)
def initial_origins(family):
    data, source, primitives, us, generators = setup()
    old = data[NAMES[1]]["modules"][family]
    z = I["fold"]((1, 2, 3, 4)*2, source)
    seeds = [I["compose"](conj(us[family], s), I["inverse"](I["fold"](w, source))) for s, w in zip(source, NORMAL)]
    origins = [z] + seeds
    for x in (1, 2, 3, -1, -2, -3):
        h = source[abs(x)-1] if x > 0 else I["inverse"](source[-x-1])
        origins.extend(conj(h, s) for s in seeds)
    basis = tuple(powers(origins, [row[j] for row in old["basis_from_origins"]]) for j in range(4))
    for j, s in enumerate(basis):
        expected = FRAMED["fd"](FRAMED["unia"]([row[j] for row in old["basis"]]))
        exact(I["lower"](s), expected, "old module lift lost based or arc data")
    records = []
    def add(recipe, s):
        v = top(s)
        if any(v):
            records.append({**recipe, "vector": list(v)})
    add({"kind": "source-c"}, source[3])
    add({"kind": "second-c"}, generators[family][7])
    for i, s in enumerate(origins):
        add({"kind": "origin-reconstruction", "index": i},
            I["compose"](s, I["inverse"](powers(basis, old["origin_coordinates"][i]))))
    for i, j in combinations(range(4), 2):
        add({"kind": "module-commutator", "left": i, "right": j}, comm(basis[i], basis[j]))
    for action in old["generator_actions"]:
        x = action["source_letter"]
        h = source[abs(x)-1] if x > 0 else I["inverse"](source[-x-1])
        for j in range(4):
            rhs = powers(basis, [row[j] for row in action["matrix"]])
            add({"kind": "module-action", "source_letter": x, "basis_index": j},
                I["compose"](conj(h, basis[j]), I["inverse"](rhs)))
    j = I["fold"]((1, 2, 3, 4), source)
    translations = [comm(j, s) for s in source[:3]]
    for i, j in combinations(range(3), 2):
        s = comm(translations[i], translations[j])
        low = I["lower"](s)
        # Extract the charge directly from the inverse-arc homology. The
        # central unit has nonzero homology; verify the entire lower state.
        unit_hom = I["lower"](z)["inverse_arc"]["homology"]
        q = low["inverse_arc"]["homology"][4] // unit_hom[4]
        exact(low, I["lower"](SOURCE["power"](z, q)), "invalid translation central charge")
        add({"kind": "translation-commutator", "left": i, "right": j, "charge": q},
            I["compose"](s, SOURCE["power"](z, -q)))
    abstract = tuple(I["fold"](w, source) for w in SOURCE["setup"]()[2])
    for name, raw, q in SOURCE["specs"]():
        rel = raw + ((6,)*(-q) if q <= 0 else (-6,)*q)
        add({"kind": "complete-source-relator", "name": name}, I["fold"](rel, abstract))
    return tuple(records), basis


def _check_closure(certificate, family):
    fields(certificate, ("origins", "rounds"))
    recipes, oldbasis = initial_origins(family)
    exact(certificate["origins"], list(recipes), "actual origin recipe or full arc changed")
    inputs = tuple(tuple(row["vector"]) for row in recipes)
    rounds = certificate["rounds"]
    if type(rounds) is not list or not 1 <= len(rounds) <= 16:
        raise ValueError("invalid closure length")
    generators = setup()[4][family]
    signed_generators = {x: generators[abs(x)-1] if x > 0 else I["inverse"](generators[-x-1]) for x in SIGNED}
    for depth, row in enumerate(rounds):
        fields(row, ("position", "operation", "basis", "basis_from_inputs", "inputs_from_basis",
                     "pivot_rows", "minor_determinant", "stable", "signed_actions", "next_inputs"))
        if integer(row["position"]) != depth or row["operation"] != "actual-origin-integral-basis-and-orbit-check":
            raise ValueError("unregistered closure step or invalid position")
        if type(row["basis"]) is not list or not row["basis"] or type(row["basis"][0]) is not list:
            raise ValueError("missing lattice basis")
        rank = integer(len(row["basis"][0]), 1, 750)
        b = matrix(row["basis"], 750, rank)
        pre = matrix(row["basis_from_inputs"], len(inputs), rank)
        inside = matrix(row["inputs_from_basis"], rank, len(inputs))
        basis = columns(b)
        for j in range(rank):
            if combination(inputs, [r[j] for r in pre]) != basis[j]:
                raise ValueError("basis has no actual integer origin expression")
        for j, v in enumerate(inputs):
            if combination(basis, [r[j] for r in inside]) != v:
                raise ValueError("basis does not contain every input integrally")
        pivots = row["pivot_rows"]
        if type(pivots) is not list or len(pivots) != rank or len(set(pivots)) != rank:
            raise ValueError("invalid independence minor")
        for i in pivots:
            integer(i, 0, 749)
        minor = [b[i] for i in pivots]
        if any(minor[i][j] for i in range(rank) for j in range(i)) or any(minor[i][i] <= 0 for i in range(rank)):
            raise ValueError("independence minor is not positive triangular")
        if integer(row["minor_determinant"], 1) != prod(minor[i][i] for i in range(rank)):
            raise ValueError("wrong independence determinant")
        actions = row["signed_actions"]
        if type(actions) is not list:
            raise ValueError("missing signed actions")
        action_map = {}
        for action in actions:
            fields(action, ("generator", "matrix"))
            x = integer(action["generator"])
            if x not in SIGNED or x in action_map:
                raise ValueError("invalid or repeated signed action")
            action_map[x] = matrix(action["matrix"], rank, rank)
        if [a["generator"] for a in actions] != [x for x in SIGNED if x in action_map]:
            raise ValueError("signed actions are out of order")
        targets = {x: tuple(top_action(signed_generators[x], v) for v in basis) for x in SIGNED}
        for x, a in action_map.items():
            for j, v in enumerate(targets[x]):
                if combination(basis, [r[j] for r in a]) != v:
                    raise ValueError("signed action fails on full based-and-arc vector")
        if type(row["stable"]) is not bool or type(row["next_inputs"]) is not list:
            raise ValueError("invalid closure flag or next inputs")
        next_vectors = []
        seen = set()
        for item in row["next_inputs"]:
            fields(item, ("generator", "basis_index"))
            x = integer(item["generator"])
            j = integer(item["basis_index"], 0, rank-1)
            if x not in SIGNED or x in action_map:
                raise ValueError("invalid expansion origin")
            v = targets[x][j]
            if v in seen:
                raise ValueError("duplicate expansion vector")
            seen.add(v)
            next_vectors.append(v)
        if row["stable"]:
            if set(action_map) != set(SIGNED) or next_vectors or depth != len(rounds)-1:
                raise ValueError("closure declared stable without all signed actions")
            return basis, oldbasis
        if depth == len(rounds)-1 or not next_vectors:
            raise ValueError("unfinished integer closure")
        # Every expansion is an actual conjugate. Missing some failed
        # conjugates can delay closure but cannot falsify final normality.
        inputs = basis + tuple(next_vectors)
    raise ValueError("no terminal stable lattice")


@lru_cache(maxsize=8)
def _cached_closure(serialized, family):
    # The entire exact JSON is the cache key, never rank or a selected
    # projection. Changed arcs, coefficients and operations force replay.
    return _check_closure(json.loads(serialized), family)


def check_closure(certificate, family):
    try:
        basis, module = _cached_closure(json.dumps(certificate, sort_keys=True, allow_nan=False), family)
        return basis, deepcopy(module)
    except (KeyError, IndexError, TypeError, ZeroDivisionError, StopIteration) as exc:
        raise ValueError("malformed integral closure certificate") from exc


def _verify(data):
    fields(data, ("schema", "relation_registry", "inputs", "coordinate_conventions", "kernel_certificates",
                  "geometric_word", "correction_word", "generator_inclusions", "kernel_transports",
                  "proof_reference", "claim_levels", "scope", "not_claimed"))
    fixed = {
        "schema": "huang-hurwitz/matsumoto-integral-three-collision/v1",
        "relation_registry": "actual-origin-integral-cubic-module/v1",
        "inputs": {name: sha256((ROOT / "search" / name).read_bytes()).hexdigest() for name in NAMES},
        "coordinate_conventions": "five cubic generator images followed by cubic inverse arc, lexicographic triples; 750 integers",
        "proof_reference": "reports/MATSUMOTO_INTEGRAL_CUBIC_COLLISION.md",
        "claim_levels": {"actual_origin_lattices_and_inclusions": "exact_external", "whole_kernel_presentation_argument": "exact_external"},
        "scope": "Complete integral framed class-three subgroup-image conjugacy by an actual word, not ordered-tuple/Hurwitz or original fibration equivalence.",
        "not_claimed": ["Hurwitz equivalence of the original mixed factorizations", "Conjugacy of their full geometric generated subgroups",
                        "Isomorphism of the original sectioned fibrations", "Realizability of arbitrary top tensors",
                        "A full Lean formalization or novelty"],
    }
    for key, value in fixed.items():
        exact(data[key], value, "invalid integral cubic header or evidence scope")
    old, source, primitives, us, generators = setup()
    hword = commword((7,), commword((6,), (8,))) + commword((7,), commword((7,), (8,))) + commword((8,), commword((7,), (9,)))
    exact(data["correction_word"], list(hword), "wrong actual correction word")
    gword = hword + tuple(old[NAMES[0]]["known_conjugator"]["word"])
    exact(data["geometric_word"], list(gword), "wrong actual conjugator word")
    top(I["fold"](hword, primitives))
    g = I["fold"](gword, primitives)
    if I["compose"](g, I["inverse"](g)) != I["IDENTITY"]:
        raise ValueError("actual conjugator inverse failed")
    certificates = data["kernel_certificates"]
    if type(certificates) is not list or len(certificates) != 2:
        raise ValueError("missing integral kernel certificates")
    closures = tuple(check_closure(c, i) for i, c in enumerate(certificates))
    comparisons = data["generator_inclusions"]
    transports = data["kernel_transports"]
    if type(comparisons) is not list or len(comparisons) != 2 or type(transports) is not list or len(transports) != 2:
        raise ValueError("missing bidirectional inclusion witnesses")
    for pos, (start, end, sign) in enumerate(((0, 1, 1), (1, 0, -1))):
        row = comparisons[pos]
        fields(row, ("source_group", "target_group", "conjugator_sign", "memberships"))
        exact([row["source_group"], row["target_group"], row["conjugator_sign"]], [start, end, sign], "wrong inclusion direction")
        gg = g if sign > 0 else I["inverse"](g)
        basis, module = closures[end]
        members = row["memberships"]
        if type(members) is not list or len(members) != 8:
            raise ValueError("not all original generators are included")
        for j, item in enumerate(members):
            fields(item, ("generator_index", "target_source_word", "module_coordinates", "top_coordinates"))
            if integer(item["generator_index"]) != j:
                raise ValueError("wrong original generator index")
            w = word(item["target_source_word"], 4)
            mc, tc = item["module_coordinates"], item["top_coordinates"]
            if type(mc) is not list or len(mc) != 4 or type(tc) is not list or len(tc) != len(basis):
                raise ValueError("wrong membership-coordinate dimension")
            residual = I["compose"](conj(gg, generators[start][j]), I["inverse"](I["fold"](w, source)))
            residual = I["compose"](residual, I["inverse"](powers(module, mc)))
            if top(residual) != combination(basis, tc):
                raise ValueError("original-generator membership loses based or arc data")
        a = matrix(transports[pos], len(basis), len(closures[start][0]))
        for j, v in enumerate(closures[start][0]):
            if top_action(gg, v) != combination(basis, [r[j] for r in a]):
                raise ValueError("kernel transport is not integral on the full arc")
    rank = len(closures[0][0])
    if rank != len(closures[1][0]):
        raise ValueError("different kernel ranks")
    for a, b in ((transports[0], transports[1]), (transports[1], transports[0])):
        if any(sum(a[i][k]*b[k][j] for k in range(rank)) != int(i == j) for i in range(rank) for j in range(rank)):
            raise ValueError("kernel transports are not integer inverses")
    return {"actual_conjugator_letters": len(gword), "kernel_ranks": [rank, rank],
            "closure_rounds": [len(c["rounds"]) for c in certificates],
            "signed_final_actions": 32, "original_generator_inclusions": 16,
            "top_coordinates": 750, "claim": "integral framed subgroup images only"}


def verify(data):
    try:
        return _verify(data)
    except (KeyError, IndexError, TypeError, ZeroDivisionError, StopIteration) as exc:
        raise ValueError("malformed integral cubic certificate") from exc


if __name__ == "__main__":
    data = json.loads((ROOT / "search/matsumoto_integral_three.json").read_text())
    print("PASS independent integral cubic collision:", verify(data))
    print("Scope: actual integral subgroup images; not ordered-tuple, Hurwitz or original fibration equivalence.")
