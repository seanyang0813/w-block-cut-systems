"""Independent INTEGER covered-fiber audit of the paired model.

Surface intersections come from nine actual polygon faces and simplicial
cup product, not the registered Fox-pairing table. That table is imported
only AFTER the independent intersection matrix has been constructed.
The geometric handle deduction is an ordinary proof in the companion note.
"""
from __future__ import annotations

import hashlib
import json

import numpy as np
import sympy as S
from sympy.polys.domains import ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

import matsumoto_mod3_cover as c


assert S.__version__ == "1.14.0"
RHO_F = ((0,0),(1,0),(0,1),(1,1))
SOURCE = ((1,),(1,-2,1,-4,3,-2,1),(1,-2,3,-2,1,-4),(1,-2,3,-1,2,-3))
ALPHA = (1,1,2,3)
G_WORD = (1,2,3,4,5,-4,-3,-2,-1)
THETA = (3,4,-2,-3,-3,-3,-3)
Q_WORD = (1,2,3,4,5)*2


def smith(a):
    d,l,r = smith_normal_decomp(DomainMatrix.from_Matrix(a).convert_to(ZZ))
    d,l,r = d.to_Matrix(),l.to_Matrix(),r.to_Matrix()
    assert l*a*r == d and abs(l.det()) == abs(r.det()) == 1
    return d,l,r


def base_orientation():
    pref,twocup = S.zeros(4,1),S.zeros(4)
    for t in c.RELATOR:
        edge = S.zeros(4,1)
        edge[abs(t)-1] = 1 if t>0 else -1
        twocup += pref*edge.T-edge*pref.T
        pref += edge
    assert pref == S.zeros(4,1)
    # R is the remaining boundary word. The closing cap has opposite
    # orientation. Fix this ONCE against the predeclared RAW surface form.
    cup = -twocup/2
    target = S.Matrix(c.C.tolist()).T*S.Matrix(c.J.tolist())*S.Matrix(c.C.tolist())
    assert -cup.inv() == target
    assert -(-cup).inv() != target  # reject the opposite source orientation
    return cup


def covered_fiber():
    base_orientation()
    e,f = c.boundaries((c.RELATOR,),RHO_F)
    e,f = S.Matrix(e.tolist()),S.Matrix(f.tolist())
    assert e*f == S.zeros(9)
    twice_fan,twice_aw = S.zeros(36),S.zeros(36)
    for g in c.G:
        pos,pref = g,S.zeros(36,1)
        for t in c.RELATOR:
            q = RHO_F[abs(t)-1]
            if t<0: pos = c.translate(pos,(-q[0],-q[1]))
            edge = S.zeros(36,1)
            edge[9*(abs(t)-1)+c.G.index(pos)] = 1 if t>0 else -1
            twice_fan += pref*edge.T-edge*pref.T
            # Two barycentric triangles, ordered vertex < edge-midpoint <
            # face-center, give -edge*pref^T - edge*edge^T/2.
            twice_aw += -2*edge*pref.T-edge*edge.T
            pref += edge
            if t>0: pos = c.translate(pos,q)
        assert pos == g and pref == f[:,c.G.index(g)]
    assert twice_fan-twice_aw == f*f.T
    d,l,r = smith(f.T)
    assert [abs(d[i,i]) for i in range(9)] == [1]*8+[0]
    cocycles = r[:,8:]
    assert f.T*cocycles == S.zeros(9,28)
    coefficients = r.inv()*e.T
    assert coefficients[:8,:] == S.zeros(8,9)
    d2,l2,r2 = smith(coefficients[8:,:])
    assert [abs(d2[i,i]) for i in range(9)] == [1]*8+[0]
    cohomology = (cocycles*l2.inv())[:,8:]
    cup = -(cohomology.T*twice_fan*cohomology)/2
    assert cup == -(cohomology.T*twice_aw*cohomology)/2
    assert all(x.q == 1 for x in cup)
    assert cup == -cup.T and cup.det() == 1
    assert e*twice_fan*cocycles == S.zeros(9,28)
    assert f*S.ones(9,1) == S.zeros(36,1)
    for h in ((1,0),(0,1)):
        a = S.Matrix(c.deck(np.eye(36,dtype=np.int64),4,h).tolist())
        assert a.T*twice_fan*a == twice_fan
    return {"edge_boundary":e,"face_boundary":f,"cohomology":cohomology,"cup":cup}


def words(s):
    h = ALPHA+(c.inverse(G_WORD)*(-s) if s<0 else G_WORD*s)+THETA+Q_WORD
    return tuple(c.substitute(w,c.action(h)) for w in SOURCE)*2+SOURCE*2+(c.RELATOR,)


