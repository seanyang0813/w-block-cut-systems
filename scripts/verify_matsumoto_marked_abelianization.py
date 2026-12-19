#!/usr/bin/env python3
"""Independent marked relation replay; stdlib only, no normal-form solver.

Checks actual word-exponent DAGs, all relators (including zero cubic
lifts), both integer lattice containments, and explicit unimodular splits.
Presentation completeness remains the ordinary extension argument.
"""
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
F = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_integral_three.py"))
NAMES = ("matsumoto_framed_collision.json", "matsumoto_integral_three.json")
exact, fields, matrix = F["exact"], F["fields"], F["matrix"]
NORMAL = ((1,), (3, 1, 2, -1, -3), (1, 2, 1, 2, 3, 3, 3), (4,))


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def columns(a):
    return [list(c) for c in zip(*a)]


def mm(a, b):
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("incompatible exact matrices")
    out = [[0]*len(b[0]) for _ in a]
    for i, row in enumerate(a):
        for k, x in enumerate(row):
            if x:
                for j, y in enumerate(b[k]):
                    if y:
                        out[i][j] += x*y
    return out


def add(*vectors):
    return [sum(v[i] for v in vectors) for i in range(8)]


def scale(v, n):
    return [n*x for x in v]


def fold(word, states):
    out = [0]*8
    for x in word:
        out = add(out, scale(states[abs(x)-1], 1 if x > 0 else -1))
    return out


def recipe_key(p):
    return tuple(sorted((k, v) for k, v in p.items() if k != "vector"))


def record(position, operation, before, after):
    return {"position": position, "operation": operation, "input": before, "output": after, "checker": True}


@lru_cache(maxsize=1)
def setup():
    old = json.loads((ROOT / "search" / NAMES[0]).read_text())
    cubic = json.loads((ROOT / "search" / NAMES[1]).read_text())
    F["verify"](cubic)
    return old, cubic


def relator_log(old, cert):
    e = eye(8)
    z = fold((1, 2, 3, 4)*2, e)
    seeds = [fold((5+i,)+F["invword"](w), e) for i, w in enumerate(NORMAL)]
    origins = [z]+seeds
    for x in (1, 2, 3, -1, -2, -3):
        h = fold((x,), e)
        origins.extend(add(h, s, scale(h, -1)) for s in seeds)
    basis = columns(mm(columns(origins), old["basis_from_origins"]))
    log, lookup = [], {}
    def powers(states, co):
        out = [0]*8
        for s, n in zip(states, co):
            out = add(out, scale(s, n))
        return out
    def emit(recipe, value):
        log.append(record(len(log), "abelianize-complete-class-two-relator", recipe, value))
        lookup[recipe_key(recipe)] = value
    emit({"kind": "source-c"}, e[3])
    emit({"kind": "second-c"}, e[7])
    for i, co in enumerate(old["origin_coordinates"]):
        emit({"kind": "origin-reconstruction", "index": i}, add(origins[i], scale(powers(basis, co), -1)))
    for i in range(4):
        for j in range(i+1, 4):
            emit({"kind": "module-commutator", "left": i, "right": j}, [0]*8)
    for action in old["generator_actions"]:
        for j in range(4):
            rhs = powers(basis, [row[j] for row in action["matrix"]])
            emit({"kind": "module-action", "source_letter": action["source_letter"], "basis_index": j}, add(basis[j], scale(rhs, -1)))
    abstract = [fold(w, e) for w in F["SOURCE"]["setup"]()[2]]
    for name, raw, q in F["SOURCE"]["specs"]():
        word = raw+((6,)*(-q) if q <= 0 else (-6,)*q)
        emit({"kind": "complete-source-relator", "name": name}, fold(word, abstract))
    for origin in cert["origins"]:
        if origin["kind"] == "translation-commutator":
            recipe = {k: v for k, v in origin.items() if k != "vector"}
            emit(recipe, scale(z, -recipe["charge"]))
    return log, lookup


