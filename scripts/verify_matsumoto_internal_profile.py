#!/usr/bin/env python3
"""Independent actual-origin cubic transporter and displayed-profile replay."""
from collections import defaultdict
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
M = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_marked_abelianization.py"))
F, I = M["F"], M["F"]["I"]
NAMES = ("matsumoto_degree_three.json", "matsumoto_integral_three.json", "matsumoto_marked_abelianization.json")
exact, fields = F["exact"], F["fields"]


@lru_cache(maxsize=1)
def setup():
    marked = json.loads((ROOT / "search" / NAMES[2]).read_text())
    M["verify"](marked)
    cubic = json.loads((ROOT / "search" / NAMES[1]).read_text())
    source, primitives = F["setup"]()[1:3]
    return marked, cubic, source, F["setup"]()[4], I["fold"](tuple(cubic["geometric_word"]), primitives)


def actual_top(basis, n):
    if type(n) is not list or len(n) != 44 or any(type(x) is not int for x in n):
        raise ValueError("invalid actual top-basis coordinates")
    value = [sum(x*y for x, y in zip(row, n)) for row in basis]
    # Realization is the integer product of the INDEPENDENTLY CHECKED
    # actual basis words, not an arbitrary zero-arc tensor.
    triples = I["MONOMIALS"][30:]
    a = tuple({(): 1, (j+1,): 1, **{t: v for t, v in zip(triples, value[125*j:125*(j+1)]) if v}} for j in range(5))
    ai = tuple({(): 1, (j+1,): 1, **{t: -v for t, v in zip(triples, value[125*j:125*(j+1)]) if v}} for j in range(5))
    arc = {(): 1, **{t: v for t, v in zip(triples, value[625:]) if v}}
    return a, ai, arc


def _verify(data):
    fields(data, ("schema", "relation_registry", "inputs", "steps", "class_partition", "factor_multiplicities",
                  "ambient_verified_indices", "ambient_unresolved_indices", "claim_levels", "proof_reference", "scope", "not_claimed"))
    fixed = {"schema": "huang-hurwitz/matsumoto-internal-profile/v1",
        "relation_registry": "actual-cubic-factor-class-transport/v1",
        "inputs": {name: sha256((ROOT / "search" / name).read_bytes()).hexdigest() for name in NAMES},
        "ambient_verified_indices": [0, 3, 4, 7], "ambient_unresolved_indices": [1, 2, 5, 6],
        "claim_levels": {"displayed_internal_profile_and_partial_ambient_match": "exact_external"},
        "proof_reference": "reports/MATSUMOTO_INTERNAL_FACTOR_CLASSES.md",
        "scope": "Complete internal class profile of displayed cubic image factors and four positive ambient class matches, not a full ambient match or Hurwitz equivalence.",
        "not_claimed": ["A classification of all conjugacy classes in either image group", "Failure of all conjugators for the unresolved types",
                        "A full ambient nonabelian factor-class match", "Original Hurwitz equivalence or sectioned-fibration isomorphism",
                        "Full geometric curve equality from truncated tensors", "A full Lean formalization or novelty"]}
    for k, v in fixed.items():
        exact(data[k], v, "invalid internal-profile header or scope")
    marked, cubic, source, families, g = setup()
    positions = (("internal-factor-conjugacy", 0, 0, 0, 4), ("internal-factor-conjugacy", 1, 1, 0, 4),
                 ("ambient-factor-class-match", 0, 1, 0, 0), ("ambient-factor-class-match", 0, 1, 3, 7),
                 ("ambient-factor-class-match", 0, 1, 4, 4), ("ambient-factor-class-match", 0, 1, 7, 3))
    if type(data["steps"]) is not list or len(data["steps"]) != len(positions):
        raise ValueError("missing actual transporter replay")
    for pos, (row, (op, start, end, idx, target)) in enumerate(zip(data["steps"], positions)):
        fields(row, ("position", "operation", "input", "output", "checker"))
        exact([row["position"], row["operation"], row["checker"]], [pos, op, True], "invalid transporter step or checker flag")
        before = row["input"]
        fields(before, ("source_group", "target_group", "source_index", "target_index", "source_state", "target_state", "recipe"))
        exact([before["source_group"], before["target_group"], before["source_index"], before["target_index"]],
              [start, end, idx, target], "wrong factor or internal group")
        x, y = families[start][idx], families[end][target]
        exact(before["source_state"], I["state_dict"](x), "wrong source factor state")
        exact(before["target_state"], I["state_dict"](y), "wrong target factor state")
        recipe = before["recipe"]
        fields(recipe, ("top_coordinates", "source_word"))
        word = F["word"](recipe["source_word"], 4)
        top = actual_top(cubic["kernel_certificates"][end]["rounds"][-1]["basis"], recipe["top_coordinates"])
        k = I["compose"](top, I["fold"](word, source))
        result = F["conj"](k, x if op == "internal-factor-conjugacy" else y)
        expected = y if op == "internal-factor-conjugacy" else F["conj"](g, x)
        if result != expected:
            raise ValueError("internal transporter fails on full based-and-arc state")
        exact(row["output"], {"conjugator": I["state_dict"](k), "result": I["state_dict"](result),
                              "expected": I["state_dict"](expected)}, "false transporter output state")
    for family in marked["families"]:
        inverse = family["lattices"]["3"]["splitting_inverse"]
        classes = defaultdict(list)
        for j in range(8):
            v = [r[j] for r in inverse]
            label = tuple(v[:4])+tuple(x%n for x, n in zip(v[4:], (1, 2, 4, 4)))
            classes[label].append(j)
        partition = list(classes.values())
        if partition != [[0, 4], [1], [2], [3], [5], [6], [7]]:
            raise ValueError("abelian-equal classes lack the required internal witnesses")
        exact(data["class_partition"], partition, "unjustified merging of abelian-distinct factor classes")
        counts = [sum(marked["factor_type_pattern"].count(j) for j in block) for block in partition]
        exact(data["factor_multiplicities"], counts, "wrong internal factor multiplicities")
    return {"internal_class_counts": [7, 7], "factor_multiplicities": [4, 2, 2, 2, 2, 2, 2],
            "ambient_matched_indices": [0, 3, 4, 7], "ambient_unresolved_indices": [1, 2, 5, 6],
            "full_cubic_transporter_replays": 6, "claim": "displayed cubic factors only, not a Hurwitz theorem"}


def verify(data):
    try:
        return _verify(data)
    except (KeyError, IndexError, TypeError, ZeroDivisionError, StopIteration) as exc:
        raise ValueError("malformed internal-profile certificate") from exc


if __name__ == "__main__":
    data = json.loads((ROOT / "search/matsumoto_internal_profile.json").read_text())
    print("PASS independent internal factor profile:", verify(data))
    print("Scope: displayed cubic factor classes and four positive ambient matches; remaining types unresolved.")
