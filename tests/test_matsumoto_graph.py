from copy import deepcopy
from itertools import product
import json
from pathlib import Path
import runpy

import pytest
from hypothesis import given, settings, strategies as st

from huang_hurwitz.matsumoto_graph import (
    GraphNormalForm, Syllable, involution_conjugator, normal_form,
)

ROOT = Path(__file__).resolve().parents[1]
checker = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_graph.py"))
ALPHABET = (-5,-4,-3,-2,-1,1,2,3,4,5)
words = st.lists(st.sampled_from(ALPHABET),max_size=16)


def test_recorded_calibration_has_actual_independent_closed_checks():
    data = json.loads((ROOT/"search/matsumoto_graph_calibration.json").read_text())
    assert checker["verify"](data) == (1111,488,111)
    assert all(not row["raw_B6_identity"] and row["closed_identity"] for row in data["boundary_controls"])


@settings(max_examples=100,derandomize=True,deadline=None)
@given(words,words,words)
def test_compact_operations_form_a_group_and_roundtrip(x,y,z):
    a,b,c = normal_form(x),normal_form(y),normal_form(z)
    assert a.multiply(b) == normal_form(x+y)
    assert a.multiply(b).multiply(c) == a.multiply(b.multiply(c))
    assert a.multiply(a.inverse()) == GraphNormalForm()
    assert normal_form(a.to_word()) == a
    assert GraphNormalForm.from_dict(a.as_dict()) == a


def test_large_integer_exponents_stay_compact_under_group_operations():
    a = GraphNormalForm((Syllable("ad",10**30,()),),0)
    assert a.multiply(a.inverse()) == GraphNormalForm()
    assert a.multiply(a).syllables[0].a_power == 2*10**30


def test_centralizer_and_involution_algorithms_on_all_short_inputs():
    j = normal_form((5,))
    for size in range(4):
        for w in product(ALPHABET,repeat=size):
            g = normal_form(w)
            assert (g.multiply(j) == j.multiply(g)) == g.is_in_H()
            s = g.multiply(j).multiply(g.inverse())
            h = involution_conjugator(s)
            assert h.multiply(j).multiply(h.inverse()) == s


@pytest.mark.parametrize("relation", [(5,5),(5,1,-5,-1),(5,2,-5,-2),(5,3,-5,-3),(1,4,-1,-4)])
def test_five_relations_are_enforced(relation):
    assert normal_form(relation) == GraphNormalForm()


def test_d1_is_swapped_not_identified_with_d0():
    nf = normal_form((5,4,-5))
    assert nf == GraphNormalForm((Syllable("ad",0,(2,)),),0)
    assert nf != normal_form((4,))
    assert normal_form((5,4,-5,-4)) != GraphNormalForm()


@pytest.mark.parametrize("w", [(),(1,),(4,),(5,4)])
def test_noninvolutions_are_rejected(w):
    with pytest.raises(ValueError):
        involution_conjugator(normal_form(w))


@pytest.mark.parametrize("value", [(0,),(6,),(True,),(1.0,),(-6,)])
def test_invalid_source_words_are_rejected(value):
    with pytest.raises(ValueError):
        normal_form(value)


@pytest.mark.parametrize("change", ["parity","boolean_exponent","identity","unreduced","adjacent","unknown"])
def test_noncanonical_rows_are_rejected_by_both_parsers(change):
    data = normal_form((4,)).as_dict()
    if change == "parity":
        data["j_parity"] = True
    elif change == "boolean_exponent":
        data["syllables"][0]["a_power"] = True
    elif change == "identity":
        data["syllables"][0]["word"] = []
    elif change == "unreduced":
        data["syllables"][0]["word"] = [1,-1]
    elif change == "adjacent":
        data["syllables"].append(deepcopy(data["syllables"][0]))
    else:
        data["unexpected"] = 1
    with pytest.raises(ValueError):
        GraphNormalForm.from_dict(data)
    with pytest.raises(ValueError):
        checker["normal_rep"](data,10)


def test_independent_checker_rejects_a_false_first_endpoint():
    data = json.loads((ROOT/"search/matsumoto_graph_calibration.json").read_text())
    data["rows"][0]["normal_form"] = normal_form((4,)).as_dict()
    with pytest.raises(ValueError):
        checker["verify"](data)
