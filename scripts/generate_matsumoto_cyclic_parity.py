#!/usr/bin/env python3
"""Construct exact parity obstructions for one specified cubic conjugator.

This is linear algebra in the actual rank-44 kernel, not a Hurwitz search.
The independent replayer reconstructs the full based and inverse-arc data.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import sympy as sp
from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_integral_three import decode, fold, comm, conj, power, top, module_lifts, powers

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("matsumoto_degree_three.json", "matsumoto_integral_three.json", "matsumoto_framed_collision.json")
PI = (0, 6, 5, 7, 4, 2, 1, 3)


def rows(a):
    if any(x.is_Integer is not True for x in a):
        raise ValueError("noninteger certificate matrix")
    return [[int(x) for x in row] for row in a.tolist()]


def primitive_kernel(a):
    """Rank-one constraints, with an explicit full unimodular completion."""
    values = next((list(a[i, :]) for i in range(a.rows) if any(a[i, :])), None)
    if values is None:
        raise ValueError("expected a nonzero old fixed-kernel constraint")
    transform = sp.eye(4)
    for j in range(1, 4):
        x, y = values[0], values[j]
        if not y:
            continue
        u, v, g = sp.gcdex(x, y)
        c0, cj = transform[:, 0], transform[:, j]
        transform[:, 0], transform[:, j] = u*c0+v*cj, -(y/g)*c0+(x/g)*cj
        values[0], values[j] = g, 0
    image = a*transform
    if image[:, 1:] != sp.zeros(4, 3) or not any(image[:, 0]):
        raise ValueError("rank-one integer kernel completion failed")
    inverse = transform.inv()
    rows(transform), rows(inverse)
    return transform, inverse, image, transform[:, 1:]


def parity_character(constraints, target):
    equations = [[int(x) % 2 for x in constraints[:, j]]+[0] for j in range(constraints.cols)]
    equations.append([int(x) % 2 for x in target]+[1])
    rank, pivots = 0, []
    for col in range(44):
        pivot = next((j for j in range(rank, len(equations)) if equations[j][col]), None)
        if pivot is None:
            continue
        equations[rank], equations[pivot] = equations[pivot], equations[rank]
        for j in range(len(equations)):
            if j != rank and equations[j][col]:
                equations[j] = [a ^ b for a, b in zip(equations[j], equations[rank])]
        pivots.append(col)
        rank += 1
    if any(not any(row[:44]) and row[-1] for row in equations):
        raise ValueError("no complete-centralizer mod-two character found")
    answer = [0]*44
    for row, col in zip(equations, pivots):
        answer[col] = row[-1]
    return answer


def build():
    data = {name: json.loads((ROOT / "search" / name).read_text()) for name in NAMES}
    d, c, old = (data[name] for name in NAMES)
    source = tuple(decode(z) for z in d["source_states"])
    primitives = tuple(decode(z["state"]) for z in d["primitives"])
    g = fold(c["geometric_word"], primitives)
    p, pr = primitives[5], fold((6, 6, 7, -6, -7), primitives)
    families = tuple(source+tuple(conj(w, z) for z in source) for w in (p, pr))
    jword = (1, 2, 3, 4)
    uword = jword+(1,)+tuple(-x for x in reversed(jword))+(-1,)
    j = fold(jword, source)
    final = c["kernel_certificates"][1]["rounds"][-1]
    basis = sp.Matrix(final["basis"])
    pivots = final["pivot_rows"]
    inverse = basis[pivots, :].inv()
    module = module_lifts(source, pr, old["modules"][1])[3]
    actions = {z["generator"]: sp.Matrix(z["matrix"]) for z in final["signed_actions"]}
    old_actions = {z["source_letter"]: sp.Matrix(z["matrix"]) for z in old["modules"][1]["generator_actions"]}
    old_actions[4] = old_actions[-4] = sp.eye(4)
    image_actions, image_old_actions = [], []
    for member in c["generator_inclusions"][0]["memberships"]:
        a, a4 = sp.eye(44), sp.eye(4)
        for letter in member["target_source_word"]:
            a, a4 = a*actions[letter], a4*old_actions[letter]
        image_actions.append(a)
        image_old_actions.append(a4)

    def coordinates(state):
        vector = sp.Matrix(top(state))
        co = inverse*vector[pivots, :]
        if basis*co != vector:
            raise ValueError("cubic coordinate lost full based/arc data")
        rows(co)
        return co

    steps = []

    def emit(operation, before, after):
        steps.append({"position": len(steps), "operation": operation,
                      "input": before, "output": after, "checker": True})

    for idx, (ue, m0) in {1: (-2, -1), 2: (-1, -1), 5: (-1, 0), 6: (0, 0)}.items():
        a, a4 = image_actions[idx], image_old_actions[idx]
        transform, tinverse, image, kernel = primitive_kernel(sp.eye(4)-a4)
        emit("unimodular-fixed-kernel", {"source_index": idx, "target_index": PI[idx], "old_action": rows(a4)},
             {"unimodular": rows(transform), "inverse": rows(tinverse), "image": rows(image), "basis": rows(kernel)})
        word = tuple(-x for x in reversed(uword))*(-ue)+((-1,) if idx in (1, 5) else ())
        recipe = {"old_module_coordinates": [m0, 0, 0, 0], "source_word": list(word)}
        k0 = powers(module, recipe["old_module_coordinates"]).compose(fold(word, source))
        x, y = families[1][PI[idx]], conj(g, families[0][idx])
        x0 = conj(k0, x)
        if x0.project_two() != y.project_two():
            raise ValueError("lower alignment failed")
        e = coordinates(y.compose(x0.inverse()))
        defects = sp.Matrix.hstack(*(coordinates(comm(powers(module, [int(z) for z in kernel[:, k]]), x0)) for k in range(3)))
        tau = conj(g, comm(j if idx < 4 else conj(p, j), families[0][idx]))
        dd = coordinates(comm(tau, x0))
        aj = sp.eye(44)
        for k in (range(4) if idx < 4 else range(4, 8)):
            aj = aj*image_actions[k]
        b = aj*a*aj.inv()*a.inv()
        emit("actual-cubic-defects", {"source_index": idx, "target_index": PI[idx], "lower_transporter": recipe,
                                      "old_fixed_basis": rows(kernel)},
             {"residue": list(map(int, e)), "primitive_defect": list(map(int, dd)), "fixed_defects": rows(defects),
              "factor_action": rows(a), "primitive_action": rows(b)})
        constraints = sp.Matrix.hstack(sp.eye(44)-a, defects, dd, b-sp.eye(44))
        chi = parity_character(constraints, e)
        pairing = sp.Matrix([chi])*constraints
        if any(int(z) % 2 for z in pairing) or int((sp.Matrix([chi])*e)[0]) % 2 != 1:
            raise ValueError("parity witness failed")
        emit("mod-two-centralizer-character", {"source_index": idx, "character": chi},
             {"factor_relations": [0]*44, "fixed_defects": [0]*3, "primitive_defect": 0,
              "primitive_invariance": [0]*44, "target": 1})
    return {"schema": "huang-hurwitz/matsumoto-cyclic-parity/v1", "relation_registry": "actual-cubic-cyclic-parity/v1",
            "inputs": {name: sha256((ROOT / "search" / name).read_bytes()).hexdigest() for name in NAMES}, "steps": steps,
            "excluded_source_indices": [1, 2, 5, 6], "ambient_conjugator": "matsumoto_integral_three.json:geometric_word",
            "claim_levels": {"specified_conjugator_internal_factor_class_obstruction": "exact_external"},
            "proof_reference": "reports/MATSUMOTO_CYCLIC_PARITY_OBSTRUCTION.md",
            "scope": "All internal conjugators for four factor pairs after the specified ambient cubic conjugator only.",
            "not_claimed": ["Failure of every ambient conjugator", "Original Hurwitz inequivalence",
                            "Sectioned-fibration inequivalence", "An exhaustive mapping-class-group search",
                            "A full Lean formalization or novelty"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / "search/matsumoto_cyclic_parity.json"
    text = certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale cyclic parity artifact")
    else:
        path.write_text(text)
    print("checked cyclic parity artifact" if args.check else "generated cyclic parity artifact")
