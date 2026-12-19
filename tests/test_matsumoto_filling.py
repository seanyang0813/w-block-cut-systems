"""Exact rational geometry, independent of the external source backend."""
import ast
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

ROOT=Path(__file__).resolve().parents[1]
G=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_filling.py'))
S=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_filling_source.py'))


@pytest.fixture(scope='module')
def geometry():return json.loads(G['ARTIFACT'].read_text())


@pytest.fixture(scope='module')
def source():return json.loads(S['ARTIFACT'].read_text())


def test_independent_filling_and_external_source_controls(geometry,source):
    assert G['verify'](geometry)==6
    assert S['verify'](source)==4
    assert len(geometry['steps'])==13
    assert geometry['scope']['flipper_imported'] is False
    assert source['scope']['PA_classifier_used'] is False
    assert source['scope']['marked_geometry_formalized'] is False


@pytest.mark.parametrize('i',range(13))
@pytest.mark.parametrize('field,value',[('position',True),('operation','unknown'),('checker',False)])
def test_malformed_geometry_replay_rejected(geometry,i,field,value):
    bad=deepcopy(geometry);bad['steps'][i][field]=value
    with pytest.raises(ValueError):G['verify'](bad)


@pytest.mark.parametrize('i',range(4))
@pytest.mark.parametrize('field,value',[('position',True),('operation','unknown'),('checker',False)])
def test_malformed_source_replay_rejected(source,i,field,value):
    bad=deepcopy(source);bad['steps'][i][field]=value
    with pytest.raises(ValueError):S['verify'](bad)


@pytest.mark.parametrize('path,value',[
    (('input','base',0),True),(('input','image',0),1.0),
    (('input','source_h',0),-1),(('input','symmetric_lift_index',0),3),
    (('scope','closed_cover_geometry_formalized'),True),
    (('overlay','intersections'),3),(('overlay','empty_bigons'),[0]),
    (('overlay','regions',0,'punctures'),[]),
    (('overlay','colored_ribbon_automorphisms',0,'vertices'),[1,0,2,3]),
])
def test_geometry_words_counts_rationals_and_claims_rejected(geometry,path,value):
    bad=deepcopy(geometry);at=bad
    for key in path[:-1]:at=at[key]
    at[path[-1]]=value
    with pytest.raises(ValueError):G['verify'](bad)


@pytest.mark.parametrize('path,value',[
    (('geometry_sha256',),'wrong'),
    (('scope','marked_geometry_formalized'),True),
    (('steps',2,'output','PA_classifier_used'),True),
    (('steps',3,'output','raw_source_equals_symmetric'),True),
    (('steps',3,'output','even_closed_difference_loop'),[]),
])
def test_source_lift_and_scope_tampering_rejected(source,path,value):
    bad=deepcopy(source);at=bad
    for key in path[:-1]:at=at[key]
    at[path[-1]]=value
    with pytest.raises(ValueError):S['verify'](bad)


def test_shapes_and_immutable_expected_caches(geometry,source):
    for data,model in ((geometry,G),(source,S)):
        for change in (lambda x:x['steps'].pop(),lambda x:x['steps'].reverse(),lambda x:x.update(extra=True)):
            bad=deepcopy(data);change(bad)
            with pytest.raises(ValueError):model['verify'](bad)
        model['expected']()['steps'].clear()
        model['verify'](data)


@pytest.mark.parametrize('shift',[101,103])
def test_independent_rational_realizations_have_same_filling_data(shift):
    data=G['overlay'](shift=shift)
    assert data['intersections']==4
    assert len(data['regions'])==6
    assert all(len(r['punctures'])==1 for r in data['regions'])
    assert sorted(r['curve_sides'] for r in data['regions'])==[2,2,2,2,4,4]
    assert not data['empty_bigons']
    assert len(data['colored_ribbon_automorphisms'])==4


def test_complete_colored_ribbon_automorphisms_form_klein_four(geometry):
    autos=geometry['overlay']['colored_ribbon_automorphisms']
    values={(tuple(x['vertices']),tuple(x['curve_orientations'])) for x in autos}
    assert len(values)==4
    identity=((0,1,2,3),(1,1))
    for p,s in values:
        assert (tuple(p[p[i]] for i in range(4)),(s[0]**2,s[1]**2))==identity
        for q,t in values:
            assert (tuple(p[q[i]] for i in range(4)),(s[0]*t[0],s[1]*t[1])) in values


def test_wrong_sign_is_explicitly_nonfilling(geometry):
    row=geometry['steps'][-1]['output']
    assert row['intersections']==2 and row['fills'] is False
    assert sorted(len(r['punctures']) for r in row['regions'])==[1,1,2,2]


@pytest.mark.parametrize('bad',[None,(),((),()),(G['BASE'],None),([True]*12,G['IMAGE']),([1.0]*12,G['IMAGE'])])
def test_invalid_normal_coordinates_rejected(bad):
    with pytest.raises(ValueError):G['overlay'](bad)


@pytest.mark.parametrize('bad',[True,1,0,-1,None,1.5])
def test_endpoint_shift_is_exact_and_nondegenerate(bad):
    with pytest.raises(ValueError):G['overlay'](shift=bad)


def test_raw_symmetric_lift_in_separate_project_Artin_model(source):
    from huang_hurwitz.braid import ArtinBraidModel,BraidWord
    from huang_hurwitz.matsumoto_capping_stabilizer import sources
    row=source['steps'][3];model=ArtinBraidModel(6);j=sources()[3]
    h=BraidWord.from_letters(row['input']['raw_symmetric_transporter'])
    raw=BraidWord.from_letters(row['input']['closed_target'])
    assert model.equal(h.multiply(j).multiply(h.inverse()),j)
    assert not model.equal(h,raw)
    assert not model.equal(raw.multiply(j).multiply(raw.inverse()),j)


def test_geometry_checker_has_no_external_or_project_imports(geometry):
    for node in ast.walk(ast.parse((ROOT/'scripts/verify_matsumoto_filling.py').read_text())):
        if isinstance(node,ast.Import):
            assert all(not a.name.startswith(('flipper','huang_hurwitz')) for a in node.names)
        if isinstance(node,ast.ImportFrom):
            assert not (node.module or '').startswith(('flipper','huang_hurwitz'))
    def check(x):
        assert not isinstance(x,float)
        if isinstance(x,dict):
            for y in x.values():check(y)
        elif isinstance(x,list):
            for y in x:check(y)
    check(geometry)
