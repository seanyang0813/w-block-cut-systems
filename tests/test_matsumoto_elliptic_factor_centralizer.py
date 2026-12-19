"""Finite source audits, not formal proofs of the infinite centralizer theorem."""
import ast
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/verify_matsumoto_elliptic_factor_centralizer.py"
D=runpy.run_path(str(SCRIPT))


@pytest.fixture(scope="module")
def audit():
    return json.loads(D["ARTIFACT"].read_text())


def test_fixed_audit_passes_and_has_exact_scope(audit):
    assert D["verify"](audit)==15
    assert [x["position"] for x in audit["steps"]]==list(range(15))
    assert audit["scope"]["all_word_geometry_formalized"] is False
    assert audit["scope"]["elliptic_fixed_point_permutations_formalized"] is False
    assert audit["scope"]["whole_marked_factor_presentation"] is False
    assert audit["scope"]["new_elementary_Hurwitz_log"] is False


@pytest.mark.parametrize("path,value",[
    (("schema",),"unregistered"),
    (("relation_registry",),"unregistered"),
    (("external_source","sha256"),"0"*64),
    (("external_source","path"),"papers/unknown.pdf"),
    (("scope","whole_marked_factor_presentation"),True),
    (("scope","all_word_geometry_formalized"),True),
    (("scope","same_code_as_discovery"),True),
    (("scope","new_elementary_Hurwitz_log"),True),
    (("source_alphabet",0),"chain_sigma_1"),
    (("steps",0,"checker"),False),
    (("steps",4,"input","source_relation",0),True),
    (("steps",4,"output","candidate_parity"),False),
    (("steps",4,"output","candidate_syllables"),[]),
    (("steps",5,"output","not_a_marked_deck_identification"),False),
    (("steps",6,"output","quotient_free_word"),[1]),
    (("steps",6,"input","basis_index"),True),
    (("steps",10,"input","inverse",0),[1,3]),
    (("steps",11,"input","index_word"),[1,-1]),
    (("steps",11,"output","raw_commutes_with_j"),False),
])
def test_corrupted_fixed_controls_are_rejected(audit,path,value):
    bad=deepcopy(audit)
    parent=bad
    for x in path[:-1]:parent=parent[x]
    parent[path[-1]]=value
    with pytest.raises(ValueError):D["verify"](bad)


@pytest.mark.parametrize("i",range(15))
def test_unknown_registry_operation_rejected(audit,i):
    bad=deepcopy(audit);bad["steps"][i]["operation"]="unnamed-simplification"
    with pytest.raises(ValueError):D["verify"](bad)


@pytest.mark.parametrize("i",range(15))
def test_wrong_operation_position_rejected(audit,i):
    bad=deepcopy(audit);bad["steps"][i]["position"]=i+1
    with pytest.raises(ValueError):D["verify"](bad)


def test_missing_extra_and_reordered_rows_rejected(audit):
    bad=deepcopy(audit);bad["steps"].pop()
    with pytest.raises(ValueError):D["verify"](bad)
    bad=deepcopy(audit);bad["steps"]+=[deepcopy(bad["steps"][0])]
    with pytest.raises(ValueError):D["verify"](bad)
    bad=deepcopy(audit);bad["steps"][1:3]=bad["steps"][1:3][::-1]
    with pytest.raises(ValueError):D["verify"](bad)
    bad=deepcopy(audit);bad["unchecked_extra_claim"]=True
    with pytest.raises(ValueError):D["verify"](bad)


@pytest.mark.parametrize("bad",[None,"1",[0],[True],[-False],[1.0],[8],[-8],[[1]],[1,-1]])
def test_strict_source_words(bad):
    with pytest.raises(ValueError):D["exact_word"](bad,7)


