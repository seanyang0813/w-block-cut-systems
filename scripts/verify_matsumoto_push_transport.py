#!/usr/bin/env python3
"""Independent actual-origin normalizer and all eight cubic class matches."""
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_push_kernel.py"))
F, I = P["F"], P["I"]
exact, fields = F["exact"], F["fields"]
NAMES = ("search/matsumoto_degree_three.json", "search/matsumoto_integral_three.json",
         "search/matsumoto_framed_collision.json", "search/matsumoto_push_kernel.json",
         "data/matsumoto_push_transport_recipe.json")
PI = (0, 6, 5, 7, 4, 2, 1, 3)


def vector(n, rank):
    if type(n) is not list or len(n) != rank:
        raise ValueError("incorrect actual-basis coordinate dimension")
    for x in n:
        F["integer"](x)
    return n


def actual_top(basis, n):
    vector(n, len(basis[0]))
    v = F["combination"](F["columns"](basis), n)
    triples = I["MONOMIALS"][30:]
    images = tuple({(): 1, (j+1,): 1, **{m: x for m, x in zip(triples, v[125*j:125*(j+1)]) if x}} for j in range(5))
    inverses = tuple({(): 1, (j+1,): 1, **{m: -x for m, x in zip(triples, v[125*j:125*(j+1)]) if x}} for j in range(5))
    arc = {(): 1, **{m: x for m, x in zip(triples, v[625:]) if x}}
    return images, inverses, arc


@lru_cache(maxsize=1)
def setup():
    cubic = json.loads((ROOT / NAMES[1]).read_text())
    push = json.loads((ROOT / NAMES[3]).read_text())
    P["verify"](push)
    F["verify"](cubic)
    files, source, primitives, us, families = F["setup"]()
    module = F["initial_origins"](1)[1]
    basis = cubic["kernel_certificates"][1]["rounds"][-1]["basis"]
    g = I["fold"](tuple(cubic["geometric_word"]), primitives)
    return cubic, push, source, us, families, module, basis, g


@lru_cache(maxsize=16)
def ambient(coords):
    cubic, push, source, us, families, module, basis, g = setup()
    correction = actual_top(push["rounds"][-1]["basis"], list(coords))
    return correction, I["compose"](correction, g)


@lru_cache(maxsize=64)
def transporter(serialized, coords, idx):
    row = json.loads(serialized)
    fields(row, ("position", "operation", "input", "output", "checker"))
    exact([row["position"], row["operation"], row["checker"]], [idx+1, "internal-factor-class-transport", True], "invalid factor-transport operation")
    before = row["input"]
    fields(before, ("source_index", "target_index", "base_recipe", "top_coordinates", "fixed_basis", "fixed_powers", "primitive_exponent"))
    exact([before["source_index"], before["target_index"]], [idx, PI[idx]], "wrong source/target factor")
    base = before["base_recipe"]
    if type(base) is not dict:
        raise ValueError("invalid base transporter")
    old = "old_module_coordinates" in base
    fields(base, ("old_module_coordinates" if old else "top_coordinates", "source_word"))
    word = F["word"](base["source_word"], 4)
    n = vector(before["top_coordinates"], 44)
    powers = before["fixed_powers"]
    if type(powers) is not list:
        raise ValueError("invalid old fixed-lift powers")
    for x in powers:
        F["integer"](x)
    if powers:
        km = F["matrix"](before["fixed_basis"], 4, len(powers))
    else:
        exact(before["fixed_basis"], [], "unused fixed-basis data")
        km = None
    exponent = F["integer"](before["primitive_exponent"])
    cubic, push, source, us, families, module, basis, g = setup()
    newg = ambient(coords)[1]
    prefix = F["powers"](module, vector(base["old_module_coordinates"], 4)) if old else actual_top(basis, base["top_coordinates"])
    base_state = I["compose"](prefix, I["fold"](word, source))
    fixed = [F["powers"](module, [r[j] for r in km]) for j in range(len(powers))] if powers else []
    j = I["fold"]((1, 2, 3, 4), source)
    if idx >= 4:
        j = F["conj"](us[0], j)
    # Whole-image membership of g's source factors was checked by F;
    # hence this primitive lift is internal to the TARGET IMAGE group.
    tau = F["conj"](g, F["comm"](j, families[0][idx]))
    k = I["compose"](I["compose"](I["compose"](actual_top(basis, n), F["powers"](fixed, powers)),
                                      F["SOURCE"]["power"](tau, exponent)), base_state)
    result = F["conj"](k, families[1][PI[idx]])
    expected = F["conj"](newg, families[0][idx])
    if result != expected:
        raise ValueError("push-corrected internal transporter fails full based-and-arc state")
    exact(row["output"], {"conjugator": I["state_dict"](k), "conjugated_target": I["state_dict"](result),
                           "image_source": I["state_dict"](expected)}, "false complete factor-transport output")


