"""Reduce actual higher-precision forms and test a linear-adjoint construction.

The construction permits a different finite representative. A successful full
matrix still requires the separate independent source-and-matrix replayer.
"""
from __future__ import annotations

import hashlib
import json

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_mod3_projective_reduction as field
import matsumoto_prime_power_lift as power


def left_inverse(matrix, modulus):
    rows = c.rref(matrix.T)[1]
    assert len(rows) == matrix.shape[1]
    result = np.zeros((matrix.shape[1],matrix.shape[0]),dtype=np.int64)
    result[:,rows] = power.inverse(matrix[rows],modulus)
    assert np.array_equal(result @ matrix % modulus,np.eye(matrix.shape[1],dtype=np.int64))
    return result


def boundary_split(module,modulus):
    boundary = module['boundary']; left = left_inverse(boundary,modulus)
    ops = [left @ op @ boundary % modulus for op in module['ops']]
    assert all(np.array_equal(op @ boundary % modulus,boundary @ r % modulus)
               for op,r in zip(module['ops'],ops))
    generators = np.eye(21,dtype=np.int64)[:,c.rref(sum(ops))[1]]
    assert generators.shape == (21,2)
    free = np.column_stack([op @ generators[:,i] % modulus for i in range(2) for op in ops])
    fixed,_ = power.kernel(np.vstack([ops[c.G.index(g)]-np.eye(21,dtype=np.int64)
                                      for g in ((1,0),(0,1))]),modulus)
    pivots = c.rref(np.hstack((free,fixed)))[1]
    trivial = fixed[:,[i-18 for i in pivots if i>=18]]
    change = np.hstack((free,trivial)); power.inverse(change,modulus)
    assert trivial.shape == (21,3)
    assert all(np.array_equal(op @ trivial % modulus,trivial) for op in ops)
    return {'free':free,'trivial':trivial,'change':change,'ops':ops}


def reduce(module,marked,modulus):
    form,ops,boundary = module['form'],module['ops'],module['boundary']
    indices = c.rref(form @ sum(ops))[1]
    assert len(indices) == 8
    generators = np.eye(125,dtype=np.int64)[:,indices]
    projective = np.column_stack([op @ generators[:,i] % modulus for i in range(8) for op in ops])
    gram = projective.T @ form @ projective % modulus
    gram_inverse = power.inverse(gram,modulus)
    projection = (np.eye(125,dtype=np.int64)-projective @ gram_inverse @ projective.T @ form) % modulus
    assert np.array_equal(projection @ projection % modulus,projection)
    assert np.array_equal(projection @ boundary % modulus,boundary)
    remaining = projection[:,c.rref(projection)[1]]
    assert remaining.shape == (125,53)
    left = left_inverse(remaining,modulus)
    r_ops = [left @ op @ remaining % modulus for op in ops]
    r_boundary = left @ boundary % modulus
    for op,r in zip(ops,r_ops): assert np.array_equal(op @ remaining % modulus,remaining @ r % modulus)
    free,trivial = r_boundary @ marked['free'] % modulus,r_boundary @ marked['trivial'] % modulus
    dual = left_inverse(np.hstack((free,trivial)),modulus)[[0,9]]
    retract = np.vstack([dual[i] @ r_ops[c.G.index(((-g[0])%3,(-g[1])%3))] % modulus
                         for i in range(2) for g in c.G])
    assert np.array_equal(retract @ free % modulus,np.eye(18,dtype=np.int64))
    assert not np.any(retract @ trivial % modulus)
    for g,op in zip(c.G,r_ops):
        regular = c.deck(np.eye(18,dtype=np.int64),2,g)
        assert np.array_equal(retract @ op % modulus,regular @ retract % modulus)
    kernel,coordinates = power.kernel(retract,modulus)
    embedding = remaining @ kernel % modulus
    core_ops = [(op @ kernel)[coordinates] % modulus for op in r_ops]
    core_boundary = trivial[coordinates]
    core_form = embedding.T @ form @ embedding % modulus
    assert embedding.shape == (125,35)
    for op,small in zip(ops,core_ops): assert np.array_equal(op @ embedding % modulus,embedding @ small % modulus)
    assert np.array_equal(embedding @ core_boundary % modulus,boundary @ marked['trivial'] % modulus)
    assert all(np.array_equal(op @ core_boundary % modulus,core_boundary) for op in core_ops)
    whole = np.hstack((projective,remaining @ free % modulus,embedding))
    winverse = power.inverse(whole,modulus)
    expected = np.zeros((125,125),dtype=np.int64)
    expected[:72,:72],expected[90:,90:] = gram,core_form
    assert np.array_equal(whole.T @ form @ whole % modulus,expected)
    return {'core_ops':core_ops,'core_boundary':core_boundary,'core_form':core_form,
            'projective_gram':gram,'projective_generators':generators,'decomposition':whole,
            'inverse':winverse}


