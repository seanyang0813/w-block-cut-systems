#!/usr/bin/env python3
"""Stdlib independent replay: actual fourfold groupoid words and eight terms."""
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
S = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_push_sym2.py"))
P, F, I = S["P"], S["F"], S["I"]
exact, fields = F["exact"], F["fields"]
PAIRS = tuple((i, j) for i in range(4) for j in range(i, 4))
QUADS = tuple(product(range(4), repeat=4))
NAMES = ("matsumoto_push_kernel.json", "matsumoto_push_sym2.json")


@lru_cache(maxsize=1)
def setup():
    data = json.loads((ROOT / "search/matsumoto_push_sym2.json").read_text())
    S["verify"](data)
    boundary, omega, pairing, change, inverse, phi, actual, primitives = S["setup"]()
    return pairing, F["columns"](phi), primitives[5:9]


def theta(q, pairing):
    a, b, c, d = q
    n = [0]*10
    n[PAIRS.index(tuple(sorted((b, c))))] += pairing[a][d]
    n[PAIRS.index(tuple(sorted((b, d))))] -= pairing[a][c]
    return n


def eight_term_endpoint(q, pairing):
    a, b, c, d = q
    terms = ((1, a, b, c, d), (-1, a, b, d, c), (-1, a, c, d, b), (1, a, d, c, b),
             (-1, b, c, d, a), (1, b, d, c, a), (1, c, d, b, a), (-1, d, c, b, a))
    out = [[0]*4 for _ in range(4)]
    for sign, a, b, c, d in terms:
        out[b][c] += sign*pairing[a][d]
    return out


@lru_cache(maxsize=64)
def triple(b, c, d):
    pushes = setup()[2]
    return F["comm"](pushes[b], F["comm"](pushes[c], pushes[d]))


@lru_cache(maxsize=256)
def replay(q):
    pairing, phi, pushes = setup()
    a, b, c, d = q
    n = theta(q, pairing)
    endpoint = eight_term_endpoint(q, pairing)
    norm = [[0]*4 for _ in range(4)]
    for x, (i, j) in zip(n, PAIRS):
        norm[i][j] += x
        norm[j][i] += x
    if endpoint != norm:
        raise ValueError("eight-term Lie contraction does not equal the integral norm")
    actual = F["top"](F["comm"](pushes[a], triple(b, c, d)))
    if actual != F["combination"](phi, n):
        raise ValueError("full actual fourfold source action disagrees with contraction")
    return {"endpoint_tensor": endpoint, "sym2_coordinates": n, "actual_top": list(actual)}


def _verify(data):
    header = {"schema": "huang-hurwitz/matsumoto-push-contraction/v1",
              "relation_registry": "integral-source-endpoint-contraction/v1",
              "inputs": {n: sha256((ROOT / "search" / n).read_bytes()).hexdigest() for n in NAMES},
              "pairing": setup()[0], "source_degree": 4, "source_degree_rank": 60,
              "image_rank": 10, "kernel_rank": 50,
              "claim_levels": {"full_source_degree_four_contraction": "exact_external"},
              "proof_reference": "reports/MATSUMOTO_SOURCE_CONTRACTION.md",
              "scope": "The full degree-four source map for the specified four-push cubic groupoid image.",
              "not_claimed": ["An untruncated mapping-class relation or Hurwitz equivalence",
                              "Geometric realization of the larger divided-square lattice",
                              "A geometric realization theorem in other genera", "A full Lean formalization or novelty"]}
    fields(data, (*header, "steps"))
    for k, value in header.items():
        exact(data[k], value, "invalid source-contraction header or scope")
    if type(data["steps"]) is not list or len(data["steps"]) != 266:
        raise ValueError("incomplete source-contraction replay")
    for pos, q in enumerate(QUADS):
        row = data["steps"][pos]
        fields(row, ("position", "operation", "input", "output", "checker"))
        exact([row["position"], row["operation"], row["input"], row["checker"]],
              [pos, "full-source-fourfold-contraction", {"push_indices": list(q), "bracketing": "[a,[b,[c,d]]]"}, True],
              "unknown or reordered source-bracket replay")
        exact(row["output"], replay(q), "false full source image or integral endpoint formula")
    pairing, phi, pushes = setup()
    for pos, (i, j) in enumerate(PAIRS, 256):
        row = data["steps"][pos]
        fields(row, ("position", "operation", "input", "output", "checker"))
        exact([row["position"], row["operation"], row["input"], row["checker"]],
              [pos, "primitive-symmetric-square-preimage", {"monomial": [i, j]}, True], "invalid primitive-preimage replay")
        d = next(k for k in range(4) if abs(pairing[j][k]) == 1)
        q, sign = (j, i, j, d), pairing[j][d]
        n = [int(pair == (i, j)) for pair in PAIRS]
        actual = [sign*x for x in replay(q)["actual_top"]]
        if tuple(actual) != F["combination"](phi, n) or [sign*x for x in theta(q, pairing)] != n:
            raise ValueError("preimages do not split the integer surjection")
        exact(row["output"], {"push_indices": list(q), "exponent": sign, "sym2_coordinates": n, "actual_top": actual},
              "nonprimitive or incorrectly signed source preimage")
    return {"tensor_basis_inputs": 256, "full_coordinates": 750, "primitive_preimages": 10,
            "source_degree_rank": 60, "image_rank": 10, "kernel_rank": 50,
            "scope": "source degree-four map to the declared cubic groupoid image"}


def verify(data):
    try:
        return _verify(data)
    except (KeyError, IndexError, TypeError, ZeroDivisionError, StopIteration) as exc:
        raise ValueError("malformed integral source-contraction certificate") from exc


if __name__ == "__main__":
    data = json.loads((ROOT / "search/matsumoto_push_contraction.json").read_text())
    print("PASS independent integral source contraction:", verify(data))
    print("Scope: the complete tensor-basis map, not untruncated mapping-class or Hurwitz relations.")
