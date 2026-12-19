"""Restore both boundary frames and certify the same whole-image collision."""
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path
import sympy as sp
from sympy import ZZ
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

from .certificate import certificate_json
from .class_two_outer import PAIRS,serialized
from .class_two_groupoid import (GroupoidTwo,IDENTITY,P_LOG,B_LOG,BOUNDARY_HOMOLOGY,
    encode_groupoid,fold,ia_coordinates,from_ia_coordinates)
from .matsumoto_class_two_collision import audit as outer_audit
from .matsumoto_section_power import integers
from .matsumoto_zero_sector import source_words
from .two_boundary_groupoid import raw_generator,raw_word,extension_generator,push_basis,positive_boundary_twists

SCHEMA="huang-hurwitz/matsumoto-framed-collision/v1"
REGISTRY="matsumoto-framed-class-two-kernel/v1"
NORMAL_WORDS=((1,),(3,1,2,-1,-3),(1,2,1,2,3,3,3),(4,))


def integer_vector(v):
    if any(Fraction(x).denominator!=1 for x in v):raise ValueError("nonintegral lattice coefficient")
    return [int(x) for x in v]


def module_certificate(source,u,diagonal):
    seeds=[u.compose(h).compose(u.inverse()).compose(fold(w,source).inverse()) for h,w in zip(source,NORMAL_WORDS)]
    origin_states=[diagonal]+seeds
    origins=[{"kind":"diagonal-boundary-product"}]+[{"kind":"normalized-source-seed","source_index":i} for i in range(4)]
    for x in (1,2,3,-1,-2,-3):
        h=source[abs(x)-1] if x>0 else source[-x-1].inverse()
        for i,seed in enumerate(seeds):
            origin_states.append(h.compose(seed).compose(h.inverse()))
            origins.append({"kind":"source-conjugated-seed","source_letter":x,"source_index":i})
    columns=[sp.Matrix(ia_coordinates(v)) for v in origin_states]
    a=sp.Matrix.hstack(*columns)
    basis=hermite_normal_form(a)
    if basis.shape!=(51,4):raise AssertionError("unexpected framed whole-kernel rank")
    pivots=list(basis.T.rref()[1]);minor=basis[pivots,:]
    def coordinates(v):
        c=minor.inv()*v[pivots,:]
        if basis*c!=v or any(sp.denom(x)!=1 for x in c):raise AssertionError("module is not integrally closed")
        return integer_vector(c)
    d,left,right=(v.to_Matrix() for v in smith_normal_decomp(DomainMatrix.from_Matrix(a[pivots,:]).convert_to(ZZ)))
    bc=[]
    for j in range(4):
        rhs=left*basis[pivots,j];v=sp.zeros(a.cols,1)
        for i in range(4):v[i]=rhs[i]/d[i,i]
        c=right*v
        if a*c!=basis[:,j]:raise AssertionError("basis has no actual integer origin expression")
        bc.append(integer_vector(c))
    origin_coordinates=[coordinates(v) for v in columns]
    actions=[]
    for x in (1,2,3,-1,-2,-3):
        h=source[abs(x)-1] if x>0 else source[-x-1].inverse()
        cols=[]
        for j in range(4):
            value=h.compose(from_ia_coordinates(integer_vector(basis[:,j]))).compose(h.inverse())
            cols.append(coordinates(sp.Matrix(ia_coordinates(value))))
        actions.append({"source_letter":x,"matrix":[list(row) for row in zip(*cols)]})
    projected=sp.Matrix.hstack(*(sp.Matrix([x for row in from_ia_coordinates(integer_vector(basis[:,j])).outer()[1] for x in row]) for j in range(4)))
    pc=list(projected.rref()[1]);pr=list(projected[:,pc].T.rref()[1])
    if len(pc)!=3 or len(pr)!=3:raise AssertionError("outer kernel rank is not three")
    out={"origins":[{**o,"vector":integer_vector(v)} for o,v in zip(origins,columns)],
         "basis":integers(basis.tolist()),"basis_from_origins":[list(row) for row in zip(*bc)],
         "origin_coordinates":origin_coordinates,"pivot_rows":pivots,"minor_determinant":int(minor.det()),
         "generator_actions":actions,"diagonal_coordinates":coordinates(columns[0]),
         "outer_rank_witness":{"rows":pr,"columns":pc,"minor":integers(projected[pr,pc].tolist()),"determinant":int(projected[pr,pc].det())}}
    return out,basis,coordinates


def tensor_injection():
    triples=tuple(product(range(5),repeat=3));s=BOUNDARY_HOMOLOGY
    matrix=sp.Matrix([[s[a]*(int(b==i and c==j)-int(b==j and c==i))
                       -(int(a==i and b==j)-int(a==j and b==i))*s[c] for i,j in PAIRS] for a,b,c in triples])
    rows=list(matrix.T.rref()[1]);minor=matrix[rows,:]
    if len(rows)!=10 or not minor.det():raise AssertionError("degree-three boundary tensor is not injective")
    return {"rows":rows,"minor":integers(minor.tolist()),"determinant":int(minor.det())}


