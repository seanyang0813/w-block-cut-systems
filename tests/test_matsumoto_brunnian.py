"""Actual marked deck/source controls; no formal infinite-basis claim."""
from copy import deepcopy
import json
from pathlib import Path
import runpy
import pytest

from huang_hurwitz.matsumoto_brunnian import brunnian_transport,brunnian_involution,deck_conjugate,deck_data,_power
from huang_hurwitz.matsumoto_two_boundary_stabilizer import symmetric_mod_framing
from huang_hurwitz.two_boundary_groupoid import B,raw_generator,positive_boundary_twists
from huang_hurwitz.free_group import FreeWord

ROOT=Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker(): return runpy.run_path(str(ROOT/"scripts/verify_matsumoto_brunnian.py"))


@pytest.fixture(scope="module")
def artifact(): return json.loads((ROOT/"search/matsumoto_brunnian_involution.json").read_text())


def test_independent_actual_source_controls(checker,artifact):
    assert checker["verify"](artifact)=={"raw_signed_generators":10,"swapped_boundary_units":2,"Brunnian_sources":4,
        "registered_operations":23,"scope":"finite full source controls; arbitrary-rank theorem and geometry external"}


def test_deterministic_generator(artifact):
    assert runpy.run_path(str(ROOT/"scripts/generate_matsumoto_brunnian.py"))["build"]()==artifact


@pytest.mark.parametrize("x",[1,-1,2,-2,3,-3,4,-4,5,-5])
def test_signed_raw_deck_centrality(x):
    g=raw_generator(x)
    assert deck_conjugate(g)==g


def test_the_deck_swaps_boundary_units_not_their_squares():
    p,m=positive_boundary_twists()
    assert deck_conjugate(p)==m and deck_conjugate(m)==p


def test_based_delta_is_not_an_involution_without_the_arc():
    _,delta,ell=deck_data()
    assert delta.compose(delta).images!=tuple(FreeWord((i,)) for i in range(1,6))
    assert delta.apply(ell)==ell


@pytest.mark.parametrize("i",range(4))
def test_source_involution_and_exact_frame_return(artifact,i):
    row=artifact["steps"][13+i]
    w=tuple(row["input"]["source_word"])
    a=brunnian_transport(w);b=brunnian_transport(a.image.letters)
    assert b.image.letters==w
    assert b.first_exponent==-a.second_exponent
    assert b.second_exponent==-a.first_exponent
    assert (a.image.letters==w)==symmetric_mod_framing(a.source_state)


def test_B_needs_both_framing_corrections():
    r=brunnian_transport(B.letters)
    assert r.image==B
    assert (r.first_exponent,r.second_exponent)==(-2,2)
    assert r.deck_state!=r.source_state
    with pytest.raises(ValueError): r.deck_state.push_loop()


def test_nonfixed_Brunnian_and_larger_source_boundary(artifact):
    t=artifact["steps"][15]
    assert t["output"]["fixed_source_word"] is False
    assert t["output"]["image_word"]!=t["input"]["source_word"]
    row=artifact["steps"][-1]["output"]
    assert any(row["conjugator_closed_homology"])
    assert row["conjugator_is_Brunnian"] is False
    assert row["conjugated_word_absorbed"] is True


def test_recorded_source_powers_are_freely_reduced(checker,artifact):
    for row in artifact["steps"][18:22]:
        for key in ("source_power","image_power"):
            w=tuple(row["output"][key])
            assert checker["red"](w)==w


@pytest.mark.parametrize("w",[(1,),(2,),(1,2),(1,2,-1,-2)])
def test_non_Brunnian_words_are_not_in_the_involution_domain(w):
    with pytest.raises(ValueError): brunnian_involution(w)


@pytest.mark.parametrize("x",[True,1.0,0,5,-5,"1"])
def test_invalid_source_letters_rejected_before_cache_aliasing(x):
    brunnian_involution(B.letters)
    bad=(x,)+B.letters[1:]
    with pytest.raises(ValueError): brunnian_transport(bad)


@pytest.mark.parametrize("x",[True,1.0,"1"])
def test_boundary_power_types_are_strict(x):
    with pytest.raises(ValueError): _power(positive_boundary_twists()[0],x)


