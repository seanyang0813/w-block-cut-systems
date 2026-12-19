from copy import deepcopy
from itertools import product
import json
from pathlib import Path
from random import Random
import runpy

import pytest

from huang_hurwitz.class_two_groupoid import IDENTITY,fold
from huang_hurwitz.matsumoto_source_presentation import (
    NormalForm,audit,verify,normalize,relation_specs,source_setup,evaluate_normal_form,power,
)

ROOT=Path(__file__).resolve().parents[1]
INDEPENDENT=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_source_presentation.py"))
LETTERS=tuple(x for i in range(1,7) for x in (i,-i))
wi=lambda w:tuple(-x for x in reversed(w))
pw=lambda i,n:(i,)*n if n>=0 else (-i,)*(-n)


def test_full_source_audit_and_independent_charge_checks():
    data=audit()
    assert data==json.loads((ROOT/"search/matsumoto_source_presentation.json").read_text())
    verify(data)
    assert INDEPENDENT["verify"](data)=={
        "source_generators":6,"relations":13,"nonzero_central_charges":[1,-8,-4,4],
        "normalization_witnesses":8,"claim":"ordinary completeness proof; finite exact audits"}
    assert sum(any(row["cubic_based"]) for row in data["relations"])==5


@pytest.mark.parametrize("index",range(13))
def test_every_charged_relator_collects_to_the_identity(index):
    row=audit()["relations"][index]
    assert normalize(row["relator_word"])==NormalForm()
    source=source_setup()[-1]
    assert fold(tuple(row["relator_word"]),source)==IDENTITY
    assert fold(tuple(row["raw_word"]),source)==power(source[5],row["central_charge"])


def test_all_words_through_two_and_fixed_longer_words_match_actual_framed_states():
    source=source_setup()[-1]
    words=[w for n in range(3) for w in product(LETTERS,repeat=n)]
    rng=Random(20261020)
    words += [tuple(rng.choice(LETTERS) for _ in range(14)) for _ in range(24)]
    for w in words:
        nf=normalize(w)
        assert evaluate_normal_form(nf,source)==fold(w,source)
        assert normalize(w+wi(w))==NormalForm()


def test_heisenberg_and_shear_collection_for_all_signed_small_powers():
    for m,n in product(range(-3,4),repeat=2):
        u,v=pw(4,m),pw(5,n)
        assert normalize(u+v+wi(u)+wi(v))==NormalForm(-8*m*n)
        a=pw(1,m)
        assert normalize(a+v+wi(a))==NormalForm(m*(4*n-8*n*n),-2*m*n,n)
        b=pw(2,n)
        assert normalize(b+u+wi(b))==NormalForm(n*(8*m*m-4*m),m,2*n*m)


def test_central_unit_infinite_order_and_large_integer_collection():
    z=source_setup()[-1][5]
    n=2**100
    value=power(z,n)
    assert value.inverse_arc[0]==tuple(n*x for x in z.inverse_arc[0])
    assert value!=IDENTITY
    form=NormalForm(2**170,-2**90,2**80,(-1,2,-1),1)
    assert all(type(x) is int for x in (form.central,form.u,form.v))
    for sign in (1,-1):
        assert normalize((3,)*sign if sign>0 else (-3,))==NormalForm(-1 if sign<0 else 0,0,0,(),1)


@pytest.mark.parametrize("letter",[0,7,-7,True,1.0,"1"])
def test_invalid_source_letters_fail_hard(letter):
    with pytest.raises(ValueError):normalize((letter,))


@pytest.mark.parametrize("kwargs",[
    {"central":True},{"u":1.0},{"v":"1"},{"j_parity":2},{"j_parity":-1},
    {"free_word":(1,-1)},{"free_word":(3,)},{"free_word":[1]},{"free_word":(True,)},
])
def test_noncanonical_normal_forms_are_rejected(kwargs):
    with pytest.raises(ValueError):NormalForm(**kwargs)


def test_cached_artifacts_are_not_mutable_by_callers():
    data=audit();data["relations"].clear()
    assert len(audit()["relations"])==13


@pytest.mark.parametrize("kind",[
    "schema","registry","hash","category","source_word","basis","matrix","central_arc",
    "relator_name","raw_word","charge","final_word","raw_state","cubic_based","cubic_arc",
    "normal_input","normal_central","normal_free","normal_parity","normal_boolean","normal_extra",
    "scope","claim","missing_gap","unknown",
])
def test_tampered_source_audits_are_rejected_by_both_checkers(kind):
    data=deepcopy(audit());r=data["relations"][6];n=data["normalization_checks"][0]
    if kind=="schema":data["schema"]="unknown"
    elif kind=="registry":data["relation_registry"]="unknown"
    elif kind=="hash":data["input_sha256"]="0"*64
    elif kind=="category":data["category"]="the full geometric source subgroup"
    elif kind=="source_word":data["source_words"][0]=[]
    elif kind=="basis":data["adapted_basis"][0][0]=[2,1]
    elif kind=="matrix":data["active_matrices"][0][0][0]+=1
    elif kind=="central_arc":data["central_unit"]["inverse_arc"]["homology"][0]+=1
    elif kind=="relator_name":r["name"]="unnamed"
    elif kind=="raw_word":r["raw_word"]=[]
    elif kind=="charge":r["central_charge"]=-4
    elif kind=="final_word":r["relator_word"]=[]
    elif kind=="raw_state":r["class_two_raw_state"]["inverse_arc"]["homology"][0]+=1
    elif kind=="cubic_based":r["cubic_based"][0]+=1
    elif kind=="cubic_arc":r["cubic_inverse_arc"][0]+=1
    elif kind=="normal_input":n["word"]=[True]
    elif kind=="normal_central":n["normal_form"]["central"]+=1
    elif kind=="normal_free":n["normal_form"]["free_word"]=[1,-1]
    elif kind=="normal_parity":n["normal_form"]["j_parity"]=2
    elif kind=="normal_boolean":n["normal_form"]["central"]=True
    elif kind=="normal_extra":n["normal_form"]["unknown"]=0
    elif kind=="scope":data["scope"]="All mapping-class relations proved in Lean."
    elif kind=="claim":data["claim_levels"]["complete_source_presentation"]="formal"
    elif kind=="missing_gap":data["not_claimed"]=[]
    else:data["unknown"]=True
    with pytest.raises(ValueError):verify(data)
    with pytest.raises(ValueError):INDEPENDENT["verify"](data)
