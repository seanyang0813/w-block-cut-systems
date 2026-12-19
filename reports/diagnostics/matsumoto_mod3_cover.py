"""Independent source-word/Fox controls, NOT a paired or geometric certificate.

Run with the existing pinned .venv/bin/python. JSON goes to stdout only.
No project producer, braid search engine, or floating-point algebra is used.
"""
from __future__ import annotations

import hashlib
import json
from itertools import permutations, product

import numpy as np


assert np.__version__ == "2.4.6"
G = tuple(product(range(3), repeat=2))
IDENTITY = tuple((i,) for i in range(1, 5))
RELATOR = (1, -2, 3, -4, -1, 2, -3, 4)
C = np.array(((0,-1,-1,0),(1,1,0,0),(0,0,0,-1),(1,1,1,1)), dtype=np.int64)
J = np.array(((0,1,0,0),(-1,0,0,0),(0,0,0,1),(0,0,-1,0)), dtype=np.int64)
CHAIN = ((1,0,0,0),(0,1,0,0),(-1,0,1,0),(0,0,0,1),(0,0,-1,0))
RHO = ((0,1),(2,1),(2,0),(0,2))


def reduced(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def inverse(word):
    return tuple(-x for x in reversed(word))


def substitute(word, images):
    return reduced(x for t in word for x in
                   (images[t-1] if t > 0 else inverse(images[-t-1])))


def lift(word):
    if len(word) % 2:
        raise ValueError("odd orbifold word has no even-cover lift")
    a = tuple(((-1)**i)*x for i,x in enumerate(word) if x != 6)
    return substitute(a, IDENTITY + ((-1,2,-3,4),))


def generator(index, sign=1):
    if index not in range(1,6) or sign not in (-1,1):
        raise ValueError("invalid five-chain generator")
    meridians = [(i,) for i in range(1,7)]
    if sign > 0:
        meridians[index-1],meridians[index] = (index,index+1,index),(index,)
    else:
        meridians[index-1],meridians[index] = (index+1,),(index+1,index,index+1)
    return tuple(lift(meridians[i-1]+meridians[5]) for i in range(1,5))


def compose(left, right):
    return tuple(substitute(w,left) for w in right)


def action(word):
    out = IDENTITY
    for i in word:
        out = compose(out,generator(abs(i),1 if i>0 else -1))
    return out


def abelian(word):
    return np.array([sum((1 if t>0 else -1) for t in word if abs(t)==i)
                     for i in range(1,5)], dtype=np.int64)


def quotient(word, rho=None):
    rho = RHO if rho is None else rho
    out = [0,0]
    for t in word:
        if not isinstance(t,int) or not 1 <= abs(t) <= 4:
            raise ValueError("invalid free-cover generator")
        q = rho[abs(t)-1]
        for j in range(2): out[j] = (out[j]+(1 if t>0 else -1)*q[j])%3
    return tuple(out)


def translate(g,h):
    return ((g[0]+h[0])%3,(g[1]+h[1])%3)


def deck(a, blocks, h):
    shaped = a.reshape(blocks,9,a.shape[1])
    out = np.empty_like(shaped)
    out[:,[G.index(translate(g,h)) for g in G],:] = shaped
    return out.reshape(a.shape)


def rref(a):
    a = a.copy()%3
    pivots = []
    for j in range(a.shape[1]):
        r = len(pivots)
        choices = np.flatnonzero(a[r:,j])
        if not len(choices): continue
        i = r+int(choices[0])
        a[[r,i]] = a[[i,r]]
        a[r] = (a[r]*int(a[r,j]))%3
        factors = a[:,j].copy()
        factors[r] = 0
        a = (a-factors[:,None]*a[r:r+1])%3
        pivots.append(j)
        if len(pivots) == a.shape[0]: break
    return a, pivots


def kernel(a):
    rr,piv = rref(a)
    free = [j for j in range(a.shape[1]) if j not in piv]
    k = np.zeros((a.shape[1],len(free)),dtype=np.int64)
    k[free,:] = np.eye(len(free),dtype=np.int64)
    k[piv,:] = -rr[:len(piv),free]
    assert not np.any((a@k)%3)
    return k%3,free


def fingerprint(k,free,blocks):
    assert np.array_equal(k[free],np.eye(k.shape[1],dtype=np.int64))
    dim = k.shape[1]
    ops = [((deck(k,blocks,h)[free]-np.eye(dim,dtype=np.int64))%3)
           for h in ((1,0),(0,1))]
    assert not np.any((ops[0]@ops[1]-ops[1]@ops[0])%3)
    assert all(not np.any((a@a@a)%3) for a in ops)
    invariants = dim-len(rref(np.vstack(ops))[1])
    loewy = [dim]
    current = k
    for _ in range(5):
        image = np.hstack([(deck(current,blocks,h)-current)%3 for h in ((1,0),(0,1))])
        piv = rref(image)[1]
        current = image[:,piv]
        loewy.append(len(piv))
    assert loewy[-1] == 0
    jordan = []
    for h in ((1,0),(0,1),(1,1),(1,2)):
        a = (deck(k,blocks,h)[free]-np.eye(dim,dtype=np.int64))%3
        rank1,rank2 = len(rref(a)[1]),len(rref((a@a)%3)[1])
        n3,n2 = rank2,rank1-2*rank2
        n1 = dim-3*n3-2*n2
        jordan.append([n1,n2,n3])
    return {"dimension":dim,"fixed_dimension":invariants,
            "loewy_image_dimensions":loewy,"cyclic_Jordan_counts_1_2_3":jordan}


def boundaries(words, rho=None):
    rho = RHO if rho is None else rho
    d1 = np.zeros((9,36),dtype=np.int64)
    d2 = np.zeros((36,9*len(words)),dtype=np.int64)
    for j,q in enumerate(rho):
        for k,g in enumerate(G):
            d1[G.index(translate(g,q)),9*j+k] += 1
            d1[k,9*j+k] -= 1
    for f,w in enumerate(words):
        if quotient(w,rho) != (0,0):
            raise ValueError("attaching word survives the claimed quotient")
        for k,g in enumerate(G):
            pos = g
            for t in w:
                q = rho[abs(t)-1]
                if t > 0:
                    d2[9*(t-1)+G.index(pos),9*f+k] += 1
                    pos = translate(pos,q)
                else:
                    pos = translate(pos,(-q[0],-q[1]))
                    d2[9*(-t-1)+G.index(pos),9*f+k] -= 1
            assert pos == g
    return d1,d2


def check_chain(d1,d2):
    if np.any(d1@d2): raise ValueError("integer cellular boundary square is nonzero")


def main():
    det = sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
              *int(np.prod([C[i,p[i]] for i in range(4)])) for p in permutations(range(4)))
    assert det == 1
    assert tuple(map(tuple,((np.array(((1,0,0,0),(0,-2,1,0)))@C)%3).T)) == RHO
    for i,c in enumerate(CHAIN,1):
        a = generator(i)
        assert compose(a,generator(i,-1)) == IDENTITY
        assert substitute(RELATOR,a) == RELATOR
        h = np.column_stack([abelian(w) for w in a])
        v = np.array(c,dtype=np.int64)[:,None]
        assert np.array_equal(C@h,(np.eye(4,dtype=np.int64)+v@(v.T@J))@C)
        for j in range(i+1,6):
            b = generator(j)
            if j==i+1: assert compose(compose(a,b),a) == compose(compose(b,a),b)
            else: assert compose(a,b) == compose(b,a)
    source = tuple(substitute(lift((j,j+1)),action(w)) for w,j in
                   (((1,2,3,4),5),((1,1,2,3),4),((2,1,1,2),3)))
    source += (lift((1,2,3,1,2,3)),)
    assert source == ((1,),(1,-2,1,-4,3,-2,1),(1,-2,3,-2,1,-4),(1,-2,3,-1,2,-3))
    for w,j,c in zip(((1,2,3,4),(1,1,2,3),(2,1,1,2)),(5,4,3),source):
        twist = w+(j,)+inverse(w)
        assert substitute(c,action(twist)) == c
    g = (1,2,3,4,5,-4,-3,-2,-1)
    theta = (3,4,-2,-3,-3,-3,-3)
    q = (1,2,3,4,5)*2
    alpha_inv = (-3,-2,-1,-1)
    cap_quotient = np.array(((1,0,0,0),(0,-2,1,0)),dtype=np.int64)@C
    f_quotient = np.array(((0,1,0,-2),(0,0,1,1)),dtype=np.int64)
    alpha_matrix = np.column_stack([abelian(w) for w in action((1,1,2,3))])
    assert np.array_equal(cap_quotient,(f_quotient@alpha_matrix)[[1,0]])
    results = []
    for s in (0,-3):
        h = (inverse(g)*(-s) if s<0 else g*s)+theta+q
        words = tuple(substitute(w,action(h)) for w in source)*2
        words += tuple(substitute(w,action(alpha_inv)) for w in source)*2+(RELATOR,)
        extra = cap_quotient@np.column_stack([abelian(w) for w in words[:4]])
        assert not np.any(extra%3)
        assert abs(int(extra[0,0]*extra[1,1]-extra[0,1]*extra[1,0])) == 9
        # The prior single-F abelian quotient gate plus this FULL index-nine
        # lattice identifies the actual group, not just an arbitrary quotient.
        d1,d2 = boundaries(words)
        check_chain(d1,d2)
        bad = d2.copy(); bad[0,0] += 1
        try: check_chain(d1,bad)
        except ValueError: pass
        else: raise AssertionError("corrupted chain was accepted")
        try: boundaries(words+(words[0]+(1,),))
        except ValueError: pass
        else: raise AssertionError("nonclosed attaching word was accepted")
        augmentation = d2.reshape(4,9,17,9).sum(axis=1)[:,: ,0]
        expected = np.column_stack([abelian(w) for w in words])
        assert np.array_equal(augmentation,expected)
        assert len(rref(d1)[1]) == 8 and len(rref(d2)[1]) == 28
        assert len(rref(augmentation)[1]) == 2
        for hshift in ((1,0),(0,1)):
            assert np.array_equal(d2@deck(np.eye(153,dtype=np.int64),17,hshift),
                                  deck(d2,4,hshift))
        k,free = kernel(d2)
        profile = fingerprint(k,free,17)
        results.append({"parameter":s,"word_lengths":[len(w) for w in words],
                        "boundary_ranks_mod3":[8,28],"profile":profile,
                        "integer_d2_sha256":hashlib.sha256(json.dumps(d2.tolist(),
                            separators=(',',':')).encode('ascii')).hexdigest()})
    reg = np.eye(9,dtype=np.int64)
    x,y = deck(reg,1,(1,0)),deck(reg,1,(0,1))
    u,v,nx,ny = x-reg,y-reg,reg+x+x@x,reg+y+y@y
    zero = np.zeros((9,9),dtype=np.int64)
    std1 = np.hstack((u,v))
    std2 = np.block([[nx,-v,zero],[zero,u,ny]])
    std3 = np.block([[u,v,zero,zero],[zero,nx,-ny,zero],[zero,zero,u,v]])
    assert not np.any(std1@std2) and not np.any(std2@std3)
    assert [len(rref(a)[1]) for a in (std1,std2,std3)] == [8,10,17]
    syz,free = kernel(std2)
    model = np.block([[syz,np.zeros((27,108),dtype=np.int64)],
                      [np.zeros((108,17),dtype=np.int64),np.eye(108,dtype=np.int64)]])
    model_free = free+list(range(27,135))
    expected = fingerprint(model,model_free,15)
    assert all(r["profile"] == expected for r in results)
    print(json.dumps({"schema":"matsumoto-mod3-cover-controls/v1",
                      "claim_scope":"exact source/Fox and finite module-profile controls, not paired equivalence",
                      "raw_basis_from_free_cover":C.tolist(),"quotient_generator_images":RHO,
                      "source_vanishing_words":source,"standard_resolution_ranks_mod3":[8,10,17],
                      "predicted_unpaired_module":"Omega^3(F3) plus F3[G]^12",
                      "results":results},indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
