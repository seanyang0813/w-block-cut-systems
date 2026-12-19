#!/usr/bin/env python3
"""Stdlib-only replay of the complete actual four-push image certificates."""
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json
from math import prod
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
F = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_integral_three.py"))
I = F["I"]
exact, fields, matrix = F["exact"], F["fields"], F["matrix"]
SIGNED = tuple(x for i in range(1, 5) for x in (i, -i))


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mm(a, b):
    out = [[0]*len(b[0]) for _ in a]
    for row, result in zip(a, out):
        for x, other in zip(row, b):
            if x:
                for j, y in enumerate(other):
                    if y:
                        result[j] += x*y
    return out


def determinant(a):
    a = [r[:] for r in a]
    sign, previous = 1, 1
    for i in range(len(a)-1):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return 0
        if j != i:
            a[i], a[j] = a[j], a[i]
            sign *= -1
        pivot = a[i][i]
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                value = a[j][k]*pivot-a[j][i]*a[i][k]
                if value % previous:
                    raise ValueError("nonexact determinant division")
                a[j][k] = value//previous
            a[j][i] = 0
        previous = pivot
    return sign*a[-1][-1]


@lru_cache(maxsize=1)
def setup():
    data = json.loads((ROOT / "search/matsumoto_degree_three.json").read_text())
    I["verify"](data)
    pushes = tuple(F["SOURCE"]["from_dict"](x["state"]) for x in data["primitives"][5:9])
    pairs = tuple(combinations(range(4), 2))
    comms = tuple(F["comm"](pushes[i], pushes[j]) for i, j in pairs)
    return pushes, pairs, comms


def ia(state):
    low = I["lower"](state)
    t = [[Fraction(*x) for x in row] for row in low["based_IA"]]
    arc = low["inverse_arc"]
    return F["FRAMED"]["ia"]((low["linear"], t, (arc["homology"], [Fraction(*x) for x in arc["central"]])))


def minor_check(data, key, a, rank):
    rows = data[key+"_rows"]
    if type(rows) is not list or len(rows) != rank or len(set(rows)) != rank:
        raise ValueError("bad independence rows")
    for i in rows:
        F["integer"](i, 0, len(a)-1)
    det = determinant([a[i] for i in rows])
    if not det:
        raise ValueError("dependent source normal-form coordinates")
    exact(data[key+"_minor_determinant"], det, "false independence determinant")


def closure(rounds, origins, pushes):
    if type(rounds) is not list or not 1 <= len(rounds) <= 8:
        raise ValueError("unfinished push closure")
    inputs = tuple(origins)
    for depth, row in enumerate(rounds):
        fields(row, ("position", "operation", "basis", "basis_from_inputs", "inputs_from_basis", "pivot_rows",
                     "minor_determinant", "stable", "signed_actions", "next_inputs"))
        exact([row["position"], row["operation"]], [depth, "actual-push-integral-orbit-closure"], "unknown push closure operation")
        rank = len(row["basis"][0])
        F["integer"](rank, 1, 750)
        b = matrix(row["basis"], 750, rank)
        pre = matrix(row["basis_from_inputs"], len(inputs), rank)
        inside = matrix(row["inputs_from_basis"], rank, len(inputs))
        basis = F["columns"](b)
        for j, v in enumerate(basis):
            if F["combination"](inputs, [r[j] for r in pre]) != v:
                raise ValueError("push basis has no actual integer word origin")
        for j, v in enumerate(inputs):
            if F["combination"](basis, [r[j] for r in inside]) != v:
                raise ValueError("push basis misses an integer input")
        rows = row["pivot_rows"]
        if type(rows) is not list or len(rows) != rank or len(set(rows)) != rank:
            raise ValueError("invalid push independence minor")
        for i in rows:
            F["integer"](i, 0, 749)
        minor = [b[i] for i in rows]
        if any(minor[i][j] for i in range(rank) for j in range(i)) or any(minor[i][i] <= 0 for i in range(rank)):
            raise ValueError("nonpositive or nontriangular push minor")
        exact(row["minor_determinant"], prod(minor[i][i] for i in range(rank)), "false push minor")
        actions = row["signed_actions"]
        if type(actions) is not list:
            raise ValueError("missing signed push actions")
        amap = {}
        for action in actions:
            fields(action, ("generator", "matrix"))
            x = F["integer"](action["generator"])
            if x not in SIGNED or x in amap:
                raise ValueError("invalid repeated push action")
            amap[x] = matrix(action["matrix"], rank, rank)
        exact([x["generator"] for x in actions], [x for x in SIGNED if x in amap], "out-of-order signed push actions")
        targets = {}
        for x in SIGNED:
            g = pushes[x-1] if x > 0 else I["inverse"](pushes[-x-1])
            targets[x] = tuple(F["top_action"](g, v) for v in basis)
        for x, a in amap.items():
            if F["columns"](mm(b, a)) != targets[x]:
                raise ValueError("push action fails full based-and-arc replay")
        if type(row["stable"]) is not bool or type(row["next_inputs"]) is not list:
            raise ValueError("bad push closure termination data")
        next_inputs, seen = [], set()
        for item in row["next_inputs"]:
            fields(item, ("generator", "basis_index"))
            x, j = F["integer"](item["generator"]), F["integer"](item["basis_index"], 0, rank-1)
            if x not in SIGNED or x in amap:
                raise ValueError("invalid actual push expansion")
            v = targets[x][j]
            if v in seen:
                raise ValueError("duplicate actual push expansion")
            seen.add(v)
            next_inputs.append(v)
        if row["stable"]:
            if set(amap) != set(SIGNED) or next_inputs or depth != len(rounds)-1:
                raise ValueError("false terminal integral push stability")
            return b, amap
        if depth == len(rounds)-1 or not next_inputs:
            raise ValueError("unterminated actual push closure")
        inputs = basis+tuple(next_inputs)
    raise ValueError("missing terminal push closure")


