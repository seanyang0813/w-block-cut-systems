"""Independent chosen-parent obstruction replay; imports NO lifting solver.

Source cells/form/boundary are rebuilt by the earlier independent replayer.
Mod-nine inverses use direct unit Gaussian elimination, not Hensel updates.
A weighted gradient checks the dual, without replicating row reduction.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_mod3_boundary_replay as r
import matsumoto_covered_fiber_pairing as a


def inverse9(matrix):
    n = matrix.shape[0]
    if matrix.shape!=(n,n):raise ValueError('nonsquare inverse input')
    work = np.hstack((matrix%9,np.eye(n,dtype=np.int64)))
    for j in range(n):
        indices = np.flatnonzero(work[j:,j]%3)
        if not len(indices):raise ValueError('nonunit inverse pivot')
        i = j+int(indices[0]);work[[i,j]] = work[[j,i]]
        work[j] = work[j]*pow(int(work[j,j]),-1,9)%9
        factors = work[:,j].copy();factors[j] = 0
        work = (work-factors[:,None]*work[j])%9
    inv = work[:,n:]
    if not np.array_equal(matrix@inv%9,np.eye(n,dtype=np.int64)):raise ValueError('inverse equation failed')
    if not np.array_equal(inv@matrix%9,np.eye(n,dtype=np.int64)):raise ValueError('reverse inverse equation failed')
    return inv


def source9(s,surface):
    raw = r.integer_data(s,surface)
    boundary = raw['boundary_matrix']
    old,free = c.kernel(boundary)
    columns,rows = c.rref(boundary)[1],c.rref(boundary.T)[1]
    assert len(columns)==len(rows)==28 and len(free)==125
    basis = np.zeros((153,125),dtype=np.int64)
    basis[free] = np.eye(125,dtype=np.int64)
    basis[columns] = -inverse9(boundary[np.ix_(rows,columns)])@boundary[np.ix_(rows,free)]%9
    assert not np.any(boundary@basis%9) and np.array_equal(basis%3,old)
    native = raw['raw_boundary'][free]%9
    assert np.array_equal(basis@native%9,raw['raw_boundary']%9)
    ops = [c.deck(basis,17,g)[free]%9 for g in c.G]
    for g,op in zip(c.G,ops):assert np.array_equal(basis@op%9,c.deck(basis,17,g)%9)
    gram = basis.T@raw['chain_form']@basis%9
    assert np.array_equal(gram,gram.T) and not np.any(gram@native%9)
    return {'boundary':native,'ops':ops,'form':gram}


def decode9(rows):
    if not isinstance(rows,list) or len(rows)!=125 or any(
        not isinstance(row,str) or len(row)!=125 or set(row)-set('012345678') for row in rows):
        raise ValueError('bad modulus-nine row encoding')
    return np.array([[int(x) for x in row] for row in rows],dtype=np.int64)


def quotient_isometry(source,target,linear):
    quotients = []
    for module in (source,target):
        pivots = c.rref(module['form'])[1]
        assert len(pivots)==104
        section = np.eye(125,dtype=np.int64)[:,pivots]
        form = section.T@module['form']@section%9
        project = inverse9(form)@section.T@module['form']%9
        assert np.array_equal(project@section%9,np.eye(104,dtype=np.int64))
        assert not np.any(project@module['boundary']%9)
        operators = [project@op@section%9 for op in module['ops']]
        for op,small in zip(module['ops'],operators):
            assert np.array_equal(small@project%9,project@op%9)
        quotients.append((section,form,project,operators))
    e0,h0,p0,ops0 = quotients[0]
    e1,h1,p1,ops1 = quotients[1]
    initial = p1@linear@e0%9
    adjoint = inverse9(h0)@initial.T@h1@initial%9
    identity = np.eye(104,dtype=np.int64)
    assert np.array_equal(adjoint%3,identity%3)
    assert not np.any((adjoint-identity)@(adjoint-identity)%9)
    assert np.array_equal(adjoint@adjoint@adjoint%9,identity)
    corrected = initial@adjoint%9
    inverse9(corrected)
    assert np.array_equal(corrected.T@h1@corrected%9,h0)
    for x,y in zip(ops0,ops1):assert np.array_equal(corrected@x%9,y@corrected%9)
    return {'dimension':104,'modulus':9,'equivariant_paired_isometry':True,
            'polar_adjoint_reduces_to_identity':True,'correction_is_adjoint_power':1,
            'scope':'nondegenerate quotient ONLY; extension compatibility not implied'}


def replay(witness,source,target,parent):
    if witness.get('schema')!='matsumoto-mod9-native-boundary-paired-lift/v1' or witness.get('modulus')!=9:
        raise ValueError('wrong obstruction schema/modulus')
    if (witness.get('source_parameter'),witness.get('target_parameter'))!=(0,-3):
        raise ValueError('wrong ordered source parameters')
    checksum = hashlib.sha256(parent.astype(np.uint8).tobytes()).hexdigest()
    if witness.get('parent_matrix_sha256')!=checksum:raise ValueError('wrong prescribed parent')
    identity = np.eye(125,dtype=np.int64)
    assert np.array_equal(parent@source['boundary']%3,target['boundary']%3)
    assert np.array_equal(parent.T@target['form']@parent%3,source['form']%3)
    for x,y in zip(source['ops'],target['ops']):assert not np.any((parent@x-y@parent)%3)
    details = witness['controls']
    linear,linverse = decode9(details['linear_lift_matrix_rows']),decode9(details['linear_lift_inverse_rows'])
    if not np.array_equal(linear@linverse%9,identity) or not np.array_equal(linverse@linear%9,identity):
        raise ValueError('linear lift inverse failed')
    if not np.array_equal(linear%3,parent):raise ValueError('linear lift has wrong reduction')
    for x,y in zip(source['ops'],target['ops']):
        if np.any((linear@x-y@linear)%9):raise ValueError('linear lift not equivariant')
    if not np.array_equal(linear@source['boundary']%9,target['boundary']):
        raise ValueError('linear lift boundary mismatch')
    linear_paired = np.array_equal(linear.T@target['form']@linear%9,source['form'])
    if linear_paired:raise ValueError('linear witness contradicts claimed paired obstruction')
    quotient_control = quotient_isometry(source,target,linear)
    indices,pivots = details['source_generator_indices'],details['cover_pivot_columns']
    if len(indices)!=16 or len(set(indices))!=16 or any(not 0<=x<125 for x in indices):
        raise ValueError('invalid generator indices')
    if len(pivots)!=125 or len(set(pivots))!=125 or any(not 0<=x<144 for x in pivots):
        raise ValueError('invalid covering pivot indices')
    gen = identity[:,indices]
    cover = np.column_stack([op@gen[:,i]%9 for i in range(16) for op in source['ops']])
    cinverse = inverse9(cover[:,pivots])
    free = [i for i in range(144) if i not in pivots]
    relations = np.zeros((144,19),dtype=np.int64)
    relations[free] = np.eye(19,dtype=np.int64)
    relations[pivots] = -cinverse@cover[:,free]%9
    assert not np.any(cover@relations%9)
    boundary_coordinates = np.zeros((144,21),dtype=np.int64)
    boundary_coordinates[pivots] = cinverse@source['boundary']%9
    assert np.array_equal(cover@boundary_coordinates%9,source['boundary'])
    last = details['index']
    if details['phase']!='paired' or not isinstance(last,int) or not 0<=last<16:
        raise ValueError('unsupported equation layout')
    count = 5000+(last+1)*144
    encoded = details['dual_coefficients']
    if details['equations_used']!=count or not isinstance(encoded,str) or len(encoded)!=count or set(encoded)-set('012'):
        raise ValueError('invalid dual layout/encoding')
    dual = np.array([int(x) for x in encoded],dtype=np.int64)
    initial = parent@gen%3
    orbit = np.column_stack([op@initial[:,i]%9 for i in range(16) for op in target['ops']])
    gradient = np.zeros((125,16),dtype=np.int64)
    right,offset = 0,0
    def divided_rhs(value):
        value = np.array(value,dtype=np.int64)%9
        if np.any(value%3):raise ValueError('equations do not vanish at prescribed reduction')
        return -(value//3)%3
    # Weighted module residuals: gradient in the16 unknown image columns.
    for phase,columns in (('relation',relations),('boundary',boundary_coordinates)):
        for j in range(columns.shape[1]):
            weights = dual[offset:offset+125];offset += 125
            residual = orbit@columns[:,j]%9
            if phase=='boundary':residual = (residual-target['boundary'][:,j])%9
            right = (right+int(weights@divided_rhs(residual)))%3
            for i in range(16):
                for g,op in enumerate(target['ops']):
                    gradient[:,i] += int(columns[9*i+g,j]%3)*((op%3).T@weights)
            gradient %= 3
    # Independently differentiate the weighted quadratic expression:
    # y_i^t B rho(g)y_j. No original coefficient matrix or elimination.
    for i in range(last+1):
        for j in range(16):
            for g,op in enumerate(target['ops']):
                weight = int(dual[offset]);offset += 1
                residual = (initial[:,i]@target['form']@op@initial[:,j]
                            -gen[:,i]@source['form']@source['ops'][g]@gen[:,j])%9
                right = (right+weight*int(divided_rhs(residual)))%3
                if weight:
                    matrix = (target['form']%3)@(op%3)%3
                    gradient[:,i] += weight*(matrix@initial[:,j])
                    gradient[:,j] += weight*(matrix.T@initial[:,i])
                    gradient %= 3
    assert offset==count
    if np.any(gradient%3):raise ValueError('dual does not annihilate all correction coefficients')
    if right!=1:raise ValueError('dual does not give the normalized contradiction')
    return {'coefficient_gradient_zero':True,'weighted_rhs':1,'equations_checked':count,
            'dual_support_size':int(np.count_nonzero(dual)),'linear_lift_inverse':True,
            'linear_lift_native_boundary':True,'linear_lift_paired':bool(linear_paired),
            'nondegenerate_quotient_control':quotient_control,
            'conclusion':'no paired coefficient9 lift of THIS prescribed reduction'}


def main():
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name(
        'matsumoto_mod9_prescribed_lift_obstruction.json')
    witness = json.loads(path.read_text())
    parent_data = json.loads(Path(__file__).with_name('matsumoto_mod3_native_boundary_paired_witness.json').read_text())
    parent = np.array([[int(x) for x in row] for row in parent_data['matrix_rows']],dtype=np.int64)
    surface = a.covered_fiber()
    source,target = source9(0,surface),source9(-3,surface)
    result = replay(witness,source,target,parent)
    bad = deepcopy(witness);bad['controls']['dual_coefficients'] = '0'*len(bad['controls']['dual_coefficients'])
    try:replay(bad,source,target,parent)
    except ValueError:pass
    else:raise AssertionError('zero dual accepted')
    bad = deepcopy(witness);bad['controls']['cover_pivot_columns'][1] = bad['controls']['cover_pivot_columns'][0]
    try:replay(bad,source,target,parent)
    except ValueError:pass
    else:raise AssertionError('duplicate pivot accepted')
    bad = deepcopy(witness);bad['parent_matrix_sha256'] = '0'*64
    try:replay(bad,source,target,parent)
    except ValueError:pass
    else:raise AssertionError('wrong parent accepted')
    bad = deepcopy(witness)
    matrix = 4*decode9(bad['controls']['linear_lift_matrix_rows'])%9
    inv = 7*decode9(bad['controls']['linear_lift_inverse_rows'])%9
    bad['controls']['linear_lift_matrix_rows'] = [''.join(str(int(x)) for x in row) for row in matrix]
    bad['controls']['linear_lift_inverse_rows'] = [''.join(str(int(x)) for x in row) for row in inv]
    try:replay(bad,source,target,parent)
    except ValueError as error:assert str(error)=='linear lift boundary mismatch'
    else:raise AssertionError('wrong boundary scalar lift accepted')
    print(json.dumps({'schema':'matsumoto-mod9-prescribed-obstruction-replay/v1',
                      'claim_status':'exact_external: independent finite dual replay; source geometry ordinary',
                      'lifting_solver_imported':False,'negative_controls_passed':4,'result':result,
                      'scope':'chosen reduction only, NOT all mod-nine isometries or ambient inequivalence'},indent=2,sort_keys=True))


if __name__=='__main__':main()
