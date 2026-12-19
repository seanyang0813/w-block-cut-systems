"""Exact finite quadratic-flag tests; collisions are NOT paired isometry.

The actual kernel forms come from the independently audited covered fiber.
Only the listed 70 labelled restrictions per piece are tested, not all
submodules, all paired invariants, or all boundary-compatible maps.
"""
from __future__ import annotations

from itertools import product
import json

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_mod3_pairing as p
import matsumoto_covered_fiber_pairing as a


def quadratic(matrix):
    """Rank and determinant square class of the nondegenerate quotient."""
    x = np.array(matrix,dtype=np.int64,copy=True)%3
    if x.ndim != 2 or x.shape[0] != x.shape[1] or not np.array_equal(x,x.T):
        raise ValueError("quadratic input must be square and symmetric")
    determinant,rank = 1,0
    for k in range(x.shape[0]):
        diagonal = next((i for i in range(k,len(x)) if x[i,i]),None)
        if diagonal is None:
            pair = next(((i,j) for i in range(k,len(x))
                         for j in range(i+1,len(x)) if x[i,j]),None)
            if pair is None: break
            i,j = pair
            x[i,:] = (x[i,:]+x[j,:])%3
            x[:,i] = (x[:,i]+x[:,j])%3
            diagonal = i
        x[[k,diagonal],:] = x[[diagonal,k],:]
        x[:,[k,diagonal]] = x[:,[diagonal,k]]
        pivot = int(x[k,k])
        determinant = determinant*pivot%3
        column = x[k+1:,k].copy()
        x[k+1:,k+1:] = (x[k+1:,k+1:]-pivot*np.outer(column,column))%3
        x[k+1:,k],x[k,k+1:] = 0,0
        rank += 1
    return [rank,determinant]


def self_check():
    gl2 = []
    for entries in product(range(3),repeat=4):
        t = np.array(entries,dtype=np.int64).reshape(2,2)
        if (t[0,0]*t[1,1]-t[0,1]*t[1,0])%3: gl2.append(t)
    assert len(gl2) == 48
    checked = 0
    for x,y,z in product(range(3),repeat=3):
        matrix = np.array(((x,y),(y,z)),dtype=np.int64)
        determinant = (x*z-y*y)%3
        reference = ([2,determinant] if determinant else
                     [1,x or z] if x or y or z else [0,1])
        assert quadratic(matrix) == reference
        for t in gl2:
            assert quadratic(t.T@matrix@t) == reference
            checked += 1
    assert quadratic([[1]]) != quadratic([[2]])
    assert quadratic([[0,1],[1,0]]) == [2,2]
    for bad in ([[0,1],[0,0]],[[1,0,0],[0,1,0]]):
        try: quadratic(bad)
        except ValueError: pass
        else: raise AssertionError("malformed quadratic form was accepted")
    assert checked == 1296
    return checked


def build(s,surface):
    actual = a.actual_data(s,surface)
    basis,free = c.kernel(np.array(actual["boundary"].tolist(),dtype=np.int64))
    form = basis.T@np.array(actual["ordered_form"].tolist(),dtype=np.int64)@basis%3
    ops = [c.deck(basis,17,h)[free]%3 for h in ((1,0),(0,1))]
    flags = p.layers(ops)
    identity = np.eye(125,dtype=np.int64)
    seen = set()
    def profile(v):
        canonical,pivots = c.rref(v.T)
        assert len(pivots) == v.shape[1]
        # Unique reduced row space in this piece's fixed exact coordinates;
        # used only to count duplicate subspaces, never to compare pieces.
        seen.add(canonical.astype(np.int8).tobytes())
        return [v.shape[1],*quadratic(v.T@form@v)]
    result = {"augmentation_flags":[profile(v) for v in flags],"cyclic_lines":[]}
    for h in ((1,0),(0,1),(1,1),(1,2)):
        z = (c.deck(basis,17,h)[free]-identity)%3
        entries = []
        for power in (1,2):
            zp = np.linalg.matrix_power(z,power)%3
            ker,_ = c.kernel(zp)
            image = zp[:,c.rref(zp)[1]]
            intersections = []
            for v in flags:
                coordinates,_ = c.kernel((zp@v)%3)
                intersections.append(profile(v@coordinates%3))
            entries.append({"power":power,"kernel":profile(ker),"image":profile(image),
                            "augmentation_kernel_intersections":intersections})
        result["cyclic_lines"].append({"generator":h,"profiles":entries})
    return {"parameter":s,"distinct_subspaces_checked":len(seen),"quadratic_profiles":result}


def main():
    checked = self_check()
    surface = a.covered_fiber()
    results = [build(s,surface) for s in (0,-3)]
    equal = results[0]["quadratic_profiles"] == results[1]["quadratic_profiles"]
    print(json.dumps({"schema":"matsumoto-mod3-quadratic-flags/v1",
                      "claim_status":"exact_external: finite exact invariants, not paired classification",
                      "profile_entry_order":["subspace_dimension","form_rank","quotient_determinant_in_F3"],
                      "labelled_restrictions_checked_per_piece":70,
                      "exhaustive_GL2_self_checks":checked,
                      "same_tested_quadratic_profiles":equal,
                      "scope":"listed flags only; not all submodules, isometry, or boundary equivalence",
                      "results":results},indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
