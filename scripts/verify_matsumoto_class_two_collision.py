#!/usr/bin/env python3
"""Independent realized-word replay and both whole-image containment gates.

Only stdlib tuple groupoids/full Magnus coefficients and exact arithmetic.
No producer, project-model, NumPy or SymPy imports.
"""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).resolve().parents[1]
PREVIOUS=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_integral_transport.py"))
HELP=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_commutator_section.py"))
K=PREVIOUS["K"]
same,mul,inv,act,minus=(K[k] for k in ("same","mul","inverse","act","minus"))
integral=HELP["integral"]
LINEAR=[[-1,1,3,-1,-1],[2,-1,-4,1,1],[-2,0,1,-1,1],[2,1,1,1,-2],[-2,1,3,0,1]]
MODULE=[[4,2,1],[-5,-2,-1],[2,1,1]]
J=(1,2,3,4)


def wi(w):return tuple(-x for x in reversed(w))
def power(w,n):return w*n if n>=0 else wi(w)*(-n)


def point_word(i):
    r=(1,2,3,4,5,5,4,3,2,1);m=tuple(range(-(i-1),0))
    return m+r+wi(m)+wi(r)


def make_word(base):
    b0,b2=(tuple(base["source"][i]["chain_word"]) for i in (0,2))
    base_word=(6,)*3+(-7,)*4+(9,)*2+power((1,5),-4)+wi((2,4))+power(wi(b2)+wi(b0),2)
    out=()
    for i,j,n in ((1,2,6),(1,3,-2),(2,3,1),(2,4,2)):
        out+=power((5+i,5+j,-5-i,-5-j),n)
    for i,n in ((2,1),(3,1),(4,-2),(5,1)):
        out+=power(tuple((9+abs(x))*(1 if x>0 else -1) for x in point_word(i)),n)
    return out+base_word


def normalizer_words():
    k0=J+(1,)+wi(J)+(-1,);k2=J+(3,)+wi(J)+(-3,)
    return ((1,0,k0+(1,)),(1,1,power(k0,6)+power(k2,3)+(-1,3,1)),
            (1,2,wi(k0)+(-1,-3)+wi(J)),(-1,0,wi(k0)+(1,)),
            (-1,1,wi(k2)+(3,)),(-1,2,k0+power(k2,-2)+(-3,)+wi(J)+(-1,)))


def sinverse(state):
    l,t=state;li=inv(l)
    return li,minus(K["ZERO"],act(li,t))


def smul(left,right):
    l,t=left;m,u=right
    acted=act(l,u)
    return mul(l,m),K["canonical"]([[x+y for x,y in zip(a,b)] for a,b in zip(t,acted)])


def sdict(state):
    l,t=state
    return {"linear":integral(l),"outer_IA":K["serial"](t)}


