#!/usr/bin/env python3
"""Stdlib replay of actual deck/source data, not the Dyer--Scott theorem."""
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
V=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_two_boundary_stabilizer.py"))
Z,F=V["Z"],V["F"]
red,inv,sub,comp,mul,pinv,power=(Z[k] for k in ("red","inv","sub","comp","pmul","pinv","power"))
exact,fields=F["exact"],F["fields"]
ID,B,U,VB=Z["ID"],Z["B"],Z["U"],Z["V"]
ELL=inv(B)
DELTA=tuple(red(inv(U)+(-i,)+U) for i in range(1,5))+(Z["SECOND"],)
DNEW=tuple((-i,) for i in range(1,5))+(red(U+(-5,)+VB),)
CAP=ID[:4]+(B,)
NAMES=("matsumoto_absorbed_push_geometry.json","matsumoto_two_boundary_stabilizer.json")
PDF="papers/tolstykh_1997_automorphism_tower.pdf"
SHA="50591d092351e259cd016eeeb75830609800378f10fb0453c75c1b0b077eae13"
TP=Z["pair"](tuple(red((5,)+(i,)+(-5,)) for i in range(1,6)),
              tuple(red((-5,)+(i,)+(5,)) for i in range(1,6)),(5,))
TM=Z["pair"](ID,ID,inv(Z["SECOND"]))


def inner(w): return tuple(red(w+(i,)+inv(w)) for i in range(1,6))


def changed(a,c):
    q=red(inv(ELL)+inv(sub(c,DELTA)))
    return comp(inner(q),comp(DELTA,comp(a,DELTA))),red(q+sub(sub(ELL,a),DELTA))


def deck(g):
    a,c=changed(g[0],g[2])
    gi=pinv(g)
    ai,_=changed(gi[0],gi[2])
    return Z["pair"](a,ai,c)


def boundary_exponent(images):
    # Different complete cyclic-reduction/two-generator inner test from
    # the producer's all-image visible-prefix test.
    w=V["inner_witness"](images)
    if w is None: raise ValueError("first cap is not inner")
    if not w: return 0
    if len(w)%8: raise ValueError("not an integral boundary power")
    n=len(w)//8
    if w[0]==inv(B)[0]: n=-n
    if w!=(B if n>0 else inv(B))*abs(n):
        raise ValueError("wrong primitive first-boundary element")
    return n


@lru_cache(maxsize=None)
def push(w): return V["push_word"](w)


@lru_cache(maxsize=None)
def transport(w):
    if Z["K"]["closed_reduce"](w): raise ValueError("outside the Brunnian domain")
    g=push(w)
    h=deck(g)
    e=boundary_exponent(tuple(sub(y,CAP) for y in h[0][:4]))
    normalized=mul(h,power(TP,-e))
    if tuple(sub(y,CAP) for y in normalized[0][:4])!=ID[:4]:
        raise ValueError("first boundary power was not normalized")
    image=sub(inv(normalized[2]),CAP)
    if Z["K"]["closed_reduce"](image): raise ValueError("image is not Brunnian")
    target=push(image)
    difference=mul(normalized,pinv(target))
    f=sum(1 if x>0 else -1 for x in difference[2] if abs(x)==5)
    if difference!=power(TM,f) or h!=mul(mul(power(TP,e),target),power(TM,f)):
        raise ValueError("full source transport or second framing failed")
    return {"source":w,"image":image,"e":e,"f":f,"g":g,"h":h,"normalized":normalized,"target":target}


def outer_fixed(g):
    a,ai=Z["old_action"](g),Z["old_action"](pinv(g))
    d=tuple((-i,) for i in range(1,6))
    return V["inner_witness"](comp(comp(comp(a,d),ai),d)) is not None


def examples():
    return (),B,red((1,)+B+(-1,)),red((-4,3,-2)+inv(B)+(2,-3,4))


