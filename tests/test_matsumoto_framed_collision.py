from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.class_two_groupoid import (
    GroupoidTwo,IDENTITY,encode_groupoid,fold,ia_coordinates,from_ia_coordinates,logarithm)
from huang_hurwitz.class_two_outer import EYE,ZERO,encode
from huang_hurwitz.free_group import FreeWord
from huang_hurwitz.matsumoto_framed_collision import audit,verify
from huang_hurwitz.matsumoto_zero_sector import source_words
from huang_hurwitz.two_boundary_groupoid import (
    raw_generator,raw_word,extension_generator,push_basis,positive_boundary_twists,old_action)

ROOT=Path(__file__).resolve().parents[1]
INDEPENDENT=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_framed_collision.py"))


def test_stored_framed_collision_and_both_lattice_containments():
    data=audit()
    assert json.loads((ROOT/"search/matsumoto_framed_collision.json").read_text())==data
    verify(data)
    assert INDEPENDENT["verify"](data)=={
        "framed_steps":225,"kernel_ranks":[4,4],"origin_vectors":[29,29],
        "boundary_units":2,"transport_determinant":1,"claim":"framed subgroup images only"}


def test_unit_frames_are_distinct_and_source_saturates_only_the_based_unit():
    a,b=[encode_groupoid(g) for g in positive_boundary_twists()]
    assert a!=b and a!=IDENTITY and b!=IDENTITY
    assert a.outer()==b.outer()==IDENTITY.outer()
    assert b.linear==EYE and b.based_IA==ZERO
    source=[encode_groupoid(raw_word(w)) for w in source_words()]
    product=fold((1,2,3,4)*2,source)
    assert product==a.compose(b)
    assert (product.linear,product.based_IA)==(a.linear,a.based_IA)
    assert product.inverse_arc!=a.inverse_arc
    assert all(s.preserves_boundaries() for s in (a,b,product))


@pytest.mark.parametrize("left,right",[(1,3),(3,6),(6,7),(7,10),(-6,12),(14,-1)])
def test_full_geometric_composition_and_projection(left,right):
    primitives=tuple(raw_generator(i) for i in range(1,6))+push_basis()+tuple(extension_generator(i) for i in range(1,6))
    get=lambda x:primitives[abs(x)-1] if x>0 else primitives[-x-1].inverse()
    l,r=get(left),get(right)
    value=encode_groupoid(l).compose(encode_groupoid(r))
    assert value==encode_groupoid(l.compose(r))
    assert value.outer()==encode(old_action(l.compose(r)))
    assert value.compose(value.inverse())==IDENTITY


@pytest.mark.parametrize("location",[0,4,18,39,40,41,50])
def test_intrinsic_IA_coordinates_are_integral_and_additive(location):
    a=[0]*51;a[location]=1
    b=[0]*51;b[(location+3)%51]=-2
    left,right=from_ia_coordinates(a),from_ia_coordinates(b)
    assert ia_coordinates(left)==tuple(a)
    assert left.preserves_boundaries() and right.preserves_boundaries()
    assert ia_coordinates(left.compose(right))==tuple(x+y for x,y in zip(a,b))
    assert left.compose(right)==right.compose(left)
    assert left.compose(left.inverse())==IDENTITY


@pytest.mark.parametrize("bad",[[0]*50,[0]*52,[True]+[0]*50,[0.0]+[0]*50,[Fraction(1,2)]+[0]*50])
def test_bad_IA_coordinates_are_hard_errors(bad):
    with pytest.raises(ValueError):from_ia_coordinates(bad)


@pytest.mark.parametrize("bad",[6,-6])
def test_unknown_free_letters_are_not_silently_dropped(bad):
    with pytest.raises(ValueError):logarithm(FreeWord.generator(abs(bad)) if bad>0 else FreeWord.generator(abs(bad)).inverse())


@pytest.mark.parametrize("bad",[True,1.0])
def test_inexact_or_boolean_state_coordinates_are_rejected(bad):
    l=[list(row) for row in EYE];l[0][0]=bad
    with pytest.raises(ValueError):GroupoidTwo(tuple(tuple(row) for row in l),ZERO,IDENTITY.inverse_arc)


def test_truncated_compatibility_is_not_geometric_realizability():
    bad=from_ia_coordinates([0]*41+[1]+[0]*9)
    assert bad.preserves_boundaries() and bad.outer()==IDENTITY.outer() and bad!=IDENTITY
    tensor=audit()["degree_three_injection"]
    assert tensor["determinant"]==1
    assert any(row[0] for row in tensor["minor"])
    assert "unrestricted abstract truncated model" in audit()["not_claimed"][1]


