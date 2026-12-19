#!/usr/bin/env python3
"""Full paired symmetric-square model, integral central equality and naturality."""
import argparse
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sympy as sp

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.class_three_groupoid import magnus, P_SERIES
from huang_hurwitz.two_boundary_groupoid import B
from huang_hurwitz.matsumoto_integral_three import decode, conj, top, top_state, ints

ROOT = Path(__file__).resolve().parents[1]
TRIPLES = tuple(product(range(5), repeat=3))
PAIRS = tuple((i, j) for i in range(4) for j in range(i, 4))
NAMES = ("matsumoto_degree_three.json", "matsumoto_push_kernel.json")


def bracket(a, b):
    result = {}
    for m, x in a.items():
        for n, y in b.items():
            result[m+n] = result.get(m+n, 0)+x*y
            result[n+m] = result.get(n+m, 0)-x*y
    return {m: x for m, x in result.items() if x}


def symmetric_action(a):
    return sp.Matrix([[a[k, i]*a[k, j] if k == l else a[k, i]*a[l, j]+a[l, i]*a[k, j]
                       for i, j in PAIRS] for k, l in PAIRS])


def model():
    omega = sp.Matrix(4, 4, lambda i, j: magnus(B)[5+5*i+j])
    if omega != -omega.T or abs(omega.det()) != 1:
        raise ValueError("boundary tensor is not unimodular alternating")
    s = sp.eye(5)
    s[:, 4] = sp.Matrix(P_SERIES[:5])
    tensor = sp.kronecker_product(s, s, s)
    h = [{(i,): 1} for i in range(5)]
    adpp = sp.Matrix.hstack(*(sp.Matrix([bracket(h[4], bracket(h[4], h[i])).get(m, 0) for m in TRIPLES]) for i in range(4)))
    columns = []
    for i, j in PAIRS:
        m = sp.zeros(4)
        m[i, j] += 1
        m[j, i] += 1
        based = tensor*sp.Matrix.hstack(adpp*m*omega.inv(), sp.zeros(125, 1))*s.inv()
        a, b = bracket(h[i], bracket(h[4], h[j])), bracket(h[j], bracket(h[4], h[i]))
        arc = tensor*sp.Matrix([a.get(t, 0)+b.get(t, 0) for t in TRIPLES])
        columns.append(sp.Matrix.vstack(*(based[:, k] for k in range(5)), arc))
    return omega, s, sp.Matrix.hstack(*columns)


@lru_cache(maxsize=1)
def build():
    degree, push = [json.loads((ROOT / "search" / name).read_text()) for name in NAMES]
    omega, s, phi = model()
    diagonal = [2 if i == j else 1 for i, j in PAIRS]
    first = {"position": 0, "operation": "peripheral-symmetric-square-formula",
             "input": {"boundary_word": list(B.letters), "connecting_arc": "unchanged; inverse-arc convention"},
             "output": {"omega": ints(omega), "omega_inverse": ints(omega.inv()), "new_to_old": ints(s), "old_to_new": ints(s.inv()),
                        "model_basis": ints(phi), "diagonal_multipliers": diagonal, "larger_formula_index": 16}, "checker": True}
    actual = sp.Matrix(push["rounds"][-1]["basis"])*sp.Matrix(push["graded"]["output"]["completion"])[:, :10]
    arc_rows = [625+i for i in phi[625:, :].T.rref()[1]]
    minor = phi[arc_rows, :]
    coordinates = minor.inv()*actual[arc_rows, :]
    if phi*coordinates != actual or abs(coordinates.det()) != 1:
        raise ValueError("full actual central model is not integrally equal")
    second = {"position": 1, "operation": "actual-integral-central-identification",
              "input": {"central_basis": "matsumoto_push_kernel.json:graded.completion:first ten columns"},
              "output": {"coordinates": ints(coordinates), "inverse": ints(coordinates.inv()),
                         "arc_rows": arc_rows, "arc_minor_determinant": int(minor.det())}, "checker": True}
    steps = [first, second]
    for idx, record in enumerate(degree["primitives"]):
        state = decode(record["state"])
        for sign in (1, -1):
            g = state if sign > 0 else state.inverse()
            lower = g.project_two()
            linear = s.inv()*sp.Matrix(lower.linear)*s
            v = s.inv()*sp.Matrix(lower.inverse_arc[0])
            a, r, w = linear[:4, :4], linear[4:5, :4], v[:4, :]
            if a*omega*a.T != omega or w != a*omega*r.T:
                raise ValueError("linear-arc boundary compatibility failed")
            action = symmetric_action(a)
            acted = sp.Matrix.hstack(*(sp.Matrix(top(conj(g, top_state(tuple(int(z) for z in phi[:, j]))))) for j in range(10)))
            if acted != phi*action:
                raise ValueError("full symmetric-square equivariance failed")
            old_v = sp.Matrix(lower.inverse_arc[0])
            correction = sp.Matrix.hstack(*(sp.Matrix.hstack(*(acted[125*k:125*(k+1), j] for k in range(5)))*old_v for j in range(10)))
            old_l = sp.Matrix(lower.linear)
            raw_arc = sp.kronecker_product(old_l, old_l, old_l)*phi[625:, :]
            if raw_arc-correction != acted[625:, :]:
                raise ValueError("inverse-arc shear cancellation failed")
            steps.append({"position": len(steps), "operation": "full-based-and-arc-naturality",
                          "input": {"primitive_letter": sign*(idx+1)},
                          "output": {"linear": ints(linear), "inverse_arc_homology": [int(z) for z in v],
                                     "capped_symplectic_action": ints(a), "symmetric_square_action": ints(action),
                                     "arc_correction": ints(correction), "full_equivariance": True}, "checker": True})
    return {"schema": "huang-hurwitz/matsumoto-push-symmetric-square/v1",
            "relation_registry": "full-peripheral-symmetric-square/v1",
            "inputs": {name: sha256((ROOT / "search" / name).read_bytes()).hexdigest() for name in NAMES},
            "steps": steps, "module_rank": 10, "formula_lattice_index": 16,
            "claim_levels": {"integral_central_symmetric_square_and_naturality": "exact_external"},
            "proof_reference": "reports/MATSUMOTO_CENTRAL_SYMMETRIC_SQUARE.md",
            "scope": "The central degree-four push image in the declared labelled boundary-pointwise two-object model; full paired naturality.",
            "not_claimed": ["A rank-ten commuting subgroup of the untruncated push group",
                            "The whole integral symplectic Lie lattice is realized by the central push image",
                            "A new H1-only obstruction", "Hurwitz or sectioned-fibration equivalence",
                            "A full Lean formalization or novelty"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / "search/matsumoto_push_sym2.json"
    text = certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale central symmetric-square artifact")
    else:
        path.write_text(text)
    print("checked central symmetric-square model" if args.check else "generated central symmetric-square model")
