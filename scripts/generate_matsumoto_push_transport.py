#!/usr/bin/env python3
"""Actual push correction and eight positive cubic internal-class matches."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sympy as sp

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_integral_three import decode, fold, conj, comm, top, top_state, module_lifts, powers, power

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("search/matsumoto_degree_three.json", "search/matsumoto_integral_three.json",
         "search/matsumoto_framed_collision.json", "search/matsumoto_push_kernel.json",
         "data/matsumoto_push_transport_recipe.json")
PI = (0, 6, 5, 7, 4, 2, 1, 3)


def build():
    d, cubic, old, push, recipe = [json.loads((ROOT / name).read_text()) for name in NAMES]
    source = tuple(decode(x) for x in d["source_states"])
    primitives = tuple(decode(x["state"]) for x in d["primitives"])
    p, pr = primitives[5], fold((6, 6, 7, -6, -7), primitives)
    families = tuple(source+tuple(conj(u, x) for x in source) for u in (p, pr))
    g = fold(cubic["geometric_word"], primitives)
    pv = sp.Matrix(push["rounds"][-1]["basis"])*sp.Matrix(recipe["push_top_coordinates"])
    correction = top_state(tuple(int(z) for z in pv))
    newg = correction.compose(g)
    final = cubic["kernel_certificates"][1]["rounds"][-1]
    basis, rows = sp.Matrix(final["basis"]), final["pivot_rows"]
    inverse = basis[rows, :].inv()
    module = module_lifts(source, pr, old["modules"][1])[3]
    j = fold((1, 2, 3, 4), source)

    def tstate(n):
        return top_state(tuple(int(z) for z in basis*sp.Matrix(n)))

    def coords(state):
        v = sp.Matrix(top(state))
        co = inverse*v[rows, :]
        if basis*co != v or any(z.q != 1 for z in co):
            raise ValueError("normalizer lacks full integral target membership")
        return co

    defects = sp.Matrix.hstack(*(coords(comm(correction, x)) for x in families[1]))
    steps = [{"position": 0, "operation": "actual-push-normalizer",
              "input": {"push_top_coordinates": recipe["push_top_coordinates"]},
              "output": {"correction": correction.as_dict(), "old_conjugator": g.as_dict(), "new_conjugator": newg.as_dict(),
                         "target_generator_defects": [[int(z) for z in row] for row in defects.tolist()]}, "checker": True}]
    for idx, row in enumerate(recipe["transporters"]):
        if row["source_index"] != idx or row["target_index"] != PI[idx]:
            raise ValueError("incorrect curated factor order")
        base = row["base_recipe"]
        base_state = powers(module, base["old_module_coordinates"]) if "old_module_coordinates" in base else tstate(base["top_coordinates"])
        base_state = base_state.compose(fold(base["source_word"], source))
        fixed = []
        if row["fixed_powers"]:
            km = sp.Matrix(row["fixed_basis"])
            fixed = [powers(module, [int(z) for z in km[:, k]]) for k in range(km.cols)]
        source_j = j if idx < 4 else conj(p, j)
        tau = conj(g, comm(source_j, families[0][idx]))
        k = tstate(row["top_coordinates"]).compose(powers(fixed, row["fixed_powers"])).compose(power(tau, row["primitive_exponent"])).compose(base_state)
        result, expected = conj(k, families[1][PI[idx]]), conj(newg, families[0][idx])
        if result != expected or not k.valid() or not newg.valid():
            raise ValueError("curated push-corrected transporter fails full state")
        steps.append({"position": idx+1, "operation": "internal-factor-class-transport",
                      "input": row, "output": {"conjugator": k.as_dict(), "conjugated_target": result.as_dict(),
                                                "image_source": expected.as_dict()}, "checker": True})
    return {"schema": "huang-hurwitz/matsumoto-push-transport/v1", "relation_registry": "actual-push-normalizer-factor-transport/v1",
            "inputs": {name: sha256((ROOT / name).read_bytes()).hexdigest() for name in NAMES},
            "steps": steps, "factor_type_permutation": list(PI), "matched_factor_occurrences": 16,
            "claim_levels": {"actual_cubic_whole_images_and_internal_factor_classes": "exact_external"},
            "proof_reference": "reports/MATSUMOTO_PUSH_CORRECTED_FACTOR_MATCH.md",
            "scope": "An actual ambient word matches whole integral framed cubic subgroup images and all displayed internal factor classes.",
            "not_claimed": ["Original Hurwitz equivalence", "Section-preserving fibration isomorphism",
                            "Conjugacy of the full untruncated subgroups", "Equality of full curve or groupoid words",
                            "Classification of all ambient conjugators", "A full Lean formalization or novelty"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / "search/matsumoto_push_transport.json"
    text = certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale push factor-transport artifact")
    else:
        path.write_text(text)
    print("checked complete push factor match" if args.check else "generated complete push factor match")
