#!/usr/bin/env python3
"""Independent full-Magnus groupoid replay and exact module-basis witnesses.

No producer/model, SymPy, NumPy, Hermite or Smith algorithm imports.
The actual-image kernel theorem remains the ordinary boundary argument.
"""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).resolve().parents[1]
PREVIOUS=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_class_two_collision.py"))
K=PREVIOUS["K"];HELP=PREVIOUS["HELP"]
mul,inv,canonical,same=(K[k] for k in ("mul","inverse","canonical","same"))
PAIRS=K["PAIRS"];EYE=K["EYE"];ZERO=K["ZERO"]
NORMAL=((1,),(3,1,2,-1,-3),(1,2,1,2,3,3,3),(4,))


def mv(a,v):return [sum(x*y for x,y in zip(row,v)) for row in a]
def wedge(a):return [[a[i][r]*a[j][s]-a[i][s]*a[j][r] for r,s in PAIRS] for i,j in PAIRS]
def rawact(l,t):return mul(mul(wedge(l),t),inv(l))
def nprod(a,b):
    v,z=a;w,u=b
    return [x+y for x,y in zip(v,w)],[x+y+Q(v[i]*w[j]-v[j]*w[i],2) for x,y,(i,j) in zip(z,u,PAIRS)]
def ninv(a):return [-x for x in a[0]],[-x for x in a[1]]


def magnus(w):
    v=[0]*5;m=[[0]*5 for _ in range(5)]
    for x in w:
        if type(x) is not int or not 1<=abs(x)<=5:raise ValueError("bad rank-five free letter")
        j,s=abs(x)-1,1 if x>0 else -1
        for i in range(5):m[i][j]+=s*v[i]
        if s<0:m[j][j]+=1
        v[j]+=s
    return v,[Q(m[i][j]-m[j][i],2) for i,j in PAIRS]


PLOG=magnus(K["sub"]((5,),K["OLD"]))
BLOG=magnus(K["sub"](K["SECOND"],K["OLD"]))
S=PLOG[0]
ID=(EYE,ZERO,([0]*5,[0]*10))


def apply(state,value):
    l,t,_=state;v,z=value;w=mv(l,v)
    return w,[x+y for x,y in zip(mv(wedge(l),z),mv(t,w))]


def fm(left,right):
    l,t,a=left;m,u,b=right;acted=rawact(l,u)
    return mul(l,m),[[x+y for x,y in zip(r,s)] for r,s in zip(t,acted)],nprod(a,apply(left,b))


def fi(state):
    l,t,a=state;li=inv(l);tt=[[-x for x in row] for row in rawact(li,t)]
    return li,tt,apply((li,tt,ID[2]),ninv(a))


def fencode(g):
    columns=[magnus(w) for w in K["old_action"](g)]
    l=[list(row) for row in zip(*(v for v,z in columns))]
    t=mul([list(row) for row in zip(*(z for v,z in columns))],inv(l))
    a=magnus(K["sub"](K["inv"](g[2]),K["OLD"]))
    state=l,t,a
    if not boundary(state):raise ValueError("geometric primitive lost boundary/arc data")
    return state


def boundary(state):return apply(state,PLOG)==PLOG and apply(state,BLOG)==nprod(nprod(ninv(state[2]),BLOG),state[2])


def ints(v):
    if any(Q(x).denominator!=1 for x in v):raise ValueError("nonintegral lattice data")
    return [int(x) for x in v]


def fd(state):
    l,t,(v,z)=state
    return {"linear":[ints(row) for row in l],"based_IA":K["serial"](t),
            "inverse_arc":{"homology":ints(v),"central":[[Q(x).numerator,Q(x).denominator] for x in z]}}


def fold(w,states):
    out=ID
    for x in w:
        if type(x) is not int or not 1<=abs(x)<=len(states):raise ValueError("bad signed generator")
        out=fm(out,states[abs(x)-1] if x>0 else fi(states[-x-1]))
    return out


