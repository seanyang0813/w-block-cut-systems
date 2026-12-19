from copy import deepcopy
from itertools import product
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.matsumoto_core import reduced_ball,strip_outer_b
from huang_hurwitz.matsumoto_graph import normal_form
from huang_hurwitz.matsumoto_word_classes import (
    alpha_normal_form, class_count, classification_table, fingerprint, lies_in_bd, split_outer_b,
)

ROOT=Path(__file__).resolve().parents[1]
CHECKER=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_word_classes.py"))
REPLAYER=runpy.run_path(str(ROOT/"scripts/replay_matsumoto_words.py"))["replay"]


@pytest.fixture(scope="module")
def table():
    return classification_table()


def test_full_short_word_partition_and_action_formulas_are_independent(table):
    assert CHECKER["verify_table"](table)==(1457,183,2555)


def test_source_relations_planes_and_four_move_action_are_independent():
    data=json.loads((ROOT/"search/matsumoto_word_normalizer.json").read_text())
    assert CHECKER["verify_normalizer"](data)==(8,11)


def test_fingerprint_invariance_under_outer_powers_and_inversion():
    for word in reduced_ball(5):
        inverse=tuple(-a for a in reversed(word))
        assert fingerprint(word)==fingerprint(inverse)
        assert fingerprint((1,1)+word+(-1,))==fingerprint(word)
        assert split_outer_b(word)[1]==strip_outer_b(word)


def test_exact_class_count_formula_against_all_words_through_length_eight():
    words=tuple(reduced_ball(8))
    for n in range(9):
        assert len({fingerprint(w) for w in words if len(w)<=n})==class_count(n)


@pytest.mark.parametrize('value',[True,-1,1.5,'3',None])
def test_invalid_class_count_bound_rejected(value):
    with pytest.raises(ValueError):
        class_count(value)


def test_small_H_multiplier_grid_falsifies_double_coset_rigidity():
    h=[normal_form(())]+[normal_form((a,)) for a in (-5,-3,-2,-1,1,2,3,5)]
    middles=sorted({strip_outer_b(w) for w in reduced_ball(3)}-{()})
    checked=0
    for middle in middles:
        for k in range(-2,3):
            image=alpha_normal_form(middle,k)
            for left,right in product(h,repeat=2):
                output=left.multiply(image).multiply(right)
                if lies_in_bd(output):
                    bd=tuple(a//2 for a in output.to_word())
                    assert strip_outer_b(bd)==middle
                checked+=1
    assert checked==5670


@pytest.mark.parametrize("field",["fingerprint","left_boolean","classes","count","action_boolean","action_word","claim","formula"])
def test_corrupt_census_rejected(table,field):
    data=deepcopy(table)
    if field=="fingerprint":
        data["rows"][1]["fingerprint"]=[]
    elif field=="left_boolean":
        data["rows"][0]["left_b_power"]=False
    elif field=="classes":
        data["classes"][0]["members"].append(0)
    elif field=="count":
        data["counts"]["classes"]+=1
    elif field=="action_boolean":
        data["normalizer_action_grid"][0]["power"]=True
    elif field=='claim':
        data['claim_levels']['all_word_classification']='formal'
    elif field=='formula':
        data['class_count_formula']='incorrect'
    else:
        next(row for row in data["normalizer_action_grid"] if row["normal_form"]["syllables"])["normal_form"]["syllables"][0]["word"][0]=True
    with pytest.raises(ValueError):
        CHECKER["verify_table"](data)


@pytest.mark.parametrize("field",["registry","source","plane_boolean","odd_witness","hash","path"])
def test_corrupt_normalizer_input_rejected(field):
    data=json.loads((ROOT/"search/matsumoto_word_normalizer.json").read_text())
    if field=="registry":
        data["action_registry"]["version"]="unknown"
    elif field=="source":
        data["action_registry"]["relations"][0]["left"]=[]
    elif field=="plane_boolean":
        data["plane_rows"][0]["k"]=False
    elif field=="odd_witness":
        data["plane_rows"][0]["B_witness_exponent"]=0
    elif field=="hash":
        data["source_C_certificate"]["sha256"]="wrong"
    else:
        data["source_C_certificate"]["path"]="../unrelated"
    with pytest.raises(ValueError):
        CHECKER["verify_normalizer"](data)


@pytest.mark.parametrize("name,count",[("strip_right",42),("strip_left",43),("invert_mixed",65)])
def test_full_normalization_logs_replay_independently(name,count):
    data=json.loads((ROOT/f"certificates/matsumoto_word_{name}.json").read_text())
    assert REPLAYER(data)==count


@pytest.mark.parametrize("change",["index","index_boolean","kind","flag","product","invariant","target","identity","empty","group","surface"])
def test_malformed_normalization_log_rejected(change):
    data=json.loads((ROOT/"certificates/matsumoto_word_strip_right.json").read_text())
    if change=="index":
        data["steps"][0]["index"]=15
    elif change=="index_boolean":
        data["steps"][0]["index"]=True
    elif change=="kind":
        data["steps"][0]["kind"]="named_relation"
    elif change=="flag":
        data["steps"][0]["verified"]=False
    elif change=="product":
        data["steps"][0]["product_after"]=[]
    elif change=="invariant":
        data["steps"][0]["invariant"]="conjugate_product"
    elif change=="target":
        data["metadata"]["target_fingerprint_bd"]=[]
    elif change=="identity":
        data["identity_claim"]=True
    elif change=='group':
        data['group']['kind']='flipper_sphere_braid'
    elif change=='surface':
        data['group']['surface']='SB_6'
    else:
        data["steps"]=[]
        data["final"]=deepcopy(data["initial"])
    with pytest.raises(ValueError):
        REPLAYER(data)


def test_global_conjugation_cannot_claim_literal_product_preservation():
    data=json.loads((ROOT/"certificates/matsumoto_word_strip_left.json").read_text())
    assert data["steps"][0]["kind"]=="global_conjugation"
    data["steps"][0]["invariant"]="equal_product"
    with pytest.raises(ValueError,match="category"):
        REPLAYER(data)
