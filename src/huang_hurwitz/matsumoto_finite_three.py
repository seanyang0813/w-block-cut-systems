"""An actual correction conjugates the complete finite degree-three images."""
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

from .certificate import certificate_json
from .finite_magnus_groupoid import (
    IDENTITY,compose,decode,inverse_from_dict,lower,complete_group,membership,
)
from .class_three_groupoid import GroupoidThree,fold as integer_fold,IDENTITY as INTEGER_ID

ROOT=Path(__file__).resolve().parents[2]
SCHEMA="huang-hurwitz/matsumoto-finite-three-collision/v1"
REGISTRY="mod-two-magnus-schreier/v1"


def wi(w):return tuple(-x for x in reversed(w))
def commword(a,b):return a+b+wi(a)+wi(b)


def correction_word():
    return (commword((7,),commword((6,),(8,)))+
            commword((7,),commword((7,),(8,)))+
            commword((8,),commword((7,),(9,))))


def fold(word,states,inverses):
    out=IDENTITY
    for x in word:
        if type(x) is not int or not 1<=abs(x)<=len(states):raise ValueError("bad actual primitive")
        out=compose(out,states[x-1] if x>0 else inverses[-x-1])
    return out


def group_record(group):
    n=len(group["representatives"])
    rank=len(group["basis"])
    return {"quotient_order":n,"kernel_rank":rank,"image_order":n*(1<<rank),
        "signed_edges":group["edges"],"edge_digest":group["edge_digest"],
        "kernel_basis":[v for p,v in sorted(group["basis"].items(),reverse=True)],
        "enumeration":{"alphabet":"eight displayed generators, each followed by its inverse",
            "direction":"left multiplication; right Schreier errors",
            "canonicalization":"literal full mod-two Magnus generator/arc coefficients through degree two",
            "state_cap":group["max_states"],"cap_reached":False,"pruning":"none"}}


@lru_cache(maxsize=1)
def _audit():
    path=ROOT/"search/matsumoto_degree_three.json"
    data=json.loads(path.read_text())
    source=tuple(decode(s) for s in data["source_states"])
    sourceinv=tuple(inverse_from_dict(s) for s in data["source_states"])
    states=tuple(decode(r["state"]) for r in data["primitives"])
    inverses=tuple(inverse_from_dict(r["state"]) for r in data["primitives"])
    for s,t in zip(states,inverses):
        if compose(s,t)!=IDENTITY or compose(t,s)!=IDENTITY:raise AssertionError("actual primitive inverse lost")
    p,pi=states[5],inverses[5]
    r=fold((6,7,-6,-7),states,inverses)
    ri=fold((7,6,-7,-6),states,inverses)
    groups=[]
    generators=[]
    for b in (0,1):
        u=p if not b else compose(p,r)
        ui=pi if not b else compose(ri,pi)
        gen=source+tuple(compose(compose(u,s),ui) for s in source)
        invgen=sourceinv+tuple(compose(compose(u,s),ui) for s in sourceinv)
        signed=tuple(x for pair in zip(gen,invgen) for x in pair)
        groups.append(complete_group(signed))
        generators.append(gen)
    hword=correction_word()
    h=fold(hword,states,inverses)
    hi=fold(wi(hword),states,inverses)
    integer_states=tuple(GroupoidThree(tuple(tuple(w) for w in r["state"]["images"]),
        tuple(tuple(w) for w in r["state"]["inverse_images"]),tuple(r["state"]["inverse_arc"])) for r in data["primitives"])
    if integer_fold(hword,integer_states).project_two()!=INTEGER_ID.project_two():
        raise AssertionError("correction changes integral framed class-two image")
    gword=tuple(data["known_conjugator"]["word"])
    g=fold(gword,states,inverses)
    gi=fold(wi(gword),states,inverses)
    if g!=decode(data["known_conjugator"]["endpoint"]):raise AssertionError("actual g word changed")
    corrected,correctedinv=compose(h,g),compose(gi,hi)
    comparisons=[]
    for name,a,ai in (("old",g,gi),("corrected",corrected,correctedinv)):
        directions=[]
        for start,end,v,vi in ((0,1,a,ai),(1,0,ai,a)):
            rows=[membership(compose(compose(v,s),vi),groups[end]) for s in generators[start]]
            directions.append({"source":start,"target":end,"generator_memberships":rows})
        comparisons.append({"conjugator":name,"directions":directions})
    if not all(row["member"] for d in comparisons[1]["directions"] for row in d["generator_memberships"]):
        raise AssertionError("actual corrected conjugator does not match complete finite groups")
    return {"schema":SCHEMA,"relation_registry":REGISTRY,"input_sha256":sha256(path.read_bytes()).hexdigest(),
        "representation":"characteristic mod-two standard-Magnus two-object action, degrees at most three; not integral BCH reduction",
        "groups":[group_record(g) for g in groups],
        "correction":{"actual_word":list(hword),"integral_framed_class_two_identity":True,
            "formula":"[Q2,[Q1,Q3]] [Q2,[Q2,Q3]] [Q3,[Q2,Q4]]"},
        "old_geometric_word":list(gword),"corrected_geometric_word":list(hword+gword),
        "comparisons":comparisons,
        "claim_levels":{"complete_finite_images_and_actual_conjugator":"exact_external"},
        "scope":"Complete finite subgroup-image conjugacy by an actual mapping-class word; not a Hurwitz replay or an integral degree-three classification.",
        "not_claimed":["Integral class-three generated-subgroup conjugacy","Ordered-tuple or Hurwitz equivalence",
            "Isomorphism of the original sectioned fibrations","A complete integral higher-kernel presentation",
            "A full Lean formalization or novelty"]}


def audit():return deepcopy(_audit())


def verify(data):
    if certificate_json(data)!=certificate_json(_audit()):raise ValueError("finite degree-three collision artifact mismatch")
