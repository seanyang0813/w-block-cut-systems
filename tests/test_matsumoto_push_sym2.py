"""Integral central normalization and the full peripheral/arc action."""
from copy import deepcopy
import json
from pathlib import Path
import runpy
import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT / "scripts/verify_matsumoto_push_sym2.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT / "search/matsumoto_push_sym2.json").read_text())


def test_integral_full_paired_symmetric_square(checker, artifact):
    assert checker["verify"](artifact) == {"integral_module": "Sym^2(Z4)", "rank": 10, "larger_formula_index": 16,
        "paired_coordinates": 750, "signed_primitive_checks": 28,
        "scope": "central push image and labelled boundary-pointwise naturality"}


def test_deterministic_producer(artifact):
    producer = runpy.run_path(str(ROOT / "scripts/generate_matsumoto_push_sym2.py"))
    assert producer["build"]() == artifact


def test_larger_formula_lattice_is_primitive_but_not_the_actual_push_lattice(checker, artifact):
    data = checker["setup"]()
    si, phi = data[4], data[5]
    columns = checker["F"]["columns"](phi)
    pairs = checker["PAIRS"]
    arc_columns = []
    for (i, j), col in zip(pairs, columns):
        if i == j:
            assert all(x % 2 == 0 for x in col)
            col = tuple(x//2 for x in col)
        arc_columns.append(checker["tensor_apply"](si, col[625:]))
    # Coefficients of h_i h_j p, i<=j, form a negative identity minor.
    # Hence the larger lattice really is the integral saturation.
    assert [[col[25*i+5*j+4] for col in arc_columns] for i, j in pairs] == [
        [-int(i == j) for j in range(10)] for i in range(10)]
    assert artifact["formula_lattice_index"] == 2**4


def test_push_action_needs_the_nonzero_arc_correction(checker, artifact):
    row = next(x for x in artifact["steps"][2:] if x["input"]["primitive_letter"] == 6)
    out = row["output"]
    assert out["capped_symplectic_action"] == checker["eye"](4)
    assert out["symmetric_square_action"] == checker["eye"](10)
    assert any(x for r in out["arc_correction"] for x in r)


@pytest.mark.parametrize("kind", ["schema", "registry", "hash", "claim", "scope", "limits", "rank", "index"])
def test_unsupported_claim_upgrades_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    if kind == "schema": d["schema"] = "unknown"
    elif kind == "registry": d["relation_registry"] = "unknown"
    elif kind == "hash": d["inputs"]["matsumoto_push_kernel.json"] = "0"*64
    elif kind == "claim": d["claim_levels"]["integral_central_symmetric_square_and_naturality"] = "formal"
    elif kind == "scope": d["scope"] = "Full commuting geometric push subgroup"
    elif kind == "limits": d["not_claimed"] = []
    elif kind == "rank": d["module_rank"] = 30
    else: d["formula_lattice_index"] = 1
    with pytest.raises(ValueError): checker["verify"](d)


@pytest.mark.parametrize("kind", ["position", "operation", "flag", "missing", "boundary_word", "arc_framing",
    "omega", "omega_inverse", "basis_change", "basis_inverse", "model_based", "model_arc", "diagonal_factor",
    "larger_index", "central_ref", "central_coordinates", "central_inverse", "arc_rows_boolean", "arc_minor",
    "primitive", "linear", "arc_homology", "symplectic_action", "symmetric_action_even", "arc_correction_even", "equivariance"])
def test_corrupt_full_models_lattices_and_actions_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    first, second, natural = d["steps"][0], d["steps"][1], d["steps"][12]
    if kind == "position": first["position"] = False
    elif kind == "operation": natural["operation"] = "unnamed-simplification"
    elif kind == "flag": second["checker"] = False
    elif kind == "missing": d["steps"].pop()
    elif kind == "boundary_word": first["input"]["boundary_word"] = [1, 2]
    elif kind == "arc_framing": first["input"]["connecting_arc"] = "recapped and reframed"
    elif kind == "omega": first["output"]["omega"][0][1] += 1
    elif kind == "omega_inverse": first["output"]["omega_inverse"][0][0] += 1
    elif kind == "basis_change": first["output"]["new_to_old"][0][4] += 1
    elif kind == "basis_inverse": first["output"]["old_to_new"][0][4] += 1
    elif kind == "model_based": first["output"]["model_basis"][0][0] += 2
    elif kind == "model_arc": first["output"]["model_basis"][-1][0] += 2
    elif kind == "diagonal_factor": first["output"]["diagonal_multipliers"][0] = 1
    elif kind == "larger_index": first["output"]["larger_formula_index"] = 1
    elif kind == "central_ref": second["input"]["central_basis"] = "arbitrary compatible tensor"
    elif kind == "central_coordinates": second["output"]["coordinates"][0][0] += 1
    elif kind == "central_inverse": second["output"]["inverse"][0][0] += 1
    elif kind == "arc_rows_boolean": second["output"]["arc_rows"][0] = True
    elif kind == "arc_minor": second["output"]["arc_minor_determinant"] += 1
    elif kind == "primitive": natural["input"]["primitive_letter"] = 0
    elif kind == "linear": natural["output"]["linear"][4][0] += 1
    elif kind == "arc_homology": natural["output"]["inverse_arc_homology"][0] += 1
    elif kind == "symplectic_action": natural["output"]["capped_symplectic_action"][0][0] += 1
    elif kind == "symmetric_action_even": natural["output"]["symmetric_square_action"][0][0] += 2
    elif kind == "arc_correction_even": natural["output"]["arc_correction"][0][0] += 2
    else: natural["output"]["full_equivariance"] = False
    with pytest.raises(ValueError): checker["verify"](d)


def test_checker_uses_neither_dense_producer_nor_symbolic_library():
    text = (ROOT / "scripts/verify_matsumoto_push_sym2.py").read_text()
    assert "from huang_hurwitz" not in text and "import sympy" not in text
