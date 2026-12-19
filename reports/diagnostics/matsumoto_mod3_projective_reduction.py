"""Exact marked projective reduction of the two actual F3[G]-forms.

Splits a nondegenerate free A^8 block, then the marked radical A^2.
The residual object has dimension35, radical3 and quotient32. A unipotent
adjoint correction identifies these residual forms and the full marked
F3[G]-forms. This is NOT a3-adic, integral or geometric equivalence.
"""
from __future__ import annotations

import json
import hashlib

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_mod3_pairing as p
import matsumoto_mod3_boundary_extension as b
import matsumoto_mod3_quadratic_flags as q
import matsumoto_covered_fiber_pairing as a


def inverse(matrix):
    n = matrix.shape[0]
    assert matrix.shape == (n,n)
    reduced,pivots = c.rref(np.hstack((matrix,np.eye(n,dtype=np.int64))))
    assert pivots == list(range(n))
    inv = reduced[:,n:]
    assert np.array_equal(matrix@inv%3,np.eye(n,dtype=np.int64))
    assert np.array_equal(inv@matrix%3,np.eye(n,dtype=np.int64))
    return inv


def left_inverse(matrix):
    rows = c.rref(matrix.T)[1]
    assert len(rows) == matrix.shape[1]
    out = np.zeros((matrix.shape[1],matrix.shape[0]),dtype=np.int64)
    out[:,rows] = inverse(matrix[rows,:])
    assert np.array_equal(out@matrix%3,np.eye(matrix.shape[1],dtype=np.int64))
    return out


def boundary_decomposition(module):
    bound = module["boundary"]
    left = left_inverse(bound)
    ops = [left@op@bound%3 for op in module["ops"]]
    assert all(np.array_equal(op@bound%3,bound@r%3) for op,r in zip(module["ops"],ops))
    norm = sum(ops)%3
    indices = c.rref(norm)[1]
    assert len(indices) == 2
    generators = np.eye(21,dtype=np.int64)[:,indices]
    free = np.column_stack([op@generators[:,i]%3 for i in range(2) for op in ops])
    assert len(c.rref(free)[1]) == 18
    fixed,_ = c.kernel(np.vstack([ops[c.G.index(h)]-np.eye(21,dtype=np.int64) for h in ((1,0),(0,1))])%3)
    pivots = c.rref(np.hstack((free,fixed)))[1]
    trivial = fixed[:,[i-18 for i in pivots if i>=18]]
    assert trivial.shape == (21,3)
    change = np.hstack((free,trivial))
    inverse(change)
    for op in ops: assert np.array_equal(op@trivial%3,trivial)
    return {"free":free,"trivial":trivial,"change":change,"operators":ops}


