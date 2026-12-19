#!/usr/bin/env python3
"""Independent stdlib replay of complete-centralizer parity obstructions.

No producer, SymPy, HNF, Smith or group-model imports. The imported sparse
checker chain has the same independence contract. Geometry is not checked.
"""
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
F = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_integral_three.py"))
I = F["I"]
exact, fields, matrix = F["exact"], F["fields"], F["matrix"]
NAMES = ("matsumoto_degree_three.json", "matsumoto_integral_three.json", "matsumoto_framed_collision.json")
PAIRS = ((1, 6), (2, 5), (5, 2), (6, 1))


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mm(a, b):
    result = [[0]*len(b[0]) for _ in a]
    for row, out in zip(a, result):
        for x, other in zip(row, b):
            if x:
                for j, y in enumerate(other):
                    if y:
                        out[j] += x*y
    return result


def difference(a, b):
    return [[x-y for x, y in zip(row, other)] for row, other in zip(a, b)]


def vector(a, n):
    if type(a) is not list or len(a) != n:
        raise ValueError("invalid integer vector dimension")
    for x in a:
        F["integer"](x)
    return a


def mod_pair(chi, a):
    return [x % 2 for x in mm([chi], a)[0]]


@lru_cache(maxsize=1)
def setup():
    cubic = json.loads((ROOT / "search" / NAMES[1]).read_text())
    F["verify"](cubic)
    files, source, primitives, us, families = F["setup"]()
    module = F["initial_origins"](1)[1]
    basis = cubic["kernel_certificates"][1]["rounds"][-1]["basis"]
    columns = F["columns"](basis)
    for m in module:
        if any(F["top_action"](m, v) != v for v in columns):
            raise ValueError("an old-kernel lift acts nontrivially on the actual top kernel")
    return cubic, source, primitives, us, families, module, basis, columns


def check_step(row, pos, op, before_fields, after_fields):
    fields(row, ("position", "operation", "input", "output", "checker"))
    exact([row["position"], row["operation"], row["checker"]], [pos, op, True], "invalid registry operation, position or checker flag")
    fields(row["input"], before_fields)
    fields(row["output"], after_fields)
    return row["input"], row["output"]


@lru_cache(maxsize=64)
def check_case(serialized, case):
    steps = json.loads(serialized)
    idx, target = PAIRS[case]
    before, after = check_step(steps[0], 3*case, "unimodular-fixed-kernel",
        ("source_index", "target_index", "old_action"), ("unimodular", "inverse", "image", "basis"))
    exact([before["source_index"], before["target_index"]], [idx, target], "incorrect old centralizer factor")
    a4 = matrix(before["old_action"], 4, 4)
    u, ui, image = (matrix(after[k], 4, 4) for k in ("unimodular", "inverse", "image"))
    kernel = matrix(after["basis"], 4, 3)
    if mm(u, ui) != eye(4) or mm(ui, u) != eye(4):
        raise ValueError("fixed-kernel completion is not unimodular")
    if mm(difference(eye(4), a4), u) != image:
        raise ValueError("false full old fixed-kernel image")
    if any(x for row in image for x in row[1:]) or not any(row[0] for row in image):
        raise ValueError("incomplete or wrong-rank integer fixed kernel")
    exact(kernel, [row[1:] for row in u], "fixed kernel is not the full primitive kernel")
    bbefore, out = check_step(steps[1], 3*case+1, "actual-cubic-defects",
        ("source_index", "target_index", "lower_transporter", "old_fixed_basis"),
        ("residue", "primitive_defect", "fixed_defects", "factor_action", "primitive_action"))
    exact([bbefore["source_index"], bbefore["target_index"], bbefore["old_fixed_basis"]],
          [idx, target, kernel], "wrong cubic case or fixed kernel")
    recipe = bbefore["lower_transporter"]
    fields(recipe, ("old_module_coordinates", "source_word"))
    mc, word = vector(recipe["old_module_coordinates"], 4), F["word"](recipe["source_word"], 4)
    e, d = vector(out["residue"], 44), vector(out["primitive_defect"], 44)
    defects = matrix(out["fixed_defects"], 44, 3)
    a, b = matrix(out["factor_action"], 44, 44), matrix(out["primitive_action"], 44, 44)
    cbefore, cout = check_step(steps[2], 3*case+2, "mod-two-centralizer-character",
        ("source_index", "character"), ("factor_relations", "fixed_defects", "primitive_defect", "primitive_invariance", "target"))
    exact(cbefore["source_index"], idx, "wrong parity source factor")
    chi = vector(cbefore["character"], 44)
    if any(x not in (0, 1) for x in chi):
        raise ValueError("parity character is not binary")
    pairings = {"factor_relations": mod_pair(chi, difference(eye(44), a)),
                "fixed_defects": mod_pair(chi, defects), "primitive_defect": sum(x*y for x, y in zip(chi, d)) % 2,
                "primitive_invariance": mod_pair(chi, difference(b, eye(44))),
                "target": sum(x*y for x, y in zip(chi, e)) % 2}
    expected = {"factor_relations": [0]*44, "fixed_defects": [0]*3, "primitive_defect": 0,
                "primitive_invariance": [0]*44, "target": 1}
    exact(pairings, expected, "parity character does not obstruct the complete cyclic equation")
    exact(cout, pairings, "false recorded parity pairings")

    cubic, source, primitives, us, families, module, basis, columns = setup()
    g = I["fold"](tuple(cubic["geometric_word"]), primitives)
    x, y = families[1][target], F["conj"](g, families[0][idx])
    k0 = I["compose"](F["powers"](module, mc), I["fold"](word, source))
    x0 = F["conj"](k0, x)
    if I["lower"](x0) != I["lower"](y):
        raise ValueError("lower transporter loses based or inverse-arc data")
    for k, original in enumerate(module):
        expected_old = F["powers"](module, [row[k] for row in a4])
        if I["lower"](F["conj"](y, original)) != I["lower"](expected_old):
            raise ValueError("old action is not the actual full framed action")
    j = I["fold"]((1, 2, 3, 4), source)
    source_j = j if idx < 4 else F["conj"](us[0], j)
    source_u = F["comm"](source_j, families[0][idx])
    if I["lower"](F["comm"](source_u, families[0][idx])) != I["lower"](I["IDENTITY"]):
        raise ValueError("source centralizer lift does not commute at the lower level")
    tau = F["conj"](g, source_u)
    if I["lower"](F["comm"](tau, x0)) != I["lower"](I["IDENTITY"]):
        raise ValueError("primitive transported lift is not a lower centralizer")

    def check_coordinates(state, co):
        if tuple(row[0] for row in mm(basis, [[x] for x in co])) != F["top"](state):
            raise ValueError("false actual cubic coordinates, including inverse arc")

    check_coordinates(I["compose"](y, I["inverse"](x0)), e)
    check_coordinates(F["comm"](tau, x0), d)
    for k in range(3):
        lift = F["powers"](module, [row[k] for row in kernel])
        check_coordinates(F["comm"](lift, x0), [row[k] for row in defects])
    for state, action in ((y, a), (tau, b)):
        actual = tuple(F["top_action"](state, v) for v in columns)
        if actual != F["columns"](mm(basis, action)):
            raise ValueError("false cubic action on the complete actual kernel")
    return idx


