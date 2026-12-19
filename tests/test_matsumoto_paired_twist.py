"""Exact finite falsification gates, not an all-word fixed-subgroup proof."""
import ast
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/verify_matsumoto_paired_twist.py"
D=runpy.run_path(str(SCRIPT))


@pytest.fixture(scope="module")
def audit():
    return json.loads(D["ARTIFACT"].read_text())


def test_independent_source_controls_and_scope(audit):
    assert D["verify"](audit)==8
    for name in ("all_word_fixed_groups_formalized","self_commensurator_formalized",
                 "arbitrary_pair_classification","full_ambient_commensurator"):
        assert audit["scope"][name] is False


@pytest.mark.parametrize("i",range(8))
@pytest.mark.parametrize("field,value",[("position",True),("operation","unknown"),("checker",False)])
def test_malformed_registry_rejected(audit,i,field,value):
    bad=deepcopy(audit)
    bad["steps"][i][field]=value
    with pytest.raises(ValueError):D["verify"](bad)


@pytest.mark.parametrize("path,value",[
    (("scope","full_ambient_commensurator"),True),
    (("scope","arbitrary_pair_classification"),True),
    (("steps",0,"output","E_images",2),[3]),
    (("steps",1,"input","powers",0),True),
    (("steps",2,"output","u_equals_raw_c_squared"),True),
    (("steps",3,"output","base_dihedral_retraction_of_j1_image"),[2]),
    (("steps",4,"output","j_fixed"),False),
    (("steps",7,"output","zero_power_fixes_whole_E"),False),
])
def test_false_action_scope_or_parameter_claim_rejected(audit,path,value):
    bad=deepcopy(audit);parent=bad
    for key in path[:-1]:parent=parent[key]
    parent[path[-1]]=value
    with pytest.raises(ValueError):D["verify"](bad)


def test_audit_shape_and_cache(audit):
    for mutate in (lambda x:x["steps"].reverse(),lambda x:x["steps"].pop(),lambda x:x.update(extra=True)):
        bad=deepcopy(audit);mutate(bad)
        with pytest.raises(ValueError):D["verify"](bad)
    D["expected"]()["steps"].clear()
    assert D["verify"](audit)==8


@pytest.mark.parametrize("bad",[True,1.0,None,"1"])
def test_integer_power_type_is_strict(bad,audit):
    with pytest.raises(ValueError):D["predicted_action"](bad)
    with pytest.raises(ValueError):D["power_action"](D["IDENTITY"],D["IDENTITY"],bad)


def test_exact_u_action_matches_separate_project_composition(audit):
    from huang_hurwitz import matsumoto_marked_normal_form as M
    actions=dict(M.actions())
    def compose(a,b):return tuple(M.substitute(w,a,M.ered) for w in b)
    j=tuple(M.ered((1,)+w+(1,)) for w in D["IDENTITY"])
    u=compose(actions[3],compose(j,compose(actions[3],j)))
    assert u==tuple(map(tuple,audit["steps"][0]["output"]["E_images"]))
    assert u==D["predicted_action"](1)


@pytest.mark.parametrize("n",[-3,-1,1,2,4])
def test_all_reduced_E_inputs_through_length3_fixed_only_in_dihedral(n):
    from huang_hurwitz import matsumoto_marked_normal_form as M
    layer=[()];count=0
    for depth in range(4):
        for w in layer:
            fixed=M.substitute(w,D["predicted_action"](n),M.ered)==w
            assert fixed==all(abs(x)<=2 for x in w)
            count+=1
        if depth<3:
            layer=sorted({M.ered(w+(x,)) for w in layer for x in (1,2,3,-3,4,-4,5,-5,6,-6)
                          if len(M.ered(w+(x,)))==len(w)+1})
    assert count==911


@pytest.mark.parametrize("row_index",range(3,7))
def test_actual_basis_transports_killed_by_core_retraction(audit,row_index):
    from huang_hurwitz import matsumoto_marked_normal_form as M
    row=audit["steps"][row_index]
    image=tuple(row["output"]["E_images"][1])
    factors,tail=M.core_split(image)
    assert not tail and factors==tuple(reversed(factors))
    assert factors[len(factors)//2] not in (((),0),((),1))
    retained=tuple(e+1 for index,e in factors if index==())
    assert M.mixed(retained,2)==D["retract_base_dihedral"](image)==()


def test_identity_and_noncore_negative_controls():
    assert D["predicted_action"](0)==D["IDENTITY"]
    assert D["retract_base_dihedral"]((2,))==(2,)
    with pytest.raises(ValueError):D["retract_base_dihedral"]((3,))


def test_checker_imports_no_project_or_discovery_module():
    for node in ast.walk(ast.parse(SCRIPT.read_text())):
        if isinstance(node,ast.Import):
            assert all(not x.name.startswith("huang_hurwitz") for x in node.names)
        if isinstance(node,ast.ImportFrom):
            assert not (node.module or "").startswith("huang_hurwitz")