def reduce(module,marked):
    form,ops,boundary = module["form"],module["ops"],module["boundary"]
    norm = sum(ops)%3
    twisted = form@norm%3
    assert np.array_equal(twisted,twisted.T)
    indices = c.rref(twisted)[1]
    assert len(indices) == 8
    generators = np.eye(125,dtype=np.int64)[:,indices]
    projective = np.column_stack([op@generators[:,i]%3 for i in range(8) for op in ops])
    assert len(c.rref(projective)[1]) == 72
    gram = projective.T@form@projective%3
    gram_inv = inverse(gram)
    projection = (np.eye(125,dtype=np.int64)-projective@gram_inv@projective.T@form)%3
    assert np.array_equal(projection@projection%3,projection)
    assert not np.any(projection@projective%3)
    assert np.array_equal(projection@boundary%3,boundary)
    remaining = projection[:,c.rref(projection)[1]]
    assert remaining.shape == (125,53)
    left = left_inverse(remaining)
    r_ops = [left@op@remaining%3 for op in ops]
    r_bound = left@boundary%3
    for op,r in zip(ops,r_ops): assert np.array_equal(op@remaining%3,remaining@r%3)
    native_ops = [left_inverse(boundary)@op@boundary%3 for op in ops]
    assert all(np.array_equal(x,y) for x,y in zip(native_ops,marked["operators"]))
    free,trivial = r_bound@marked["free"]%3,r_bound@marked["trivial"]%3
    dual = left_inverse(np.hstack((free,trivial)))[[0,9],:]
    # Coinduction: p_i(x)=sum_g phi_i(g^-1 x)g. This is equivariant
    # without dividing by |G|, which is zero in characteristic three.
    retract = np.vstack([dual[i]@r_ops[c.G.index(((-g[0])%3,(-g[1])%3))]%3
                         for i in range(2) for g in c.G])
    assert np.array_equal(retract@free%3,np.eye(18,dtype=np.int64))
    assert not np.any(retract@trivial%3)
    for g,op in zip(c.G,r_ops):
        regular = c.deck(np.eye(18,dtype=np.int64),2,g)
        assert np.array_equal(retract@op%3,regular@retract%3)
    kernel,coordinates = c.kernel(retract)
    assert kernel.shape == (53,35)
    embedding = remaining@kernel%3
    core_form = embedding.T@form@embedding%3
    core_ops = [(op@kernel)[coordinates]%3 for op in r_ops]
    core_boundary = trivial[coordinates]
    assert not np.any(core_form@core_boundary%3)
    assert len(c.rref(core_form)[1]) == 32
    assert len(c.rref(core_boundary)[1]) == 3
    for op,core in zip(ops,core_ops): assert np.array_equal(op@embedding%3,embedding@core%3)
    assert np.array_equal(embedding@core_boundary%3,boundary@marked["trivial"]%3)
    assert all(np.array_equal(op@core_boundary%3,core_boundary) for op in core_ops)
    free_embedding = remaining@free%3
    whole = np.hstack((projective,free_embedding,embedding))
    whole_inv = inverse(whole)
    expected = np.zeros((125,125),dtype=np.int64)
    expected[:72,:72],expected[90:,90:] = gram,core_form
    assert np.array_equal(whole.T@form@whole%3,expected)
    boundary_expected = np.zeros((125,21),dtype=np.int64)
    boundary_expected[72:90,:18] = np.eye(18,dtype=np.int64)
    boundary_expected[90:,18:] = core_boundary
    assert np.array_equal(whole_inv@boundary@marked["change"]%3,boundary_expected)
    cyclic_twists = []
    identity = np.eye(125,dtype=np.int64)
    for g in ((1,0),(0,1),(1,1),(1,2)):
        op = ops[c.G.index(g)]
        cyclic_twists.append(q.quadratic(form@(identity+op+op@op)%3))
    return {"core_form":core_form,"core_ops":core_ops,"core_boundary":core_boundary,
            "projective_gram":gram,"projective_generators":generators,
            "decomposition":whole,
            "controls":{"full_norm_form":q.quadratic(twisted),"cyclic_norm_forms":cyclic_twists,
                        "nondegenerate_projective_rank_over_A":8,
                        "radical_projective_rank_over_A":2,"marked_trivial_radical_dimension":3,
                        "residual_dimension":35,"residual_form_rank":32,
                        "residual_loewy_dimensions":[v.shape[1] for v in p.layers(
                            [core_ops[c.G.index(h)] for h in ((1,0),(0,1))])],
                        "residual_norm_rank":len(c.rref(sum(core_ops)%3)[1]),
                        "native_boundary_decomposition_checked":True,
                        "whole_decomposition_invertible":True}}


def orthonormalizer(form):
    n = form.shape[0]
    moved,change = form.copy()%3,np.eye(n,dtype=np.int64)
    def update(step):
        nonlocal moved,change
        moved = step.T@moved@step%3
        change = change@step%3
    for k in range(n):
        diagonal = next((i for i in range(k,n) if moved[i,i]),None)
        if diagonal is None:
            i,j = next((i,j) for i in range(k,n) for j in range(i+1,n) if moved[i,j])
            step = np.eye(n,dtype=np.int64); step[j,i] = 1
            update(step); diagonal = i
        step = np.eye(n,dtype=np.int64); step[:,[k,diagonal]] = step[:,[diagonal,k]]
        update(step)
        step = np.eye(n,dtype=np.int64)
        for j in range(k+1,n): step[k,j] = -moved[k,k]*moved[k,j]%3
        update(step)
    twos = [i for i in range(n) if moved[i,i]==2]
    assert len(twos)%2==0
    for i,j in zip(twos[::2],twos[1::2]):
        step = np.eye(n,dtype=np.int64)
        step[i,i],step[i,j],step[j,i],step[j,j] = 1,1,1,2
        update(step)
    assert np.array_equal(moved,np.eye(n,dtype=np.int64))
    assert np.array_equal(change.T@form@change%3,moved)
    return change


