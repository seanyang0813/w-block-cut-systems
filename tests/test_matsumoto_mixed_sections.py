from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.matsumoto_mixed_sections import audit,smith_formula,verify

ROOT=Path(__file__).resolve().parents[1]
INDEPENDENT=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_mixed_sections.py"))


def test_stored_graph_and_independent_all_minors_checker():
    x=audit()
    assert json.loads((ROOT/"search/matsumoto_mixed_sections.json").read_text())==x
    verify(x)
    assert INDEPENDENT["verify"](x)=={"graph_rank":3,"ambient_row_index":4,"arithmetic_pairs":289,"claim":"necessary only"}


@pytest.mark.parametrize("a,b,expected",[(0,0,()),(0,-3,(3,6)),(1,7,(1,1,1)),(2,1,(1,2,4)),(2,2,(2,2,2)),(3,1,(1,1,3)),(4,2,(2,4,8)),(-6,-3,(3,6,12)),(10**12,0,(10**12,)*3)])
def test_formula_edges_parity_and_large_exponents(a,b,expected):
    assert smith_formula(a,b)==expected


@pytest.mark.parametrize("a,b",[(True,1),(1,False),(1.0,2),(1,"2")])
def test_noninteger_exponents_are_rejected(a,b):
    with pytest.raises(ValueError): smith_formula(a,b)


def test_blind_line_is_not_reported_as_hurwitz_equivalence():
    rows=[r for r in audit()["arithmetic_grid"] if r["a"]==1]
    assert {tuple(r["smith_factors"]) for r in rows}=={(1,1,1)}
    assert "Equal invariants do not prove" in audit()["scope"]


def test_actual_pushes_are_not_assumed_to_commute():
    assert audit()["noncommutation_control"]["actual_push_loop_commutator"]==[1,1,2,-1,-2,-1,2,1,-2,-1]
    assert "actual commutation of P and R" in audit()["not_claimed"]


def test_cached_audit_is_not_modified_by_a_caller():
    x=audit();x["arithmetic_grid"]=[]
    assert len(audit()["arithmetic_grid"])==289


@pytest.mark.parametrize("field",["registry","hash","phi","kernel","intertwiner","rho","row_basis","coordinates","selected_rows","minor","reverse","index","mixed","mixed_frame","commutator","formula","grid","saturation","claim","scope","boolean","unknown"])
def test_tampering_is_rejected_in_both_implementations(field):
    x=deepcopy(audit());row=x["row_lattice"]
    if field=="registry":x["relation_registry"]="unknown"
    elif field=="hash":x["input_sha256"]="0"*64
    elif field=="phi":x["graph_map"][0][0]=2
    elif field=="kernel":x["graph_kernel"]=[0,0,0]
    elif field=="intertwiner":x["intertwining"][0]["both_sides"][0][0]+=1
    elif field=="rho":x["rho_L_fixes_S"]=False
    elif field=="row_basis":row["basis"][0][0]=1
    elif field=="coordinates":row["all_rows_coordinates"][0][0]+=1
    elif field=="selected_rows":row["selected_source_rows"]=[0]*5
    elif field=="minor":row["selected_minor_determinant"]=0
    elif field=="reverse":row["basis_from_selected_rows"][0][0]+=1
    elif field=="index":row["index"]=1
    elif field=="mixed":x["actual_mixed_control"]["linear"][0][0]=2
    elif field=="mixed_frame":x["actual_mixed_control"]["groupoid"]["arc_image_prefix"]=[]
    elif field=="commutator":x["noncommutation_control"]["actual_push_loop_commutator"]=[]
    elif field=="formula":x["smith_formula"]["a_nonzero"]="(a,b)"
    elif field=="grid":x["arithmetic_grid"].pop()
    elif field=="saturation":x["arithmetic_grid"][0]["saturation_index"]=1
    elif field=="claim":x["claim_levels"]["mixed_equivalence_obstruction"]="formal"
    elif field=="scope":x["scope"]="Smith equality proves Hurwitz equivalence"
    elif field=="boolean":row["index"]=True
    else:x["unknown"]=True
    with pytest.raises(ValueError):verify(x)
    with pytest.raises(ValueError):INDEPENDENT["verify"](x)
