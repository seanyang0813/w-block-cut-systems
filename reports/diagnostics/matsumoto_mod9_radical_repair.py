"""Repair a prescribed quotient isometry by solving its radical extension.

This allows mod-three radical shears rather than insisting on the earlier
full parent matrix. No claim about all quotient-isometry orbits is made.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_mod9_paired_lift as l


def left_inverse(matrix):
    rows = c.rref(matrix.T)[1]
    assert len(rows)==matrix.shape[1]
    result = np.zeros((matrix.shape[1],matrix.shape[0]),dtype=np.int64)
    result[:,rows] = l.inverse9(matrix[rows])
    assert np.array_equal(result@matrix%9,np.eye(matrix.shape[1],dtype=np.int64))
    return result


def boundary_split(module):
    boundary = module['boundary']
    left = left_inverse(boundary)
    ops = [left@op@boundary%9 for op in module['ops']]
    for op,bop in zip(module['ops'],ops):assert np.array_equal(op@boundary%9,boundary@bop%9)
    generators = np.eye(21,dtype=np.int64)[:,c.rref(sum(ops)%9)[1]]
    assert generators.shape==(21,2)
    free = np.column_stack([op@generators[:,i]%9 for i in range(2) for op in ops])
    fixed,_ = l.kernel9(np.vstack([ops[c.G.index(g)]-np.eye(21,dtype=np.int64) for g in ((1,0),(0,1))])%9)
    assert fixed.shape==(21,5)
    pivots = c.rref(np.hstack((free,fixed)))[1]
    trivial = fixed[:,[i-18 for i in pivots if i>=18]]
    change = np.hstack((free,trivial));l.inverse9(change)
    assert trivial.shape==(21,3)
    for op in ops:assert np.array_equal(op@trivial%9,trivial)
    return {'free':free,'trivial':trivial,'change':change,'ops':ops}


def split_module(module,marked):
    boundary = module['boundary']
    native = [left_inverse(boundary)@op@boundary%9 for op in module['ops']]
    assert all(np.array_equal(x,y) for x,y in zip(native,marked['ops']))
    free,trivial = boundary@marked['free']%9,boundary@marked['trivial']%9
    dual = left_inverse(np.hstack((free,trivial)))[[0,9]]
    retract = np.vstack([dual[i]@module['ops'][c.G.index(((-g[0])%3,(-g[1])%3))]%9
                         for i in range(2) for g in c.G])
    assert np.array_equal(retract@free%9,np.eye(18,dtype=np.int64))
    assert not np.any(retract@trivial%9)
    for g,op in zip(c.G,module['ops']):
        regular = c.deck(np.eye(18,dtype=np.int64),2,g)
        assert np.array_equal(retract@op%9,regular@retract%9)
    basis,coordinates = l.kernel9(retract)
    assert basis.shape==(125,107)
    project = (np.eye(125,dtype=np.int64)-free@retract)%9
    coordinate_map = project[coordinates]
    assert np.array_equal(basis@coordinate_map%9,project)
    ops = [(op@basis)[coordinates]%9 for op in module['ops']]
    for op,small in zip(module['ops'],ops):assert np.array_equal(op@basis%9,basis@small%9)
    native_trivial = trivial[coordinates]
    assert np.array_equal(basis@native_trivial%9,trivial)
    gram = basis.T@module['form']@basis%9
    assert not np.any(gram@native_trivial%9)
    change = np.hstack((free,basis));l.inverse9(change)
    return {'basis':basis,'coordinate_map':coordinate_map,'ops':ops,'form':gram,
            'boundary':native_trivial,'change':change,'retract':retract}


def quotient(module):
    pivots = c.rref(module['form'])[1]
    assert len(pivots)==104
    section = np.eye(107,dtype=np.int64)[:,pivots]
    form = section.T@module['form']@section%9
    project = l.inverse9(form)@section.T@module['form']%9
    assert np.array_equal(project@section%9,np.eye(104,dtype=np.int64))
    assert not np.any(project@module['boundary']%9)
    change = np.hstack((module['boundary'],section));cinv=l.inverse9(change)
    actions = [cinv@op@change%9 for op in module['ops']]
    for action in actions:
        assert np.array_equal(action[:3,:3],np.eye(3,dtype=np.int64))
        assert not np.any(action[3:,:3])
    assert np.array_equal(project.T@form@project%9,module['form'])
    return {'section':section,'form':form,'project':project,'change':change,'actions':actions}


def linear9(coefficients,rhs):
    """Complete unit/three/zero reduction for an affine system over Z/9."""
    m,n = coefficients.shape
    joined = np.hstack((coefficients,rhs))%9
    pivots = []
    for j in range(n):
        r = len(pivots);indices=np.flatnonzero(joined[r:,j]%3)
        if not len(indices):continue
        i = r+int(indices[0]);joined[[r,i]]=joined[[i,r]]
        joined[r] = joined[r]*pow(int(joined[r,j]),-1,9)%9
        factors = joined[:,j].copy();factors[r]=0
        joined = (joined-factors[:,None]*joined[r])%9
        pivots.append(j)
    r = len(pivots);free=[j for j in range(n) if j not in pivots]
    assert not np.any(joined[r:,:n]%3)
    if np.any(joined[r:,n:]%3):return None,{'consistent':False,'phase':'unit-cokernel','unit_pivots':r}
    residual = joined[r:,free]//3%3
    right = joined[r:,n:]//3%3
    reduced,p = c.rref(np.hstack((residual,right)))
    if any(i>=len(free) for i in p):return None,{'consistent':False,'phase':'three-cokernel','unit_pivots':r}
    solution = np.zeros((n,rhs.shape[1]),dtype=np.int64)
    small = np.zeros((len(free),rhs.shape[1]),dtype=np.int64)
    small[p] = reduced[:len(p),len(free):]
    solution[free] = small
    solution[pivots] = (joined[:r,n:]-joined[np.ix_(range(r),free)]@small)%9
    assert np.array_equal(coefficients@solution%9,rhs%9)
    return solution,{'consistent':True,'unit_pivots':r,'three_pivots':len(p),
                     'free_Z9_parameters_per_column':len(free)-len(p),
                     'free_Z3_parameters_per_column':len(p),
                     'solution_count_power_of3':rhs.shape[1]*(2*len(free)-len(p))}


def tangent_repair(q0,q1,phi,coefficients,rhs):
    """Allow every first-order unitary quotient adjustment with this reduction."""
    form=q0['form']%3
    ops=[x[3:,3:]%3 for x in q0['actions']]
    identity=np.eye(104,dtype=np.int64)
    j=np.hstack([ops[c.G.index(g)]-identity for g in ((1,0),(0,1))])%3
    j=j[:,c.rref(j)[1]]
    pivots=c.rref(np.hstack((j,identity)))[1]
    generators=identity[:,[i-j.shape[1] for i in pivots if i>=j.shape[1]]]
    assert generators.shape==(104,14)
    cover=np.column_stack([op@generators[:,i]%3 for i in range(14) for op in ops])
    pivots=c.rref(cover)[1]
    cinv=l.inverse9(cover[:,pivots])%3
    relations,_=c.kernel(cover)
    assert relations.shape==(126,22)
    rows,columns=c.rref(coefficients.T)[1],c.rref(coefficients)[1]
    assert len(rows)==len(columns)==90
    residual_rows=[i for i in range(208) if i not in rows]
    free=[i for i in range(104) if i not in columns]
    minor_inv=l.inverse9(coefficients[np.ix_(rows,columns)])
    multiplier=coefficients[np.ix_(residual_rows,columns)]@minor_inv%9
    schur=(coefficients[np.ix_(residual_rows,free)]-multiplier@coefficients[np.ix_(rows,free)])%9
    right=(rhs[residual_rows]-multiplier@rhs[rows])%9
    assert not np.any(schur%3) and not np.any(right%3)
    e=schur//3
    three_rank=len(c.rref(e)[1])
    n=1456+42
    system=l.DualSystem(n,4406)
    for k in range(22):
        row=np.hstack([np.sum(relations[9*i:9*i+9,k,None,None]*np.array(ops),axis=0)%3 for i in range(14)])
        system.feed(np.hstack((row,np.zeros((104,42),dtype=np.int64))),np.zeros(104,dtype=np.int64))
    for i in range(14):
        batch=[]
        for j in range(14):
            for op in ops:
                row=np.zeros(n,dtype=np.int64)
                row[104*i:104*i+104]+=form@op@generators[:,j]
                row[104*j:104*j+104]+=generators[:,i]@form@op
                batch.append(row%3)
        system.feed(np.array(batch),np.zeros(126,dtype=np.int64))
    cleft=np.zeros((126,104),dtype=np.int64);cleft[pivots]=cinv
    weights=np.zeros((118,208),dtype=np.int64)
    weights[np.arange(118),residual_rows]=1
    weights[:,rows]=-multiplier%3
    z=np.array([weights[:,104*i:104*i+104]@cleft.T%3 for i in range(2)]).reshape(2,118,14,9)
    factors=[]
    for g in ((1,0),(0,1)):
        fixed=q1['actions'][c.G.index(g)][:3,3:]@phi%3
        factors.append(np.array([fixed@op%3 for op in ops]).transpose(1,0,2))
    factors=np.array(factors)
    gradient=np.einsum('gijh,grhk->irjk',z,factors).reshape(354,1456)%3
    equations=np.zeros((354,n),dtype=np.int64);equations[:,:1456]=-gradient%3
    for i in range(118):
        for r in range(3):equations[3*i+r,1456+14*r:1456+14*r+14]=e[i]
    system.feed(equations,(right//3).reshape(354))
    if system.inconsistent:
        return None,None,{'consistent':False,'phase':'unitary-tangent-and-radical',
                          'unknowns':n,'coefficient_rank':len(system.rows),
                          'equations':system.offset,'dual_support_size':int(np.count_nonzero(system.dual)),
                          'dual_coefficients':''.join(str(int(x)) for x in system.dual),
                          'scope':'all quotient9 isometries with THIS mod3 quotient reduction; replay still needed'}
    solution=system.solution()
    images=solution[:1456].reshape(14,104).T
    orbit=np.column_stack([op@images[:,i]%3 for i in range(14) for op in ops])
    h=orbit[:,pivots]@cinv%3
    assert np.array_equal(h@cover%3,orbit)
    for op in ops:assert np.array_equal(h@op%3,op@h%3)
    assert not np.any((h.T@form+form@h)%3)
    adjusted=phi@(identity+3*h)%9
    assert np.array_equal(adjusted.T@q1['form']@adjusted%9,q0['form'])
    new_rhs=np.vstack([(q1['actions'][c.G.index(g)][:3,3:]@adjusted-q0['actions'][c.G.index(g)][:3,3:]).T%9
                      for g in ((1,0),(0,1))])
    upper=np.zeros((104,3),dtype=np.int64)
    upper[free]=solution[1456:].reshape(3,14).T
    upper[columns]=minor_inv@(new_rhs[rows]-coefficients[np.ix_(rows,free)]@upper[free])%9
    assert np.array_equal(coefficients@upper%9,new_rhs)
    return adjusted,upper,{'consistent':True,'unknowns':n,'coefficient_rank':len(system.rows),
                          'equations':system.offset,'unit_pivots':90,'three_pivots':three_rank,
                          'unitary_tangent_rank':len(c.rref(h)[1]),'radical_shear_reduction_allowed':True}


def repair(source,target,linear):
    marked=boundary_split(source)
    reduced=[split_module(module,marked) for module in (source,target)]
    left0,left1=reduced
    induced=left1['coordinate_map']@linear@left0['basis']%9
    l.inverse9(induced)
    for x,y in zip(left0['ops'],left1['ops']):assert np.array_equal(induced@x%9,y@induced%9)
    assert np.array_equal(induced@left0['boundary']%9,left1['boundary'])
    quotients=[quotient(module) for module in reduced]
    q0,q1=quotients
    phi=q1['project']@induced@q0['section']%9
    adjoint=l.inverse9(q0['form'])@phi.T@q1['form']@phi%9
    assert np.array_equal(adjoint%3,np.eye(104,dtype=np.int64)%3)
    assert np.array_equal(adjoint@adjoint@adjoint%9,np.eye(104,dtype=np.int64))
    phi=phi@adjoint%9
    assert np.array_equal(phi.T@q1['form']@phi%9,q0['form'])
    for x,y in zip(q0['actions'],q1['actions']):assert np.array_equal(phi@x[3:,3:]%9,y[3:,3:]@phi%9)
    coefficients,rhs=[],[]
    for g in ((1,0),(0,1)):
        i=c.G.index(g);x,y=q0['actions'][i],q1['actions'][i]
        coefficients.append((x[3:,3:]-np.eye(104,dtype=np.int64)).T%9)
        rhs.append((y[:3,3:]@phi-x[:3,3:]).T%9)
    coefficients,rhs=np.vstack(coefficients),np.vstack(rhs)
    upper,controls=linear9(coefficients,rhs)
    if upper is None:
        phi,upper,controls=tangent_repair(q0,q1,phi,coefficients,rhs)
        if upper is None:return None,controls
    block=np.zeros((107,107),dtype=np.int64)
    block[:3,:3],block[:3,3:],block[3:,3:]=np.eye(3,dtype=np.int64),upper.T,phi
    small=q1['change']@block@l.inverse9(q0['change'])%9
    assert np.array_equal(small.T@left1['form']@small%9,left0['form'])
    assert np.array_equal(small@left0['boundary']%9,left1['boundary'])
    for x,y in zip(left0['ops'],left1['ops']):assert np.array_equal(small@x%9,y@small%9)
    fullblock=np.zeros((125,125),dtype=np.int64)
    fullblock[:18,:18],fullblock[18:,18:]=np.eye(18,dtype=np.int64),small
    # Retain the original map on the free radical component. This avoids
    # adding an irrelevant18-dimensional radical shear during splitting.
    fullblock[:18,18:]=left1['retract']@linear@left0['basis']%9
    full=left1['change']@fullblock@l.inverse9(left0['change'])%9
    l.inverse9(full)
    assert np.array_equal(full.T@target['form']@full%9,source['form'])
    assert np.array_equal(full@source['boundary']%9,target['boundary'])
    for x,y in zip(source['ops'],target['ops']):assert np.array_equal(full@x%9,y@full%9)
    return full,controls


def main():
    witness=json.loads(Path(__file__).with_name('matsumoto_mod9_prescribed_lift_obstruction.json').read_text())
    linear=np.array([[int(x) for x in row] for row in witness['controls']['linear_lift_matrix_rows']],dtype=np.int64)
    parent=json.loads(Path(__file__).with_name('matsumoto_mod3_native_boundary_paired_witness.json').read_text())
    old=np.array([[int(x) for x in row] for row in parent['matrix_rows']],dtype=np.int64)
    surface=a.covered_fiber();source,target=l.data9(0,surface),l.data9(-3,surface)
    full,controls=repair(source,target,linear)
    result={'schema':'matsumoto-mod9-radical-extension-repair/v1','modulus':9,
            'claim_status':'exact_external: finite paired matrix witness; source geometry ordinary',
            'source_parameter':0,'target_parameter':-3,'has_paired_map':full is not None,
            'comparison_mod3_matrix_sha256':parent['matrix_sha256'],
            'extension_controls':controls,
            'scope':'explicit native-boundary paired Z9[G] map; no3-adic/integral/ambient equivalence or all-isometries classification'}
    if full is not None:
        inverse=l.inverse9(full)
        residue=full%3
        assert not np.any(target['form']@(residue-old)%3)
        assert not np.any((residue-old)@source['boundary']%3)
        original_inverse=np.array([[int(x) for x in row] for row in parent['inverse_rows']],dtype=np.int64)
        shear=(residue@original_inverse-np.eye(125,dtype=np.int64))%3
        assert not np.any(shear@shear%3)
        result.update({'matrix_rows':[''.join(str(int(x)) for x in row) for row in full],
                       'inverse_rows':[''.join(str(int(x)) for x in row) for row in inverse],
                       'matrix_sha256':hashlib.sha256(full.astype(np.uint8).tobytes()).hexdigest(),
                       'mod3_radical_shear_rank':len(c.rref(shear)[1]),
                       'mod3_radical_shear_square_zero':True,
                       'same_mod3_matrix':bool(np.array_equal(residue,old))})
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__=='__main__':main()