def lattice(row, a, level):
    fields(row, ("basis", "basis_from_relators", "relators_from_basis", "splitting_basis", "splitting_inverse",
                 "split_relations", "split_from_basis", "basis_from_split", "free_rank", "torsion_orders"))
    free, orders = (2, [1, 1, 1, 2, 2, 8]) if level == 2 else (4, [1, 2, 4, 4])
    rank, n = 8-free, len(a[0])
    b = matrix(row["basis"], 8, rank)
    pre = matrix(row["basis_from_relators"], n, rank)
    inside = matrix(row["relators_from_basis"], rank, n)
    if mm(a, pre) != b or mm(b, inside) != a:
        raise ValueError("relation lattice lacks both integral containments")
    t = matrix(row["splitting_basis"], 8, 8)
    ti = matrix(row["splitting_inverse"], 8, 8)
    if mm(t, ti) != eye(8) or mm(ti, t) != eye(8):
        raise ValueError("splitting change is not unimodular")
    d = matrix(row["split_relations"], 8, rank)
    if d != [[r[free+j]*orders[j] for j in range(rank)] for r in t]:
        raise ValueError("invalid diagonal relation basis")
    s = matrix(row["split_from_basis"], rank, rank)
    si = matrix(row["basis_from_split"], rank, rank)
    if mm(b, s) != d or mm(d, si) != b or mm(s, si) != eye(rank) or mm(si, s) != eye(rank):
        raise ValueError("diagonal relations do not give the exact lattice")
    exact([row["free_rank"], row["torsion_orders"]], [free, [x for x in orders if x > 1]], "false abelian-group decomposition")
    return b