@lru_cache(maxsize=1)
def expected_steps():
    if comp(DELTA,DELTA)!=inner(ELL) or sub((5,),DELTA)!=Z["SECOND"] or sub(Z["SECOND"],DELTA)!=red(ELL+(5,)+inv(ELL)) or sub(ELL,DELTA)!=ELL:
        raise ValueError("swapped-object peripheral or arc-square equation failed")
    steps=[{"position":0,"operation":"actual-swapped-object-deck-data",
        "input":{"old_deck_images":[[-i] for i in range(1,6)],"arc_square":list(ELL)},
        "output":{"new_deck_images":[list(w) for w in DNEW],"delta_images":[list(w) for w in DELTA],
                  "delta_square_images":[list(w) for w in comp(DELTA,DELTA)],
                  "first_boundary_image":list(sub((5,),DELTA)),"second_boundary_image":list(sub(Z["SECOND"],DELTA)),
                  "arc_square_image":list(sub(ELL,DELTA))},"checker":True}]
    for i in range(1,6):
        for x in (i,-i):
            g=Z["raw"](x);h=deck(g)
            if h!=g: raise ValueError("raw braid is not deck symmetric")
            steps.append({"position":len(steps),"operation":"signed-raw-deck-centrality",
                "input":{"raw_chain_letter":x},"output":{"source_state":Z["pdict"](g),"deck_state":Z["pdict"](h)},"checker":True})
    for name,g,h in (("plus",TP,TM),("minus",TM,TP)):
        dg=deck(g)
        if dg!=h: raise ValueError("primitive boundary units were not exchanged")
        steps.append({"position":len(steps),"operation":"primitive-boundary-deck-swap",
            "input":{"boundary":name},"output":{"source_state":Z["pdict"](g),"deck_state":Z["pdict"](dg)},"checker":True})
    controls=examples()
    for w in controls:
        r=transport(w);twice=transport(r["image"])
        fixed=r["image"]==w;outer=outer_fixed(r["g"])
        if twice["image"]!=w or twice["e"]!=-r["f"] or twice["f"]!=-r["e"] or deck(r["h"])!=r["g"] or fixed!=outer:
            raise ValueError("Brunnian involution or independent fixed-point test failed")
        steps.append({"position":len(steps),"operation":"normalized-Brunnian-source-transport",
            "input":{"source_word":list(w),"source_state":Z["pdict"](r["g"])},
            "output":{"deck_state":Z["pdict"](r["h"]),"normalized_state":Z["pdict"](r["normalized"]),"image_state":Z["pdict"](r["target"]),
                      "image_word":list(r["image"]),"first_boundary_exponent":r["e"],"second_boundary_exponent":r["f"],
                      "twice_word":list(twice["image"]),"twice_first_exponent":twice["e"],"twice_second_exponent":twice["f"],
                      "fixed_source_word":fixed,"fixed_outer_deck":outer},"checker":True})
    g,h=V["pushes"]()[1],V["pushes"]()[2]
    product=mul(g,h);image=deck(product)
    if image!=mul(deck(g),deck(h)) or deck(image)!=product:
        raise ValueError("actual deck action is inconsistent with composition")
    steps.append({"position":len(steps),"operation":"full-groupoid-deck-composition",
        "input":{"source_push_word":[1,2]},"output":{"product_state":Z["pdict"](product),"deck_product_state":Z["pdict"](image)},"checker":True})
    for w in controls[1:3]:
        image=transport(w)["image"]
        for n in (2,-2):
            a=red((w if n>0 else inv(w))*abs(n))
            b=red((image if n>0 else inv(image))*abs(n))
            steps.append({"position":len(steps),"operation":"free-source-power-control",
                "input":{"source_word":list(w),"exponent":n},
                "output":{"source_power":list(a),"image_power":list(b),"equal":a==b},"checker":True})
    k=(-4,3,-2)
    vector=[sum((1 if x>0 else -1)*int(abs(x)==i) for x in k) for i in range(1,5)]
    if not any(vector) or transport(controls[3])["image"]!=controls[3]:
        raise ValueError("larger-source nonmalnormality control failed")
    steps.append({"position":len(steps),"operation":"larger-source-malnormality-boundary",
        "input":{"conjugator_word":list(k),"absorbed_word":list(inv(B))},
        "output":{"conjugator_closed_homology":vector,"conjugator_is_Brunnian":False,
                  "conjugated_source_word":list(controls[3]),"conjugated_word_absorbed":True},"checker":True})
    return steps


def verify(data):
    if (ROOT/PDF).exists() and sha256((ROOT/PDF).read_bytes()).hexdigest()!=SHA:
        raise ValueError("changed arbitrary-rank theorem source lock")
    header={"schema":"huang-hurwitz/matsumoto-Brunnian-involution/v1","relation_registry":"actual-Brunnian-deck-controls/v1",
        "inputs":{n:sha256((ROOT/"search"/n).read_bytes()).hexdigest() for n in NAMES},
        "external_input":{"source_pdf":PDF,"sha256":SHA,"arxiv":"math/9711203v1","location":"arbitrary-rank convention; Theorem 2.1, printed page 3",
                          "scope":"External Dyer--Scott canonical-basis theorem; not machine proved"},
        "claim_levels":{"finite_actual_source_controls":"exact_external","free_factor_application":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_BRUNNIAN_FREE_FACTOR.md",
        "scope":"Finite full deck/source and free-word power controls; the arbitrary-rank free-factor and universal consequences are ordinary proofs.",
        "not_claimed":["A computed infinite canonical basis or retraction algorithm","A free factor or malnormal subgroup of the whole source F4",
                       "An exact rank for the free complement","Classification of arbitrary nonzero push pairs",
                       "A full Lean proof of geometry","An elementary Hurwitz move log","A uniform runtime bound for expanded full-word actions"]}
    try:
        fields(data,(*header,"steps"))
        for k,value in header.items(): exact(data[k],value,"invalid Brunnian theorem scope or source header")
        exact(data["steps"],expected_steps(),"invalid full deck, framing, source or power control")
    except (KeyError,IndexError,TypeError,StopIteration) as exc:
        raise ValueError("malformed Brunnian deck/source artifact") from exc
    return {"raw_signed_generators":10,"swapped_boundary_units":2,"Brunnian_sources":4,
            "registered_operations":23,"scope":"finite full source controls; arbitrary-rank theorem and geometry external"}


if __name__=="__main__":
    data=json.loads((ROOT/"search/matsumoto_brunnian_involution.json").read_text())
    print("PASS independent Brunnian source involution:",verify(data))
    print("Scope: finite source data, not a formal proof of the infinite-rank free-factor theorem.")
