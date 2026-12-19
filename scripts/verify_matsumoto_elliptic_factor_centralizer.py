#!/usr/bin/env python3
"""Independent stdlib audit of elliptic factor-centralizer source controls.

No producer, discovery script or project group model is imported. The
all-word BH/kernel theorem remains an ordinary proof. --write records this
fixed identity audit, NOT an expanded new Hurwitz certificate.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
R=runpy.run_path(str(ROOT/"scripts/replay_matsumoto_absorption.py"))
V=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_capping_stabilizer.py"))
P=V["PRIMITIVES"]
reduce,inverse,substitute=(P[x] for x in ("reduce","inverse","substitute"))
conj=lambda x,y:reduce(x+y+inverse(x))
ARTIFACT=ROOT/"search/matsumoto_elliptic_factor_centralizer.json"
PDF="papers/birman_hilden_1973_isotopies.pdf"
PDF_SHA="f5a89ba6c39799fa5820fd611f12e17175eaffd57442708c823e2d3af6f7b19a"
CERTS=(("certificates/matsumoto_stabilizer_t1_t5.json",4,(4,0)),
       ("certificates/matsumoto_stabilizer_t2_t4.json",5,(1,5)),
       ("certificates/matsumoto_stabilizer_t3.json",6,(6,2,2,6)))


def exact_word(data,rank):
    if not isinstance(data,(list,tuple)) or any(type(x) is not int or not 1<=abs(x)<=rank for x in data):
        raise ValueError("invalid exact source word")
    if reduce(data)!=tuple(data):
        raise ValueError("nonreduced exact source word")
    return tuple(data)


def chain(w):
    w=exact_word(w,7)
    gens=V["sources"]()
    return reduce(x for a in w for x in (gens[a-1] if a>0 else inverse(gens[-a-1])))


def raw_equal(x,y):
    return R["artin"](x)==R["artin"](y)


def closed_difference(x,y):
    """Actual closed genus-two equality: exact sphere inner loop PLUS parity."""
    delta=reduce(x+inverse(y))
    loop=V["inner"](P["action"](delta))
    if len(loop)%2:
        raise ValueError("odd inner loop is the nonidentity hyperelliptic class")
    return loop


def q_even(w):
    # Separate Schreier implementation in F(X,Y)*C2(t), transversal {1,X}.
    w=P["project"](w)
    table={(1,1):1,(1,2):2,(2,-1):3,(3,-1):4}
    table.update({P["quotient"](inverse(a)):-b for a,b in tuple(table.items())})
    table[()]=0
    parity=0
    out=[]
    for x in w:
        term=P["quotient"](((1,) if parity else ())+(x,)+((-1,) if not parity else ()))
        if term not in table:
            raise ValueError("invalid even quotient Schreier term")
        if table[term]:out.append(table[term])
        parity^=1
    if parity:raise ValueError("odd quotient loop")
    return reduce(out)


def candidate_form(w):
    """REJECTED candidate only: first rewrite index two, then free-product reduce."""
    w=exact_word(w,4)
    even=[];parity=0
    for x in w:
        if abs(x)==4:
            parity^=1
        else:
            label=2*(abs(x)-1)+parity+1
            even.append(label if x>0 else -label)
    stack=[]
    for x in even:
        free=abs(x)<=4
        tag="f" if free else "c"
        value=(x,) if free else ((1 if x>0 else -1,0) if abs(x)==5 else (0,1 if x>0 else -1))
        if stack and stack[-1][0]==tag:
            old=stack.pop()[1]
            value=reduce(old+value) if free else tuple(a+b for a,b in zip(old,value))
        if any(value):stack.append((tag,value))
    return [list((tag,list(value))) for tag,value in stack],parity


def replay_registered(data,g,positions):
    if data.get("schema")!="huang-hurwitz/factorization-certificate/v1" or data.get("group",{}).get("kind")!="artin_braid":
        raise ValueError("unknown source certificate model")
    if type(data["group"].get("strands")) is not int or data["group"]["strands"]!=6 or data.get("identity_claim") is not False:
        raise ValueError("wrong source product convention")
    metadata=data.get("metadata",{})
    if not raw_equal(R["word"](metadata.get("conjugator")),g):raise ValueError("wrong registered conjugator")
    if json.dumps(metadata.get("inverse_hurwitz_positions"))!=json.dumps(list(positions)):
        raise ValueError("wrong registered position declaration")
    a,b,c,j,*_=V["sources"]()
    b1=conj((1,1,2,3),(4,))
    source=(a,b1,b,c)*2
    def state(value):
        if not isinstance(value,list) or len(value)!=8:raise ValueError("expected eight source factors")
        return tuple(R["word"](x) for x in value)
    current=state(data.get("initial"))
    if not R["equal_states"](current,source):raise ValueError("wrong source tuple")
    total=R["artin"](R["product"](current))
    steps=data.get("steps")
    if not isinstance(steps,list) or len(steps)!=len(positions):raise ValueError("wrong move count")
    for step,position in zip(steps,positions):
        if step.get("kind")!="inverse_hurwitz" or step.get("invariant")!="equal_product" or step.get("verified") is not True:
            raise ValueError("unregistered source operation")
        if type(step.get("index")) is not int or step["index"]!=position:raise ValueError("wrong zero-based position")
        if not R["equal_states"](state(step.get("before")),current):raise ValueError("source before mismatch")
        x,y=current[position:position+2]
        pair=y,conj(inverse(y),x)
        if not raw_equal(reduce(x+y),R["product"](pair)):raise ValueError("local product changed")
        current=current[:position]+pair+current[position+2:]
        if not R["equal_states"](state(step.get("after")),current):raise ValueError("source after mismatch")
        if R["artin"](R["product"](current))!=total:raise ValueError("ordered total changed")
        if any(R["artin"](R["word"](step.get(k)))!=total for k in ("product_before","product_after")):
            raise ValueError("recorded ordered product changed")
    target=tuple(conj(g,x) for x in source)
    if not R["equal_states"](state(data.get("final")),current) or not R["equal_states"](current,target):
        raise ValueError("source endpoint mismatch")
    return len(steps)


@lru_cache(maxsize=1)
def _expected_cached():
    if (ROOT/PDF).exists() and sha256((ROOT/PDF).read_bytes()).hexdigest()!=PDF_SHA:raise ValueError("primary PDF source lock changed")
    gens=V["sources"]();a,b,c,j,p,q,s=gens
    z=(1,2,3,4,5)*6
    mirror=(4,5)*6
    if not raw_equal(j+j,z) or not raw_equal(conj(j,c),mirror) or not raw_equal(c+mirror,mirror+c):
        raise ValueError("raw source square or disjoint-chain relation failed")
    if raw_equal(conj(j,c+c),c+c) or raw_equal(c+c,c+mirror):
        raise ValueError("the raw c squared is not the symmetric lift of its closed class")
    steps=[]
    def add(name,inp,out):
        steps.append({"position":len(steps),"operation":name,"input":inp,"output":out,"checker":True})
    add("raw-central-square-and-mirrored-chains",{"c":list(c),"j":list(j)},
        {"j_squared":list(z),"mirrored_chain":list(mirror),"commutes":True,
         "raw_c_squared_commutes_with_j":False,"raw_c_squared_equals_symmetric_lift":False})
    hashes={}
    for name,i,positions in CERTS:
        path=ROOT/name
        hashes[name]=sha256(path.read_bytes()).hexdigest()
        count=replay_registered(json.loads(path.read_text()),gens[i],positions)
        add("registered-full-Hurwitz-replay",{"certificate":name},
            {"inverse_zero_based_positions":list(positions),"moves":count,"all_products_preserved":True})
    w=(-3,-2,3,2,3)
    partner=conj((4,),w)
    relation=reduce(w+partner+inverse(w)+inverse(partner))
    bad,parity=candidate_form(relation)
    if not bad or parity or not raw_equal(chain(relation),()):raise ValueError("missing candidate counterexample")
    if not raw_equal(conj(s,c),chain(w)):raise ValueError("wrong normalizer transport")
    add("rejected-presentation-counterexample",{"w":list(w),"source_relation":list(relation)},
        {"raw_identity":True,"candidate_syllables":bad,"candidate_parity":parity})
    Rword=(1,2,3,4,5,5,4,3,2,1)
    dword=(-3,)+(5,6)*3
    loop=closed_difference(chain(dword),Rword)
    add("closed-deck-identity-only",{"source_word":list(dword),"raw_palindrome":list(Rword)},
        {"even_inner_loop":list(loop),"closed_equality":True,"not_a_marked_deck_identification":True,
         "ordinary_character_prediction_not_geometrically_checked":[1,1,1,0,0,0,0]})
    u=(3,4,3,-4);v=(5,5,-7);va=conj((-5,-6),v);zeta=(5,6)*3
    lifts=(reduce(va+inverse(u)),reduce(v+inverse(u)),conj(zeta,va),conj(zeta,v))
    xs=((1,-3),(2,-3),(3,1),(3,2))
    ys=((-1,-4),(2,),(4,),(4,1,3,-4))
    for i,(h,x,y) in enumerate(zip(lifts,xs,ys),1):
        hc=chain(h)
        if not raw_equal(conj(hc,j),j):raise ValueError("lift fails raw elliptic centrality")
        loop=closed_difference(hc,chain(x))
        image=q_even(loop)
        if image!=y:raise ValueError("wrong nonabelian quotient image")
        add("actual-symmetric-Schreier-lift",{"basis_index":i,"normalizer_word":list(h),"closed_factor_word":list(x)},
            {"even_inner_loop":list(loop),"quotient_free_word":list(image),"raw_commutes_with_j":True})
    inv=((-3,-1),(2,),(1,4,3),(3,))
    identities=tuple((i,) for i in range(1,5))
    left=tuple(substitute(x,inv) for x in ys)
    right=tuple(substitute(x,ys) for x in inv)
    if left!=identities or right!=identities:raise ValueError("not a two-sided FREE basis inverse")
    add("two-sided-free-basis-inverse",{"images":[list(x) for x in ys],"inverse":[list(x) for x in inv]},
        {"both_compositions":[list(x) for x in identities],"not_only_homology":True})
    for index in ((),(1,),(-2,),(1,-3)):
        h=reduce(x for i in index for x in (lifts[i-1] if i>0 else inverse(lifts[-i-1])))
        target=reduce(x for i in index for x in (xs[i-1] if i>0 else inverse(xs[-i-1])))
        source=conj(h,u)
        closed=conj(target,(3,3))
        if not raw_equal(conj(chain(source),j),j):raise ValueError("indexed source basis fails centrality")
        loop=closed_difference(chain(source),chain(closed))
        add("indexed-centralizer-basis-control",{"index_word":list(index),"normalizer_source_word":list(source)},
            {"closed_factor_word":list(closed),"even_inner_loop":list(loop),"raw_commutes_with_j":True})
    return {"schema":"huang-hurwitz/elliptic-factor-centralizer-audit/v1",
            "relation_registry":"elliptic-factor-centralizer-controls/v1",
            "source_alphabet":["a","b","c","j","p","q","s"],
            "external_source":{"path":PDF,"sha256":PDF_SHA},"input_sha256":hashes,
            "scope":{"fixed_source_controls":True,"all_word_geometry_formalized":False,
                     "elliptic_fixed_point_permutations_formalized":False,
                     "whole_marked_factor_presentation":False,"complete_two_block_classification":False,
                     "new_elementary_Hurwitz_log":False,"same_code_as_discovery":False},
            "steps":steps}


def canonical(value):
    return json.dumps(value,sort_keys=True,indent=2,allow_nan=False)+"\n"


def expected():
    # Never expose the cached mutable baseline to a caller.
    return json.loads(canonical(_expected_cached()))


def verify(data):
    # Type-sensitive fixed-audit equality: True is never accepted as integer 1.
    if canonical(data)!=canonical(_expected_cached()):raise ValueError("elliptic centralizer audit mismatch")
    return len(data["steps"])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--write",action="store_true",help="record the independently recomputed fixed audit")
    mode.add_argument("--check",action="store_true",help="check the recorded fixed audit (default)")
    args=parser.parse_args()
    data=expected()
    if args.write:ARTIFACT.write_text(canonical(data))
    count=verify(json.loads(ARTIFACT.read_text()))
    print(f"PASS independent elliptic factor-centralizer audit: {count} operations, 8 original moves, 4 actual lifts and free-basis inverse")
    print("Scope: exact raw/closed source controls; the BH and infinite centralizer theorem remain ordinary proofs.")


if __name__=="__main__":main()
