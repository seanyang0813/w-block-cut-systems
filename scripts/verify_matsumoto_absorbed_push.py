#!/usr/bin/env python3
"""Stdlib exact replay; the covering/kernel geometry is an ordinary proof."""
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
V=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_two_boundary_stabilizer.py"))
Z,F=V["Z"],V["F"]
K=Z["K"]
red,inv,sub,mul,pinv=(Z[k] for k in ("red","inv","sub","pmul","pinv"))
exact,fields=F["exact"],F["fields"]
B=Z["B"]
R=(1,2,3,4,5,5,4,3,2,1)
FULL=(1,2,3,4,5)*6
BASIS=((1,1),)+tuple((i,-1) for i in range(2,6))+tuple((1,i) for i in range(2,6))
KS=((-4,3,-2),(-4,3,-2,1,-2),(-4,3,-2,1,-3),
    (-4,3,-2,1,-4),(-4,3,-2,1,-4,3,-2,1),(-4,3,-2,1))
ELIM=((),(1,),(2,),(3,),(4,),(-1,),(-2,),(-3,),(-4,))
RELATOR=(4,-3,2,-1,-4,3,-2,1)
NAMES=("matsumoto_peripheral.json","matsumoto_two_boundary_stabilizer.json")


def conj(g,w): return red(g+w+inv(g))
def surface(w): return K["sub"](K["cover"](K["orbi_red"](w)),K["CAP"])
def epsilon(w): return [sum((-1)**j*int(abs(x)==i) for j,x in enumerate(w)) for i in range(1,6)]


def schreier(w):
    lookup={():0}
    for i,u in enumerate(BASIS,1):
        lookup[u],lookup[inv(u)]=i,-i
    out,parity=[],0
    for x in w:
        nxt=1-parity
        t=red(((1,) if parity else ())+(x,)+((-1,) if nxt else ()))
        if t not in lookup: raise ValueError("not a valid Schreier edge")
        if lookup[t]: out.append(lookup[t])
        parity=nxt
    if parity: raise ValueError("odd loop does not fix both labels")
    return red(out)


