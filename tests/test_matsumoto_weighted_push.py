"""Finite hypotheses, arc retention and quantifier/scope rejection tests."""
from copy import deepcopy
import json
from pathlib import Path
import runpy
import pytest

from huang_hurwitz.matsumoto_weighted_push import depth_for_level,leading_tensor,source_word

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT/"scripts/verify_matsumoto_weighted_push.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT/"search/matsumoto_weighted_push_filtration.json").read_text())


def test_independent_weighted_hypotheses(checker,artifact):
    assert checker["verify"](artifact) == {"signed_actual_generators":8,"paired_arc_controls":2,
        "source_leading_depths":8,"operations":19,"scope":"finite hypotheses and conventions; not a formal all-level proof"}


def test_deterministic_producer(artifact):
    assert runpy.run_path(str(ROOT/"scripts/generate_matsumoto_weighted_push.py"))["build"]() == artifact


def test_peripheral_weight_and_arc_are_both_necessary(artifact):
    first = artifact["steps"][0]["output"]
    assert any(first["linear"][4][j] for j in range(4))
    c = artifact["steps"][9]["output"]
    assert c["based_linear"] == [[int(i == j) for j in range(5)] for i in range(5)]
    assert c["inverse_arc_linear"] == [0,0,0,0,-2]
    assert any(c["inverse_arc_linear"])
    # A based-only or mod-two check would lose this genuine control.
    assert not any(x % 2 for x in c["inverse_arc_linear"])


def test_uniform_depth_rule_is_only_an_upper_bound():
    for r in range(1,100):
        assert depth_for_level(r) == 2*r+1 > 2*r


@pytest.mark.parametrize("k",range(1,9))
def test_source_recursion_and_primitive_coordinate(k):
    w = source_word(k)
    assert w.letters and all(abs(x) in (1,2) for x in w.letters)
    assert leading_tensor(k)[(0,)*(k-1)+(1,)] == 1
    assert all(len(m) == k for m in leading_tensor(k))
    if k > 1:
        a = source_word(k-1)
        assert w.letters == checker_word_comm((1,),a.letters)


def checker_word_comm(a,b):
    def inv(w): return tuple(-x for x in reversed(w))
    out = []
    for x in a+b+inv(a)+inv(b):
        if out and out[-1] == -x: out.pop()
        else: out.append(x)
    return tuple(out)


@pytest.mark.parametrize("x",[0,-1,True,1.0,"1"])
def test_bad_level_and_source_depth_rejected(x):
    for f in (depth_for_level,source_word,leading_tensor):
        with pytest.raises(ValueError): f(x)


@pytest.mark.parametrize("kind",["schema","registry","hash","weights","false_depth","sharp_class","fixed_pair",
    "formal","scope","limits","position","operation","flag","missing","peripheral_image","cap",
    "inverse_image","inverse_arc","arc_sign","shift","frame","operator_side","composition_arc","arc_zero",
    "comm_state","dehn_relator","free_pair","omission","source_word","leading_sign","lower_zero",
    "primitive_coefficient","source_depth_bool"])
def test_malformed_hypotheses_and_overclaims_rejected(checker,artifact,kind):
    d = deepcopy(artifact)
    q,law,c,dehn,w = d["steps"][0],d["steps"][8],d["steps"][9],d["steps"][10],d["steps"][12]
    if kind == "schema": d["schema"] += "-bad"
    elif kind == "registry": d["relation_registry"] = "unregistered"
    elif kind == "hash": d["inputs"]["matsumoto_two_boundary_stabilizer.json"] = "0"*64
    elif kind == "weights": d["fiber_weights"] = [1,1,1,1,1]
    elif kind == "false_depth": d["depth_rule"]["killed_source_depth"] = "r+1"
    elif kind == "sharp_class": d["depth_rule"]["class_exact"] = d["depth_rule"].pop("class_upper_bound")
    elif kind == "fixed_pair": d["witness_recipe"]["level_depth"] = "one fixed k for all r"
    elif kind == "formal": d["claim_levels"]["all_level_bound_and_geometry"] = "formal"
    elif kind == "scope": d["scope"] = "All geometric section classes formally classified"
    elif kind == "limits": d["not_claimed"] = []
    elif kind == "position": q["position"] = False
    elif kind == "operation": q["operation"] = "unnamed-simplification"
    elif kind == "flag": q["checker"] = False
    elif kind == "missing": d["steps"].pop()
    elif kind == "peripheral_image": q["output"]["full_state"]["images"][4] = [4]
    elif kind == "cap": q["output"]["capped_images"][0] = [2]
    elif kind == "inverse_image": q["output"]["full_state"]["inverse_images"][0].append(1)
    elif kind == "inverse_arc": q["output"]["inverse_arc"].append(1)
    elif kind == "arc_sign": q["output"]["inverse_arc_weight_one"][0] *= -1
    elif kind == "shift": q["output"]["based_shift_lower_bound"] = 2
    elif kind == "frame": q["input"]["connecting_arc"] = "reframed"
    elif kind == "operator_side": law["input"]["operator"] = "S_(A,a)(f)=A(f)*a"
    elif kind == "composition_arc": law["output"]["inverse_arc"].append(1)
    elif kind == "arc_zero": c["output"]["inverse_arc_linear"][-1] += 2
    elif kind == "comm_state": c["output"]["full_state"]["arc_image_prefix"] = []
    elif kind == "dehn_relator": dehn["input"]["surface_relator"][0] *= -1
    elif kind == "free_pair": dehn["input"]["source_pair"] = [1,5]
    elif kind == "omission": dehn["output"]["every_length_five_window_uses_omitted_generator"] = False
    elif kind == "source_word": w["output"]["source_word"][0] *= -1
    elif kind == "leading_sign": w["output"]["leading_terms"][0]["coefficient"] *= -1
    elif kind == "lower_zero": w["output"]["lower_terms_zero"] = False
    elif kind == "primitive_coefficient": w["output"]["primitive_coefficient"] = 2
    else: w["input"]["source_depth"] = True
    with pytest.raises(ValueError): checker["verify"](d)


def test_independent_checker_has_no_project_or_producer_import():
    text = (ROOT/"scripts/verify_matsumoto_weighted_push.py").read_text()
    assert "from huang_hurwitz" not in text and "import sympy" not in text
    assert "generate_matsumoto" not in text