def free_isometry(source,target,reduced_source,reduced_target):
    """Construct A-hermitian congruence by lifting residue congruence, J^5=0."""
    def ring_product(x,y):
        out = np.zeros_like(x)
        for i,g in enumerate(c.G):
            for j,h in enumerate(c.G): out[c.G.index(c.translate(g,h))] += x[i]@y[j]
        return out%3
    def star(x): return np.array([x[c.G.index(((-g[0])%3,(-g[1])%3))].T for g in c.G])
    def constant(x):
        out = np.zeros((9,8,8),dtype=np.int64);out[0] = x
        return out
    identity = constant(np.eye(8,dtype=np.int64))
    hermitian = []
    for module,reduced in ((source,reduced_source),(target,reduced_target)):
        x = reduced['projective_generators']
        h = np.array([x.T@module['form']@module['ops'][c.G.index(((-g[0])%3,(-g[1])%3))]@x%3 for g in c.G])
        assert np.array_equal(h,star(h))
        assert q.quadratic(sum(h)%3)==[8,1]
        hermitian.append(h)
    h0,h1 = hermitian
    residue0,residue1 = orthonormalizer(sum(h0)%3),orthonormalizer(sum(h1)%3)
    congruence = constant(residue1@inverse(residue0)%3)
    initial = constant(inverse(sum(h0)%3))
    error = (identity-ring_product(initial,h0))%3
    power,series = identity.copy(),identity.copy()
    for _ in range(4):
        power = ring_product(power,error);series = (series+power)%3
    assert not np.any(ring_product(power,error))
    hinv = ring_product(series,initial)
    assert np.array_equal(ring_product(hinv,h0),identity)
    assert np.array_equal(ring_product(h0,hinv),identity)
    stages = 0
    while True:
        delta = (ring_product(ring_product(star(congruence),h1),congruence)-h0)%3
        if not np.any(delta): break
        assert not np.any(sum(delta)%3) and stages<3
        # -1/2=1 in F3; the new error is at least twice as deep in J.
        correction = (identity+ring_product(hinv,delta))%3
        congruence = ring_product(congruence,correction);stages += 1
    regular = sum(np.kron(congruence[i],c.deck(np.eye(9,dtype=np.int64),1,g))
                  for i,g in enumerate(c.G))%3
    assert np.array_equal(regular.T@reduced_target['projective_gram']@regular%3,
                          reduced_source['projective_gram'])
    inverse(regular)
    for g in ((1,0),(0,1)):
        op = c.deck(np.eye(72,dtype=np.int64),8,g)
        assert np.array_equal(op@regular%3,regular@op%3)
    return regular,{"free_rank_over_A":8,"ordinary_dimension":72,
                    "residue_form_determinant_class":1,"nilpotent_lifting_steps":stages,
                    "full_gram_congruence_checked":True,"deck_equivariant":True}


def core_linear(source,target,prescribed_form=None):
    n,top = 35,6
    identity = np.eye(n,dtype=np.int64)
    ops = source['core_ops']
    j = np.hstack([ops[c.G.index(g)]-identity for g in ((1,0),(0,1))])%3
    j = j[:,c.rref(j)[1]]
    pivots = c.rref(np.hstack((j,identity)))[1]
    generators = identity[:,[i-j.shape[1] for i in pivots if i>=j.shape[1]]]
    assert generators.shape == (n,top)
    covering = np.column_stack([op@generators[:,i]%3 for i in range(top) for op in ops])
    pivots = c.rref(covering)[1]
    inv = inverse(covering[:,pivots])
    relations,_ = c.kernel(covering)
    assert relations.shape == (54,19)
    coordinates = np.zeros((54,3),dtype=np.int64)
    coordinates[pivots,:] = inv@source['core_boundary']%3
    system = b.LinearSystem(210)
    target_ops = np.array(target['core_ops'])
    constraints = [(relations[:,i],np.zeros(n,dtype=np.int64)) for i in range(19)]
    constraints += [(coordinates[:,i],target['core_boundary'][:,i]) for i in range(3)]
    for x,y in constraints:
        matrix = np.hstack([np.sum(x[9*i:9*i+9,None,None]*target_ops,axis=0)%3 for i in range(top)])
        system.feed(matrix,y)
    if prescribed_form is not None:
        for i in range(top):
            matrix = np.zeros((n,210),dtype=np.int64)
            matrix[:,n*i:n*i+n] = source['core_form']
            system.feed(matrix,prescribed_form@generators[:,i]%3)
    assert not system.inconsistent
    images = system.solution().reshape(top,n).T
    orbit = np.column_stack([op@images[:,i]%3 for i in range(top) for op in target['core_ops']])
    matrix = orbit[:,pivots]@inv%3
    assert np.array_equal(matrix@covering%3,orbit)
    assert np.array_equal(matrix@source['core_boundary']%3,target['core_boundary'])
    for x,y in zip(ops,target['core_ops']): assert np.array_equal(matrix@x%3,y@matrix%3)
    inverse(matrix)
    if prescribed_form is not None:
        assert np.array_equal(source['core_form']@matrix%3,prescribed_form)
    return matrix,len(system.rows)