def actual_data(s,surface=None):
    surface = covered_fiber() if surface is None else surface
    w = words(s)
    e,d = c.boundaries(w,RHO_F)
    c.check_chain(e,d)
    d = S.Matrix(d.tolist())
    h,cup = surface["cohomology"],surface["cup"]
    thimbles = d[:,:144]
    classes = h.T*thimbles
    intersections = -classes.T*cup.inv()*classes
    assert all(x.q == 1 for x in intersections)
    assert intersections == -intersections.T
    assert classes.rank() == 20
    assert all(intersections[9*i:9*i+9,9*i:9*i+9] == S.zeros(9) for i in range(16))
    change = S.eye(20)
    change[0,1],change[3,4] = 2,-1
    moved = change.T*classes
    assert -moved.T*(change.T*cup*change).inv()*moved == intersections
    qform = -S.eye(153)
    qform[144:,144:] = S.zeros(9)
    for i in range(144):
        for j in range(i+1,144): qform[i,j] = intersections[i,j]
    for shift in ((1,0),(0,1)):
        a = S.Matrix(c.deck(np.eye(144,dtype=np.int64),16,shift).tolist())
        assert a.T*intersections*a == intersections
    return {"words":w,"boundary":d,"classes":classes,
            "intersections":intersections,"ordered_form":qform}


def lifted_twist_curves(surface):
    gamma = c.substitute((1,),c.action(ALPHA))
    image = c.quotient(gamma,RHO_F)
    assert image == (1,0)
    _,lifted = c.boundaries((gamma*3,),RHO_F)
    subgroup = {tuple(k*x%3 for x in image) for k in range(3)}
    seen,reps = set(),[]
    for g in c.G:
        if g in seen: continue
        reps.append(c.G.index(g))
        seen.update(c.translate(g,z) for z in subgroup)
    all_classes = surface["cohomology"].T*S.Matrix(lifted.tolist())
    curves = all_classes[:,reps]
    assert len(reps) == curves.rank() == 3
    return gamma,image,curves


def partial_twist(surface,first,second):
    gamma,image,curves = lifted_twist_curves(surface)
    form = -surface["cup"].inv()
    d,_,_ = smith(curves)
    assert [abs(d[i,i]) for i in range(3)] == [1]*3
    assert curves.T*form*curves == S.zeros(3)
    nilpotent = -curves*curves.T*form
    transform = S.eye(20)+nilpotent
    assert nilpotent.rank() == 3 and nilpotent**2 == S.zeros(20)
    assert len(c.rref(np.array(nilpotent.tolist(),dtype=np.int64))[1]) == 3
    assert transform.T*form*transform == form
    assert transform*first["classes"][:,:72] == second["classes"][:,:72]
    assert first["classes"][:,72:] == second["classes"][:,72:]
    update = second["ordered_form"]-first["ordered_form"]
    assert update.rank() == 3
    assert update[:72,:72] == S.zeros(72) and update[72:,72:] == S.zeros(81)
    assert update[72:,:72] == S.zeros(81,72)
    assert (second["intersections"]-first["intersections"]).rank() == 6
    assert (second["classes"][:,:72]-first["classes"][:,:72]).rank() == 3
    return {"base_curve_word":gamma,"base_curve_group_image":image,
            "lift_components":3,"degree_of_each_curve_cover":3,
            "lifted_homology_update_rank":3,"nilpotent_square_zero":True,
            "lifted_curve_lattice_primitive":True,"update_rank_mod3":3,
            "ordered_extension_update_rank":3,"skew_intersection_update_rank":6,
            "scope":"rank update of chain extensions, NOT a kernel-form isometry"}


def boundary_variation(surface,actual):
    classes = actual["classes"]
    qform = actual["ordered_form"][:144,:144]
    form = -surface["cup"].inv()
    # A unit maximal minor is an explicit integral surjectivity witness.
    # GF(2) only proposes columns; the determinant and inverse are checked
    # OVER THE INTEGERS. No saturation inference is made from mod two.
    pivots = DomainMatrix.from_Matrix(classes).convert_to(S.GF(2)).rref()[1]
    minor = classes[:,pivots]
    assert minor.shape == (20,20) and abs(minor.det()) == 1
    section = S.zeros(144,20)
    inverse = minor.inv()
    for i,j in enumerate(pivots): section[j,:] = inverse[i,:]
    assert classes*section == S.eye(20) and all(x.q == 1 for x in section)
    variation = classes.T*form
    # Back substitution in -Q=I-upper(Q), avoiding a large inverse.
    for i in range(143,-1,-1):
        variation[i,:] += sum((qform[i,j]*variation[j,:]
                              for j in range(i+1,144) if qform[i,j]),S.zeros(1,20))
    assert qform*variation == -classes.T*form
    assert variation.T*qform == form*classes
    assert classes*variation == S.zeros(20)
    assert variation.rank() == 20 and all(x.q == 1 for x in variation)
    # Stronger chain check, not just vanishing in surface homology.
    assert actual["boundary"][:,:144]*variation == S.zeros(36,20)
    for start in (0,72):
        block = qform[start:start+72,start:start+72]
        cycles = classes[:,start:start+72]
        swept = variation[start:start+72,:]
        assert block*swept == -cycles.T*form
        assert cycles*swept == S.zeros(20) and swept.rank() == 18
    radical = S.zeros(153,21)
    radical[144:,0] = -S.ones(9,1)  # positive fiber orientation
    radical[:144,1:] = variation
    assert actual["boundary"]*radical == S.zeros(36,21)
    for shift in ((1,0),(0,1)):
        deck = S.Matrix(c.deck(np.eye(144,dtype=np.int64),16,shift).tolist())
        action = classes*deck*section
        assert all(x.q == 1 for x in action) and action*classes == classes*deck
        assert action.T*form*action == form
        full_deck = S.Matrix(c.deck(np.eye(153,dtype=np.int64),17,shift).tolist())
        assert full_deck*radical == radical*S.diag(1,action)
    basis,free = c.kernel(np.array(actual["boundary"].tolist(),dtype=np.int64))
    gram = basis.T@np.array(actual["ordered_form"].tolist(),dtype=np.int64)@basis%3
    coords = np.array(radical.tolist(),dtype=np.int64)[free]%3
    assert not np.any((gram@coords)%3) and len(c.rref(coords)[1]) == 21
    # Saturation follows integrally from A's right inverse, unimodular J,Q,
    # and the separate primitive fiber column, not merely this mod3 rank.
    return variation,{"integral_surjectivity_minor_determinant":int(minor.det()),
                      "variation_rank":20,"block_variation_ranks":[18,18],
                      "zero_face_coordinate_radical_rank":21,
                      "deck_equivariant":True,"chain_boundary_zero":True,
                      "scope":"actual primitive radical; full native boundary splitting not identified"}