def test_full_kernel_bases_are_not_claimed_primitive_from_nonunit_minors():
    data=audit()
    assert [m["minor_determinant"] for m in data["modules"]]==[4,16]
    assert [len(m["origins"]) for m in data["modules"]]==[29,29]
    assert [r["coordinates"] for r in data["source_residual_memberships"]]==[[0,0,0,0],[82,-81,79,-78],[7,-7,5,-4]]
    assert data["kernel_transport"]["determinant"]==1
    assert "not Hurwitz moves" in data["scope"]


def test_caller_cannot_mutate_the_cached_data():
    data=audit();data["framed_steps"].clear()
    assert len(audit()["framed_steps"])==225


@pytest.mark.parametrize("field",[
    "schema","registry","hash","arc_convention","primitive","unit_arc","unit_IA","diagonal","saturation",
    "tensor_rows","tensor_minor","tensor_det","spurious_state","spurious_reason","source_word",
    "basis","basis_expression","basis_type","pivot","minor","origin","origin_coordinates","action",
    "diagonal_coords","outer_rank","word","operation","position","letter","input_arc","output_IA","checker",
    "endpoint","transport","inverse","det","source_residual","membership","theorem","scope","claim","boolean","unknown"])
def test_corrupted_framed_proofs_are_rejected_by_both_checkers(field):
    data=deepcopy(audit());m=data["modules"][0];step=data["framed_steps"][2]
    if field=="schema":data["schema"]="unknown"
    elif field=="registry":data["relation_registry"]="unknown"
    elif field=="hash":data["inputs"]["matsumoto_class_two_collision.json"]="0"*64
    elif field=="arc_convention":data["coordinate_conventions"]["arc"]="discarded"
    elif field=="primitive":data["geometric_primitives"][0]["state"]["linear"][0][0]+=1
    elif field=="unit_arc":data["boundary_units"][1]["inverse_arc"]["homology"][0]+=1
    elif field=="unit_IA":data["boundary_units"][0]["based_IA"][0][0]=[100,1]
    elif field=="diagonal":data["diagonal_IA_vector"][0]+=1
    elif field=="saturation":data["based_unit_saturation"]=False
    elif field=="tensor_rows":data["degree_three_injection"]["rows"]=[0]*10
    elif field=="tensor_minor":data["degree_three_injection"]["minor"][0][0]+=1
    elif field=="tensor_det":data["degree_three_injection"]["determinant"]=0
    elif field=="spurious_state":data["nonprolongable_control"]["state"]["inverse_arc"]["central"][0]=[0,1]
    elif field=="spurious_reason":data["nonprolongable_control"]["reason"]="An actual mapping class."
    elif field=="source_word":data["source_normalization_words"][1]=[]
    elif field=="basis":m["basis"][0][0]+=1
    elif field=="basis_expression":m["basis_from_origins"][0][0]+=1
    elif field=="basis_type":m["basis"][0][0]=True
    elif field=="pivot":m["pivot_rows"]=[0]*4
    elif field=="minor":m["minor_determinant"]=1
    elif field=="origin":m["origins"][0]["vector"][0]+=1
    elif field=="origin_coordinates":m["origin_coordinates"][0][0]+=1
    elif field=="action":m["generator_actions"][0]["matrix"][0][0]+=1
    elif field=="diagonal_coords":m["diagonal_coordinates"][0]+=1
    elif field=="outer_rank":m["outer_rank_witness"]["determinant"]=0
    elif field=="word":data["geometric_word"][0]=0
    elif field=="operation":step["operation"]="Hurwitz"
    elif field=="position":step["position"]=-1
    elif field=="letter":step["letter"]=100
    elif field=="input_arc":step["input"]["inverse_arc"]["central"][0]=[100,1]
    elif field=="output_IA":step["output"]["based_IA"][0][0]=[100,1]
    elif field=="checker":step["checker"]=False
    elif field=="endpoint":data["final_state"]["inverse_arc"]["homology"][0]+=1
    elif field=="transport":data["kernel_transport"]["matrix"][0][0]+=1
    elif field=="inverse":data["kernel_transport"]["inverse"][0][0]+=1
    elif field=="det":data["kernel_transport"]["determinant"]=2
    elif field=="source_residual":data["source_residual_memberships"][1]["vector"][0]+=1
    elif field=="membership":data["source_residual_memberships"][1]["coordinates"][0]+=1
    elif field=="theorem":data["theorem"]="The sectioned fibrations are isomorphic."
    elif field=="scope":data["scope"]="All abstract truncated states are geometric."
    elif field=="claim":data["claim_levels"]["actual_image_kernel_and_whole_subgroups"]="formal"
    elif field=="boolean":data["degree_three_injection"]["determinant"]=True
    else:data["unknown"]=True
    with pytest.raises(ValueError):verify(data)
    with pytest.raises(ValueError):INDEPENDENT["verify"](data)
