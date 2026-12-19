from copy import deepcopy
from fractions import Fraction
from itertools import product as cartesian
import json
from math import comb
from pathlib import Path
import runpy
from types import SimpleNamespace

import pytest

from huang_hurwitz.class_three_groupoid import (
    GENERATORS, IDENTITY, GroupoidThree, ZERO, encode_groupoid, fold,
    magnus, product, unit_inverse,
)
from huang_hurwitz.class_two_groupoid import encode_groupoid as encode_two
from huang_hurwitz.free_group import FreeWord
from huang_hurwitz.matsumoto_degree_three import audit, verify
from huang_hurwitz.two_boundary_groupoid import (
    extension_generator, positive_boundary_twists, push_basis, raw_generator,
)

ROOT = Path(__file__).resolve().parents[1]
INDEPENDENT = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_degree_three.py"))


@pytest.fixture(scope="module")
def primitives():
    return tuple(raw_generator(i) for i in range(1,6))+push_basis()+tuple(extension_generator(i) for i in range(1,6))


def test_saved_diagnostics_match_both_integer_implementations():
    data = audit()
    assert data == json.loads((ROOT/"search/matsumoto_degree_three.json").read_text())
    verify(data)
    assert INDEPENDENT["verify"](data) == {
        "actual_primitives":14,"framed_prefix_projections":225,"new_cubic_controls":3,
        "separating_factors_equal":True,"claim":"finite diagnostics only"}
    assert [data[k]["witness"]["coefficient"] for k in
            ("separating_source","raw_capping_control","fixed_source_relation")] == [-1,1,29]
    assert all(data[k]["witness"]["based_content"] == 1 for k in
               ("separating_source","raw_capping_control","fixed_source_relation"))


def test_dense_word_scan_equals_independent_convolution_through_length_four():
    for n in range(5):
        for letters in cartesian((1,2,-1,-2),repeat=n):
            value = FreeWord.from_letters(letters)
            expected = tuple(INDEPENDENT["pd"](INDEPENDENT["scan"](letters)))
            assert magnus(value) == expected
            assert product(magnus(value),magnus(value.inverse())) == ZERO
            assert unit_inverse(magnus(value)) == magnus(value.inverse())


def test_all_signed_actual_primitives_project_and_keep_inverses(primitives):
    for a in primitives:
        for g in (a,a.inverse()):
            s = encode_groupoid(g)
            assert s.valid()
            assert s.project_two() == encode_two(g)
            assert s.inverse() == encode_groupoid(g.inverse())
            assert s.compose(s.inverse()) == IDENTITY


@pytest.mark.parametrize("left,right",[(1,3),(3,6),(6,7),(7,10),(-6,12),(14,-1)])
def test_composition_matches_actual_free_group_action(primitives,left,right):
    get = lambda x:primitives[abs(x)-1] if x > 0 else primitives[-x-1].inverse()
    a,b = get(left),get(right)
    s = encode_groupoid(a).compose(encode_groupoid(b))
    assert s == encode_groupoid(a.compose(b))
    assert s.valid() and s.project_two() == encode_two(a.compose(b))


def test_raw_braid_relations_at_degree_three():
    states = tuple(encode_groupoid(raw_generator(i)) for i in range(1,6))
    for i in range(1,6):
        for j in range(i+1,6):
            if j == i+1:
                assert fold((i,j,i),states) == fold((j,i,j),states)
            else:
                assert fold((i,j),states) == fold((j,i),states)


def test_boundary_units_remain_distinct_and_central(primitives):
    a,b = tuple(map(encode_groupoid,positive_boundary_twists()))
    assert a != b and a != IDENTITY and b != IDENTITY
    for g in primitives:
        s = encode_groupoid(g)
        assert a.compose(s) == s.compose(a)
        assert b.compose(s) == s.compose(b)


def test_truncated_compatibility_does_not_assert_realizability():
    # A degree-three central arc passes degree-three boundary equations;
    # the ordinary next-degree theorem excludes its exact prolongation.
    arc = magnus(FreeWord.from_letters((1,2,-1,-2,1,2,1,-2,-1,-1)))
    assert arc[:30] == ZERO[:30] and arc != ZERO
    fake = GroupoidThree(GENERATORS,GENERATORS,arc)
    assert fake.valid() and fake != IDENTITY
    assert fake.project_two() == IDENTITY.project_two()


def test_large_coefficients_are_python_integers_not_fixed_width():
    n = 2**90
    value = [0]*155
    value[0],value[5],value[30] = n,comb(n,2),comb(n,3)
    value = tuple(value)
    assert max(value) > 2**256
    assert product(value,unit_inverse(value)) == ZERO
    assert all(type(x) is int for x in unit_inverse(value))


