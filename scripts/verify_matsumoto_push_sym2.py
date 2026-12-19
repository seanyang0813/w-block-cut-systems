#!/usr/bin/env python3
"""Independent integral paired Sym^2 identification and shear cancellation.

Stdlib only; closed monomial formulas replace the producer's Lie brackets,
Kronecker products and dense groupoid composition.
"""
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_push_kernel.py"))
F, I = P["F"], P["I"]
exact, fields, matrix = F["exact"], F["fields"], F["matrix"]
mm, eye = P["mm"], P["eye"]
PAIRS = tuple((i, j) for i in range(4) for j in range(i, 4))
SIGNED = tuple(x for i in range(1, 15) for x in (i, -i))
NAMES = ("matsumoto_degree_three.json", "matsumoto_push_kernel.json")


def transpose(a):
    return [list(x) for x in zip(*a)]


def inverse_integer(a):
    n = len(a)
    rows = [[Fraction(x) for x in r]+[Fraction(i == j) for j in range(n)] for i, r in enumerate(a)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        x = rows[i][i]
        rows[i] = [z/x for z in rows[i]]
        for j in range(n):
            if j != i:
                x = rows[j][i]
                rows[j] = [a-x*b for a, b in zip(rows[j], rows[i])]
    out = [r[n:] for r in rows]
    if any(x.denominator != 1 for r in out for x in r):
        raise ValueError("source basis/form is not unimodular")
    out = [[int(x) for x in r] for r in out]
    if mm(a, out) != eye(n) or mm(out, a) != eye(n):
        raise ValueError("source inverse failed")
    return out


def tensor_apply(a, vector):
    columns = F["tensor_columns"](tuple(map(tuple, a)))
    out = [0]*125
    for x, col in zip(vector, columns):
        if x:
            for i, y in col:
                out[i] += x*y
    return out


def closed_model(omega_inverse, s, si):
    columns = []
    for i, j in PAIRS:
        m = [[int(a == i and b == j)+int(a == j and b == i) for b in range(4)] for a in range(4)]
        e = mm(m, omega_inverse)
        based = [[0]*125 for _ in range(5)]
        for h in range(4):
            for k in range(4):
                for t, c in (((4, 4, k), 1), ((4, k, 4), -2), ((k, 4, 4), 1)):
                    based[h][25*t[0]+5*t[1]+t[2]] += c*e[k][h]
        arc = [0]*125
        for x, y in ((i, j), (j, i)):
            for t, c in (((x, 4, y), 1), ((x, y, 4), -1), ((4, y, x), -1), ((y, 4, x), 1)):
                arc[25*t[0]+5*t[1]+t[2]] += c
        transformed = [tensor_apply(s, v) for v in based]
        # Domain and output both change, unlike an arc-only comparison.
        old_based = [[sum(transformed[k][t]*si[k][h] for k in range(5)) for t in range(125)] for h in range(5)]
        columns.append(tuple(x for v in old_based+[tensor_apply(s, arc)] for x in v))
    return transpose(columns)


@lru_cache(maxsize=1)
def setup():
    degree, push = [json.loads((ROOT / "search" / name).read_text()) for name in NAMES]
    P["verify"](push)
    boundary = I["K"]["B"]
    series = I["scan"](boundary)
    omega = [[series.get((i+1, j+1), 0) for j in range(4)] for i in range(4)]
    if any(omega[i][j] != -omega[j][i] for i in range(4) for j in range(4)):
        raise ValueError("source boundary tensor is not alternating")
    oi = inverse_integer(omega)
    old_images = [I["scan"](w) for w in I["K"]["OLD"]]
    s = [[p.get((i+1,), 0) for p in old_images] for i in range(5)]
    si = inverse_integer(s)
    phi = closed_model(oi, s, si)
    actual = mm(push["rounds"][-1]["basis"], [r[:10] for r in push["graded"]["output"]["completion"]])
    primitives = tuple(F["SOURCE"]["from_dict"](x["state"]) for x in degree["primitives"])
    return list(boundary), omega, oi, s, si, phi, actual, primitives


@lru_cache(maxsize=28)
def naturality(letter):
    boundary, omega, oi, s, si, phi, actual, primitives = setup()
    g = primitives[letter-1] if letter > 0 else I["inverse"](primitives[-letter-1])
    old_linear = I["lower"](g)["linear"]
    old_v = [g[2].get((i,), 0) for i in range(1, 6)]
    linear = mm(si, mm(old_linear, s))
    v = [r[0] for r in mm(si, [[x] for x in old_v])]
    if [r[4] for r in linear] != [0, 0, 0, 0, 1]:
        raise ValueError("first boundary is not fixed")
    a, r, w = [row[:4] for row in linear[:4]], [linear[4][:4]], v[:4]
    if mm(mm(a, omega), transpose(a)) != omega or [r[0] for r in mm(mm(a, omega), transpose(r))] != w:
        raise ValueError("linear/peripheral arc compatibility failed")
    action = [[a[k][i]*a[k][j] if k == l else a[k][i]*a[l][j]+a[l][i]*a[k][j] for i, j in PAIRS] for k, l in PAIRS]
    columns = F["columns"](phi)
    acted = tuple(F["top_action"](g, col) for col in columns)
    if acted != F["columns"](mm(phi, action)):
        raise ValueError("full paired symmetric-square equivariance failed")
    corrections = []
    for v0, v1 in zip(columns, acted):
        correction = [sum(v1[125*i+j]*old_v[i] for i in range(5)) for j in range(125)]
        raw_arc = tensor_apply(old_linear, v0[625:])
        if [x-y for x, y in zip(raw_arc, correction)] != list(v1[625:]):
            raise ValueError("uncancelled inverse-arc shear")
        corrections.append(correction)
    return {"linear": linear, "inverse_arc_homology": v, "capped_symplectic_action": a,
            "symmetric_square_action": action, "arc_correction": transpose(corrections), "full_equivariance": True}


def _verify(data):
    fields(data, ("schema", "relation_registry", "inputs", "steps", "module_rank", "formula_lattice_index",
                  "claim_levels", "proof_reference", "scope", "not_claimed"))
    fixed = {"schema": "huang-hurwitz/matsumoto-push-symmetric-square/v1",
        "relation_registry": "full-peripheral-symmetric-square/v1",
        "inputs": {name: sha256((ROOT / "search" / name).read_bytes()).hexdigest() for name in NAMES},
        "module_rank": 10, "formula_lattice_index": 16,
        "claim_levels": {"integral_central_symmetric_square_and_naturality": "exact_external"},
        "proof_reference": "reports/MATSUMOTO_CENTRAL_SYMMETRIC_SQUARE.md",
        "scope": "The central degree-four push image in the declared labelled boundary-pointwise two-object model; full paired naturality.",
        "not_claimed": ["A rank-ten commuting subgroup of the untruncated push group",
                        "The whole integral symplectic Lie lattice is realized by the central push image",
                        "A new H1-only obstruction", "Hurwitz or sectioned-fibration equivalence",
                        "A full Lean formalization or novelty"]}
    for k, v in fixed.items():
        exact(data[k], v, "invalid symmetric-square header or scope")
    if type(data["steps"]) is not list or len(data["steps"]) != 30:
        raise ValueError("missing paired symmetric-square replay")
    boundary, omega, oi, s, si, phi, actual, primitives = setup()
    first, second = data["steps"][:2]
    for pos, row, op in ((0, first, "peripheral-symmetric-square-formula"), (1, second, "actual-integral-central-identification")):
        fields(row, ("position", "operation", "input", "output", "checker"))
        exact([row["position"], row["operation"], row["checker"]], [pos, op, True], "unregistered model/identification step")
    exact(first["input"], {"boundary_word": boundary, "connecting_arc": "unchanged; inverse-arc convention"}, "source boundary or arc changed")
    exact(first["output"], {"omega": omega, "omega_inverse": oi, "new_to_old": s, "old_to_new": si,
                          "model_basis": phi, "diagonal_multipliers": [2 if i == j else 1 for i, j in PAIRS],
                          "larger_formula_index": 16}, "false full paired model or integral normalization")
    exact(second["input"], {"central_basis": "matsumoto_push_kernel.json:graded.completion:first ten columns"}, "wrong actual central basis")
    out = second["output"]
    fields(out, ("coordinates", "inverse", "arc_rows", "arc_minor_determinant"))
    a, ai = matrix(out["coordinates"], 10, 10), matrix(out["inverse"], 10, 10)
    if mm(a, ai) != eye(10) or mm(ai, a) != eye(10) or mm(phi, a) != actual:
        raise ValueError("full integral actual central lattice equality failed")
    rows = out["arc_rows"]
    if type(rows) is not list or len(rows) != 10 or len(set(rows)) != 10:
        raise ValueError("invalid arc injectivity minor")
    for i in rows:
        F["integer"](i, 625, 749)
    det = P["determinant"]([phi[i] for i in rows])
    if not det:
        raise ValueError("arc projection is not injective")
    exact(out["arc_minor_determinant"], det, "false arc minor determinant")
    for pos, (row, letter) in enumerate(zip(data["steps"][2:], SIGNED), 2):
        fields(row, ("position", "operation", "input", "output", "checker"))
        exact([row["position"], row["operation"], row["input"], row["checker"]],
              [pos, "full-based-and-arc-naturality", {"primitive_letter": letter}, True], "invalid naturality operation or primitive")
        exact(row["output"], naturality(letter), "false full naturality or arc correction")
    return {"integral_module": "Sym^2(Z4)", "rank": 10, "larger_formula_index": 16,
            "paired_coordinates": 750, "signed_primitive_checks": 28,
            "scope": "central push image and labelled boundary-pointwise naturality"}


def verify(data):
    try:
        return _verify(data)
    except (KeyError, IndexError, TypeError, ZeroDivisionError, StopIteration) as exc:
        raise ValueError("malformed paired symmetric-square certificate") from exc


if __name__ == "__main__":
    data = json.loads((ROOT / "search/matsumoto_push_sym2.json").read_text())
    print("PASS independent full central symmetric square:", verify(data))
    print("Scope: exact integral model/action checks; universal naturality is the separate ordinary proof.")