@pytest.mark.parametrize("kind",["schema","registry","hash","pdf","pdf_scope","formal","scope","limits","basis_claim",
    "extra","position_bool","position_range","operation","flag","missing","old_deck","delta","arc_square",
    "delta_square","boundary_image","raw_inverse","raw_arc","unit_swap","source_input","deck_state","normalized",
    "image_state","image_word","first_frame","second_frame","twice_word","twice_frame","fixed_word","fixed_outer",
    "composition","power_exponent","power_word","power_flag","domain","closed_homology","absorbed_flag"])
def test_corrupt_transport_and_strengthened_theorems_rejected(checker,artifact,kind):
    d=deepcopy(artifact)
    a,r,u,b,t,c,p,n=(d["steps"][i] for i in (0,1,11,14,15,17,20,22))
    if kind=="schema": d["schema"]+="-bad"
    elif kind=="registry": d["relation_registry"]="unnamed"
    elif kind=="hash": d["inputs"]["matsumoto_absorbed_push_geometry.json"]="0"*64
    elif kind=="pdf": d["external_input"]["sha256"]="0"*64
    elif kind=="pdf_scope": d["external_input"]["scope"]="canonical infinite basis computed by Lean"
    elif kind=="formal": d["claim_levels"]["free_factor_application"]="formal"
    elif kind=="scope": d["scope"]="All second sections classified"
    elif kind=="limits": d["not_claimed"]=[]
    elif kind=="basis_claim": d["not_claimed"][0]="The computed canonical basis"
    elif kind=="extra": d["complement_rank"]=4
    elif kind=="position_bool": r["position"]=True
    elif kind=="position_range": r["position"]=23
    elif kind=="operation": r["operation"]="closed-equality-shortcut"
    elif kind=="flag": r["checker"]=False
    elif kind=="missing": d["steps"].pop()
    elif kind=="old_deck": a["input"]["old_deck_images"][0]=[1]
    elif kind=="delta": a["output"]["delta_images"][0].append(1)
    elif kind=="arc_square": a["input"]["arc_square"]=[]
    elif kind=="delta_square": a["output"]["delta_square_images"][0]=[1]
    elif kind=="boundary_image": a["output"]["first_boundary_image"]=[5]
    elif kind=="raw_inverse": r["output"]["source_state"]["inverse_images"][0].append(1)
    elif kind=="raw_arc": r["output"]["deck_state"]["arc_image_prefix"].append(1)
    elif kind=="unit_swap": u["output"]["deck_state"]=u["output"]["source_state"]
    elif kind=="source_input": b["input"]["source_word"].append(1)
    elif kind=="deck_state": b["output"]["deck_state"]["arc_image_prefix"]=[]
    elif kind=="normalized": b["output"]["normalized_state"]["images"][0].append(1)
    elif kind=="image_state": t["output"]["image_state"]["inverse_images"][0].append(1)
    elif kind=="image_word": t["output"]["image_word"]=t["input"]["source_word"]
    elif kind=="first_frame": b["output"]["first_boundary_exponent"]=0
    elif kind=="second_frame": b["output"]["second_boundary_exponent"]=0
    elif kind=="twice_word": t["output"]["twice_word"]=[]
    elif kind=="twice_frame": t["output"]["twice_first_exponent"]+=1
    elif kind=="fixed_word": t["output"]["fixed_source_word"]=True
    elif kind=="fixed_outer": t["output"]["fixed_outer_deck"]=True
    elif kind=="composition": c["output"]["deck_product_state"]["images"][0].append(1)
    elif kind=="power_exponent": p["input"]["exponent"]=True
    elif kind=="power_word": p["output"]["image_power"].extend([1,-1])
    elif kind=="power_flag": p["output"]["equal"]=True
    elif kind=="domain": n["output"]["conjugator_is_Brunnian"]=True
    elif kind=="closed_homology": n["output"]["conjugator_closed_homology"]=[0]*4
    else: n["output"]["conjugated_word_absorbed"]=False
    with pytest.raises(ValueError): checker["verify"](d)


def test_checker_imports_no_project_or_producer():
    text=(ROOT/"scripts/verify_matsumoto_brunnian.py").read_text()
    assert "from huang_hurwitz" not in text and "generate_matsumoto" not in text
    assert "import sympy" not in text
