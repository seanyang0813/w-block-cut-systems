#!/usr/bin/env python3
"""Independent exact charge/normal-form witnesses; no producer imports.

Relation validity is computational; presentation completeness remains the
ordinary normal-form proof. Sparse integer Magnus states come from the
earlier independent free-word checker, never from the new collector.
"""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
I=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_degree_three.py"))
wi=lambda w:tuple(-x for x in reversed(w))
cw=lambda a,b:a+b+wi(a)+wi(b)


def from_dict(d):
    def p(v):return {():1,**{m:x for m,x in zip(I["MONOMIALS"],v) if x}}
    return tuple(p(w) for w in d["images"]),tuple(p(w) for w in d["inverse_images"]),p(d["inverse_arc"])


def power(value,n):
    if type(n) is not int:raise ValueError("invalid exponent")
    if n<0:value,n=I["inverse"](value),-n
    out=I["IDENTITY"]
    while n:
        if n&1:out=I["compose"](out,value)
        value=I["compose"](value,value);n//=2
    return out


def specs():
    return (("u-definition",(-4,)+cw((3,),(1,)),0),("v-definition",(-5,)+cw((3,),(2,)),0),
        ("j-square",(3,3),1),("z-a",cw((6,),(1,)),0),("z-b",cw((6,),(2,)),0),("z-j",cw((6,),(3,)),0),
        ("translation-commutator",cw((4,),(5,)),-8),("a-u",cw((1,),(4,)),0),
        ("a-v",(1,5,-1)+wi((-4,-4,5)),-4),("b-u",(2,4,-2)+wi((4,5,5)),4),
        ("b-v",cw((2,),(5,)),0),("j-u",(3,4,-3,4),0),("j-v",(3,5,-3,5),0))


@lru_cache(maxsize=1)
def setup():
    path=ROOT/"search/matsumoto_degree_three.json";d=json.loads(path.read_text());I["verify"](d)
    source=tuple(from_dict(s) for s in d["source_states"])
    j=(1,2,3,4)
    words=((1,),(3,),j,cw(j,(1,)),cw(j,(3,)),j+j)
    gen=tuple(I["fold"](w,source) for w in words)
    return path,source,words,gen


def normal_value(d,gen):
    if type(d) is not dict or set(d)!={"central","u","v","free_word","j_parity"}:
        raise ValueError("bad normal-form fields")
    if any(type(d[k]) is not int for k in ("central","u","v","j_parity")) or d["j_parity"] not in (0,1):
        raise ValueError("bad normal-form integers")
    w=d["free_word"]
    if type(w) is not list or any(type(x) is not int or abs(x) not in (1,2) for x in w) or any(a==-b for a,b in zip(w,w[1:])):
        raise ValueError("bad reduced free word")
    value=power(gen[5],d["central"])
    for s,n in ((gen[3],d["u"]),(gen[4],d["v"]),(I["fold"](tuple(w),gen[:2]),1),(gen[2],d["j_parity"])):
        value=I["compose"](value,power(s,n))
    return value


@lru_cache(maxsize=1)
def expected_core():
    path,source,words,gen=setup()
    k=I["K"]
    S=[[Q(1),Q(2),Q(1,2),Q(1,2),Q(-1)],[0,-2,-1,-1,1],[0,1,1,0,-1],[0,-1,0,1,1],[0,0,0,0,-1]]
    si=k["inverse"](S)
    matrices=[]
    for g in gen:
        a=k["mul"](k["mul"](si,I["lower"](g)["linear"]),S)
        for i in range(5):
            for j in range(5):
                if i in (2,3) or j in (2,3):
                    if a[i][j]!=int(i==j):raise ValueError("incorrect fixed summand")
        active=[[a[i][j] for j in (0,1,4)] for i in (0,1,4)]
        if any(Q(x).denominator!=1 for row in active for x in row):raise ValueError("nonintegral active source matrix")
        matrices.append([[int(x) for x in row] for row in active])
    relations=[]
    triples=I["MONOMIALS"][30:]
    for name,raw,q in specs():
        value=I["fold"](raw,gen);z=power(gen[5],q)
        if I["lower"](value)!=I["lower"](z):raise ValueError("incorrect full framed central charge")
        rel=raw+((6,)*(-q) if q<=0 else (-6,)*q)
        lift=I["fold"](rel,gen)
        if I["lower"](lift)!=I["lower"](I["IDENTITY"]):raise ValueError("relator is not class-two identity")
        based=[w.get(m,0) for w in lift[0] for m in triples]
        relations.append({"name":name,"raw_word":list(raw),"central_charge":q,"relator_word":list(rel),
            "class_two_raw_state":I["lower"](z),"cubic_based":based,
            "cubic_inverse_arc":[lift[2].get(m,0) for m in triples]})
    if I["lower"](gen[5])["inverse_arc"]["homology"]!=[-2,2,-2,2,-2]:raise ValueError("infinite central source unit lost")
    return {"schema":"huang-hurwitz/matsumoto-source-presentation/v1",
        "relation_registry":"matsumoto-integral-source-central-extension/v1","input_sha256":sha256(path.read_bytes()).hexdigest(),
        "category":"actual integral framed class-two source image, not the full geometric subgroup",
        "source_words":[list(w) for w in words],"adapted_basis":k["serial"](S),"active_matrices":matrices,
        "central_unit":I["lower"](gen[5]),"relations":relations,
        "normal_form":"z^t u^m v^n w(a,b) j^epsilon; integers t,m,n, reduced free w, epsilon=0 or 1",
        "claim_levels":{"complete_source_presentation":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_INTEGRAL_SOURCE_PRESENTATION.md",
        "scope":"Ordinary presentation-completeness proof plus exact relation, charge and collector checks; not a Hurwitz certificate or full Lean proof.",
        "not_claimed":["This presentation for the full geometric source subgroup","Hurwitz equivalence or fibration isomorphism",
            "A presentation proved merely by checking relations","A full Lean formalization or novelty"]}


def verify(data):
    if type(data) is not dict:raise ValueError("bad source audit")
    actual=dict(data)
    cases=actual.pop("normalization_checks",None)
    fixed=((3,1,-3,-1),(3,2,-3,-2),(4,5,-4,-5),(1,5,-1),(2,4,-2),(3,3),
           (3,-1,5,-3,2,4,-2,1,-5),(1,2,3,4,5,-1,-2,-3,-4,-5))
    if type(cases) is not list or len(cases)!=len(fixed):raise ValueError("missing normalization checks")
    gen=setup()[3]
    for row,word in zip(cases,fixed):
        if type(row) is not dict or set(row)!={"word","normal_form"} or json.dumps(row["word"])!=json.dumps(list(word)):
            raise ValueError("bad normalization input")
        if I["lower"](normal_value(row["normal_form"],gen))!=I["lower"](I["fold"](word,gen)):
            raise ValueError("normal-form witness does not evaluate to the source word")
    if json.dumps(actual,sort_keys=True,allow_nan=False)!=json.dumps(expected_core(),sort_keys=True,allow_nan=False):
        raise ValueError("source audit differs from independent word/Magnus calculation")
    return {"source_generators":6,"relations":13,"nonzero_central_charges":[1,-8,-4,4],
            "normalization_witnesses":8,"claim":"ordinary completeness proof; finite exact audits"}


if __name__=="__main__":
    data=json.loads((ROOT/"search/matsumoto_source_presentation.json").read_text())
    print("PASS independent source presentation audit:",verify(data))
    print("Scope: relation/charge/collector witnesses; all-word completeness is the ordinary normal-form proof.")
