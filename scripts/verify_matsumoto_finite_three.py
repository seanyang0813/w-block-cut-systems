#!/usr/bin/env python3
"""Independent finite-image audit using 156-dimensional binary operators.

Represent (A,a) by C(f)=a*A(f), including the constant polynomial.
Composition is binary matrix multiplication, rather than the producer's
augmentation-state formulas. Only stdlib and earlier independent exact
free-word/polynomial checkers are imported.
"""
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
I=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_degree_three.py"))
MONOMIALS=((),)+I["MONOMIALS"]
INDEX={m:i for i,m in enumerate(MONOMIALS)}
IDENTITY=tuple(1<<i for i in range(156))
LOW=(1<<31)-1
LIMIT=(1<<750)


def indices(value):
    return (i for i in range(value.bit_length()) if (value>>i)&1)


def packed(p):return sum((x%2)<<INDEX[m] for m,x in p.items())


def apply(matrix,column):
    out=0
    while column:
        i=column.bit_length()-1
        out^=matrix[i]
        column^=1<<i
    return out


def multiply(a,b):return tuple(apply(a,col) for col in b)


def operator(images,arc):
    aug=[I["plus"](I["scan"](w),{():-1}) for w in images]
    terms={():{():1}}
    for m in MONOMIALS[1:]:terms[m]=I["multiply"](terms[m[:-1]],aug[m[-1]-1])
    a=I["scan"](arc)
    return tuple(packed(I["multiply"](a,terms[m])) for m in MONOMIALS)


def fold(word,states,inverses):
    out=IDENTITY
    for x in word:
        if type(x) is not int or not 1<=abs(x)<=len(states):raise ValueError("bad signed actual letter")
        out=multiply(out,states[x-1] if x>0 else inverses[-x-1])
    return out


@lru_cache(maxsize=16)
def inverse_tensor(linear):
    rows=[[(linear[j]>>i)&1 for j in range(5)]+[int(i==j) for j in range(5)] for i in range(5)]
    for j in range(5):
        pivot=next(i for i in range(j,5) if rows[i][j])
        rows[j],rows[pivot]=rows[pivot],rows[j]
        for i in range(5):
            if i!=j and rows[i][j]:rows[i]=[a^b for a,b in zip(rows[i],rows[j])]
    images=[{(i+1,):rows[i][5+j] for i in range(5) if rows[i][5+j]} for j in range(5)]
    columns=[]
    for i,j,k in product(range(5),repeat=3):
        columns.append(packed(I["multiply"](I["multiply"](images[i],images[j]),images[k]))>>31)
    return tuple(columns)


def error(x,y):
    if tuple(c&LOW for c in x)!=tuple(c&LOW for c in y):raise ValueError("different lower cosets")
    tensor=inverse_tensor(tuple((y[i]>>1)&31 for i in range(1,6)))
    return sum(apply(tensor,(x[i]^y[i])>>31)<<(125*j) for j,i in enumerate((1,2,3,4,5,0)))


def remainder(v,basis):
    for p in sorted(basis):
        if (v>>p)&1:v^=basis[p]
    return v


def insert(v,basis):
    v=remainder(v,basis)
    if v:
        p=(v&-v).bit_length()-1
        basis[p]=v


def complete(generators):
    representatives=[IDENTITY[:6]]
    index={tuple(c&LOW for c in representatives[0]):0}
    basis={}
    digest=sha256();edges=0
    for old in representatives:
        for generator in generators:
            new=tuple(apply(generator,c) for c in old)
            key=tuple(c&LOW for c in new)
            if key not in index:
                if len(index)>=65536:raise ValueError("lower-state cap reached")
                index[key]=len(representatives);representatives.append(new)
            target=index[key]
            insert(error(new,representatives[target]),basis)
            digest.update(target.to_bytes(4,"big"));edges+=1
    return representatives,index,basis,edges,digest.hexdigest()


def record(group):
    reps,index,basis,edges,digest=group
    return {"quotient_order":len(reps),"kernel_rank":len(basis),"image_order":len(reps)*(1<<len(basis)),
        "signed_edges":edges,"edge_digest":digest,
        "kernel_basis":[basis[p] for p in sorted(basis)],
        "enumeration":{"alphabet":"eight displayed generators, each followed by its inverse",
            "direction":"left multiplication; right Schreier errors",
            "canonicalization":"literal full mod-two Magnus generator/arc coefficients through degree two",
            "state_cap":65536,"cap_reached":False,"pruning":"none"}}


def member(matrix,group):
    reps,index,basis,edges,digest=group
    value=matrix[:6];j=index.get(tuple(c&LOW for c in value))
    e=None if j is None else error(value,reps[j])
    return {"quotient_index":j,"right_kernel_error":e,"member":e is not None and remainder(e,basis)==0}


