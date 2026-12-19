#!/usr/bin/env python3
"""Replay curated actual cubic factor transporters, not a Hurwitz search."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_integral_three import decode, fold, top_state, conj

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("matsumoto_degree_three.json", "matsumoto_integral_three.json", "matsumoto_marked_abelianization.json")
B0_TOP = (0, 0, 0, 0, 2, 5, -5, -2, -8, -5, 2, 2, -2, 0, -5, 4, 0, -2, 1, 2,
          0, -1, -3, 2, 1, 3, 0, 3, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
FOUR_TOP = (56, 518, -213, 51, 162, -49, 370, 128, -275, 182, -497, 64, -168, -98, -103, 0,
            -125, -24, -77, 154, -66, 121, -218, 22, 135, 33, 63, 153, 0, 0, 123, 0, 0, 0, 0,
            129, 0, 0, 0, 0, 0, 129, 0, 129)


def inverse_word(w):
    return tuple(-x for x in reversed(w))


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def build():
    data = {name: json.loads((ROOT / "search" / name).read_text()) for name in NAMES}
    d, cubic = data[NAMES[0]], data[NAMES[1]]
    source = tuple(decode(s) for s in d["source_states"])
    primitives = tuple(decode(r["state"]) for r in d["primitives"])
    p, pr = primitives[5], fold((6, 6, 7, -6, -7), primitives)
    families = (source+tuple(conj(p, x) for x in source), source+tuple(conj(pr, x) for x in source))
    g = fold(cubic["geometric_word"], primitives)
    j = (1, 2, 3, 4)
    u = j+(1,)+inverse_word(j)+(-1,)
    v = j+(3,)+inverse_word(j)+(-3,)
    zero = (0,)*44
    actions = {r["generator"]: r["matrix"] for r in cubic["kernel_certificates"][1]["rounds"][-1]["signed_actions"]}
    aj = [[int(a == b) for b in range(44)] for a in range(44)]
    for x in j:
        aj = matmul(aj, actions[x])
    zero_top = tuple(x+sum(a*b for a, b in zip(row, B0_TOP)) for x, row in zip(FOUR_TOP, aj))
    recipes = (
        ("internal-factor-conjugacy", 0, 0, 0, 4, zero, ()),
        ("internal-factor-conjugacy", 1, 1, 0, 4, B0_TOP, u*3),
        ("ambient-factor-class-match", 0, 1, 0, 0, zero_top, j+u*3),
        ("ambient-factor-class-match", 0, 1, 3, 7, zero, inverse_word(u)+inverse_word(v)+(3, 3)),
        ("ambient-factor-class-match", 0, 1, 4, 4, FOUR_TOP, j),
        ("ambient-factor-class-match", 0, 1, 7, 3, zero, v+(3, 3)),
    )
    steps = []
    for pos, (operation, start, end, i, target, n, word) in enumerate(recipes):
        basis = cubic["kernel_certificates"][end]["rounds"][-1]["basis"]
        if len(n) != 44:
            raise ValueError("invalid curated top vector")
        vector = tuple(sum(x*y for x, y in zip(row, n)) for row in basis)
        k = top_state(vector).compose(fold(word, source))
        x, y = families[start][i], families[end][target]
        result = conj(k, x if operation == "internal-factor-conjugacy" else y)
        expected = y if operation == "internal-factor-conjugacy" else conj(g, x)
        if not k.valid() or result != expected:
            raise ValueError("curated actual transporter failed")
        steps.append({"position": pos, "operation": operation,
            "input": {"source_group": start, "target_group": end, "source_index": i, "target_index": target,
                      "source_state": x.as_dict(), "target_state": y.as_dict(),
                      "recipe": {"top_coordinates": list(n), "source_word": list(word)}},
            "output": {"conjugator": k.as_dict(), "result": result.as_dict(), "expected": expected.as_dict()},
            "checker": True})
    return {"schema": "huang-hurwitz/matsumoto-internal-profile/v1",
            "relation_registry": "actual-cubic-factor-class-transport/v1",
            "inputs": {name: sha256((ROOT / "search" / name).read_bytes()).hexdigest() for name in NAMES},
            "steps": steps, "class_partition": [[0, 4], [1], [2], [3], [5], [6], [7]],
            "factor_multiplicities": [4, 2, 2, 2, 2, 2, 2],
            "ambient_verified_indices": [0, 3, 4, 7], "ambient_unresolved_indices": [1, 2, 5, 6],
            "claim_levels": {"displayed_internal_profile_and_partial_ambient_match": "exact_external"},
            "proof_reference": "reports/MATSUMOTO_INTERNAL_FACTOR_CLASSES.md",
            "scope": "Complete internal class profile of displayed cubic image factors and four positive ambient class matches, not a full ambient match or Hurwitz equivalence.",
            "not_claimed": ["A classification of all conjugacy classes in either image group", "Failure of all conjugators for the unresolved types",
                            "A full ambient nonabelian factor-class match", "Original Hurwitz equivalence or sectioned-fibration isomorphism",
                            "Full geometric curve equality from truncated tensors", "A full Lean formalization or novelty"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / "search/matsumoto_internal_profile.json"
    text = certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale internal factor profile")
    else:
        path.write_text(text)
    print("checked internal factor profile" if args.check else "generated internal factor profile")
