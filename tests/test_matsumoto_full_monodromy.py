"""Exact source generation, malformed replay rejection and raw move probes."""
import ast
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.braid import BraidWord, ArtinBraidModel
from huang_hurwitz import matsumoto_full_monodromy as M

ROOT=Path(__file__).resolve().parents[1]
V=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_full_monodromy.py'))


@pytest.fixture(scope='module')
def artifact():return json.loads(V['ARTIFACT'].read_text())


def test_actual_raw_generation_and_independent_replay(artifact):
    assert V['verify'](artifact)==6
    assert artifact==json.loads(json.dumps(M.generation_audit()))
    assert artifact['scope']['actual_group']=='B6'
    assert not artifact['scope']['geometric_stabilization_formalized']
    assert not artifact['scope']['new_elementary_Hurwitz_certificate']
    V['expected']()['steps'].clear()
    assert V['verify'](artifact)==6


@pytest.mark.parametrize('i',range(6))
@pytest.mark.parametrize('field,value',[('position',True),('operation','unknown'),('checker',False)])
def test_malformed_generation_operations_rejected(artifact,i,field,value):
    bad=deepcopy(artifact);bad['steps'][i][field]=value
    with pytest.raises(ValueError):V['verify'](bad)


@pytest.mark.parametrize('path,value',[
    (('relation_registry',),'unknown/v1'),
    (('scope','actual_group'),'universal quotient'),
    (('scope','geometric_stabilization_formalized'),True),
    (('scope','new_elementary_Hurwitz_certificate'),True),
    (('steps',0,'input','g'),[-1,2]),
    (('steps',0,'output','F_product'),[]),
    (('steps',1,'input','expression'),[4,1,-4]),
    (('steps',3,'input','generator'),True),
    (('steps',5,'output','standard_raw'),[4]),
])
def test_source_scope_and_relation_tampering_rejected(artifact,path,value):
    bad=deepcopy(artifact);at=bad
    for key in path[:-1]:at=at[key]
    at[path[-1]]=value
    with pytest.raises(ValueError):V['verify'](bad)


def test_missing_reordered_extra_data_rejected(artifact):
    for change in (lambda x:x['steps'].pop(),lambda x:x['steps'].reverse(),lambda x:x.update(extra=True)):
        bad=deepcopy(artifact);change(bad)
        with pytest.raises(ValueError):V['verify'](bad)


@pytest.mark.parametrize('word',[(),(1,),(-1,),(1,2),(4,3)*6,(-5,-4,-3,-2,-1),(1,-2,3,-4,5)])
def test_signed_generator_compiler_is_actual_braid_equality(word):
    model=ArtinBraidModel(6)
    assert model.equal(M.evaluate_basis(M.expand_chain(word)),BraidWord.from_letters(word))


@pytest.mark.parametrize('bad',[None,True,1,'12',(0,),(6,),(-6,),(True,),(1.0,),(1,None)])
def test_bad_chain_words_rejected(bad):
    with pytest.raises(ValueError):M.expand_chain(bad)


@pytest.mark.parametrize('bad',[True,-1,None,1.5])
def test_bad_second_block_lengths_rejected(bad):
    with pytest.raises(ValueError):M.absorption_moves((1,),bad)


@pytest.mark.parametrize('bad',[True,15,-1,None,16.0])
def test_bad_prefix_lengths_rejected(bad):
    with pytest.raises(ValueError):M.absorption_moves((1,),prefix_length=bad)


@pytest.mark.parametrize('args',[(True,16,1),(0,True,1),(0,0,1),(-1,16,1),(16,16,1),(0,16,True),(0,16,0),(0,16,1.0)])
def test_bad_factor_transport_parameters_rejected(args):
    with pytest.raises(ValueError):M.factor_transport(*args)


@pytest.mark.parametrize('word',[(),(1,),(-1,),(1,2),(4,3)*6])
@pytest.mark.parametrize('q_length',[0,8])
@pytest.mark.parametrize('prefix_length',[16,24])
def test_position_plan_matches_separate_compiler(word,q_length,prefix_length):
    assert M.absorption_moves(word,q_length,prefix_length)==V['plan'](word,q_length,prefix_length)
    assert all(kind in ('forward_hurwitz','inverse_hurwitz') and 0<=i<prefix_length-1+q_length
               for kind,i in M.absorption_moves(word,q_length,prefix_length))


@pytest.mark.parametrize('word',[(1,),(-1,)])
def test_actual_faithful_hurwitz_replay_checks_every_product(word):
    assert V['probe'](word)==len(M.absorption_moves(word))==1444


def test_independent_verifier_imports_neither_producer_nor_project():
    tree=ast.parse((ROOT/'scripts/verify_matsumoto_full_monodromy.py').read_text())
    for node in ast.walk(tree):
        if isinstance(node,ast.Import):assert all(not x.name.startswith(('huang_hurwitz','flipper')) for x in node.names)
        if isinstance(node,ast.ImportFrom):assert not (node.module or '').startswith(('huang_hurwitz','flipper'))
