"""Finite source/forgetting controls, not a proof of infinite geometric rank."""
from copy import deepcopy
import json
from pathlib import Path
import runpy
import pytest

ROOT=Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT/"scripts/verify_matsumoto_absorbed_push.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT/"search/matsumoto_absorbed_push_geometry.json").read_text())


def test_independent_finite_controls(checker,artifact):
    assert checker["verify"](artifact)=={"even_cover_generators":9,"framed_peripherals":6,
        "boundary_exponent":-2,"registered_operations":18,
        "scope":"finite actual source controls; ordinary infinite-rank/geometry proof separate"}


def test_producer_is_deterministic(artifact):
    assert runpy.run_path(str(ROOT/"scripts/generate_matsumoto_absorbed_push.py"))["build"]()==artifact


def test_all_nine_even_generators_are_actual_forgetting_controls(artifact):
    rows=artifact["steps"][:9]
    assert [r["input"]["basis_index"] for r in rows]==list(range(1,10))
    assert all(r["output"]["closed_inner_residuals"]==[[],[],[],[]] for r in rows)
    assert rows[0]["output"]["surface_loop"]==[]


@pytest.mark.parametrize("i",range(6))
def test_each_peripheral_keeps_both_full_actions_and_framing(artifact,i):
    row=artifact["steps"][9+i]
    assert row["input"]["boundary_exponent"]==-2
    assert row["output"]["first_cap_images"]==[[1],[2],[3],[4]]
    for name in ("full_state","push_state"):
        assert set(row["output"][name])=={"images","inverse_images","arc_image_prefix"}
    assert row["output"]["source_push_word"]


def test_filling_retains_the_nonabelian_surface_relator(artifact):
    row=artifact["steps"][15]["output"]
    assert row["reduced_relators"][:5]==[[],[],[],[],[]]
    assert row["remaining_surface_relator"]==[4,-3,2,-1,-4,3,-2,1]
    assert row["relator_in_handles"]==[-4,3,-2,1,4,-3,2,-1]


def test_the_homology_kernel_is_strictly_too_large(artifact):
    row=artifact["steps"][17]["output"]
    assert row["epsilon"]==[0]*5
    assert row["closed_Dehn_reduced"]
    assert row["nonabelian_filling_nontrivial"] is True


@pytest.mark.parametrize("kind",["schema","registry","hash","formal","scope","limits","finite_basis","extra",
    "position_bool","position_range","unknown_operation","false_flag","missing","basis_bool","sphere_loop",
    "braid_word","surface_loop","sphere_images","peripheral_sphere","marked_images","residual","epsilon","frame","conjugator","source_word",
    "arc","inverse","capping","schreier","peripheral_fill","elimination","relator","early_relator",
    "basis_inverse","handle_relator","unit_exponent","unit_images","false_homology","lost_nonabelian","false_negative"])
def test_malformed_states_maps_and_overclaims_are_rejected(checker,artifact,kind):
    d=deepcopy(artifact)
    g,p,f,u,n=(d["steps"][i] for i in (1,9,15,16,17))
    if kind=="schema": d["schema"]+="-bad"
    elif kind=="registry": d["relation_registry"]="unregistered"
    elif kind=="hash": d["inputs"]["matsumoto_peripheral.json"]="0"*64
    elif kind=="formal": d["claim_levels"]["absorbed_subgroup_geometry"]="formal"
    elif kind=="scope": d["scope"]="All sections formally classified"
    elif kind=="limits": d["not_claimed"]=[]
    elif kind=="finite_basis": d["not_claimed"][0]="Six words are a complete group basis"
    elif kind=="extra": d["canonical_without_choices"]=True
    elif kind=="position_bool": g["position"]=True
    elif kind=="position_range": g["position"]=18
    elif kind=="unknown_operation": g["operation"]="unnamed-identification"
    elif kind=="false_flag": g["checker"]=False
    elif kind=="missing": d["steps"].pop()
    elif kind=="basis_bool": g["input"]["basis_index"]=True
    elif kind=="sphere_loop": g["input"]["sphere_loop"][0]*=-1
    elif kind=="braid_word": g["input"]["braid_word"].append(1)
    elif kind=="surface_loop": g["output"]["surface_loop"].append(1)
    elif kind=="sphere_images": g["output"]["based_sphere_images"][0].append(1)
    elif kind=="peripheral_sphere": p["output"]["based_sphere_images"][0].append(1)
    elif kind=="marked_images": g["output"]["marked_images"][0].append(1)
    elif kind=="residual": g["output"]["closed_inner_residuals"][0]=[1]
    elif kind=="epsilon": g["output"]["epsilon"][0]+=1
    elif kind=="frame": p["input"]["boundary_exponent"]=0
    elif kind=="conjugator": p["input"]["source_conjugator"][0]*=-1
    elif kind=="source_word": p["output"]["source_push_word"][0]*=-1
    elif kind=="arc": p["output"]["full_state"]["arc_image_prefix"]=[]
    elif kind=="inverse": p["output"]["push_state"]["inverse_images"][0].append(1)
    elif kind=="capping": p["output"]["first_cap_images"][0]=[2]
    elif kind=="schreier": p["output"]["schreier_word"][0]*=-1
    elif kind=="peripheral_fill": p["output"]["filled_surface_loop"]=[1]
    elif kind=="elimination": f["input"]["elimination"][0]=[1]
    elif kind=="relator": f["output"]["remaining_surface_relator"]=[]
    elif kind=="early_relator": f["output"]["reduced_relators"][0]=[1]
    elif kind=="basis_inverse": f["output"]["handles_in_remaining_basis"][0].append(1)
    elif kind=="handle_relator": f["output"]["relator_in_handles"][0]*=-1
    elif kind=="unit_exponent": u["output"]["positive_unit_exponent"]=2
    elif kind=="unit_images": u["output"]["first_cap_images"]=[[1],[2],[3],[4]]
    elif kind=="false_homology": n["output"]["epsilon"][0]=1
    elif kind=="lost_nonabelian": n["output"]["closed_Dehn_reduced"]=[]
    else: n["output"]["nonabelian_filling_nontrivial"]=False
    with pytest.raises(ValueError): checker["verify"](d)


def test_checker_has_no_project_or_producer_imports():
    text=(ROOT/"scripts/verify_matsumoto_absorbed_push.py").read_text()
    assert "from huang_hurwitz" not in text and "generate_matsumoto" not in text
    assert "import sympy" not in text