def ia(a):
    l,t,(v,z)=a
    if l!=EYE or mv(t,S)!=[0]*10:raise ValueError("not a boundary-fixing IA image")
    m=v[4]
    if v!=[m*x for x in S]:raise ValueError("nonperipheral arc homology")
    return ints([t[i][j] for i in range(10) for j in range(4)]+[m]+[x-m*y for x,y in zip(z,PLOG[1])])


def unia(v):
    if len(v)!=51 or any(type(x) is not int for x in v):raise ValueError("bad 51-coordinate IA vector")
    t=[]
    for i in range(10):
        row=list(map(Q,v[4*i:4*i+4]));row.append(-sum(x*y for x,y in zip(row,S[:4]))/S[4]);t.append(row)
    m=v[40]
    return EYE,t,([m*x for x in S],[m*x+y for x,y in zip(PLOG[1],v[41:])])


def imatrix(a,n,m):
    if not isinstance(a,list) or len(a)!=n or any(not isinstance(r,list) or len(r)!=m or any(type(x) is not int for x in r) for r in a):
        raise ValueError("bad integer witness matrix")
    return tuple(tuple(row) for row in a)


def outer(state):
    return {"linear":[ints(r) for r in state[0]],"outer_IA":K["serial"](canonical(state[1]))}


@lru_cache(maxsize=1)
def setup():
    old=json.loads((ROOT/"search/matsumoto_class_two_collision.json").read_text());PREVIOUS["verify"](old)
    base=json.loads((ROOT/"search/matsumoto_zero_sector.json").read_text())
    pushes=[K["pair"](tuple(tuple(x) for x in r["images"]),tuple(tuple(x) for x in r["inverse_images"]),tuple(r["arc_image_prefix"])) for r in base["pushes"]]
    primitives=[K["raw"](i) for i in range(1,6)]+pushes+[K["extension"](i) for i in range(1,6)]
    states=[fencode(g) for g in primitives]
    for state,g in zip(states,primitives):
        if fi(state)!=fencode(K["pinv"](g)) or fm(state,fi(state))!=ID:raise ValueError("primitive inverse mismatch")
    source=[fencode(K["raw_word"](tuple(r["chain_word"]))) for r in base["source"]]
    units=[fencode(K["pair"](tuple(tuple(x) for x in r["images"]),tuple(tuple(x) for x in r["inverse_images"]),tuple(r["arc_image_prefix"]))) for r in base["positive_boundary_twists"]]
    diagonal=fm(*units)
    if fold((1,2,3,4)*2,source)!=diagonal or source[3]!=ID or diagonal[:2]!=units[0][:2]:
        raise ValueError("primitive framing saturation failed")
    state=ID;steps=[]
    for i,x in enumerate(old["geometric_word"]):
        target=fm(state,states[abs(x)-1] if x>0 else fi(states[-x-1]))
        if not boundary(target):raise ValueError("framed prefix boundary mismatch")
        same(outer(state),old["representation_steps"][i]["input"]);same(outer(target),old["representation_steps"][i]["output"])
        steps.append({"operation":"right-framed-class-two-compose","position":i,"letter":x,
                      "input":fd(state),"output":fd(target),"checker":True})
        state=target
    p=states[5];r=fold((1,2,-1,-2),states[5:9])
    origins=[];origin_states=[]
    for u in (p,fm(p,r)):
        seeds=[fm(fm(fm(u,h),fi(u)),fi(fold(w,source))) for h,w in zip(source,NORMAL)]
        oo=[{"kind":"diagonal-boundary-product"}]+[{"kind":"normalized-source-seed","source_index":i} for i in range(4)]
        vv=[diagonal]+seeds
        for x in (1,2,3,-1,-2,-3):
            h=source[abs(x)-1] if x>0 else fi(source[-x-1])
            for i,seed in enumerate(seeds):
                vv.append(fm(fm(h,seed),fi(h)));oo.append({"kind":"source-conjugated-seed","source_letter":x,"source_index":i})
        origins.append([{**o,"vector":ia(v)} for o,v in zip(oo,vv)]);origin_states.append(vv)
    return old,source,states,units,diagonal,state,steps,origins,origin_states


