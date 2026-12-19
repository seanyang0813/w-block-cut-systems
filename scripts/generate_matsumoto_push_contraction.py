#!/usr/bin/env python3
"""Identify the full degree-four source map by integral endpoint contraction.

The producer uses the certified actual-origin lattice and signed push
actions. The independent checker instead evaluates groupoid commutators.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sympy as sp

from huang_hurwitz.certificate import certificate_json

ROOT = Path(__file__).resolve().parents[1]
PAIRS = tuple((i, j) for i in range(4) for j in range(i, 4))
QUADS = tuple(product(range(4), repeat=4))
NAMES = ("matsumoto_push_kernel.json", "matsumoto_push_sym2.json")


def bracket(a, b):
    out = {}
    for u, x in a.items():
        for v, y in b.items():
            out[u+v] = out.get(u+v, 0)+x*y
            out[v+u] = out.get(v+u, 0)-x*y
    return {w: n for w, n in out.items() if n}


def endpoint_tensor(q, pairing):
    a, b, c, d = ({(i,): 1} for i in q)
    tensor = bracket(a, bracket(b, bracket(c, d)))
    out = sp.zeros(4)
    for (a, b, c, d), n in tensor.items():
        out[b, c] += n*pairing[a, d]
    return out


def integers(a):
    return [[int(x) for x in row] for row in a.tolist()]


@lru_cache(maxsize=1)
def build():
    push, sym = [json.loads((ROOT / "search" / n).read_text()) for n in NAMES]
    pairing = sp.Matrix(sym["steps"][0]["output"]["omega_inverse"])
    phi = sp.Matrix(sym["steps"][0]["output"]["model_basis"])
    basis = sp.Matrix(push["rounds"][-1]["basis"])
    origins = sp.Matrix(push["rounds"][0]["inputs_from_basis"])
    for i in range(1, len(push["rounds"])):
        rank = len(push["rounds"][i-1]["basis"][0])
        origins = sp.Matrix(push["rounds"][i]["inputs_from_basis"])[:, :rank]*origins
    lookup = {(o["left"], *o["right_pair"]): j for j, o in enumerate(push["origins"])}
    differences = {r["generator"]-1: sp.Matrix(r["matrix"])-sp.eye(30)
                   for r in push["rounds"][-1]["signed_actions"] if r["generator"] > 0}
    steps = []
    for q in QUADS:
        a, b, c, d = q
        endpoint = endpoint_tensor(q, pairing)
        if endpoint != endpoint.T or any(endpoint[i, i] % 2 for i in range(4)):
            raise ValueError("endpoint contraction escaped the integral symmetric norm")
        n = sp.Matrix([endpoint[i, j]//2 if i == j else endpoint[i, j] for i, j in PAIRS])
        actual = sp.zeros(750, 1) if c == d else basis*differences[a]*origins[:, lookup[b, min(c, d), max(c, d)]]*(1 if c < d else -1)
        if actual != phi*n:
            raise ValueError("actual full source image is not endpoint contraction")
        steps.append({"position": len(steps), "operation": "full-source-fourfold-contraction",
                      "input": {"push_indices": list(q), "bracketing": "[a,[b,[c,d]]]"},
                      "output": {"endpoint_tensor": integers(endpoint), "sym2_coordinates": [int(x) for x in n],
                                 "actual_top": [int(x) for x in actual]}, "checker": True})
    for i, j in PAIRS:
        d = next(k for k in range(4) if abs(pairing[j, k]) == 1)
        q, sign = (j, i, j, d), int(pairing[j, d])
        n = [int(pair == (i, j)) for pair in PAIRS]
        actual = sign*sp.Matrix(steps[QUADS.index(q)]["output"]["actual_top"])
        if actual != phi*sp.Matrix(n):
            raise ValueError("source preimages do not split the integral surjection")
        steps.append({"position": len(steps), "operation": "primitive-symmetric-square-preimage",
                      "input": {"monomial": [i, j]},
                      "output": {"push_indices": list(q), "exponent": sign, "sym2_coordinates": n,
                                 "actual_top": [int(x) for x in actual]}, "checker": True})
    return {"schema": "huang-hurwitz/matsumoto-push-contraction/v1",
            "relation_registry": "integral-source-endpoint-contraction/v1",
            "inputs": {n: sha256((ROOT / "search" / n).read_bytes()).hexdigest() for n in NAMES},
            "pairing": integers(pairing), "source_degree": 4, "source_degree_rank": 60,
            "image_rank": 10, "kernel_rank": 50, "steps": steps,
            "claim_levels": {"full_source_degree_four_contraction": "exact_external"},
            "proof_reference": "reports/MATSUMOTO_SOURCE_CONTRACTION.md",
            "scope": "The full degree-four source map for the specified four-push cubic groupoid image.",
            "not_claimed": ["An untruncated mapping-class relation or Hurwitz equivalence",
                            "Geometric realization of the larger divided-square lattice",
                            "A geometric realization theorem in other genera", "A full Lean formalization or novelty"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / "search/matsumoto_push_contraction.json"
    text = certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale integral source-contraction artifact")
    else:
        path.write_text(text)
    print("checked integral source contraction" if args.check else "generated integral source contraction")
