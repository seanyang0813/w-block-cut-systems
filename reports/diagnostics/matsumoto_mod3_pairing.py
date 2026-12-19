"""Finite-characteristic controls for the independently audited actual form.

The sibling covered-fiber auditor checks every integral intersection entry;
the companion report supplies the ordinary geometric handle proof, not Lean.
Output compares finite profiles, NOT isometry classes or ambient embeddings.
No project producer is imported; the sibling source-word checker is reused.
"""
from __future__ import annotations

import json

import numpy as np

import matsumoto_mod3_cover as c


RHO_F = ((0,0),(1,0),(0,1),(1,1))
E = np.eye(9,dtype=np.int64)
ZERO = np.zeros((9,9),dtype=np.int64)
U,V = c.deck(E,1,(1,0)),c.deck(E,1,(0,1))
W = U@V
ETA = np.block([[ZERO,U,V,W],[-E,U-E,U+V-E,U+W-E],
                [-E,-E,V-E,V+W-E],[-E,-E,-E,W-E]])
for i,gi in enumerate((E,U,V,W)):
    for j,gj in enumerate((E,U,V,W)):
        a,b = ETA[9*i:9*i+9,9*j:9*j+9],ETA[9*j:9*j+9,9*i:9*i+9]
        assert np.array_equal(a+gi@b.T@gj,-(gi-E)@(gj-E))


def fox_blocks(word,right=False):
    out = np.zeros((4,9),dtype=np.int64)
    pos = (0,0)
    for t in (reversed(word) if right else word):
        q = RHO_F[abs(t)-1]
        if t<0: pos = c.translate(pos,(-q[0],-q[1]))
        out[abs(t)-1,c.G.index(pos)] += 1 if t>0 else -1
        if t>0: pos = c.translate(pos,q)
    if pos != (0,0): raise ValueError("Fox-pairing argument not closed in G")
    return tuple(sum((int(a)*c.deck(E,1,g) for a,g in zip(row,c.G)),ZERO.copy())
                 for row in out)


def rank(a): return len(c.rref(a)[1])


def layers(operators):
    current = np.eye(operators[0].shape[0],dtype=np.int64)
    result = [current]
    for _ in range(5):
        image = np.hstack([((a-np.eye(a.shape[0],dtype=np.int64))@current)%3
                           for a in operators])
        current = image[:,c.rref(image)[1]]
        result.append(current)
    assert result[-1].shape[1] == 0
    return result


def module_profile(operators):
    n = operators[0].shape[0]
    identity = np.eye(n,dtype=np.int64)
    fixed = n-rank(np.vstack([a-identity for a in operators]))
    return {"dimension":n,"fixed_dimension":fixed,
            "loewy_image_dimensions":[a.shape[1] for a in layers(operators)]}


def build(s):
    source = ((1,),(1,-2,1,-4,3,-2,1),(1,-2,3,-2,1,-4),(1,-2,3,-1,2,-3))
    g = (1,2,3,4,5,-4,-3,-2,-1)
    alpha,theta,q = (1,1,2,3),(3,4,-2,-3,-3,-3,-3),(1,2,3,4,5)*2
    # One FIXED global alpha relabeling puts the second block in the F frame.
    h = alpha+(c.inverse(g)*(-s) if s<0 else g*s)+theta+q
    words = tuple(c.substitute(w,c.action(h)) for w in source)*2+source*2+(c.RELATOR,)
    d1,d2 = c.boundaries(words,RHO_F)
    c.check_chain(d1,d2)
    left = np.block([list(fox_blocks(w)) for w in words])
    right = np.block([[fox_blocks(w,True)[i] for w in words] for i in range(4)])
    eta = left@ETA@right
    assert not np.any(eta+eta.T)
    assert not np.any(eta[-9:,:]) and not np.any(eta[:,-9:])
    qform = np.zeros((153,153),dtype=np.int64)
    for i in range(16):
        qform[9*i:9*i+9,9*i:9*i+9] = -E
        for j in range(i+1,16):
            # Coefficient-of-identity in a*eta*bar(b): block transpose is
            # essential. A regular left-multiplication block is NOT the Gram block.
            qform[9*i:9*i+9,9*j:9*j+9] = eta[9*i:9*i+9,9*j:9*j+9].T
    basis,free = c.kernel(d2)
    gram = (basis.T@qform@basis)%3
    assert np.array_equal(gram,gram.T) and rank(gram) == 104
    if s == 0:
        wrong = qform.copy()
        for i in range(16):
            for j in range(i+1,16):
                wrong[9*i:9*i+9,9*j:9*j+9] = eta[9*i:9*i+9,9*j:9*j+9]
        bad_gram = (basis.T@wrong@basis)%3
        assert not np.array_equal(bad_gram,bad_gram.T) and rank(bad_gram) == 111
    ops = [c.deck(basis,17,h)[free]%3 for h in ((1,0),(0,1))]
    for a in ops: assert not np.any((a.T@gram@a-gram)%3)
    radical,radfree = c.kernel(gram)
    radops = [(a@radical)[radfree]%3 for a in ops]
    for a,b in zip(ops,radops): assert not np.any((a@radical-radical@b)%3)
    rr,pivots = c.rref(gram)
    quotient = rr[:104]
    section = np.eye(125,dtype=np.int64)[:,pivots]
    assert np.array_equal((quotient@section)%3,np.eye(104,dtype=np.int64))
    quotops = [(quotient@a@section)%3 for a in ops]
    for a,b in zip(ops,quotops): assert not np.any((quotient@a-b@quotient)%3)
    flags = [{"dimension":a.shape[1],"restricted_form_rank":rank((a.T@gram@a)%3),
              "radical_intersection_dimension":a.shape[1]-rank((gram@a)%3)}
             for a in layers(ops)]
    fixed_forms = []
    for h in ((1,0),(0,1),(1,1),(1,2)):
        a = c.deck(basis,17,h)[free]%3
        fixed,_ = c.kernel((a-np.eye(125,dtype=np.int64))%3)
        fixed_forms.append([fixed.shape[1],rank((fixed.T@gram@fixed)%3)])
    return {"parameter":s,"gram_rank":104,"radical_rank":21,
            "radical_module":module_profile(radops),
            "nondegenerate_quotient_module":module_profile(quotops),
            "augmentation_flags":flags,"cyclic_fixed_form_profiles":fixed_forms}


def main():
    results = [build(0),build(-3)]
    a,b = ({k:v for k,v in r.items() if k!="parameter"} for r in results)
    print(json.dumps({"schema":"matsumoto-mod3-pairing-controls/v2",
                      "claim_status":"exact_external: actual form identified by covered-fiber audit and ordinary handle proof",
                      "same_tested_profiles":a==b,
                      "scope":"profile collisions are not paired isometry or ambient equivalence",
                      "results":results},indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