@pytest.mark.parametrize("mutation",["position","bool_position","kind","checker","before","after","product","count","conjugator","declared_positions"])
def test_original_hurwitz_replay_rejects_corruption(mutation):
    path,index,positions=D["CERTS"][-1]
    bad=json.loads((ROOT/path).read_text())
    if mutation=="position":bad["steps"][0]["index"]=100
    elif mutation=="bool_position":bad["steps"][0]["index"]=True
    elif mutation=="kind":bad["steps"][0]["kind"]="global_conjugation"
    elif mutation=="checker":bad["steps"][0]["verified"]=False
    elif mutation=="before":bad["steps"][0]["before"][0]=[1]
    elif mutation=="after":bad["steps"][0]["after"][0]=[1]
    elif mutation=="product":bad["steps"][0]["product_after"]=[]
    elif mutation=="count":bad["steps"].pop()
    elif mutation=="conjugator":bad["metadata"]["conjugator"]=[1]
    else:bad["metadata"]["inverse_hurwitz_positions"]=[True]
    with pytest.raises(ValueError):D["replay_registered"](bad,D["V"]["sources"]()[index],positions)


def test_negative_C2_schreier_normalization():
    # The inverse of t X^-1 is X t, NOT the unnormalized X t^-1.
    # project() works on P5, so exercise all four expected quotient basis rows.
    assert D["P"]["quotient"]((1,-3))==(1,3)
    expected=D["expected"]()
    assert [r["output"]["quotient_free_word"] for r in expected["steps"][6:10]]==[[-1,-4],[2],[4],[4,1,3,-4]]


def test_candidate_is_explicitly_rejected_not_a_marked_solver(audit):
    # Its defining relations hold, but a known normalizer image does not.
    assert D["candidate_form"]((4,4))==([],0)
    assert D["candidate_form"]((3,4,3,-4,-3,4,-3,-4))==([],0)
    row=audit["steps"][4]
    assert len(row["input"]["source_relation"])==24
    assert len(row["output"]["candidate_syllables"])==17
    assert row["output"]["raw_identity"] is True


def test_nonabelian_free_inverse_in_project_code_too(audit):
    from huang_hurwitz.free_group import FreeWord
    row=audit["steps"][10]["input"]
    images=tuple(FreeWord(tuple(w)) for w in row["images"])
    inverses=tuple(FreeWord(tuple(w)) for w in row["inverse"])
    identity=tuple(FreeWord.generator(i) for i in range(1,5))
    assert tuple(w.substitute(inverses) for w in images)==identity
    assert tuple(w.substitute(images) for w in inverses)==identity


@pytest.mark.parametrize("i",range(4))
def test_lifts_against_project_raw_and_closed_models(audit,i):
    from huang_hurwitz.braid import ArtinBraidModel
    from huang_hurwitz.matsumoto_capping_stabilizer import sources, action, inner_loop
    from huang_hurwitz.matsumoto_boundary_kernel import quotient_image,even_schreier
    from huang_hurwitz.neighbors import CLOSED_GENUS_TWO_MODEL
    row=audit["steps"][6+i];M=ArtinBraidModel(6);gens=sources()
    def evaluate(w):
        result=M.identity()
        for x in w:result=result.multiply(gens[abs(x)-1] if x>0 else gens[abs(x)-1].inverse())
        return result
    h=row["input"]["normalizer_word"];f=row["input"]["closed_factor_word"]
    hc=evaluate(h)
    assert M.equal(hc.multiply(gens[3]),gens[3].multiply(hc))
    assert CLOSED_GENUS_TWO_MODEL.equal(hc,evaluate(f))
    k=tuple(D["reduce"](tuple(h)+D["inverse"](tuple(f))))
    loop=inner_loop(action(k))
    assert list(even_schreier(quotient_image(loop.letters)).letters)==row["output"]["quotient_free_word"]


def test_expected_baseline_is_not_mutable_by_callers(audit):
    a=D["expected"]();a["steps"].clear();a["scope"].clear()
    assert D["verify"](audit)==15
    assert len(D["expected"]()["steps"])==15


def test_independent_checker_has_no_project_or_discovery_imports():
    tree=ast.parse(SCRIPT.read_text())
    modules=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.Import):modules.extend(a.name for a in node.names)
        elif isinstance(node,ast.ImportFrom):modules.append(node.module or "")
    assert all(not x.startswith("huang_hurwitz") for x in modules)
    assert not any("marked_factor_probe" in x for x in modules)
    assert "run_path" in SCRIPT.read_text()