@lru_cache(maxsize=1)
def _audit():
    outer=outer_audit()
    primitives=tuple(raw_generator(i) for i in range(1,6))+push_basis()+tuple(extension_generator(i) for i in range(1,6))
    states=[encode_groupoid(g) for g in primitives]
    units=[encode_groupoid(g) for g in positive_boundary_twists()]
    source=[encode_groupoid(raw_word(w)) for w in source_words()]
    diagonal=units[0].compose(units[1])
    if fold((1,2,3,4)*2,source)!=diagonal or source[3]!=IDENTITY:
        raise AssertionError("boundary product or separating-source calibration failed")
    if (diagonal.linear,diagonal.based_IA)!=(units[0].linear,units[0].based_IA):
        raise AssertionError("based source does not contain the primitive inner boundary unit")
    word=tuple(outer["geometric_word"]);value=IDENTITY;steps=[]
    for i,x in enumerate(word):
        target=value.compose(states[abs(x)-1] if x>0 else states[-x-1].inverse())
        if not target.preserves_boundaries():raise AssertionError("framed prefix lost boundary compatibility")
        for name,v in (("input",value),("output",target)):
            l,t=v.outer();projection={"linear":integers(l),"outer_IA":serialized(t)}
            if projection!=outer["representation_steps"][i][name]:raise AssertionError("framed-to-outer projection disagrees")
        steps.append({"operation":"right-framed-class-two-compose","position":i,"letter":x,
                      "input":value.as_dict(),"output":target.as_dict(),"checker":True})
        value=target
    p=states[5];r=fold((1,2,-1,-2),states[5:9])
    modules=[];bases=[];coordinates=[]
    for u in (p,p.compose(r)):
        data,b,c=module_certificate(source,u,diagonal);modules.append(data);bases.append(b);coordinates.append(c)
    transport=[]
    for j in range(4):
        a=from_ia_coordinates(integer_vector(bases[0][:,j]));v=value.compose(a).compose(value.inverse())
        transport.append(coordinates[1](sp.Matrix(ia_coordinates(v))))
    mt=sp.Matrix.hstack(*(sp.Matrix(v) for v in transport))
    if mt.det()!=1:raise AssertionError("framed whole-kernel transport is not unimodular")
    residuals=[]
    for row in outer["source_normalization"][:3]:
        h=source[row["source_index"]];lift=fold(tuple(row["source_word"]),source)
        residual=value.compose(h).compose(value.inverse()).compose(lift.inverse())
        v=sp.Matrix(ia_coordinates(residual));c=coordinates[1](v)
        residuals.append({"source_index":row["source_index"],"target_source_word":row["source_word"],
                          "vector":integer_vector(v),"coordinates":c})
    bad=from_ia_coordinates([0]*41+[1]+[0]*9)
    if not bad.preserves_boundaries() or bad.outer()!=IDENTITY.outer():raise AssertionError("bad-geometry control is not truncated-compatible")
    root=Path(__file__).resolve().parents[2]
    return {"schema":SCHEMA,"relation_registry":REGISTRY,
        "inputs":{name:sha256((root/"search"/name).read_bytes()).hexdigest()
                  for name in ("matsumoto_class_two_collision.json","matsumoto_zero_sector.json")},
        "coordinate_conventions":{"arc":"inverse of the connecting-arc prefix, in the old free basis",
                                  "IA":"ten rows of first four based-IA columns, peripheral arc exponent m, then arc center minus m log(p); 51 integers"},
        "geometric_primitives":[{"letter":i,"state":s.as_dict()} for i,s in enumerate(states,1)],
        "boundary_units":[s.as_dict() for s in units],"diagonal_source_product":diagonal.as_dict(),
        "diagonal_IA_vector":list(ia_coordinates(diagonal)),"based_unit_saturation":True,
        "degree_three_injection":tensor_injection(),
        "nonprolongable_control":{"state":bad.as_dict(),"central_arc_coordinate":0,
            "reason":"Boundary-compatible modulo gamma3, but its nonzero degree-three commutator prevents any exact boundary-preserving prolongation."},
        "source_normalization_words":[list(w) for w in NORMAL_WORDS],"modules":modules,
        "geometric_word":list(word),"framed_steps":steps,"final_state":value.as_dict(),
        "kernel_transport":{"matrix":integers(mt.tolist()),"inverse":integers(mt.inv().tolist()),"determinant":1},
        "source_residual_memberships":residuals,
        "theorem":"The same actual labelled-boundary g conjugates the COMPLETE two-object class-two groupoid subgroup images of F_(1,0) and F_(1,1), retaining both boundary frames.",
        "claim_levels":{"exact_framed_replays_and_lattices":"exact_external","actual_image_kernel_and_whole_subgroups":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_FRAMED_CLASS_TWO_COLLISION.md",
        "scope":"Actual-image kernel and whole-subgroup proofs use boundary prolongability and deck symmetry. Replays are framed representation operations, not Hurwitz moves or a full Lean theorem.",
        "not_claimed":["realizability of every abstract truncated groupoid automorphism","a rank-two kernel for the unrestricted abstract truncated model",
                       "Hurwitz equivalence of ordered tuples or original fibrations","classification of all sections or a new underlying fibration","a complete formalization or novelty"]}


def audit():return deepcopy(_audit())


def verify(data):
    if certificate_json(data)!=certificate_json(_audit()):raise ValueError("framed collision artifact mismatch")