@lru_cache(maxsize=None)
def module(family,bkey,ckey,pivots):
    old,source,states,units,diagonal,g,steps,origins,origin_states=setup()
    b=[list(row) for row in bkey];co=[list(row) for row in ckey]
    if len(pivots)!=4 or len(set(pivots))!=4 or any(type(i) is not int or not 0<=i<51 for i in pivots):raise ValueError("bad module pivots")
    a=[[o["vector"][i] for o in origins[family]] for i in range(51)]
    if mul(a,co)!=b:raise ValueError("basis has no actual integral origin expression")
    minor=[b[i] for i in pivots];det=HELP["determinant"](minor)
    if not det:raise ValueError("dependent basis")
    def coordinates(v):
        c=HELP["solve"](minor,[v[i] for i in pivots])
        if any(Q(x).denominator!=1 for x in c) or any(sum(x*y for x,y in zip(row,c))!=z for row,z in zip(b,v)):
            raise ValueError("nonintegral or invalid whole-module membership")
        return ints(c)
    oc=[coordinates(o["vector"]) for o in origins[family]]
    actions=[]
    for x in (1,2,3,-1,-2,-3):
        h=source[abs(x)-1] if x>0 else fi(source[-x-1])
        cols=[coordinates(ia(fm(fm(h,unia([row[j] for row in b])),fi(h)))) for j in range(4)]
        actions.append({"source_letter":x,"matrix":[list(row) for row in zip(*cols)]})
    proj=[]
    for j in range(4):proj.append([x for row in canonical(unia([r[j] for r in b])[1]) for x in row])
    pc=[]
    for j in range(4):
        if HELP["matrix_rank"]([proj[k] for k in pc]+[proj[j]])>len(pc):pc.append(j)
    projected=[list(row) for row in zip(*proj)];pr=[]
    for i,row in enumerate(projected):
        if HELP["matrix_rank"]([[projected[k][j] for j in pc] for k in pr]+[[row[j] for j in pc]])>len(pr):pr.append(i)
    if len(pc)!=3 or len(pr)!=3:raise ValueError("outer rank not three")
    pm=[[projected[i][j] for j in pc] for i in pr]
    out={"origins":origins[family],"basis":b,"basis_from_origins":co,"origin_coordinates":oc,
         "pivot_rows":list(pivots),"minor_determinant":int(det),"generator_actions":actions,"diagonal_coordinates":coordinates(ia(diagonal)),
         "outer_rank_witness":{"rows":pr,"columns":pc,"minor":[ints(row) for row in pm],"determinant":int(HELP["determinant"](pm))}}
    return out,coordinates


def tensor_injection():
    matrix=[[S[a]*(int(b==i and c==j)-int(b==j and c==i))-(int(a==i and b==j)-int(a==j and b==i))*S[c]
             for i,j in PAIRS] for a,b,c in product(range(5),repeat=3)]
    rows=[]
    for i,row in enumerate(matrix):
        if HELP["matrix_rank"]([matrix[j] for j in rows]+[row])>len(rows):rows.append(i)
        if len(rows)==10:break
    minor=[matrix[i] for i in rows];det=HELP["determinant"](minor)
    if len(rows)!=10 or not det:raise ValueError("boundary degree-three injection failed")
    return {"rows":rows,"minor":minor,"determinant":int(det)}