def _verify(data):
    fields(data, ("schema", "relation_registry", "input_sha256", "lower", "origins", "rounds", "graded", "lower_central_ranks",
                  "nilpotency_class", "claim_levels", "proof_reference", "scope", "not_claimed"))
    fixed = {"schema": "huang-hurwitz/matsumoto-push-kernel/v1", "relation_registry": "actual-push-nilpotent-images/v1",
        "input_sha256": sha256((ROOT / "search/matsumoto_degree_three.json").read_bytes()).hexdigest(),
        "lower_central_ranks": [4, 6, 20, 10], "nilpotency_class": 4,
        "claim_levels": {"complete_actual_push_images": "exact_external"},
        "proof_reference": "reports/MATSUMOTO_COMPLETE_PUSH_IMAGE.md",
        "scope": "The images of the four specified actual pushes at framed classes two and three, not the full geometric push group.",
        "not_claimed": ["This presentation for the untruncated push group", "A full ambient normalizer classification",
                        "Hurwitz or sectioned-fibration equivalence", "A full Lean formalization or novelty"]}
    for k, v in fixed.items():
        exact(data[k], v, "invalid complete-push header or scope")
    pushes, pairs, comms = setup()
    lower = data["lower"]
    fields(lower, ("position", "operation", "input", "output", "checker"))
    exact([lower["position"], lower["operation"], lower["input"], lower["checker"]],
          [0, "free-class-two-push-presentation", {"primitive_letters": [6, 7, 8, 9]}, True], "bad lower presentation step")
    out = lower["output"]
    fields(out, ("linear_columns", "linear_rows", "linear_minor_determinant", "commutator_columns", "commutator_rows", "commutator_minor_determinant"))
    linear = [I["lower"](s)["linear"] for s in pushes]
    n = [[[a-int(i == j) for j, a in enumerate(row)] for i, row in enumerate(m)] for m in linear]
    if any(any(x for row in mm(a, b) for x in row) for a in n for b in n):
        raise ValueError("push linear image is not additive")
    columns = [[m[i][j] for m in n] for i in range(5) for j in range(5)]
    exact(out["linear_columns"], columns, "false actual linear action")
    minor_check(out, "linear", columns, 4)
    central = [list(row) for row in zip(*(ia(s) for s in comms))]
    exact(out["commutator_columns"], central, "false based/peripheral commutator columns")
    minor_check(out, "commutator", central, 6)
    recipes = [(i, j, k) for i in range(4) for j, k in pairs]
    if type(data["origins"]) is not list or len(data["origins"]) != 24:
        raise ValueError("missing complete centrality relators")
    origins = []
    for row, (i, j, k) in zip(data["origins"], recipes):
        fields(row, ("left", "right_pair", "vector"))
        exact([row["left"], row["right_pair"]], [i, [j, k]], "wrong actual push relator")
        v = F["top"](F["comm"](pushes[i], comms[pairs.index((j, k))]))
        exact(row["vector"], list(v), "false cubic relator or lower centrality")
        origins.append(v)
    basis, actions = closure(data["rounds"], origins, pushes)
    if len(basis[0]) != 30:
        raise ValueError("unexpected actual top kernel rank")
    differences = [[[x-int(i == j) for j, x in enumerate(row)] for i, row in enumerate(actions[k])] for k in (1, 2, 3, 4)]
    if any(any(x for row in mm(a, b) for x in row) for a in differences for b in differences):
        raise ValueError("fifth lower-central subgroup is not trivial")
    brackets = [sum((a[i] for a in differences), []) for i in range(30)]
    graded = data["graded"]
    fields(graded, ("position", "operation", "input", "output", "checker"))
    exact([graded["position"], graded["operation"], graded["input"], graded["checker"]],
          [0, "primitive-fourth-lower-central-lattice", {"positive_generators": [1, 2, 3, 4]}, True], "bad graded step")
    fields(graded["output"], ("completion", "inverse", "basis_from_brackets", "brackets_from_basis"))
    comp, inv = (matrix(graded["output"][k], 30, 30) for k in ("completion", "inverse"))
    if mm(comp, inv) != eye(30) or mm(inv, comp) != eye(30):
        raise ValueError("fourth lower-central primitive completion is not unimodular")
    c = [row[:10] for row in comp]
    pre = matrix(graded["output"]["basis_from_brackets"], 120, 10)
    inside = matrix(graded["output"]["brackets_from_basis"], 10, 120)
    if mm(brackets, pre) != c or mm(c, inside) != brackets:
        raise ValueError("fourth lower-central integral containments fail")
    return {"lower_free_rank": 4, "lower_central_commutator_rank": 6, "top_kernel_rank": 30,
            "closure_rounds": len(data["rounds"]), "nilpotency_class": 4, "lower_central_ranks": [4, 6, 20, 10]}


def verify(data):
    try:
        return _verify(data)
    except (KeyError, IndexError, TypeError, ZeroDivisionError, StopIteration) as exc:
        raise ValueError("malformed actual push certificate") from exc


if __name__ == "__main__":
    data = json.loads((ROOT / "search/matsumoto_push_kernel.json").read_text())
    print("PASS independent complete actual push image:", verify(data))
    print("Scope: these nilpotent images only, not the untruncated geometric push group or a Hurwitz theorem.")
