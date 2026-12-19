from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.finite_magnus_groupoid import (
    IDENTITY,augmentation_product,bits,complete_group,compose,decode,
    inverse_from_dict,lower,right_error,
)
from huang_hurwitz.matsumoto_finite_three import audit,verify,correction_word
from huang_hurwitz.class_three_groupoid import GroupoidThree

ROOT=Path(__file__).resolve().parents[1]
INDEPENDENT=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_finite_three.py"))
SOURCE=json.loads((ROOT/"search/matsumoto_degree_three.json").read_text())


def test_complete_finite_groups_and_actual_corrector_match_independent_matrix_model():
    data=audit()
    assert data==json.loads((ROOT/"search/matsumoto_finite_three.json").read_text())
    verify(data)
    assert INDEPENDENT["verify"](data)=={
        "quotient_orders":[4096,4096],"kernel_ranks":[26,26],"image_orders":[2**38,2**38],
        "schreier_edges":131072,"actual_correction_letters":30,"bidirectional_memberships":16}
    assert len(correction_word())==30 and len(data["corrected_geometric_word"])==255
    assert data["correction"]["integral_framed_class_two_identity"] is True
    for d in data["comparisons"][0]["directions"]:
        assert [r["member"] for r in d["generator_memberships"]]==[False,False,False,True,False,False,False,True]
    assert all(r["member"] for d in data["comparisons"][1]["directions"] for r in d["generator_memberships"])


def test_all_primitive_binary_operators_agree_in_six_faithful_columns():
    I=INDEPENDENT["I"]
    for row in SOURCE["primitives"]:
        a,c=decode(row["state"])
        expected=(1|(c<<1),)+tuple((w^augmentation_product(c,w))<<1 for w in a)
        matrix=INDEPENDENT["operator"](tuple(tuple(w) for w in row["old_images"]),tuple(row["old_inverse_arc"]))
        assert matrix[:6]==expected
        assert compose((a,c),inverse_from_dict(row["state"]))==IDENTITY


@pytest.mark.parametrize("i,j",[(0,2),(2,5),(5,6),(6,9),(13,0)])
def test_finite_composition_is_reduction_of_integral_action(i,j):
    def integer(row):
        return GroupoidThree(tuple(tuple(w) for w in row["images"]),tuple(tuple(w) for w in row["inverse_images"]),tuple(row["inverse_arc"]))
    a,b=(SOURCE["primitives"][k]["state"] for k in (i,j))
    assert compose(decode(a),decode(b))==decode(integer(a).compose(integer(b)).as_dict())


@pytest.mark.parametrize("index",[0,5,6,10,13])
def test_schreier_order_matches_literal_enumeration_for_small_cyclic_groups(index):
    row=SOURCE["primitives"][index]["state"]
    a,ai=decode(row),inverse_from_dict(row)
    seen={IDENTITY};value=compose(IDENTITY,a)
    while value not in seen:
        assert len(seen)<128
        seen.add(value);value=compose(value,a)
    assert value==IDENTITY
    group=complete_group((a,ai),max_states=128)
    assert len(seen)==len(group["representatives"])*(1<<len(group["basis"]))


def test_source_separator_is_visible_in_the_top_kernel():
    c=decode(SOURCE["source_states"][3])
    assert lower(c)==lower(IDENTITY) and c!=IDENTITY
    group=complete_group((c,c))
    assert len(group["representatives"])==1 and len(group["basis"])==1 and group["edges"]==2


@pytest.mark.parametrize("cap",[0,-1,True,1.0])
def test_invalid_caps_are_hard_errors(cap):
    with pytest.raises(ValueError):complete_group((IDENTITY,),max_states=cap)


def test_state_cap_never_returns_an_incomplete_group_order():
    a=decode(SOURCE["primitives"][0]["state"])
    with pytest.raises(ValueError,match="no complete group-order"):
        complete_group((a,),max_states=1)
    with pytest.raises(ValueError):complete_group(())
    with pytest.raises(ValueError):right_error(a,IDENTITY)


@pytest.mark.parametrize("bad",[[0]*154,[0]*156,[True]+[0]*154,[1.0]+[0]*154])
def test_bad_source_coordinates_are_not_silently_reduced(bad):
    with pytest.raises(ValueError):bits(bad)


def test_independent_verifier_accepts_another_valid_basis_not_just_producer_bytes():
    data=audit()
    data["groups"][0]["kernel_basis"][0]^=data["groups"][0]["kernel_basis"][1]
    with pytest.raises(ValueError):verify(data)
    assert INDEPENDENT["verify"](data)["kernel_ranks"]==[26,26]


def test_callers_cannot_mutate_cached_discovery_results():
    data=audit();data["correction"]["actual_word"].clear()
    assert len(audit()["correction"]["actual_word"])==30


@pytest.mark.parametrize("kind",[
    "schema","registry","hash","representation","order","rank","lower_order","edges","edge_digest",
    "basis","dependent_basis","boolean_basis","negative_basis","state_cap","cap_reached","pruning",
    "correction_word","integer_identity","formula","old_word","corrected_word","membership",
    "coset_index","kernel_error","direction","claim","scope","not_claimed","unknown",
])
def test_malformed_finite_audits_are_rejected_by_both_checkers(kind):
    data=deepcopy(audit());g=data["groups"][0];row=data["comparisons"][1]["directions"][0]["generator_memberships"][0]
    if kind=="schema":data["schema"]="unknown"
    elif kind=="registry":data["relation_registry"]="unknown"
    elif kind=="hash":data["input_sha256"]="0"*64
    elif kind=="representation":data["representation"]="integral class-three classification"
    elif kind=="order":g["image_order"]+=1
    elif kind=="rank":g["kernel_rank"]+=1
    elif kind=="lower_order":g["quotient_order"]-=1
    elif kind=="edges":g["signed_edges"]-=1
    elif kind=="edge_digest":g["edge_digest"]="0"*64
    elif kind=="basis":g["kernel_basis"][0]=1<<749
    elif kind=="dependent_basis":g["kernel_basis"][0]=g["kernel_basis"][1]
    elif kind=="boolean_basis":g["kernel_basis"][0]=True
    elif kind=="negative_basis":g["kernel_basis"][0]=-1
    elif kind=="state_cap":g["enumeration"]["state_cap"]=4096
    elif kind=="cap_reached":g["enumeration"]["cap_reached"]=True
    elif kind=="pruning":g["enumeration"]["pruning"]="beam width 10"
    elif kind=="correction_word":data["correction"]["actual_word"][0]=0
    elif kind=="integer_identity":data["correction"]["integral_framed_class_two_identity"]=False
    elif kind=="formula":data["correction"]["formula"]="abstract formal tensor"
    elif kind=="old_word":data["old_geometric_word"][0]=0
    elif kind=="corrected_word":data["corrected_geometric_word"]=[]
    elif kind=="membership":row["member"]=False
    elif kind=="coset_index":row["quotient_index"]=-1
    elif kind=="kernel_error":row["right_kernel_error"]^=1
    elif kind=="direction":data["comparisons"][1]["directions"][0]["target"]=0
    elif kind=="claim":data["claim_levels"]["complete_finite_images_and_actual_conjugator"]="formal"
    elif kind=="scope":data["scope"]="Hurwitz equivalence proved"
    elif kind=="not_claimed":data["not_claimed"]=[]
    else:data["unknown"]=True
    with pytest.raises(ValueError):verify(data)
    with pytest.raises(ValueError):INDEPENDENT["verify"](data)
