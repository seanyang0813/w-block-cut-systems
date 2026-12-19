#!/usr/bin/env python3
"""Finite full deck/source controls for the ordinary free-factor theorem."""
import argparse
from functools import lru_cache
from hashlib import sha256
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.free_group import FreeWord
from huang_hurwitz.matsumoto_brunnian import deck_data, deck_conjugate, brunnian_transport
from huang_hurwitz.matsumoto_two_boundary_stabilizer import symmetric_mod_framing
from huang_hurwitz.pointed_outer import reduce_closed_surface_word
from huang_hurwitz.two_boundary_groupoid import B,F,P,SECOND,raw_generator,positive_boundary_twists,push_basis

ROOT=Path(__file__).resolve().parents[1]
NAMES=("matsumoto_absorbed_push_geometry.json","matsumoto_two_boundary_stabilizer.json")
PDF="papers/tolstykh_1997_automorphism_tower.pdf"
SHA="50591d092351e259cd016eeeb75830609800378f10fb0453c75c1b0b077eae13"


def power(w,n):
    return FreeWord.from_letters((w if n>0 else w.inverse()).letters*abs(n))


def examples():
    x=FreeWord((1,))
    k=FreeWord((-4,3,-2))
    return (FreeWord(()),B,x*B*x.inverse(),k*B.inverse()*k.inverse())


@lru_cache(maxsize=1)
def build():
    if (ROOT/PDF).exists() and sha256((ROOT/PDF).read_bytes()).hexdigest()!=SHA:
        raise ValueError("external arbitrary-rank source lock changed")
    d,delta,ell=deck_data()
    steps=[{"position":0,"operation":"actual-swapped-object-deck-data",
        "input":{"old_deck_images":[[-i] for i in range(1,6)],"arc_square":list(ell.letters)},
        "output":{"new_deck_images":[list(w.letters) for w in d.images],"delta_images":[list(w.letters) for w in delta.images],
                  "delta_square_images":[list(w.letters) for w in delta.compose(delta).images],
                  "first_boundary_image":list(delta.apply(P).letters),"second_boundary_image":list(delta.apply(SECOND).letters),
                  "arc_square_image":list(delta.apply(ell).letters)},"checker":True}]
    for i in range(1,6):
        for x in (i,-i):
            g=raw_generator(x);h=deck_conjugate(g)
            if h!=g: raise ValueError("the actual cover deck must commute with each raw braid")
            steps.append({"position":len(steps),"operation":"signed-raw-deck-centrality",
                "input":{"raw_chain_letter":x},"output":{"source_state":g.as_dict(),"deck_state":h.as_dict()},"checker":True})
    tp,tm=positive_boundary_twists()
    for name,g,h in (("plus",tp,tm),("minus",tm,tp)):
        dg=deck_conjugate(g)
        if dg!=h: raise ValueError("the deck did not swap primitive boundary units")
        steps.append({"position":len(steps),"operation":"primitive-boundary-deck-swap",
            "input":{"boundary":name},"output":{"source_state":g.as_dict(),"deck_state":dg.as_dict()},"checker":True})
    controls=examples()
    for w in controls:
        r=brunnian_transport(w.letters)
        twice=brunnian_transport(r.image.letters)
        fixed=r.image==w
        outer=symmetric_mod_framing(r.source_state)
        if twice.image!=w or twice.first_exponent!=-r.second_exponent or twice.second_exponent!=-r.first_exponent or deck_conjugate(r.deck_state)!=r.source_state or fixed!=outer:
            raise ValueError("actual Brunnian involution or fixed-point criterion failed")
        steps.append({"position":len(steps),"operation":"normalized-Brunnian-source-transport",
            "input":{"source_word":list(w.letters),"source_state":r.source_state.as_dict()},
            "output":{"deck_state":r.deck_state.as_dict(),"normalized_state":r.normalized_state.as_dict(),"image_state":r.image_state.as_dict(),
                      "image_word":list(r.image.letters),"first_boundary_exponent":r.first_exponent,"second_boundary_exponent":r.second_exponent,
                      "twice_word":list(twice.image.letters),"twice_first_exponent":twice.first_exponent,"twice_second_exponent":twice.second_exponent,
                      "fixed_source_word":fixed,"fixed_outer_deck":outer},"checker":True})
    g,h=push_basis()[:2]
    product=g.compose(h)
    image=deck_conjugate(product)
    if image!=deck_conjugate(g).compose(deck_conjugate(h)) or deck_conjugate(image)!=product:
        raise ValueError("swapped-object deck composition convention failed")
    steps.append({"position":len(steps),"operation":"full-groupoid-deck-composition",
        "input":{"source_push_word":[1,2]},"output":{"product_state":product.as_dict(),"deck_product_state":image.as_dict()},"checker":True})
    for w in controls[1:3]:
        image=brunnian_transport(w.letters).image
        for n in (2,-2):
            a,b=power(w,n),power(image,n)
            steps.append({"position":len(steps),"operation":"free-source-power-control",
                "input":{"source_word":list(w.letters),"exponent":n},
                "output":{"source_power":list(a.letters),"image_power":list(b.letters),"equal":a==b},"checker":True})
    k=FreeWord((-4,3,-2))
    if not reduce_closed_surface_word(k).letters or brunnian_transport(controls[3].letters).image!=controls[3]:
        raise ValueError("the larger-source nonmalnormality control changed")
    vector=[sum((1 if x>0 else -1)*int(abs(x)==i) for x in k.letters) for i in range(1,5)]
    steps.append({"position":len(steps),"operation":"larger-source-malnormality-boundary",
        "input":{"conjugator_word":list(k.letters),"absorbed_word":list(B.inverse().letters)},
        "output":{"conjugator_closed_homology":vector,"conjugator_is_Brunnian":False,
                  "conjugated_source_word":list(controls[3].letters),"conjugated_word_absorbed":True},"checker":True})
    return {"schema":"huang-hurwitz/matsumoto-Brunnian-involution/v1","relation_registry":"actual-Brunnian-deck-controls/v1",
        "inputs":{n:sha256((ROOT/"search"/n).read_bytes()).hexdigest() for n in NAMES},
        "external_input":{"source_pdf":PDF,"sha256":SHA,"arxiv":"math/9711203v1","location":"arbitrary-rank convention; Theorem 2.1, printed page 3",
                          "scope":"External Dyer--Scott canonical-basis theorem; not machine proved"},
        "steps":steps,"claim_levels":{"finite_actual_source_controls":"exact_external","free_factor_application":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_BRUNNIAN_FREE_FACTOR.md",
        "scope":"Finite full deck/source and free-word power controls; the arbitrary-rank free-factor and universal consequences are ordinary proofs.",
        "not_claimed":["A computed infinite canonical basis or retraction algorithm","A free factor or malnormal subgroup of the whole source F4",
                       "An exact rank for the free complement","Classification of arbitrary nonzero push pairs",
                       "A full Lean proof of geometry","An elementary Hurwitz move log","A uniform runtime bound for expanded full-word actions"]}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    path=ROOT/"search/matsumoto_brunnian_involution.json"
    text=certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text()!=text:
            raise SystemExit("stale Brunnian involution controls")
    else: path.write_text(text)
    print("checked Brunnian involution controls" if args.check else "generated Brunnian involution controls")