@lru_cache(maxsize=1)
def expected():
    PREVIOUS["verify"](json.loads((ROOT/"search/matsumoto_integral_transport.json").read_text()))
    base=json.loads((ROOT/"search/matsumoto_zero_sector.json").read_text())
    old=json.loads((ROOT/"search/matsumoto_commutator_section.json").read_text())
    pushes=[K["pair"](tuple(tuple(x) for x in row["images"]),tuple(tuple(x) for x in row["inverse_images"]),tuple(row["arc_image_prefix"])) for row in base["pushes"]]
    primitives=[K["raw"](i) for i in range(1,6)]+pushes+[K["extension"](i) for i in range(1,6)]
    states=[K["encode"](K["old_action"](g)) for g in primitives]
    for g,s in zip(primitives,states):
        if sinverse(s)!=K["encode"](K["old_action"](K["pinv"](g))):
            raise ValueError("signed primitive inverse or framing is inconsistent")
    state,steps=(K["EYE"],K["ZERO"]),[]
    word=make_word(base)
    for i,x in enumerate(word):
        generator=states[abs(x)-1]
        target=smul(state,generator if x>0 else sinverse(generator))
        steps.append({"operation":"right-geometric-representation-compose","position":i,"letter":x,
                      "input":sdict(state),"output":sdict(target),"checker":True})
        state=target
    l,t=state
    if l!=LINEAR:
        raise ValueError("actual primitive replay gives the wrong linear matrix")
    source=[K["encode"](K["old_action"](K["raw_word"](tuple(row["chain_word"]))))[0] for row in base["source"]]
    normalization=[]
    for sign,index,w in normalizer_words():
        h,log=K["EYE"],[]
        for i,x in enumerate(w):
            a=source[abs(x)-1];target=mul(h,a if x>0 else inv(a))
            log.append({"operation":"right-source-matrix-multiply","position":i,"letter":x,
                        "input":integral(h),"output":integral(target),"checker":True})
            h=target
        ll=l if sign>0 else inv(l)
        if h!=mul(mul(ll,source[index]),inv(ll)):
            raise ValueError("whole-source normalization is not proved in both directions")
        normalization.append({"conjugator_sign":sign,"source_index":index,"source_word":list(w),"target":integral(h),"steps":log})
    bp=old["augmentation_modules"]["P"]["basis"];br=old["augmentation_modules"]["R"]["basis"]
    phi=[[1,0,-1],[0,1,2]]
    targets=[[[bp[j][r][k]+sum(phi[i][j]*br[i][r][k] for i in range(2)) for k in range(5)] for r in range(10)] for j in range(3)]
    images=[]
    for j,b in enumerate(bp):
        image=act(l,b)
        target=[[sum(MODULE[i][j]*targets[i][r][k] for i in range(3)) for k in range(5)] for r in range(10)]
        if image!=target:raise ValueError("full integral module basis is not transported")
        images.append(integral(image))
    if HELP["determinant"](MODULE)!=1:raise ValueError("nonunimodular module transport")
    columns=[HELP["solve"](MODULE,[int(i==j) for i in range(3)]) for j in range(3)]
    inverse_module=integral([list(row) for row in zip(*columns)])
    rows=[[targets[j][i//5][i%5] for j in range(3)] for i in range(50)]
    pivots=[]
    for i,row in enumerate(rows):
        if HELP["matrix_rank"]([rows[j] for j in pivots]+[row])>len(pivots):pivots.append(i)
        if len(pivots)==3:break
    minor=[rows[i] for i in pivots]
    affine=[]
    for i,a in enumerate(source[:3]):
        v=minus(t,act(a,t));flat=[x for row in v for x in row]
        c=HELP["solve"](minor,[flat[j] for j in pivots])
        if any(Q(x).denominator!=1 for x in c) or any(sum(x*y for x,y in zip(row,c))!=v for row,v in zip(rows,flat)):
            raise ValueError("affine source displacement misses the integral target kernel")
        affine.append({"source_index":i,"translation":integral(v),"coordinates":[int(x) for x in c]})
    return {"schema":"huang-hurwitz/matsumoto-class-two-collision/v1","relation_registry":"matsumoto-realized-subgroup-conjugacy/v1",
        "inputs":{name:sha256((ROOT/"search"/name).read_bytes()).hexdigest()
                  for name in ("matsumoto_zero_sector.json","matsumoto_commutator_section.json","matsumoto_mixed_sections.json","matsumoto_integral_transport.json")},
        "geometric_alphabet":{"1-5":"actual raw chain G_i","6-9":"actual based pushes Q_(i-5)","10-14":"specified extensions E_(i-9)"},
        "generator_states":[{"letter":i,**sdict(s)} for i,s in enumerate(states,1)],
        "geometric_word":list(word),"representation_steps":steps,"final_state":sdict(state),"source_normalization":normalization,
        "module_transport":{"matrix":MODULE,"inverse":inverse_module,"determinant":1,"basis_images":images},
        "source_affine_membership":affine,
        "theorem":"An actual labelled-boundary mapping class g conjugates the COMPLETE class-two generated-subgroup images K_(1,0) and K_(1,1).",
        "claim_levels":{"finite_replays_and_memberships":"exact_external","whole_image_conjugacy":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_CLASS_TWO_COLLISION.md",
        "scope":"An actual geometric word is evaluated in the characteristic class-two outer representation. This proves subgroup-image conjugacy, not a Hurwitz path or actual fibration equivalence.",
        "not_claimed":["Hurwitz equivalence of the original mixed factorizations","Hurwitz equivalence of their ordered tuples even in this quotient",
                       "conjugacy of the full geometric factor-generated subgroups","a full mixed-word classification or all-section theorem",
                       "a complete Lean formalization or novelty"]}


def verify(data):
    same(data,expected())
    return {"geometric_primitives":14,"representation_steps":len(data["representation_steps"]),"normalizer_directions":6,"module_determinant":1,"claim":"subgroup images only"}


if __name__=="__main__":
    print("PASS independent realized class-two collision:",verify(json.loads((ROOT/"search/matsumoto_class_two_collision.json").read_text())))
    print("Scope: an actual geometric conjugator for complete quotient subgroup images, not Hurwitz equivalence of ordered tuples or fibrations.")