def _verify(data):
    fields(data, ("schema", "relation_registry", "inputs", "steps", "factor_type_permutation", "matched_factor_occurrences",
                  "claim_levels", "proof_reference", "scope", "not_claimed"))
    fixed = {"schema": "huang-hurwitz/matsumoto-push-transport/v1", "relation_registry": "actual-push-normalizer-factor-transport/v1",
        "inputs": {name: sha256((ROOT / name).read_bytes()).hexdigest() for name in NAMES},
        "factor_type_permutation": list(PI), "matched_factor_occurrences": 16,
        "claim_levels": {"actual_cubic_whole_images_and_internal_factor_classes": "exact_external"},
        "proof_reference": "reports/MATSUMOTO_PUSH_CORRECTED_FACTOR_MATCH.md",
        "scope": "An actual ambient word matches whole integral framed cubic subgroup images and all displayed internal factor classes.",
        "not_claimed": ["Original Hurwitz equivalence", "Section-preserving fibration isomorphism",
                        "Conjugacy of the full untruncated subgroups", "Equality of full curve or groupoid words",
                        "Classification of all ambient conjugators", "A full Lean formalization or novelty"]}
    for k, v in fixed.items():
        exact(data[k], v, "invalid complete-transport header or claim upgrade")
    if type(data["steps"]) is not list or len(data["steps"]) != 9:
        raise ValueError("missing complete transporter replay")
    row = data["steps"][0]
    fields(row, ("position", "operation", "input", "output", "checker"))
    exact([row["position"], row["operation"], row["checker"]], [0, "actual-push-normalizer", True], "invalid normalizer step")
    fields(row["input"], ("push_top_coordinates",))
    coords = tuple(vector(row["input"]["push_top_coordinates"], 30))
    cubic, push, source, us, families, module, basis, g = setup()
    correction, newg = ambient(coords)
    out = row["output"]
    fields(out, ("correction", "old_conjugator", "new_conjugator", "target_generator_defects"))
    exact([out["correction"], out["old_conjugator"], out["new_conjugator"]],
          [I["state_dict"](correction), I["state_dict"](g), I["state_dict"](newg)], "false actual ambient state")
    defects = F["matrix"](out["target_generator_defects"], 44, 8)
    for idx, x in enumerate(families[1]):
        expected = F["top"](F["comm"](correction, x))
        actual = F["combination"](F["columns"](basis), [r[idx] for r in defects])
        if actual != expected:
            raise ValueError("normalizer is not integral on a complete target generator")
    for idx, step in enumerate(data["steps"][1:]):
        transporter(json.dumps(step, sort_keys=True, allow_nan=False), coords, idx)
    return {"matched_types": 8, "matched_occurrences": 16, "normalizer_generator_checks": 8,
            "actual_push_correction": True, "whole_integral_cubic_images": True,
            "scope": "cubic images and internal factor classes, not Hurwitz equivalence"}


def verify(data):
    try:
        return _verify(data)
    except (KeyError, IndexError, TypeError, ZeroDivisionError, StopIteration) as exc:
        raise ValueError("malformed complete push transport certificate") from exc


if __name__ == "__main__":
    data = json.loads((ROOT / "search/matsumoto_push_transport.json").read_text())
    print("PASS independent complete push-corrected factor match:", verify(data))
    print("Scope: actual integral framed cubic images only; no original Hurwitz or geometric equivalence asserted.")
