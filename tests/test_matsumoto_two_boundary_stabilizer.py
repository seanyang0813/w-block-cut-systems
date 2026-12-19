"""Full-word controls and strict rejection; the geometric proof is ordinary."""
from copy import deepcopy
import json
from pathlib import Path
import runpy
import pytest

from huang_hurwitz.free_group import FreeGroupAutomorphism, FreeWord
from huang_hurwitz.two_boundary_groupoid import B, F, raw_generator
from huang_hurwitz.matsumoto_two_boundary_stabilizer import (
    deck_commutator, inner_conjugator, push_action, push_stabilizes, source_word,
)

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT/"scripts/verify_matsumoto_two_boundary_stabilizer.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT/"search/matsumoto_two_boundary_stabilizer.json").read_text())


def test_independent_full_source_controls(checker,artifact):
    assert checker["verify"](artifact) == {"full_source_operations":15,"nontrivial_closed_control_length":40,
        "signed_source_pushes":4,"scope":"finite full-word controls; ordinary geometry is separate"}


def test_deterministic_source_producer(artifact):
    assert runpy.run_path(str(ROOT/"scripts/generate_matsumoto_two_boundary_stabilizer.py"))["build"]() == artifact


def test_known_based_boundary_push_is_stabilized(artifact):
    assert push_stabilizes(artifact["steps"][0]["input"]["push_word"])
    assert push_stabilizes(B.letters)
    assert push_stabilizes(B.inverse().letters)
    assert push_stabilizes(())


def test_stabilizer_push_intersection_is_not_a_normal_closure():
    a = FreeWord.generator(1)
    w = a*B*a.inverse()
    from huang_hurwitz.pointed_outer import reduce_closed_surface_word
    assert not reduce_closed_surface_word(w).letters
    assert not push_stabilizes(w.letters)
    assert inner_conjugator(deck_commutator(push_action(w.letters))) is None


def test_all_nonzero_cyclic_control_powers_survive_geometric_forgetting(artifact):
    w = FreeWord.from_letters(artifact["steps"][1]["output"]["source_word"])
    for n in (-3,-2,-1,1,2,3):
        base = w if n > 0 else w.inverse()
        assert not push_stabilizes(base.letters*abs(n))
    # The all-n statement uses the checked CYCLIC Dehn condition, not these examples.
    assert len(artifact["steps"][1]["output"]["cyclic_length_five_windows"]) == 40


@pytest.mark.parametrize("i",[1,2,3,4])
def test_simple_push_symmetry_obstruction_is_full_word(i):
    assert not push_stabilizes((i,))
    assert inner_conjugator(deck_commutator(push_action((i,)))) is None


@pytest.mark.parametrize("w",[(),(1,),(1,1,1),(2,1,1),(-3,2,-1,-1)])
def test_inner_test_reconstructs_full_conjugator(w):
    q = FreeWord.from_letters(w)
    a = FreeGroupAutomorphism(tuple(q*x*q.inverse() for x in F))
    assert inner_conjugator(a) == q


@pytest.mark.parametrize("w",[(0,),(5,),(-5,),(True,),(1.0,),("1",)])
def test_push_and_braid_alphabets_are_not_silently_mixed(w):
    with pytest.raises(ValueError): source_word(w)


@pytest.mark.parametrize("kind",["schema","registry","hash","formal","scope","limits","unknown",
    "position","flag","operation","missing","braid_word","push_word","framing","based","arc",
    "source_control","surface_relator","cyclic_window","cubic_even","plane","form","elliptic","cross",
    "word_kind","inner","commutator_even","symmetry"])
def test_malformed_source_and_geometry_scope_rejected(checker,artifact,kind):
    d = deepcopy(artifact)
    a,b,c,t = d["steps"][0],d["steps"][1],d["steps"][2],d["steps"][3]
    if kind == "schema": d["schema"] += "-unknown"
    elif kind == "registry": d["relation_registry"] = "unregistered"
    elif kind == "hash": d["inputs"]["matsumoto_push_contraction.json"] = "0"*64
    elif kind == "formal": d["claim_levels"]["full_stabilizer"] = "formal"
    elif kind == "scope": d["scope"] = "Geometric theorem formally certified by these finite examples"
    elif kind == "limits": d["not_claimed"] = []
    elif kind == "unknown": d["unverified_bridge"] = True
    elif kind == "position": a["position"] = False
    elif kind == "flag": a["checker"] = False
    elif kind == "operation": t["operation"] = "unnamed-simplification"
    elif kind == "missing": d["steps"].pop()
    elif kind == "braid_word": a["input"]["braid_word"][0] = 0
    elif kind == "push_word": a["input"]["push_word"][0] = 5
    elif kind == "framing": a["input"]["second_boundary_exponent"] = 2
    elif kind == "based": a["output"]["braid_state"]["images"][0].append(1)
    elif kind == "arc": a["output"]["push_state"]["arc_image_prefix"].append(1)
    elif kind == "source_control": b["output"]["source_word"][0] *= -1
    elif kind == "surface_relator": b["output"]["surface_relator"] = []
    elif kind == "cyclic_window": b["output"]["cyclic_length_five_windows"][0][0] *= -1
    elif kind == "cubic_even": b["output"]["cubic_left_top"][0] += 2
    elif kind == "plane": c["output"]["c_plane"][0][0] += 1
    elif kind == "form": c["output"]["intersection_form"][0][0] += 1
    elif kind == "elliptic": c["output"]["elliptic_matrix"][0][0] += 1
    elif kind == "cross": c["output"]["cross_form"][0][0] = 2
    elif kind == "word_kind": t["input"]["word_kind"] = "push"
    elif kind == "inner": t["output"]["inner_conjugator"] = [1,1]
    elif kind == "commutator_even": t["output"]["commutator_images"][0].extend((1,1))
    else: t["output"]["symmetric_mod_boundary_twists"] = False
    with pytest.raises(ValueError): checker["verify"](d)


def test_independent_replayer_does_not_import_producer_or_project_model():
    text = (ROOT/"scripts/verify_matsumoto_two_boundary_stabilizer.py").read_text()
    assert "from huang_hurwitz" not in text and "import sympy" not in text
    assert "generate_matsumoto" not in text
