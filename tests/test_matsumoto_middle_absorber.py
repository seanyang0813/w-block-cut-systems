"""Source generation, independent replay, rejection, and actual Hurwitz moves."""
import ast
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.braid import ArtinBraidModel, BraidWord
from huang_hurwitz import matsumoto_middle_absorber as M

ROOT = Path(__file__).resolve().parents[1]
V = runpy.run_path(str(ROOT / 'scripts/verify_matsumoto_middle_absorber.py'))


@pytest.fixture(scope='module')
def artifact():
    return json.loads(V['ARTIFACT'].read_text())


def test_source_generation_and_independent_replay(artifact):
    assert V['verify'](artifact) == 5
    assert artifact == json.loads(json.dumps(M.generation_audit()))
    assert artifact['scope']['factor_group_is_proper']
    assert not artifact['scope']['full_factor_group_classified']
    assert not artifact['scope']['geometry_formalized']
    assert not artifact['scope']['new_elementary_Hurwitz_certificate']
    V['expected']()['steps'].clear()
    assert V['verify'](artifact) == 5


@pytest.mark.parametrize('i', range(5))
@pytest.mark.parametrize('field,value', [('position', True), ('operation', 'unknown'), ('checker', False)])
def test_bad_operations_rejected(artifact, i, field, value):
    bad = deepcopy(artifact)
    bad['steps'][i][field] = value
    with pytest.raises(ValueError):
        V['verify'](bad)


@pytest.mark.parametrize('path,value', [
    (('schema',), 'unknown'), (('relation_registry',), 'unknown/v1'),
    (('scope', 'actual_group'), 'capped'), (('scope', 'full_factor_group_classified'), True),
    (('scope', 'geometry_formalized'), True), (('scope', 'new_elementary_Hurwitz_certificate'), True),
    (('steps', 0, 'input', 'alpha'), [1, 2, 3]),
    (('steps', 0, 'input', 'basis_positions'), [0, 1, 2, 3]),
    (('steps', 1, 'input', 'generator'), 1),
    (('steps', 2, 'input', 'expression'), [4]),
    (('steps', 4, 'output', 'permutation_image_size'), 720),
])
def test_source_and_scope_tampering_rejected(artifact, path, value):
    bad = deepcopy(artifact)
    at = bad
    for key in path[:-1]:
        at = at[key]
    at[path[-1]] = value
    with pytest.raises(ValueError):
        V['verify'](bad)


def test_missing_reordered_extra_data_rejected(artifact):
    for change in (lambda x: x['steps'].pop(), lambda x: x['steps'].reverse(), lambda x: x.update(extra=True)):
        bad = deepcopy(artifact)
        change(bad)
        with pytest.raises(ValueError):
            V['verify'](bad)


@pytest.mark.parametrize('word', [(), (2,), (3,), (4,), (-3,), (2, 3, 4, -2, -3), (4, 3) * 4, (-4, -3, -2)])
def test_compiled_middle_word_is_actual_raw_equality(word):
    raw = ArtinBraidModel(6)
    assert raw.equal(M.evaluate_basis(M.expand_middle(word)), BraidWord.from_letters(word))


@pytest.mark.parametrize('bad', [None, True, 1, '23', (1,), (5,), (0,), (True,), (2.0,), (2, None)])
def test_bad_middle_words_rejected(bad):
    with pytest.raises(ValueError):
        M.expand_middle(bad)


@pytest.mark.parametrize('bad', [None, True, (0,), (5,), (True,), (1.0,)])
def test_bad_basis_words_rejected(bad):
    with pytest.raises(ValueError):
        M.evaluate_basis(bad)


@pytest.mark.parametrize('bad', [True, -1, None, 1.5])
def test_bad_second_block_length(bad):
    with pytest.raises(ValueError):
        M.absorption_moves((3,), q_length=bad)


@pytest.mark.parametrize('bad', [True, 15, -1, None, 16.0])
def test_bad_prefix_length(bad):
    with pytest.raises(ValueError):
        M.absorption_moves((3,), prefix_length=bad)


@pytest.mark.parametrize('word', [(), (2,), (3,), (-4,), (2, -3, 4)])
@pytest.mark.parametrize('second', [0, 8])
@pytest.mark.parametrize('prefix', [16, 24])
def test_position_plan_agrees_with_independent_compiler(word, second, prefix):
    assert M.absorption_moves(word, second, prefix) == V['plan'](word, second, prefix)


@pytest.mark.parametrize('word,expected', [((3,), 4180), ((-4,), 760)])
def test_actual_faithful_hurwitz_replay(word, expected):
    assert V['probe'](word) == len(M.absorption_moves(word)) == expected


def test_independent_verifier_has_only_stdlib_imports():
    tree = ast.parse((ROOT / 'scripts/verify_matsumoto_middle_absorber.py').read_text())
    allowed = {'argparse', 'collections', 'functools', 'json', 'pathlib'}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert all(x.name in allowed for x in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.module in allowed
