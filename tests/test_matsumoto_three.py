from copy import deepcopy
from itertools import product
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.matsumoto_core import reduced_ball as bd_ball
from huang_hurwitz.matsumoto_three import (
    alpha,anchor_normal_form,classification_audit,core_audit,fingerprint,
    in_nielsen_basis,inverse,normalization_data,parsed,reduced_ball,source_audit,
)
from huang_hurwitz.matsumoto_word_classes import fingerprint as bd_fingerprint

ROOT=Path(__file__).resolve().parents[1]
CHECKER=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_three.py'))


@pytest.fixture(scope='module')
def audit():
    return classification_audit()


def test_complete_finite_census_is_independent(audit):
    inputs,classes,middles=CHECKER['verify_classes'](audit)
    assert (inputs,classes,len(middles))==(23437,1211,2605)
    assert CHECKER['verify_cores'](core_audit(),middles)==2605
    assert CHECKER['verify_sources'](source_audit())==3


def test_nielsen_roundtrip_and_direct_anchor_formula_through_length_seven():
    for length in range(8):
        for w in product((-2,-1,1,2),repeat=length):
            if any(a==-b for a,b in zip(w,w[1:])):
                continue
            assert in_nielsen_basis(in_nielsen_basis(w),reverse=True)==w
            direct=CHECKER['anchor_power'](w)
            anchored,k=anchor_normal_form((3,)+w+(3,))
            assert k==(0 if direct is None else direct)
            assert CHECKER['normalization'](w)==normalization_data(w)


def test_all_short_words_are_invariant_under_outer_A_action_and_inversion():
    for w in reduced_ball(4):
        expected=fingerprint(w)
        assert fingerprint((2,-1)+w+(-2,1))==expected
        assert fingerprint(inverse(w))==expected
        for k in range(-2,3):
            assert fingerprint(alpha(w,k))==expected


def test_recovers_the_complete_previous_bd_ball():
    embed=lambda w:tuple((1 if x>0 else -1)*(3 if abs(x)==2 else 1) for x in w)
    for w in bd_ball(6):
        assert fingerprint(embed(w))==embed(bd_fingerprint(w))


def test_one_common_power_not_separate_powers_per_A_block():
    w=(-3,1,3,2,-3)
    separate=(-3,)+alpha((1,),1)+(3,2,-3)
    assert fingerprint(w)!=fingerprint(separate)
    assert fingerprint(w)==fingerprint(alpha(w,1))


def test_large_signed_powers_are_normalized_without_a_word_ball():
    w=(-3,1,3,2,-3)
    for k in (-1000,1000):
        assert fingerprint(alpha(w,k))==fingerprint(w)
    fixed=(-3,)+(1,2)*3+(3,)+(-2,-1)*2+(-3,)
    assert alpha(fixed,19)==fixed
    assert anchor_normal_form(fixed)[1]==0


@pytest.mark.parametrize('value',[(True,),(0,),(4,),(1.5,),('1',)])
def test_invalid_words_are_rejected(value):
    with pytest.raises(ValueError):
        parsed(value)


@pytest.mark.parametrize('field',['normalization','boolean','members','count','action','claim'])
def test_corrupt_census_is_rejected(audit,field):
    data=deepcopy(audit)
    if field=='normalization':
        data['normalizations'][1]['fingerprint']=[]
    elif field=='boolean':
        data['normalizations'][0]['alpha_power']=False
    elif field=='members':
        data['classes'][0]['members'].append(0)
    elif field=='count':
        data['counts']['classes']+=1
    elif field=='action':
        data['action_checks']['powers']=[0]
    else:
        data['claim_levels']['ambient_classification']='formal'
    with pytest.raises(ValueError):
        CHECKER['verify_classes'](data)


@pytest.mark.parametrize('name,count',[('alpha_two',82),('mixed_anchor',9),('relative_commutator',66),('strip_c_edges',113)])
def test_full_positive_logs_replay_independently(name,count):
    data=json.loads((ROOT/f'certificates/matsumoto_three_{name}.json').read_text())
    assert CHECKER['replay'](data)==count


@pytest.mark.parametrize('change',['target','state','position','flag','invariant','source','group'])
def test_bad_positive_log_is_rejected(change):
    data=json.loads((ROOT/'certificates/matsumoto_three_mixed_anchor.json').read_text())
    if change=='target':
        data['metadata']['target_fingerprint_bcd']=[]
    elif change=='state':
        data['steps'][0]['after'][0]=[]
    elif change=='position':
        data['steps'][1]['index']=True
    elif change=='flag':
        data['steps'][0]['verified']=False
    elif change=='invariant':
        data['steps'][0]['invariant']='equal_product'
    elif change=='source':
        data['metadata']['source_word_bcd']=[False]
    else:
        data['group']['surface']='SB_6'
    with pytest.raises(ValueError):
        CHECKER['replay'](data)


def test_corrupt_raw_relation_and_relative_projection_are_rejected():
    data=source_audit()
    data['registry']['relations'][0]['right']=[]
    with pytest.raises(ValueError):
        CHECKER['verify_sources'](data)
    data=source_audit()
    data['relative_tensor']['at_least_one_d_projection']=[]
    with pytest.raises(ValueError):
        CHECKER['verify_sources'](data)
