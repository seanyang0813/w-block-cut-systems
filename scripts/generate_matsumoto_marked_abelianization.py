#!/usr/bin/env python3
"""Discover marked relation lattices and exact integer replay witnesses."""
import argparse
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.integral_lattice_witness import integer_preimages
from huang_hurwitz.matsumoto_framed_collision import NORMAL_WORDS
from huang_hurwitz.matsumoto_source_presentation import generator_words, relation_specs

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("matsumoto_framed_collision.json", "matsumoto_integral_three.json")


def exponent(word, rank):
    v = sp.zeros(rank, 1)
    for x in word:
        v[abs(x)-1] += 1 if x > 0 else -1
    return v


def ints(a):
    if any(x.is_Integer is not True for x in a):
        raise ValueError("nonintegral marked witness")
    return [[int(x) for x in row] for row in a.tolist()]


def key(recipe):
    return tuple(sorted((k, v) for k, v in recipe.items() if k != "vector"))


def relators(old, cubic):
    units = sp.eye(8)
    diagonal = sp.Matrix([2, 2, 2, 2, 0, 0, 0, 0])
    seeds = [units[:, 4+i]-sp.Matrix.vstack(exponent(w, 4), sp.zeros(4, 1)) for i, w in enumerate(NORMAL_WORDS)]
    origins = sp.Matrix.hstack(diagonal, *seeds, *(seeds*6))
    basis = origins*sp.Matrix(old["basis_from_origins"])
    recipes, values = [], []
    def add(recipe, value):
        recipes.append(recipe)
        values.append(value)
    add({"kind": "source-c"}, units[:, 3])
    add({"kind": "second-c"}, units[:, 7])
    for i, co in enumerate(old["origin_coordinates"]):
        add({"kind": "origin-reconstruction", "index": i}, origins[:, i]-basis*sp.Matrix(co))
    for i, j in combinations(range(4), 2):
        add({"kind": "module-commutator", "left": i, "right": j}, sp.zeros(8, 1))
    for a in old["generator_actions"]:
        r = basis*(sp.eye(4)-sp.Matrix(a["matrix"]))
        for j in range(4):
            add({"kind": "module-action", "source_letter": a["source_letter"], "basis_index": j}, r[:, j])
    abstract = sp.Matrix.hstack(*(sp.Matrix.vstack(exponent(w, 4), sp.zeros(4, 1)) for w in generator_words()))
    for name, raw, q in relation_specs():
        add({"kind": "complete-source-relator", "name": name}, abstract*(exponent(raw, 6)-q*sp.eye(6)[:, 5]))
    for record in cubic["origins"]:
        if record["kind"] == "translation-commutator":
            recipe = {k: v for k, v in record.items() if k != "vector"}
            add(recipe, -recipe["charge"]*diagonal)
    lookup = {key(p): v for p, v in zip(recipes, values)}
    log = [{"position": i, "operation": "abelianize-complete-class-two-relator",
            "input": recipe, "output": ints(v.T)[0], "checker": True}
           for i, (recipe, v) in enumerate(zip(recipes, values))]
    return log, lookup


def split(level):
    e = sp.eye(8)
    p, u, v = e[:, 4]-e[:, 0], e[:, 5]-e[:, 1], e[:, 6]-e[:, 2]
    if level == 2:
        return sp.Matrix.hstack(e[:, 0], e[:, 1], e[:, 3], p, e[:, 7], u, v, e[:, 0]+e[:, 1]+e[:, 2]), 2, [1, 1, 1, 2, 2, 8]
    w = e[:, 7]-e[:, 3]+u+v
    return sp.Matrix.hstack(e[:, 0], e[:, 1], e[:, 2], e[:, 3], p, w, u, v), 4, [1, 2, 4, 4]


def lattice(a, level):
    b = hermite_normal_form(a)
    # Duplicate and zero columns are only a discovery optimization. The
    # emitted witnesses are checked against EVERY original relation.
    chosen, seen = [], set()
    for j in range(a.cols):
        v = tuple(a[:, j])
        if any(v) and v not in seen:
            chosen.append(j)
            seen.add(v)
    small = integer_preimages(a[:, chosen], b)
    pre = sp.zeros(a.cols, b.cols)
    for i, j in enumerate(chosen):
        pre[j, :] = small[i, :]
    rows = list(b.T.rref()[1])
    co = b[rows, :].inv()*a[rows, :]
    if b*co != a:
        raise AssertionError("incomplete marked relation span")
    t, free, orders = split(level)
    d = t[:, free:]*sp.diag(*orders)
    return {"basis": ints(b), "basis_from_relators": ints(pre), "relators_from_basis": ints(co),
            "splitting_basis": ints(t), "splitting_inverse": ints(t.inv()),
            "split_relations": ints(d), "split_from_basis": ints(integer_preimages(b, d)),
            "basis_from_split": ints(integer_preimages(d, b)),
            "free_rank": free, "torsion_orders": [x for x in orders if x > 1]}