def _verify(data):
    fields(data, ("schema", "relation_registry", "inputs", "families", "actual_transport", "factor_type_pattern",
                  "claim_levels", "proof_reference", "scope", "not_claimed"))
    fixed = {
        "schema": "huang-hurwitz/matsumoto-marked-abelianization/v1",
        "relation_registry": "marked-image-abelianization-from-actual-origins/v1",
        "inputs": {name: sha256((ROOT / "search" / name).read_bytes()).hexdigest() for name in NAMES},
        "factor_type_pattern": [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6, 7, 4, 5, 6, 7],
        "claim_levels": {"marked_image_abelianization": "exact_external"},
        "proof_reference": "reports/MATSUMOTO_MARKED_ABELIANIZATION.md",
        "scope": "Identical marked abelianizations of the integral class-two and class-three generated images, not original Hurwitz equivalence.",
        "not_claimed": ["Abelianizations of the full geometric generated subgroups", "Internal nonabelian factor-conjugacy classes",
                        "Hurwitz equivalence or sectioned-fibration isomorphism", "A full Lean formalization or novelty"],
    }
    for k, v in fixed.items():
        exact(data[k], v, "invalid marked-abelianization header or scope")
    if type(data["families"]) is not list or len(data["families"]) != 2:
        raise ValueError("missing marked family")
    old, cubic = setup()
    bases = []
    for family, row in enumerate(data["families"]):
        fields(row, ("family", "class_two_relators", "word_exponent_replay", "origin_coordinates", "class_three_relators", "lattices"))
        exact(row["family"], family, "wrong marked family position")
        cert = cubic["kernel_certificates"][family]
        log, lookup = relator_log(old["modules"][family], cert)
        exact(row["class_two_relators"], log, "incomplete or false class-two relator replay")
        current = columns([lookup[recipe_key(p)] for p in cert["origins"]])
        coords, weight_log = None, []
        for position, step in enumerate(cert["rounds"]):
            out = mm(current, step["basis_from_inputs"])
            weight_log.append(record(position, "transport-actual-word-exponents", current, out))
            inside = step["inputs_from_basis"]
            coords = inside if coords is None else mm([r[:previous_rank] for r in inside], coords)
            previous_rank = len(out[0])
            if not step["stable"]:
                current = [r+[r[x["basis_index"]] for x in step["next_inputs"]] for r in out]
        exact(row["word_exponent_replay"], weight_log, "word origins or conjugation exponents were lost")
        exact(row["origin_coordinates"], coords, "wrong original relator coordinates")
        actual = mm(cert["rounds"][-1]["basis"], coords)
        if actual != columns([p["vector"] for p in cert["origins"]]):
            raise ValueError("relator lift coordinates lose actual arc data")
        positions = {recipe_key(p): i for i, p in enumerate(cert["origins"])}
        log3 = []
        for i, item in enumerate(log):
            k = recipe_key(item["input"])
            c = [r[positions[k]] for r in coords] if k in positions else [0]*previous_rank
            image = [r[0] for r in mm(out, [[x] for x in c])]
            log3.append(record(len(log3), "abelianize-lifted-relator", {"source_relator": i, "top_coordinates": c},
                               add(item["output"], scale(image, -1))))
        for action in cert["rounds"][-1]["signed_actions"]:
            for j in range(previous_rank):
                c = [int(i == j)-r[j] for i, r in enumerate(action["matrix"])]
                image = [r[0] for r in mm(out, [[x] for x in c])]
                log3.append(record(len(log3), "abelianize-top-conjugation", {"generator": action["generator"], "basis_index": j}, image))
        exact(row["class_three_relators"], log3, "incomplete or false lifted-presentation replay")
        fields(row["lattices"], ("2", "3"))
        bases.append([lattice(row["lattices"][str(level)], columns([r["output"] for r in logs]), level)
                      for level, logs in ((2, log), (3, log3))])
    if bases[0] != bases[1]:
        raise ValueError("the marked relation lattices are not literally identified")
    permutation = [0, 6, 5, 7, 4, 2, 1, 3]
    if type(data["actual_transport"]) is not list or len(data["actual_transport"]) != 2:
        raise ValueError("missing actual marked transport")
    for pos, (start, end) in enumerate(((0, 1), (1, 0))):
        row = data["actual_transport"][pos]
        fields(row, ("position", "operation", "input", "output", "checker"))
        exact([row["position"], row["operation"], row["input"], row["checker"]],
              [pos, "transport-marked-factor-classes", {"source_group": start, "target_group": end}, True],
              "wrong actual transport replay")
        fields(row["output"], ("generator_class_map", "permutation", "difference_coordinates"))
        exact(row["output"]["permutation"], permutation, "wrong marked transport permutation")
        # Read the actual generator expressions from the independently
        # verified cubic inclusions, not from an abstract group isomorphism.
        e = eye(8)
        seeds = [fold((5+i,)+F["invword"](w), e) for i, w in enumerate(NORMAL)]
        origins = [fold((1, 2, 3, 4)*2, e)]+seeds+seeds*6
        module = mm(columns(origins), old["modules"][end]["basis_from_origins"])
        top = data["families"][end]["word_exponent_replay"][-1]["output"]
        images = []
        for item in cubic["generator_inclusions"][pos]["memberships"]:
            t = [r[0] for r in mm(top, [[x] for x in item["top_coordinates"]])]
            m = [r[0] for r in mm(module, [[x] for x in item["module_coordinates"]])]
            images.append(add(t, m, fold(item["target_source_word"], e)))
        exact(row["output"]["generator_class_map"], columns(images), "map is not induced by the actual conjugator")
        co = matrix(row["output"]["difference_coordinates"], 4, 8)
        differences = columns([add(v, scale(e[j], -1)) for v, j in zip(images, permutation)])
        if mm(bases[end][1], co) != differences:
            raise ValueError("actual conjugator does not match marked factor classes")
    return {"marked_generator_types": 8, "factor_entries": 16,
            "class_two": {"free_rank": 2, "torsion": [2, 2, 8]},
            "class_three": {"free_rank": 4, "torsion": [2, 4, 4]},
            "literal_marked_lattice_equality": True, "actual_transport_permutation": permutation,
            "claim": "image abelianizations, not Hurwitz equivalence"}


def verify(data):
    try:
        return _verify(data)
    except (KeyError, IndexError, TypeError, ZeroDivisionError, StopIteration) as exc:
        raise ValueError("malformed marked-abelianization certificate") from exc


if __name__ == "__main__":
    data = json.loads((ROOT / "search/matsumoto_marked_abelianization.json").read_text())
    print("PASS independent marked abelianization:", verify(data))
    print("Scope: complete image presentations and integer witnesses; not original geometric-group or Hurwitz equivalence.")