def verify(data):
    try:
        old,source,states,units,diagonal,g,steps,origins,origin_states=setup()
        modules=[];coords=[]
        for family in range(2):
            row=data["modules"][family]
            b=imatrix(row["basis"],51,4);c=imatrix(row["basis_from_origins"],29,4)
            dd,cc=module(family,b,c,tuple(row["pivot_rows"]));modules.append(dd);coords.append(cc)
        b0=modules[0]["basis"];trans=[]
        for j in range(4):trans.append(coords[1](ia(fm(fm(g,unia([r[j] for r in b0])),fi(g)))))
        mt=[list(row) for row in zip(*trans)];det=HELP["determinant"](mt)
        if det!=1:raise ValueError("nonunimodular framed transport")
        icols=[HELP["solve"](mt,[int(i==j) for i in range(4)]) for j in range(4)];mi=[ints(row) for row in zip(*icols)]
        residuals=[]
        for row in old["source_normalization"][:3]:
            h=source[row["source_index"]];lift=fold(tuple(row["source_word"]),source)
            vector=ia(fm(fm(fm(g,h),fi(g)),fi(lift)))
            residuals.append({"source_index":row["source_index"],"target_source_word":row["source_word"],"vector":vector,"coordinates":coords[1](vector)})
        bad=unia([0]*41+[1]+[0]*9)
        if not boundary(bad) or outer(bad)!=outer(ID):raise ValueError("bad-geometry control not boundary-compatible")
        expected={"schema":"huang-hurwitz/matsumoto-framed-collision/v1","relation_registry":"matsumoto-framed-class-two-kernel/v1",
            "inputs":{name:sha256((ROOT/"search"/name).read_bytes()).hexdigest()
                      for name in ("matsumoto_class_two_collision.json","matsumoto_zero_sector.json")},
            "coordinate_conventions":{"arc":"inverse of the connecting-arc prefix, in the old free basis",
                "IA":"ten rows of first four based-IA columns, peripheral arc exponent m, then arc center minus m log(p); 51 integers"},
            "geometric_primitives":[{"letter":i,"state":fd(s)} for i,s in enumerate(states,1)],
            "boundary_units":[fd(s) for s in units],"diagonal_source_product":fd(diagonal),"diagonal_IA_vector":ia(diagonal),"based_unit_saturation":True,
            "degree_three_injection":tensor_injection(),"nonprolongable_control":{"state":fd(bad),"central_arc_coordinate":0,
                "reason":"Boundary-compatible modulo gamma3, but its nonzero degree-three commutator prevents any exact boundary-preserving prolongation."},
            "source_normalization_words":[list(w) for w in NORMAL],"modules":modules,
            "geometric_word":old["geometric_word"],"framed_steps":steps,"final_state":fd(g),
            "kernel_transport":{"matrix":mt,"inverse":mi,"determinant":1},"source_residual_memberships":residuals,
            "theorem":"The same actual labelled-boundary g conjugates the COMPLETE two-object class-two groupoid subgroup images of F_(1,0) and F_(1,1), retaining both boundary frames.",
            "claim_levels":{"exact_framed_replays_and_lattices":"exact_external","actual_image_kernel_and_whole_subgroups":"exact_external"},
            "proof_reference":"reports/MATSUMOTO_FRAMED_CLASS_TWO_COLLISION.md",
            "scope":"Actual-image kernel and whole-subgroup proofs use boundary prolongability and deck symmetry. Replays are framed representation operations, not Hurwitz moves or a full Lean theorem.",
            "not_claimed":["realizability of every abstract truncated groupoid automorphism","a rank-two kernel for the unrestricted abstract truncated model",
                           "Hurwitz equivalence of ordered tuples or original fibrations","classification of all sections or a new underlying fibration","a complete formalization or novelty"]}
        same(data,expected)
        return {"framed_steps":225,"kernel_ranks":[4,4],"origin_vectors":[29,29],"boundary_units":2,"transport_determinant":1,"claim":"framed subgroup images only"}
    except (KeyError,IndexError,TypeError,ZeroDivisionError,StopIteration) as exc:
        raise ValueError("malformed framed collision certificate") from exc


if __name__=="__main__":
    print("PASS independent whole framed collision:",verify(json.loads((ROOT/"search/matsumoto_framed_collision.json").read_text())))
    print("Scope: actual framed class-two subgroup images; boundary-kernel and whole-group arguments are ordinary proofs, not a Hurwitz or Lean theorem.")