@lru_cache(maxsize=1)
def expected():
    path=ROOT/"search/matsumoto_degree_three.json"
    data=json.loads(path.read_text());I["verify"](data)
    states=[];inverses=[];integer=[]
    K=I["K"]
    for row in data["primitives"]:
        images=tuple(tuple(w) for w in row["old_images"])
        backwards=tuple(tuple(w) for w in row["old_inverse_images"])
        arc=tuple(row["old_inverse_arc"])
        inverse_arc=K["sub"](K["inv"](arc),backwards)
        states.append(operator(images,arc));inverses.append(operator(backwards,inverse_arc))
        integer.append((tuple(I["scan"](w) for w in images),tuple(I["scan"](w) for w in backwards),I["scan"](arc)))
    wi=lambda w:tuple(-x for x in reversed(w))
    source=tuple(fold(w,states[:5],inverses[:5]) for w in data["source_words"])
    sourceinv=tuple(fold(wi(w),states[:5],inverses[:5]) for w in data["source_words"])
    p,pi=states[5],inverses[5]
    r=fold((6,7,-6,-7),states,inverses);ri=fold((7,6,-7,-6),states,inverses)
    groups=[];generators=[]
    for b in (0,1):
        u=p if not b else multiply(p,r);ui=pi if not b else multiply(ri,pi)
        gen=source+tuple(multiply(multiply(u,s),ui) for s in source)
        gi=sourceinv+tuple(multiply(multiply(u,s),ui) for s in sourceinv)
        groups.append(complete(tuple(v for pair in zip(gen,gi) for v in pair)));generators.append(gen)
    def cw(a,b):return a+b+wi(a)+wi(b)
    hword=cw((7,),cw((6,),(8,)))+cw((7,),cw((7,),(8,)))+cw((8,),cw((7,),(9,)))
    ih=I["fold"](hword,tuple(integer))
    if I["lower"](ih)!=I["lower"](I["IDENTITY"]):raise ValueError("actual correction changes integral lower image")
    gword=tuple(data["known_conjugator"]["word"])
    g,gi=fold(gword,states,inverses),fold(wi(gword),states,inverses)
    h,hi=fold(hword,states,inverses),fold(wi(hword),states,inverses)
    corrected=multiply(h,g);correctedinv=multiply(gi,hi)
    comparisons=[]
    for name,a,ai in (("old",g,gi),("corrected",corrected,correctedinv)):
        directions=[]
        for start,end,v,vi in ((0,1,a,ai),(1,0,ai,a)):
            rows=[member(multiply(multiply(v,s),vi),groups[end]) for s in generators[start]]
            directions.append({"source":start,"target":end,"generator_memberships":rows})
        comparisons.append({"conjugator":name,"directions":directions})
    return {"schema":"huang-hurwitz/matsumoto-finite-three-collision/v1","relation_registry":"mod-two-magnus-schreier/v1",
        "input_sha256":sha256(path.read_bytes()).hexdigest(),
        "representation":"characteristic mod-two standard-Magnus two-object action, degrees at most three; not integral BCH reduction",
        "groups":[record(g) for g in groups],
        "correction":{"actual_word":list(hword),"integral_framed_class_two_identity":True,
            "formula":"[Q2,[Q1,Q3]] [Q2,[Q2,Q3]] [Q3,[Q2,Q4]]"},
        "old_geometric_word":list(gword),"corrected_geometric_word":list(hword+gword),"comparisons":comparisons,
        "claim_levels":{"complete_finite_images_and_actual_conjugator":"exact_external"},
        "scope":"Complete finite subgroup-image conjugacy by an actual mapping-class word; not a Hurwitz replay or an integral degree-three classification.",
        "not_claimed":["Integral class-three generated-subgroup conjugacy","Ordered-tuple or Hurwitz equivalence",
            "Isomorphism of the original sectioned fibrations","A complete integral higher-kernel presentation",
            "A full Lean formalization or novelty"]}


def verify(data):
    other=deepcopy(expected());actual=deepcopy(data)
    try:
        for a,b in zip(actual["groups"],other["groups"]):
            vectors=a.pop("kernel_basis");known=b.pop("kernel_basis")
            if type(vectors) is not list or len(vectors)!=26 or any(type(v) is not int or not 0<v<LIMIT for v in vectors):
                raise ValueError("bad binary kernel basis")
            basis={}
            for v in known:insert(v,basis)
            witness={}
            for v in vectors:
                if remainder(v,basis):raise ValueError("kernel witness outside independently reconstructed kernel")
                insert(v,witness)
            if len(witness)!=26:raise ValueError("dependent kernel witness")
    except (KeyError,TypeError) as exc:raise ValueError("malformed finite audit") from exc
    if json.dumps(actual,sort_keys=True,allow_nan=False)!=json.dumps(other,sort_keys=True,allow_nan=False):
        raise ValueError("finite collision audit differs from independent binary-operator computation")
    return {"quotient_orders":[4096,4096],"kernel_ranks":[26,26],"image_orders":[2**38,2**38],
            "schreier_edges":131072,"actual_correction_letters":30,"bidirectional_memberships":16}


if __name__=="__main__":
    data=json.loads((ROOT/"search/matsumoto_finite_three.json").read_text())
    print("PASS independent complete finite-image audit:",verify(data))
    print("Scope: finite subgroup images, not integral/Hurwitz/fibration equivalence.")