@pytest.mark.parametrize("bad",[0,6,-6,True,1.0,"1"])
def test_invalid_free_letters_are_hard_errors(bad):
    with pytest.raises(ValueError):
        magnus(SimpleNamespace(letters=(bad,)))


@pytest.mark.parametrize("bad",[0,2,-2,True,1.0,"1"])
def test_invalid_primitive_letters_are_hard_errors(bad):
    with pytest.raises(ValueError):
        fold((bad,),(IDENTITY,))


@pytest.mark.parametrize("bad",[True,1.0,Fraction(1,2),"1"])
def test_noninteger_series_are_hard_errors(bad):
    arc = list(ZERO)
    arc[0] = bad
    with pytest.raises(ValueError):
        GroupoidThree(GENERATORS,GENERATORS,tuple(arc))


def test_wrong_dimensions_and_noninverse_actions():
    with pytest.raises(ValueError):GroupoidThree(GENERATORS[:4],GENERATORS,ZERO)
    with pytest.raises(ValueError):GroupoidThree(GENERATORS,GENERATORS,ZERO[:-1])
    with pytest.raises(ValueError):GroupoidThree(GENERATORS,GENERATORS,[0]*155)
    bad = GroupoidThree((ZERO,)+GENERATORS[1:],GENERATORS,ZERO)
    assert not bad.valid()


def test_cached_data_cannot_be_mutated_by_callers():
    data = audit()
    data["known_conjugator"]["word"].clear()
    assert len(audit()["known_conjugator"]["word"]) == 225


@pytest.mark.parametrize("kind",[
    "schema","registry","input_hash","coordinates","primitive_word","primitive_inverse",
    "primitive_arc","primitive_state","source_word","source_state","boundary_unit",
    "source_witness","source_content","capping_word","capping_state","conjugator_word",
    "conjugator_endpoint","prefix_count","target_word","residual","residual_witness",
    "relation_interpretation","separating_factor","separating_equal","scope","claim",
    "not_claimed","boolean","unknown",
])
def test_malformed_diagnostics_are_rejected_by_both_checkers(kind):
    data = deepcopy(audit())
    if kind == "schema":data["schema"] = "unknown"
    elif kind == "registry":data["relation_registry"] = "unknown"
    elif kind == "input_hash":data["inputs"]["matsumoto_framed_collision.json"] = "0"*64
    elif kind == "coordinates":data["coordinates"]["arc"] = "discarded"
    elif kind == "primitive_word":data["primitives"][0]["old_images"][0] = []
    elif kind == "primitive_inverse":data["primitives"][0]["old_inverse_images"][0] = []
    elif kind == "primitive_arc":data["primitives"][0]["old_inverse_arc"] = [1]
    elif kind == "primitive_state":data["primitives"][0]["state"]["images"][0][0] += 1
    elif kind == "source_word":data["source_words"][3] = []
    elif kind == "source_state":data["source_states"][0]["inverse_arc"][0] += 1
    elif kind == "boundary_unit":data["boundary_units"][0]["inverse_arc"][0] += 1
    elif kind == "source_witness":data["separating_source"]["witness"]["coefficient"] = 0
    elif kind == "source_content":data["separating_source"]["witness"]["based_content"] = 2
    elif kind == "capping_word":data["raw_capping_control"]["chain_word"] = []
    elif kind == "capping_state":data["raw_capping_control"]["state"]["images"][0][36] += 1
    elif kind == "conjugator_word":data["known_conjugator"]["word"][0] = 0
    elif kind == "conjugator_endpoint":data["known_conjugator"]["endpoint"]["images"][0][40] += 1
    elif kind == "prefix_count":data["known_conjugator"]["class_two_prefixes_checked"] = 224
    elif kind == "target_word":data["fixed_source_relation"]["target_word"] = []
    elif kind == "residual":data["fixed_source_relation"]["residual"]["images"][0][31] += 1
    elif kind == "residual_witness":data["fixed_source_relation"]["witness"]["coefficient"] = 30
    elif kind == "relation_interpretation":data["fixed_source_relation"]["interpretation"] = "No conjugator works."
    elif kind == "separating_factor":data["separating_factor_blindness"]["P_c_P_inverse"]["images"][0][30] += 1
    elif kind == "separating_equal":data["separating_factor_blindness"]["equal"] = False
    elif kind == "scope":data["scope"] = "Hurwitz inequivalence proved."
    elif kind == "claim":data["claim_levels"]["finite_integer_diagnostics"] = "formal"
    elif kind == "not_claimed":data["not_claimed"] = []
    elif kind == "boolean":data["separating_source"]["witness"]["based_content"] = True
    else:data["unknown"] = True
    with pytest.raises(ValueError):verify(data)
    with pytest.raises(ValueError):INDEPENDENT["verify"](data)
