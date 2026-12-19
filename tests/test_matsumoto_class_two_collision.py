from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.class_two_outer import EYE,action,inverse,multiply,subtract
from huang_hurwitz.matsumoto_class_two_collision import audit,verify

ROOT=Path(__file__).resolve().parents[1]
INDEPENDENT=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_class_two_collision.py"))


def test_actual_word_and_whole_subgroup_conditions_are_independently_replayed():
    data=audit()
    assert json.loads((ROOT/"search/matsumoto_class_two_collision.json").read_text())==data
    verify(data)
    assert INDEPENDENT["verify"](data)=={
        "geometric_primitives":14,"representation_steps":225,
        "normalizer_directions":6,"module_determinant":1,"claim":"subgroup images only"}


def test_positive_normalization_proves_both_inclusions():
    rows=audit()["source_normalization"]
    assert {(r["conjugator_sign"],r["source_index"]) for r in rows}=={(s,i) for s in (1,-1) for i in range(3)}
    assert [len(r["steps"]) for r in rows]==[11,93,16,11,11,36]


def test_full_kernel_transport_and_all_affine_displacements_are_integral():
    data=audit()
    matrix=data["module_transport"]["matrix"]
    inverse_matrix=data["module_transport"]["inverse"]
    assert INDEPENDENT["HELP"]["determinant"](matrix)==1
    assert INDEPENDENT["mul"](matrix,inverse_matrix)==[[int(i==j) for j in range(3)] for i in range(3)]
    assert [r["coordinates"] for r in data["source_affine_membership"]]==[[0,0,0],[-1,0,0],[0,-1,0]]


def test_new_conjugator_is_not_a_prescribed_Q_power():
    l=audit()["final_state"]["linear"]
    assert l[1][0]!=0
    assert multiply(l,inverse(l))==EYE
    assert "original mixed factorizations" in audit()["not_claimed"][0]
    assert "ordered tuples even in this quotient" in audit()["not_claimed"][1]


def test_representation_log_is_not_mislabeled_as_elementary_hurwitz():
    data=audit()
    assert len(data["geometric_word"])==225
    assert len(data["generator_states"])==14
    assert {r["operation"] for r in data["representation_steps"]}=={"right-geometric-representation-compose"}
    assert "not a Hurwitz path" in data["scope"]


def test_cached_result_is_not_mutated_by_a_caller():
    data=audit();data["representation_steps"].clear()
    assert len(audit()["representation_steps"])==225


@pytest.mark.parametrize("field",[
    "schema","registry","hash","alphabet","primitive","word","operation","position","letter",
    "input","output","checker","endpoint_L","endpoint_T","norm_sign","norm_source","norm_word",
    "norm_position","norm_input","norm_endpoint","module_matrix","module_inverse","module_det",
    "module_image","affine_translation","affine_coordinates","theorem","claim","scope","boolean","unknown"])
def test_corrupted_positive_certificate_is_rejected_by_both_implementations(field):
    data=deepcopy(audit());step=data["representation_steps"][2];norm=data["source_normalization"][1]
    if field=="schema":data["schema"]="unknown"
    elif field=="registry":data["relation_registry"]="unknown"
    elif field=="hash":data["inputs"]["matsumoto_integral_transport.json"]="0"*64
    elif field=="alphabet":data["geometric_alphabet"]["1-5"]="arbitrary matrices"
    elif field=="primitive":data["generator_states"][0]["linear"][0][0]+=1
    elif field=="word":data["geometric_word"][0]=999
    elif field=="operation":step["operation"]="Hurwitz"
    elif field=="position":step["position"]=-1
    elif field=="letter":step["letter"]=0
    elif field=="input":step["input"]["linear"][0][0]+=1
    elif field=="output":step["output"]["outer_IA"][0][0]=[100,1]
    elif field=="checker":step["checker"]=False
    elif field=="endpoint_L":data["final_state"]["linear"][0][0]+=1
    elif field=="endpoint_T":data["final_state"]["outer_IA"][0][0]=[100,1]
    elif field=="norm_sign":norm["conjugator_sign"]=0
    elif field=="norm_source":norm["source_index"]=100
    elif field=="norm_word":norm["source_word"]=[]
    elif field=="norm_position":norm["steps"][0]["position"]=100
    elif field=="norm_input":norm["steps"][0]["input"][0][0]=0
    elif field=="norm_endpoint":norm["target"][0][0]+=1
    elif field=="module_matrix":data["module_transport"]["matrix"][0][0]+=1
    elif field=="module_inverse":data["module_transport"]["inverse"][0][0]+=1
    elif field=="module_det":data["module_transport"]["determinant"]=2
    elif field=="module_image":data["module_transport"]["basis_images"][0][0][0]+=1
    elif field=="affine_translation":data["source_affine_membership"][1]["translation"][0][0]+=1
    elif field=="affine_coordinates":data["source_affine_membership"][1]["coordinates"][0]=0
    elif field=="theorem":data["theorem"]="The fibrations are isomorphic."
    elif field=="claim":data["claim_levels"]["whole_image_conjugacy"]="formal"
    elif field=="scope":data["scope"]="A Hurwitz certificate."
    elif field=="boolean":data["module_transport"]["determinant"]=True
    else:data["unknown"]=True
    with pytest.raises(ValueError):verify(data)
    with pytest.raises(ValueError):INDEPENDENT["verify"](data)