@lru_cache(maxsize=1)
def build():
    old = json.loads((ROOT / "search" / NAMES[0]).read_text())
    cubic = json.loads((ROOT / "search" / NAMES[1]).read_text())
    families = []
    for family in range(2):
        cert = cubic["kernel_certificates"][family]
        log, lookup = relators(old["modules"][family], cert)
        a2 = sp.Matrix.hstack(*(sp.Matrix(row["output"]) for row in log))
        current = sp.Matrix.hstack(*(lookup[key(row)] for row in cert["origins"]))
        coords, weight_log = None, []
        for i, step in enumerate(cert["rounds"]):
            out = current*sp.Matrix(step["basis_from_inputs"])
            weight_log.append({"position": i, "operation": "transport-actual-word-exponents",
                               "input": ints(current), "output": ints(out), "checker": True})
            inside = sp.Matrix(step["inputs_from_basis"])
            coords = inside if coords is None else inside[:, :previous_rank]*coords
            previous_rank = out.cols
            if not step["stable"]:
                current = sp.Matrix.hstack(out, *(out[:, x["basis_index"]] for x in step["next_inputs"]))
        positions = {key(p): i for i, p in enumerate(cert["origins"])}
        log3 = []
        for i, row in enumerate(log):
            recipe = row["input"]
            c = coords[:, positions[key(recipe)]] if key(recipe) in positions else sp.zeros(out.cols, 1)
            v = sp.Matrix(row["output"])-out*c
            log3.append({"position": len(log3), "operation": "abelianize-lifted-relator",
                         "input": {"source_relator": i, "top_coordinates": ints(c.T)[0]},
                         "output": ints(v.T)[0], "checker": True})
        for action in cert["rounds"][-1]["signed_actions"]:
            values = out*(sp.eye(out.cols)-sp.Matrix(action["matrix"]))
            for j in range(out.cols):
                log3.append({"position": len(log3), "operation": "abelianize-top-conjugation",
                             "input": {"generator": action["generator"], "basis_index": j},
                             "output": ints(values[:, j].T)[0], "checker": True})
        a3 = sp.Matrix.hstack(*(sp.Matrix(row["output"]) for row in log3))
        families.append({"family": family, "class_two_relators": log, "word_exponent_replay": weight_log,
                         "origin_coordinates": ints(coords), "class_three_relators": log3,
                         "lattices": {"2": lattice(a2, 2), "3": lattice(a3, 3)}})
    for level in ("2", "3"):
        if families[0]["lattices"][level]["basis"] != families[1]["lattices"][level]["basis"]:
            raise AssertionError("marked relation lattices differ")
    permutation = [0, 6, 5, 7, 4, 2, 1, 3]
    transports = []
    for pos, (start, end) in enumerate(((0, 1), (1, 0))):
        target = families[end]
        top = sp.Matrix(target["word_exponent_replay"][-1]["output"])
        seeds = [sp.eye(8)[:, 4+i]-sp.Matrix.vstack(exponent(w, 4), sp.zeros(4, 1)) for i, w in enumerate(NORMAL_WORDS)]
        origins = sp.Matrix.hstack(sp.Matrix([2, 2, 2, 2, 0, 0, 0, 0]), *seeds, *(seeds*6))
        module = origins*sp.Matrix(old["modules"][end]["basis_from_origins"])
        images = []
        for item in cubic["generator_inclusions"][pos]["memberships"]:
            images.append(top*sp.Matrix(item["top_coordinates"])+module*sp.Matrix(item["module_coordinates"])
                          +sp.Matrix.vstack(exponent(item["target_source_word"], 4), sp.zeros(4, 1)))
        images = sp.Matrix.hstack(*images)
        p = sp.Matrix.hstack(*(sp.eye(8)[:, j] for j in permutation))
        co = integer_preimages(sp.Matrix(target["lattices"]["3"]["basis"]), images-p)
        transports.append({"position": pos, "operation": "transport-marked-factor-classes",
                           "input": {"source_group": start, "target_group": end},
                           "output": {"generator_class_map": ints(images), "permutation": permutation,
                                      "difference_coordinates": ints(co)}, "checker": True})
    return {"schema": "huang-hurwitz/matsumoto-marked-abelianization/v1",
            "relation_registry": "marked-image-abelianization-from-actual-origins/v1",
            "inputs": {name: sha256((ROOT / "search" / name).read_bytes()).hexdigest() for name in NAMES},
            "families": families, "actual_transport": transports,
            "factor_type_pattern": [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6, 7, 4, 5, 6, 7],
            "claim_levels": {"marked_image_abelianization": "exact_external"},
            "proof_reference": "reports/MATSUMOTO_MARKED_ABELIANIZATION.md",
            "scope": "Identical marked abelianizations of the integral class-two and class-three generated images, not original Hurwitz equivalence.",
            "not_claimed": ["Abelianizations of the full geometric generated subgroups", "Internal nonabelian factor-conjugacy classes",
                            "Hurwitz equivalence or sectioned-fibration isomorphism", "A full Lean formalization or novelty"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / "search/matsumoto_marked_abelianization.json"
    text = certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale marked abelianization witnesses")
    else:
        path.write_text(text)
    print("checked marked abelianization" if args.check else "generated marked abelianization")