@lru_cache(maxsize=1)
def expected_steps():
    steps=[]
    transports=[tuple(-j for j in range(i-1,0,-1)) for i in range(1,7)]
    rs=[conj(m,R) for m in transports]
    braids=[R+R]+[red(rs[i]+inv(R)) for i in range(1,5)]+[red(R+rs[i]) for i in range(1,5)]
    loops=tuple(surface(w) for w in BASIS)
    for i,(w,b,v) in enumerate(zip(BASIS,braids,loops),1):
        sphere=K["based"](b)
        images=K["pointed_images"](b)
        residuals=[K["closed_reduce"](red(y+inv(conj(v,(j,))))) for j,y in enumerate(images,1)]
        if sphere!=tuple(conj(w,(j,)) for j in range(1,6)) or any(residuals): raise ValueError("incorrect actual marked forgetting or even-cover map")
        if schreier(w)!=(i,): raise ValueError("the declared nine words are not their Schreier basis")
        steps.append({"position":len(steps),"operation":"even-cover-forgetting-generator",
            "input":{"basis_index":i,"sphere_loop":list(w),"braid_word":list(b)},
            "output":{"surface_loop":list(v),"based_sphere_images":[list(x) for x in sphere],"marked_images":[list(x) for x in images],
                      "closed_inner_residuals":[list(x) for x in residuals],"epsilon":epsilon(w)},"checker":True})
    h=R+R+inv(FULL)
    t=Z["pair"](Z["ID"],Z["ID"],inv(Z["SECOND"]))
    cap=Z["ID"][:4]+(B,)
    periph=[]
    for i,(m,k) in enumerate(zip(transports,KS),1):
        xi=(i,) if i<6 else (-5,-4,-3,-2,-1)
        square=xi+xi
        b=conj(m,h)
        sphere=K["based"](b)
        g=Z["raw_word"](b)
        w=conj(k,inv(B))
        p=V["push_word"](w)
        capped=tuple(sub(y,cap) for y in g[0][:4])
        sch=schreier(square)
        filled=sub(sch,loops)
        if sphere!=tuple(conj(square,(j,)) for j in range(1,6)) or sub(inv(g[2]),cap)!=w or g!=mul(mul(p,pinv(t)),pinv(t)) or capped!=Z["ID"][:4] or K["closed_reduce"](filled):
            raise ValueError("full framing, cap, source or peripheral equality failed")
        periph.append(sch)
        steps.append({"position":len(steps),"operation":"framed-Weierstrass-peripheral",
            "input":{"puncture":i,"sphere_loop":list(square),"transport":list(m),"braid_word":list(b),"source_conjugator":list(k),"boundary_exponent":-2},
            "output":{"schreier_word":list(sch),"filled_surface_loop":list(filled),"based_sphere_images":[list(x) for x in sphere],
                      "source_push_word":list(w),"full_state":Z["pdict"](g),"push_state":Z["pdict"](p),
                      "first_cap_images":[list(x) for x in capped]},"checker":True})
    reduced=[sub(w,ELIM) for w in periph]
    v=loops[1:5]
    iv=((1,-2,3,-4),(1,1,-2,3,-4),(2,1,-2,3,-4),(3,1,-2,3,-4))
    if any(reduced[:5]) or reduced[5]!=RELATOR or sub(RELATOR,v)!=inv(B) or tuple(sub(w,v) for w in iv)!=Z["ID"][:4] or tuple(sub(w,iv) for w in v)!=Z["ID"][:4]:
        raise ValueError("filling is not the specified surface group")
    steps.append({"position":len(steps),"operation":"nonabelian-filling-presentation",
        "input":{"peripheral_relators":[list(w) for w in periph],"elimination":[list(w) for w in ELIM]},
        "output":{"reduced_relators":[list(w) for w in reduced],"remaining_surface_relator":list(RELATOR),
                  "remaining_basis_in_handles":[list(x) for x in v],"handles_in_remaining_basis":[list(x) for x in iv],
                  "relator_in_handles":list(inv(B))},"checker":True})
    unit=tuple(conj(B,(i,)) for i in range(1,5))
    if K["pointed_images"](FULL)!=unit: raise ValueError("nonprimitive or wrong boundary unit")
    steps.append({"position":len(steps),"operation":"primitive-first-boundary-unit",
        "input":{"full_twist":list(FULL)},"output":{"first_cap_images":[list(w) for w in unit],"positive_unit_exponent":1},"checker":True})
    c=(2,3,-2,-3)
    s=sub(c,BASIS)
    filled=sub(c,loops)
    negative=K["closed_reduce"](filled)
    if any(epsilon(s)) or not negative: raise ValueError("lost the nonabelian versus homological distinction")
    steps.append({"position":len(steps),"operation":"relative-homology-only-control",
        "input":{"even_basis_word":list(c),"sphere_loop":list(s)},
        "output":{"epsilon":epsilon(s),"surface_loop":list(filled),"closed_Dehn_reduced":list(negative),"nonabelian_filling_nontrivial":True},"checker":True})
    return steps


def verify(data):
    header={"schema":"huang-hurwitz/matsumoto-absorbed-push-geometry/v1",
        "relation_registry":"absorbed-push-filling-controls/v1",
        "inputs":{n:sha256((ROOT/"search"/n).read_bytes()).hexdigest() for n in NAMES},
        "claim_levels":{"finite_source_controls":"exact_external","absorbed_subgroup_geometry":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_ABSORBED_PUSH_GEOMETRY.md",
        "scope":"Finite actual forgetting, filling and full framing controls; the infinite-rank subgroup identification is an ordinary proof.",
        "not_claimed":["Six words form a finite group basis","Normality of the absorbed subgroup in the full source F4",
                       "Equality with the full relative-homology epsilon kernel","Classification of arbitrary nonzero push pairs",
                       "A full Lean proof of geometry","An elementary Hurwitz replay log","A canonical based isomorphism without marking choices"]}
    try:
        fields(data,(*header,"steps"))
        for k,value in header.items(): exact(data[k],value,"invalid absorbed-push header or proof scope")
        exact(data["steps"],expected_steps(),"invalid actual forgetting, peripheral, framing or filling control")
    except (KeyError,IndexError,TypeError,StopIteration) as exc:
        raise ValueError("malformed absorbed-push geometry artifact") from exc
    return {"even_cover_generators":9,"framed_peripherals":6,"boundary_exponent":-2,
            "registered_operations":18,"scope":"finite actual source controls; ordinary infinite-rank/geometry proof separate"}


if __name__=="__main__":
    data=json.loads((ROOT/"search/matsumoto_absorbed_push_geometry.json").read_text())
    print("PASS independent absorbed-push geometry:",verify(data))
    print("Scope: exact finite controls, not a formal proof of the covering or infinite-rank theorem.")
