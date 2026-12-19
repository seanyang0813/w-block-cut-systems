from copy import deepcopy
import runpy
from pathlib import Path

import pytest

from huang_hurwitz.matsumoto_full import (
    alpha_normal_form,classification,census,double_coset,fingerprint,gate_audit,geometry_audit,inputs,tau,
)
from huang_hurwitz.matsumoto_graph import normal_form
from huang_hurwitz.matsumoto_three import fingerprint as old_fingerprint,reduced_ball

ROOT=Path(__file__).resolve().parents[1]
CHECKER=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_full.py'))


@pytest.fixture(scope='module')
def table():
    return census()


def test_full_census_is_independent(table):
    assert CHECKER['verify_census'](table)==(73811,21960,408)


def test_local_coset_membership_and_dihedral_alignment_are_independent():
    assert CHECKER['verify_gates'](gate_audit())==1865


def test_actual_raw_closed_difference_does_not_claim_marked_inequivalence():
    data=geometry_audit()
    assert CHECKER['verify_geometry'](data)
    assert data['raw_tuple_equal'] is False and data['closed_tuple_equal'] is True
    assert any('section-preserving' in s for s in data['not_checked'])


def test_lost_internal_a_and_path_envelope_distinction():
    assert classification(normal_form((4,2,1,-2,-4)))['K_type']=='H * H'
    assert classification(normal_form((4,5,4)))['K_type']=='H *_<a> H'
    sample=next(s for s in gate_audit()['path_samples'] if s['free_gates']==2)
    assert sample['path_envelope_free_extra']==1 and sample['endpoint_K']=='H * H'


def test_canonical_form_is_invariant_under_H_tau_inversion_and_alpha():
    for w in inputs(3):
        expected=fingerprint(w)
        assert fingerprint(tuple(-a for a in reversed(w)))==expected
        assert fingerprint((5,)+w+(-5,))==expected
        for h in (-5,-3,-2,-1,1,2,3,5):
            assert fingerprint((h,)+w)==expected
            assert fingerprint(w+(h,))==expected
    w=(4,2,1,-2,-4)
    for k in (-100,100):
        image=alpha_normal_form(normal_form(w),k)
        assert fingerprint(image.to_word())==fingerprint(w)


def test_previous_three_generator_classes_are_preserved():
    forward,backward={},{}
    for w in reduced_ball(5):
        embedded=tuple((1 if a>0 else -1)*(abs(a)+1) for a in w)
        old,new=old_fingerprint(w),fingerprint(embedded)
        assert forward.setdefault(old,new)==new
        assert backward.setdefault(new,old)==old


@pytest.mark.parametrize('field',['state','multiplier','middle','fingerprint','member','claim','type','boundary'])
def test_corrupt_census_rejected(table,field):
    data=deepcopy(table)
    if field=='state':
        data['rows'][0]['normal_form']['j_parity']=False
    elif field=='multiplier':
        data['rows'][1]['left_H']=[4]
    elif field=='middle':
        data['rows'][1]['middle']={'syllables':[],'j_parity':1}
    elif field=='fingerprint':
        next(r for r in data['rows'] if r['middle']['syllables'])['fingerprint']={'syllables':[],'j_parity':0}
    elif field=='member':
        data['input_to_row'][1]=True
    elif field=='claim':
        data['claim_levels']['closed_classification']='formal'
    elif field=='boundary':
        data['not_checked']=[]
    else:
        data['rows'][1]['K_type']='unproved'
    with pytest.raises(ValueError):
        CHECKER['verify_census'](data)


@pytest.mark.parametrize('field',['rank','membership','index','envelope'])
def test_corrupt_local_gate_rejected(field):
    data=gate_audit()
    if field=='rank':
        data['rows'][0]['edge_join_rank']=True
    elif field=='membership':
        data['rows'][0]['h_membership_prediction']=True
    elif field=='index':
        data['dihedral_alignment'][1]['translation_index']=1
    else:
        next(s for s in data['path_samples'] if s['free_gates']==2)['endpoint_K']='H * Z * H'
    with pytest.raises(ValueError):
        CHECKER['verify_gates'](data)


def test_invalid_source_word_is_rejected():
    for w in ((True,),(0,),(6,)):
        with pytest.raises(ValueError):
            fingerprint(w)
