"""Actual one-digit paired native-boundary lifts, with a prescribed parent.

The finite endpoint theorem justifies modulus81 as an algebraic target.
Failure concerns only the chosen parent. Source geometry remains ordinary.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_mod9_paired_lift as old


def inverse(matrix, modulus):
    size = matrix.shape[0]
    assert matrix.shape == (size, size)
    reduced, pivots = c.rref(np.hstack((matrix, np.eye(size, dtype=np.int64))))
    if pivots != list(range(size)):
        raise ValueError('matrix has no unit determinant')
    result = reduced[:, size:]
    precision = 3
    while precision < modulus:
        precision = min(precision * precision, modulus)
        result = result @ (2 * np.eye(size, dtype=np.int64) - matrix @ result) % precision
    assert np.array_equal(matrix @ result % modulus, np.eye(size, dtype=np.int64))
    assert np.array_equal(result @ matrix % modulus, np.eye(size, dtype=np.int64))
    return result


def kernel(matrix, modulus):
    residue, free = c.kernel(matrix)
    columns, rows = c.rref(matrix)[1], c.rref(matrix.T)[1]
    result = np.zeros_like(residue)
    result[free] = np.eye(len(free), dtype=np.int64)
    if columns:
        result[columns] = -inverse(matrix[np.ix_(rows, columns)], modulus) @ matrix[np.ix_(rows, free)] % modulus
    # Actual complete kernel equations, not merely a residue-rank argument.
    assert not np.any(matrix @ result % modulus)
    assert np.array_equal(result % 3, residue)
    return result, free


def source(s, modulus, surface):
    actual = a.actual_data(s, surface)
    variation, _ = a.boundary_variation(surface, actual)
    d2 = np.array(actual['boundary'].tolist(), dtype=np.int64)
    basis, free = kernel(d2, modulus)
    assert basis.shape == (153, 125)
    raw = np.zeros((153, 21), dtype=np.int64)
    raw[144:, 0] = -1
    raw[:144, 1:] = np.array(variation.tolist(), dtype=np.int64)
    boundary = raw[free] % modulus
    assert np.array_equal(basis @ boundary % modulus, raw % modulus)
    ops = [c.deck(basis, 17, g)[free] % modulus for g in c.G]
    for g, op in zip(c.G, ops):
        assert np.array_equal(basis @ op % modulus, c.deck(basis, 17, g) % modulus)
    form = basis.T @ np.array(actual['ordered_form'].tolist(), dtype=np.int64) @ basis % modulus
    assert np.array_equal(form, form.T) and not np.any(form @ boundary % modulus)
    assert all(np.array_equal(op.T @ form @ op % modulus, form) for op in ops)
    return {'basis': basis, 'free': free, 'ops': ops, 'boundary': boundary, 'form': form}


def presentation(module, modulus):
    identity = np.eye(125, dtype=np.int64)
    augmentation = np.hstack([module['ops'][c.G.index(g)] - identity for g in ((1,0),(0,1))]) % 3
    augmentation = augmentation[:, c.rref(augmentation)[1]]
    pivots = c.rref(np.hstack((augmentation, identity)))[1]
    indices = [i - augmentation.shape[1] for i in pivots if i >= augmentation.shape[1]]
    gen = identity[:, indices]
    assert gen.shape == (125,16)
    cover = np.column_stack([op @ gen[:,i] % modulus for i in range(16) for op in module['ops']])
    relations, _ = kernel(cover, modulus)
    assert relations.shape == (144,19)
    pivots = c.rref(cover)[1]
    inv = inverse(cover[:, pivots], modulus)
    coordinates = np.zeros((144,21), dtype=np.int64)
    coordinates[pivots] = inv @ module['boundary'] % modulus
    assert np.array_equal(cover @ coordinates % modulus, module['boundary'])
    return {'generators':gen, 'indices':indices, 'cover':cover, 'pivots':pivots,
            'inverse':inv, 'relations':relations, 'coordinates':coordinates}


def matrix_from_images(target, pres, images, modulus):
    orbit = np.column_stack([op @ images[:,i] % modulus for i in range(16) for op in target['ops']])
    matrix = orbit[:, pres['pivots']] @ pres['inverse'] % modulus
    assert np.array_equal(matrix @ pres['cover'] % modulus, orbit)
    return matrix


def solve(left, right, parent, parent_modulus, progress=False):
    modulus = 3 * parent_modulus
    assert np.array_equal(parent @ left['boundary'] % parent_modulus, right['boundary'] % parent_modulus)
    assert np.array_equal(parent.T @ right['form'] @ parent % parent_modulus, left['form'] % parent_modulus)
    for x,y in zip(left['ops'],right['ops']):
        assert not np.any((parent @ x - y @ parent) % parent_modulus)
    pres = presentation(left, modulus)
    gen = pres['generators']; initial = parent @ gen % parent_modulus
    orbit = np.column_stack([op @ initial[:,i] % modulus for i in range(16) for op in right['ops']])
    operators = np.array(right['ops']) % 3
    system = old.DualSystem(2000,7304)
    def rhs(residual):
        residual = np.array(residual,dtype=np.int64) % modulus
        assert not np.any(residual % parent_modulus)
        return -(residual // parent_modulus) % 3
    def obstruction(phase,index):
        return None, {'consistent':False, 'phase':phase, 'index':int(index),
                      'unknowns':2000, 'equations_used':int(system.offset),
                      'coefficient_rank':len(system.rows), 'source_generator_indices':pres['indices'],
                      'cover_pivot_columns':pres['pivots'],
                      'dual_coefficients':''.join(str(int(x)) for x in system.dual),
                      'scope':'THIS prescribed parent only; not object nonisometry'}
    for phase,columns in (('relation',pres['relations']),('boundary',pres['coordinates'])):
        for j in range(columns.shape[1]):
            coefficient = np.hstack([np.sum(columns[9*i:9*i+9,j,None,None] * operators,axis=0) % 3 for i in range(16)])
            residual = orbit @ columns[:,j] % modulus
            if phase == 'boundary': residual = (residual-right['boundary'][:,j]) % modulus
            system.feed(coefficient,rhs(residual))
            if system.inconsistent: return obstruction(phase,j)
        if progress: print(f'mod{modulus} {phase}: rank{len(system.rows)}',file=sys.stderr,flush=True)
    beta = right['form'] % 3
    for i in range(16):
        coefficients,values = [],[]
        for j in range(16):
            for k,op in enumerate(right['ops']):
                residual = (initial[:,i] @ right['form'] @ op @ initial[:,j]
                            -gen[:,i] @ left['form'] @ left['ops'][k] @ gen[:,j]) % modulus
                row = np.zeros(2000,dtype=np.int64)
                row[125*i:125*i+125] += beta @ (op%3) @ (initial[:,j]%3)
                row[125*j:125*j+125] += (initial[:,i]%3) @ beta @ (op%3)
                coefficients.append(row%3); values.append(rhs(residual))
        system.feed(np.array(coefficients),np.array(values))
        if system.inconsistent: return obstruction('paired',i)
        if progress: print(f'mod{modulus} paired{i+1}/16: rank{len(system.rows)}',file=sys.stderr,flush=True)
    images = (initial + parent_modulus * system.solution().reshape(16,125).T) % modulus
    matrix = matrix_from_images(right,pres,images,modulus)
    assert np.array_equal(matrix % parent_modulus,parent)
    assert np.array_equal(matrix @ left['boundary'] % modulus,right['boundary'])
    assert np.array_equal(matrix.T @ right['form'] @ matrix % modulus,left['form'])
    for x,y in zip(left['ops'],right['ops']): assert not np.any((matrix @ x-y @ matrix)%modulus)
    inverse(matrix,modulus)
    return matrix, {'consistent':True, 'unknowns':2000, 'equations':7304,
                    'coefficient_rank':len(system.rows),'affine_dimension':2000-len(system.rows)}


def encode(matrix):
    return [''.join(f'{int(x):02d}' for x in row) for row in matrix]


def main():
    parent_data = json.loads(Path(__file__).with_name('matsumoto_mod9_native_boundary_paired_witness.json').read_text())
    parent = np.array([[int(x) for x in row] for row in parent_data['matrix_rows']],dtype=np.int64)
    surface = a.covered_fiber(); stages = []; parent_modulus = 9
    for modulus in (27,81):
        left,right = source(0,modulus,surface),source(-3,modulus,surface)
        matrix,controls = solve(left,right,parent,parent_modulus,'--progress' in sys.argv)
        stage = {'modulus':modulus,'parent_modulus':parent_modulus,
                 'parent_matrix_sha256':hashlib.sha256(parent.astype(np.uint8).tobytes()).hexdigest(),
                 'has_lift':matrix is not None,'controls':controls}
        if matrix is not None:
            stage.update({'matrix_rows':encode(matrix),'inverse_rows':encode(inverse(matrix,modulus)),
                          'matrix_sha256':hashlib.sha256(matrix.astype(np.uint8).tobytes()).hexdigest()})
        stages.append(stage)
        if matrix is None: break
        parent,parent_modulus = matrix,modulus
    print(json.dumps({'schema':'matsumoto-prime-power-prescribed-lift/v1','row_decimal_width':2,
                      'source_parameter':0,'target_parameter':-3,'stages':stages,
                      'claim_status':'exact_external: finite prescribed-map affine lift; independent replay required',
                      'scope':'pointwise lift only; no object obstruction or geometric conclusion'},indent=2,sort_keys=True))


if __name__ == '__main__':
    main()