def main():
    surface = covered_fiber()
    output,actuals,variations = [],{},{}
    for s in (0,-3):
        actual = actual_data(s,surface)
        actuals[s] = actual
        # Deliberately late import: the actual surface calculation above
        # does not take the Fox-pairing table as an input.
        import matsumoto_mod3_pairing as p
        w = actual["words"]
        left = np.block([list(p.fox_blocks(t)) for t in w[:16]])
        right = np.block([[p.fox_blocks(t,True)[i] for t in w[:16]] for i in range(4)])
        eta = left@p.ETA@right
        registered = S.zeros(144)
        for i in range(16):
            for j in range(16):
                registered[9*i:9*i+9,9*j:9*j+9] = S.Matrix(
                    eta[9*i:9*i+9,9*j:9*j+9].T.tolist())
        assert actual["intersections"] == registered
        assert any(x for x in registered) and actual["intersections"] != -registered
        d = np.array(actual["boundary"].tolist(),dtype=np.int64)
        k,free = c.kernel(d)
        q = np.array(actual["ordered_form"].tolist(),dtype=np.int64)
        gram = (k.T@q@k)%3
        assert np.array_equal(gram,gram.T) and len(c.rref(gram)[1]) == 104
        for shift in ((1,0),(0,1)):
            a = c.deck(k,17,shift)[free]%3
            assert not np.any((a.T@gram@a-gram)%3)
        separating = [actual["classes"][:,9*i:9*i+9].rank() for i in (3,7,11,15)]
        assert separating == [8]*4
        torus_determinants = []
        quotient = S.Matrix(((0,1,0,-2),(0,0,1,1)))
        for conjugator in (
            ALPHA+(c.inverse(G_WORD)*(-s) if s<0 else G_WORD*s)+THETA+Q_WORD,()):
            action = S.Matrix(np.column_stack([c.abelian(t) for t in c.action(conjugator)]).tolist())
            torus_images = quotient*action*S.Matrix(c.C.tolist()).inv()
            dets = [int(torus_images[:,a:a+2].det()) for a in (0,2)]
            assert all(x%3 for x in dets)
            torus_determinants.append(dets)
        digest = hashlib.sha256(json.dumps(
            [[int(x) for x in row] for row in actual["intersections"].tolist()],
            separators=(',',':')).encode('ascii')).hexdigest()
        variations[s],boundary_control = boundary_variation(surface,actual)
        output.append({"parameter":s,"matched_integer_intersection_entries":144**2,
                       "intersection_sha256":digest,"maximum_entry_discrepancy":0,
                       "separating_lift_spans":separating,
                       "separating_torus_image_determinants":torus_determinants,
                       "mod3_kernel_form_rank":104,"mod3_kernel_radical_dimension":21,
                       "radical_embedding_control":boundary_control})
    _,_,curves = lifted_twist_curves(surface)
    inverse_change = curves*curves.T*(-surface["cup"].inv())
    assert variations[-3][:72,:]-variations[0][:72,:] == variations[0][:72,:]*inverse_change
    assert variations[-3][72:,:] == variations[0][72:,:]
    assert (variations[-3]-variations[0]).rank() == 3
    print(json.dumps({"schema":"matsumoto-covered-fiber-pairing-audit/v1",
                      "claim_status":"exact_external: independent integer surface calculation plus ordinary handle proof",
                      "scope":"identifies actual kernel forms, NOT paired isometry between the two pieces",
                      "surface_cells":[9,36,9],"covered_fiber_genus":10,
                      "integral_surface_H1_rank":20,"cup_determinant":1,
                      "closing_face_orientation_relative_to_R":-1,
                      "partial_twist":partial_twist(surface,actuals[0],actuals[-3]),
                      "variation_map_difference_rank":3,
                      "results":output},indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