def paired_core(source,target):
    matrix,linear_rank = core_linear(source,target)
    transported = matrix.T@target['core_form']@matrix%3
    adjoint,adjoint_rank = core_linear(source,source,transported)
    identity = np.eye(35,dtype=np.int64)
    nilpotent = (adjoint-identity)%3
    square = nilpotent@nilpotent%3
    assert not np.any(square@square%3)
    assert np.array_equal(adjoint.T@source['core_form']%3,source['core_form']@adjoint%3)
    assert np.array_equal(adjoint@source['core_boundary']%3,source['core_boundary'])
    root = identity.copy()
    for steps in range(3):
        error = (root@root@adjoint-identity)%3
        if not np.any(error): break
        root = root@(identity+error)%3
    assert not np.any((root@root@adjoint-identity)%3)
    fourth = adjoint@adjoint%3;fourth = fourth@fourth%3
    assert np.array_equal(root,fourth)
    assert np.array_equal(fourth@fourth@adjoint%3,identity)
    corrected = matrix@root%3
    assert np.array_equal(corrected.T@target['core_form']@corrected%3,source['core_form'])
    assert np.array_equal(corrected@source['core_boundary']%3,target['core_boundary'])
    for x,y in zip(source['core_ops'],target['core_ops']):
        assert np.array_equal(corrected@x%3,y@corrected%3)
    inverse(corrected)
    return corrected,{"dimension":35,"linear_system_unknowns":210,
                      "boundary_extension_coefficient_rank":linear_rank,
                      "adjoint_lift_coefficient_rank":adjoint_rank,
                      "nilpotent_ranks_N_N2_N4":[len(c.rref(nilpotent)[1]),len(c.rref(square)[1]),0],
                      "inverse_square_root_steps":steps,"correction_equals_C_power":4,
                      "adjoint_order_divides":9,"paired_congruence_checked":True,
                      "marked_radical_columns_checked":3}


def main():
    surface = a.covered_fiber()
    modules = [b.data(s,surface) for s in (0,-3)]
    marked = boundary_decomposition(modules[0])
    results = [reduce(module,marked) for module in modules]
    free_map,free_controls = free_isometry(*modules,*results)
    core_map,core_controls = paired_core(*results)
    blocks = np.zeros((125,125),dtype=np.int64)
    blocks[:72,:72],blocks[72:90,72:90],blocks[90:,90:] = free_map,np.eye(18,dtype=np.int64),core_map
    full = results[1]['decomposition']@blocks@inverse(results[0]['decomposition'])%3
    inv = inverse(full)
    assert np.array_equal(full.T@modules[1]['form']@full%3,modules[0]['form'])
    b.verify(*modules,full)
    result = {"schema":"matsumoto-mod3-native-boundary-paired-witness/v1",
                      "claim_status":"exact_external: finite-field paired witness with ordinary boundary normalization",
                      "source_parameter":0,"target_parameter":-3,
                      "results":[{"parameter":s,**r['controls']} for s,r in zip((0,-3),results)],
                      "free_block_isometry":free_controls,
                      "core_isometry":core_controls,
                      "scope":"full native-boundary paired F3[G] isometry; NOT 3-adic, integral, or ambient equivalence",
                      "matrix_rows":[''.join(str(int(x)) for x in row) for row in full],
                      "inverse_rows":[''.join(str(int(x)) for x in row) for row in inv],
                      "matrix_sha256":hashlib.sha256(full.astype(np.uint8).tobytes()).hexdigest()}
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__ == '__main__': main()