def affine(coefficients,rhs,modulus):
    """Complete unit elimination followed recursively by a divided prime system."""
    rows,columns = coefficients.shape
    joined = np.hstack((coefficients,rhs)) % modulus
    pivots = []
    for j in range(columns):
        rank = len(pivots); choices = np.flatnonzero(joined[rank:,j] % 3)
        if not len(choices): continue
        i = rank+int(choices[0]); joined[[rank,i]] = joined[[i,rank]]
        joined[rank] = joined[rank] * pow(int(joined[rank,j]),-1,modulus) % modulus
        factors = joined[:,j].copy(); factors[rank] = 0
        joined = (joined-factors[:,None]*joined[rank]) % modulus
        pivots.append(j)
    rank = len(pivots); free = [j for j in range(columns) if j not in pivots]
    assert not np.any(joined[rank:,:columns] % 3)
    if np.any(joined[rank:,columns:] % 3): return None,{'consistent':False,'modulus':modulus,'unit_rank':rank}
    result = np.zeros((columns,rhs.shape[1]),dtype=np.int64)
    steps = [rank]
    if modulus>3:
        small,details = affine(joined[np.ix_(range(rank,rows),free)]//3,
                               joined[rank:,columns:]//3,modulus//3)
        if small is None: return None,{'consistent':False,'modulus':modulus,'unit_rank':rank,'divided':details}
        result[free] = small
        steps += details['unit_ranks']
    result[pivots] = (joined[:rank,columns:]-joined[np.ix_(range(rank),free)] @ result[free]) % modulus
    assert np.array_equal(coefficients @ result % modulus,rhs % modulus)
    return result,{'consistent':True,'unit_ranks':steps,'modulus':modulus}


def core_linear(source,target,modulus,parent=None,prescribed=None):
    size,top = 35,6
    identity = np.eye(size,dtype=np.int64); ops = source['core_ops']
    augmentation = np.hstack([ops[c.G.index(g)]-identity for g in ((1,0),(0,1))]) % 3
    augmentation = augmentation[:,c.rref(augmentation)[1]]
    pivots = c.rref(np.hstack((augmentation,identity)))[1]
    generators = identity[:,[i-augmentation.shape[1] for i in pivots if i>=augmentation.shape[1]]]
    assert generators.shape == (size,top)
    cover = np.column_stack([op @ generators[:,i] % modulus for i in range(top) for op in ops])
    pivots = c.rref(cover)[1]; inverse = power.inverse(cover[:,pivots],modulus)
    relations,_ = power.kernel(cover,modulus)
    coordinates = np.zeros((54,3),dtype=np.int64); coordinates[pivots] = inverse @ source['core_boundary'] % modulus
    target_ops = np.array(target['core_ops'])
    coefficients,right = [],[]
    for phase,columns in (('relation',relations),('boundary',coordinates)):
        for i in range(columns.shape[1]):
            coefficients.append(np.hstack([np.sum(columns[9*j:9*j+9,i,None,None]*target_ops,axis=0) % modulus
                                           for j in range(top)]))
            right.append(np.zeros(size,dtype=np.int64) if phase=='relation' else target['core_boundary'][:,i])
    if prescribed is not None:
        for i in range(top):
            row = np.zeros((size,size*top),dtype=np.int64); row[:,size*i:size*i+size] = source['core_form']
            coefficients.append(row); right.append(prescribed @ generators[:,i] % modulus)
    coefficients,right = np.vstack(coefficients),np.concatenate(right)[:,None]
    if parent is not None:
        initial = (parent @ generators % 3).T.reshape(-1,1)
        residual = (right-coefficients @ initial) % modulus
        assert not np.any(residual % 3)
        solution,details = affine(coefficients,residual//3,modulus//3)
        if solution is None: return None,details
        solution = (initial+3*solution) % modulus
    else:
        solution,details = affine(coefficients,right,modulus)
        if solution is None: return None,details
    images = solution.reshape(top,size).T
    orbit = np.column_stack([op @ images[:,i] % modulus for i in range(top) for op in target['core_ops']])
    matrix = orbit[:,pivots] @ inverse % modulus
    assert np.array_equal(matrix @ cover % modulus,orbit)
    assert np.array_equal(matrix @ source['core_boundary'] % modulus,target['core_boundary'])
    for x,y in zip(ops,target['core_ops']): assert not np.any((matrix @ x-y @ matrix) % modulus)
    if prescribed is not None: assert np.array_equal(source['core_form'] @ matrix % modulus,prescribed)
    power.inverse(matrix,modulus)
    return matrix,details


def root_correction(adjoint,modulus,nilpotence_bound):
    from math import comb
    size = adjoint.shape[0]; identity = np.eye(size,dtype=np.int64)
    difference = (adjoint-identity) % modulus
    term = identity.copy(); root = identity.copy()
    for i in range(1,nilpotence_bound):
        term = term @ difference % modulus
        coefficient = (-1)**i * comb(2*i,i) * pow(pow(4,i,modulus),-1,modulus) % modulus
        root = (root+coefficient*term) % modulus
    assert not np.any(term @ difference % modulus)
    assert np.array_equal(root @ root @ adjoint % modulus,identity)
    return root


def core_quotient(module,modulus):
    indices = c.rref(module['core_form'])[1]
    assert len(indices) == 32
    section = np.eye(35,dtype=np.int64)[:,indices]
    change = np.hstack((module['core_boundary'],section))
    inverse = power.inverse(change,modulus)
    actions = [inverse @ op @ change % modulus for op in module['core_ops']]
    assert all(np.array_equal(op[:3,:3],np.eye(3,dtype=np.int64)) and not np.any(op[3:,:3]) for op in actions)
    form = section.T @ module['core_form'] @ section % modulus
    power.inverse(form,modulus)
    return {'section':section,'change':change,'inverse':inverse,'form':form,'actions':actions}


def tangent_repair(left,right,linear,modulus):
    """Cayley corrections: quadratic terms act trivially on the order-nine extension."""
    quotients = [core_quotient(m,modulus) for m in (left,right)]
    q0,q1 = quotients
    initial = q1['inverse'][3:] @ linear @ q0['section'] % modulus
    ratio = power.inverse(q0['form'],modulus) @ initial.T @ q1['form'] @ initial % modulus
    assert np.array_equal(ratio%3,np.eye(32,dtype=np.int64)%3)
    phi = initial @ root_correction(ratio,modulus,4) % modulus
    assert np.array_equal(phi.T @ q1['form'] @ phi % modulus,q0['form'])
    ops = [g[3:,3:] for g in q0['actions']]
    for x,y in zip(ops,q1['actions']): assert not np.any((phi @ x-y[3:,3:] @ phi)%modulus)
    identity = np.eye(32,dtype=np.int64)
    aug = np.hstack([ops[c.G.index(g)]-identity for g in ((1,0),(0,1))]) % 3
    aug = aug[:,c.rref(aug)[1]]
    piv = c.rref(np.hstack((aug,identity)))[1]
    gen = identity[:,[i-aug.shape[1] for i in piv if i>=aug.shape[1]]]
    assert gen.shape == (32,6)
    cover = np.column_stack([op @ gen[:,i] % modulus for i in range(6) for op in ops])
    piv = c.rref(cover)[1]; inv = power.inverse(cover[:,piv],modulus)
    relations,_ = power.kernel(cover,modulus)
    assert relations.shape == (54,22)
    rows,values = [],[]
    for k in range(22):
        coeff = np.hstack([np.sum(relations[9*i:9*i+9,k,None,None]*np.array(ops),axis=0) % modulus for i in range(6)])
        rows.append(np.hstack((coeff,np.zeros((32,96),dtype=np.int64))))
        values.append(np.zeros(32,dtype=np.int64))
    form = q0['form']
    for i in range(6):
        for j in range(6):
            for op in ops:
                row = np.zeros(288,dtype=np.int64)
                row[32*i:32*i+32] += form @ op @ gen[:,j]
                row[32*j:32*j+32] += gen[:,i] @ form @ op
                rows.append(row[None,:]%modulus); values.append(np.zeros(1,dtype=np.int64))
    gindices = [c.G.index(g) for g in ((1,0),(0,1))]
    factors = [q1['actions'][g][:3,3:] @ phi % modulus for g in gindices]
    upper = np.vstack([(ops[g]-identity).T for g in gindices]) % modulus
    extension = np.zeros((192,288),dtype=np.int64)
    # Variables are six32-dimensional images for H, then three32-dimensional rows t.
    for j in range(192):
        images = np.zeros((32,6),dtype=np.int64); images[j%32,j//32] = 1
        orbit = np.column_stack([op @ images[:,i] % modulus for i in range(6) for op in ops])
        trial = orbit[:,piv] @ inv % modulus
        extension[:,j] = np.concatenate([-3*factor @ trial for factor in factors],axis=None) % modulus
    for i,g in enumerate(gindices):
        for r in range(3): extension[96*i+32*r:96*i+32*r+32,192+32*r:192+32*r+32] = (ops[g]-identity).T
    rhs = np.concatenate([factor-q0['actions'][g][:3,3:] for factor,g in zip(factors,gindices)],axis=None) % modulus
    rows.append(extension); values.append(rhs)
    coefficients,values = np.vstack(rows),np.concatenate(values)[:,None]
    solution,controls = affine(coefficients,values,modulus)
    if solution is None: return None,{'phase':'liftable-skew-Cayley-repair','controls':controls}
    images = solution[:192].reshape(6,32).T
    orbit = np.column_stack([op @ images[:,i] % modulus for i in range(6) for op in ops])
    h = orbit[:,piv] @ inv % modulus
    assert np.array_equal(h @ cover % modulus,orbit)
    assert all(not np.any((h @ op-op @ h)%modulus) for op in ops)
    assert not np.any((h.T @ form+form @ h)%modulus)
    half = pow(2,-1,modulus)
    cayley = power.inverse(identity-3*half*h,modulus) @ (identity+3*half*h) % modulus
    assert np.array_equal(cayley.T @ form @ cayley % modulus,form)
    adjusted = phi @ cayley % modulus
    # Re-solve the TRUE extension equations, not the linearized surrogate.
    true_rhs = np.vstack([(q1['actions'][g][:3,3:] @ adjusted-q0['actions'][g][:3,3:]).T
                          for g in gindices]) % modulus
    lift,lift_controls = affine(upper,true_rhs,modulus)
    if lift is None: return None,{'phase':'actual-Cayley-extension','controls':controls,'lift_controls':lift_controls}
    block = np.zeros((35,35),dtype=np.int64)
    block[:3,:3],block[:3,3:],block[3:,3:] = np.eye(3,dtype=np.int64),lift.T,adjusted
    matrix = q1['change'] @ block @ q0['inverse'] % modulus
    assert np.array_equal(matrix @ left['core_boundary'] % modulus,right['core_boundary'])
    assert np.array_equal(matrix.T @ right['core_form'] @ matrix % modulus,left['core_form'])
    for x,y in zip(left['core_ops'],right['core_ops']): assert not np.any((matrix @ x-y @ matrix)%modulus)
    power.inverse(matrix,modulus)
    return matrix,{'phase':'Cayley-repaired-core','joint':controls,'actual_extension':lift_controls,
                   'unknowns':288,'equations':int(coefficients.shape[0])}


def construct(modulus=81):
    surface = a.covered_fiber(); modules = [power.source(s,modulus,surface) for s in (0,-3)]
    marked = boundary_split(modules[0],modulus)
    for module in modules:
        native_ops = [left_inverse(module['boundary'],modulus) @ op @ module['boundary'] % modulus for op in module['ops']]
        assert all(np.array_equal(x,y) for x,y in zip(native_ops,marked['ops']))
    reduced = [reduce(module,marked,modulus) for module in modules]
    left,right = reduced
    small = [{key:(value % 3 if isinstance(value,np.ndarray) else [x%3 for x in value])
              for key,value in r.items() if key in ('core_ops','core_boundary','core_form','projective_gram','projective_generators')}
             for r in reduced]
    small_modules = [{key:([x%3 for x in value] if key=='ops' else value%3)
                      for key,value in m.items() if key in ('ops','form')} for m in modules]
    parent,_ = field.paired_core(*small)
    linear,controls = core_linear(left,right,modulus,parent=parent)
    if linear is None: return None,{'phase':'core-linear','controls':controls}
    transported = linear.T @ right['core_form'] @ linear % modulus
    adjoint,adjoint_controls = core_linear(left,left,modulus,prescribed=transported)
    if adjoint is None:
        core,repair_controls = tangent_repair(left,right,linear,modulus)
        if core is None: return None,{'phase':'adjoint-and-Cayley-repair','controls':controls,
                                     'adjoint_controls':adjoint_controls,'repair':repair_controls}
        adjoint_controls = {'initial_adjoint_failed':adjoint_controls,'repair':repair_controls}
    else:
        assert not np.any((adjoint-np.eye(35,dtype=np.int64)) @ (adjoint-np.eye(35,dtype=np.int64)) % 3)
        core = linear @ root_correction(adjoint,modulus,8) % modulus
    assert np.array_equal(core.T @ right['core_form'] @ core % modulus,left['core_form'])
    free,_ = field.free_isometry(*small_modules,*small)
    regular_ops = [c.deck(np.eye(72,dtype=np.int64),8,g) for g in c.G]
    assert all(np.array_equal(free @ op,op @ free) for op in regular_ops)
    adjoint_free = power.inverse(left['projective_gram'],modulus) @ free.T @ right['projective_gram'] @ free % modulus
    assert np.array_equal(adjoint_free%3,np.eye(72,dtype=np.int64)%3)
    free = free @ root_correction(adjoint_free,modulus,4) % modulus
    assert np.array_equal(free.T @ right['projective_gram'] @ free % modulus,left['projective_gram'])
    block = np.zeros((125,125),dtype=np.int64)
    block[:72,:72],block[72:90,72:90],block[90:,90:] = free,np.eye(18,dtype=np.int64),core
    full = right['decomposition'] @ block @ left['inverse'] % modulus
    inverse = power.inverse(full,modulus)
    assert np.array_equal(full @ modules[0]['boundary'] % modulus,modules[1]['boundary'])
    assert np.array_equal(full.T @ modules[1]['form'] @ full % modulus,modules[0]['form'])
    for x,y in zip(modules[0]['ops'],modules[1]['ops']): assert not np.any((full @ x-y @ full) % modulus)
    return (full,inverse),{'phase':'full-paired','core_linear':controls,'core_adjoint':adjoint_controls,
                           'modulus':modulus,'boundary_columns':21,'deck_elements':9}


def main():
    for modulus in (3,9,27,81):
        unit = np.array(((1,3),(0,1)),dtype=np.int64)
        answer,_ = affine(unit,np.ones((2,1),dtype=np.int64),modulus)
        assert answer is not None and np.array_equal(unit @ answer % modulus,np.ones((2,1),dtype=np.int64))
        answer,_ = affine(np.zeros((1,1),dtype=np.int64),np.ones((1,1),dtype=np.int64),modulus)
        assert answer is None
        answer,_ = affine(np.zeros((1,1),dtype=np.int64),np.zeros((1,1),dtype=np.int64),modulus)
        assert answer is not None and not np.any(answer)
    for rhs,consistent in (([6,18],True),([1,18],False),([6,3],False)):
        answer,_ = affine(np.diag([3,9]),np.array(rhs,dtype=np.int64)[:,None],81)
        assert (answer is not None) == consistent
    result,controls = construct()
    value = {'schema':'matsumoto-mod81-core-construction/v1','modulus':81,'row_decimal_width':2,
             'source_parameter':0,'target_parameter':-3,'has_paired_map':result is not None,
             'controls':controls,'scope':'actual paired81 algebra only; independent replay required'}
    if result is not None:
        matrix,inverse = result
        value.update({'matrix_rows':power.encode(matrix),'inverse_rows':power.encode(inverse),
                      'matrix_sha256':hashlib.sha256(matrix.astype(np.uint8).tobytes()).hexdigest()})
    print(json.dumps(value,indent=2,sort_keys=True))


if __name__ == '__main__': main()