def _verify(data):
    fields(data, ("schema", "relation_registry", "inputs", "steps", "excluded_source_indices", "ambient_conjugator",
                  "claim_levels", "proof_reference", "scope", "not_claimed"))
    fixed = {"schema": "huang-hurwitz/matsumoto-cyclic-parity/v1", "relation_registry": "actual-cubic-cyclic-parity/v1",
        "inputs": {name: sha256((ROOT / "search" / name).read_bytes()).hexdigest() for name in NAMES},
        "excluded_source_indices": [1, 2, 5, 6], "ambient_conjugator": "matsumoto_integral_three.json:geometric_word",
        "claim_levels": {"specified_conjugator_internal_factor_class_obstruction": "exact_external"},
        "proof_reference": "reports/MATSUMOTO_CYCLIC_PARITY_OBSTRUCTION.md",
        "scope": "All internal conjugators for four factor pairs after the specified ambient cubic conjugator only.",
        "not_claimed": ["Failure of every ambient conjugator", "Original Hurwitz inequivalence",
                        "Sectioned-fibration inequivalence", "An exhaustive mapping-class-group search",
                        "A full Lean formalization or novelty"]}
    for k, v in fixed.items():
        exact(data[k], v, "invalid cyclic parity header or scope")
    if type(data["steps"]) is not list or len(data["steps"]) != 12:
        raise ValueError("missing parity replay steps")
    excluded = [check_case(json.dumps(data["steps"][3*k:3*k+3], sort_keys=True, allow_nan=False), k) for k in range(4)]
    return {"excluded_source_indices": excluded, "old_fixed_kernel_ranks": [3]*4,
            "modulus": 2, "replayed_steps": 12, "scope": "specified ambient conjugator only"}


def verify(data):
    try:
        return _verify(data)
    except (KeyError, IndexError, TypeError, ZeroDivisionError, StopIteration) as exc:
        raise ValueError("malformed cyclic parity certificate") from exc


if __name__ == "__main__":
    data = json.loads((ROOT / "search/matsumoto_cyclic_parity.json").read_text())
    print("PASS independent complete-centralizer parity:", verify(data))
    print("Scope: this specified cubic ambient conjugator only, not all ambient maps or Hurwitz inequivalence.")
