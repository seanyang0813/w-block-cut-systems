"""Exact one-digit section/boundary paired lift, for a PRESCRIBED parent.

An inconsistent finite affine system obstructs this parent only. This
producer retains dual row-combination witnesses and uses actual lifted
operators, forms, native boundary and complete section projection.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_covered_fiber_pairing as a
import matsumoto_prime_power_lift as old
from matsumoto_mod9_paired_lift import DualSystem


def solve(left, right, parent, parent_modulus, progress=False):
    modulus = 3*parent_modulus
    pres = old.presentation(left, modulus)
    gen = pres['generators']
    initial = parent@gen % parent_modulus
    orbit = np.column_stack([op@initial[:, i] % modulus for i in range(16) for op in right['ops']])
    operators = np.array(right['ops']) % 3
    system = DualSystem(2000, 7448)
    def rhs(residual):
        residual = np.asarray(residual, dtype=np.int64) % modulus
        assert not np.any(residual % parent_modulus)
        return -(residual//parent_modulus) % 3
    def obstruction(phase, index):
        return None, {'consistent': False, 'phase': phase, 'index': index,
                      'unknowns': 2000, 'equations_used': system.offset,
                      'coefficient_rank': len(system.rows), 'dual_rhs_value': 1,
                      'generator_indices': pres['indices'], 'cover_pivot_columns': pres['pivots'],
                      'dual_coefficients': ''.join(str(int(x)) for x in system.dual),
                      'scope': 'THIS prescribed parent only; not all possible marked maps'}
    for phase, columns in (('relation', pres['relations']), ('boundary', pres['coordinates'])):
        for j in range(columns.shape[1]):
            coefficients = np.hstack([np.sum(columns[9*i:9*i+9, j, None, None]*operators, axis=0) % 3
                                      for i in range(16)])
            residual = orbit@columns[:, j] % modulus
            if phase == 'boundary':
                residual = (residual-right['boundary'][:, j]) % modulus
            system.feed(coefficients, rhs(residual))
            if system.inconsistent:
                return obstruction(phase, j)
        if progress:
            print(f'{phase} rank {len(system.rows)}', file=sys.stderr, flush=True)
    for i in range(16):
        coefficients = np.zeros((9, 2000), dtype=np.int64)
        coefficients[:, 125*i:125*(i+1)] = right['mu'] % 3
        residual = right['mu']@initial[:, i]-left['mu']@gen[:, i]
        system.feed(coefficients, rhs(residual))
        if system.inconsistent:
            return obstruction('section', i)
    if progress:
        print(f'section rank {len(system.rows)}', file=sys.stderr, flush=True)
    beta = right['form'] % 3
    for i in range(16):
        coefficients, values = [], []
        for j in range(16):
            for k, op in enumerate(right['ops']):
                residual = (initial[:, i]@right['form']@op@initial[:, j]
                            -gen[:, i]@left['form']@left['ops'][k]@gen[:, j]) % modulus
                row = np.zeros(2000, dtype=np.int64)
                row[125*i:125*(i+1)] += beta@(op % 3)@(initial[:, j] % 3)
                row[125*j:125*(j+1)] += (initial[:, i] % 3)@beta@(op % 3)
                coefficients.append(row % 3)
                values.append(rhs(residual))
        system.feed(np.array(coefficients), np.array(values))
        if system.inconsistent:
            return obstruction('paired', i)
        if progress:
            print(f'paired {i+1}/16 rank {len(system.rows)}', file=sys.stderr, flush=True)
    corrections = system.solution().reshape(16, 125).T
    images = (initial+parent_modulus*corrections) % modulus
    matrix = old.matrix_from_images(right, pres, images, modulus)
    assert np.array_equal(matrix % parent_modulus, parent)
    assert np.array_equal(right['mu']@matrix % modulus, left['mu'])
    assert np.array_equal(matrix@left['boundary'] % modulus, right['boundary'])
    assert np.array_equal(matrix.T@right['form']@matrix % modulus, left['form'])
    for x, y in zip(left['ops'], right['ops']):
        assert not np.any((matrix@x-y@matrix) % modulus)
    old.inverse(matrix, modulus)
    return matrix, {'consistent': True, 'unknowns': 2000, 'equations': 7448,
                    'coefficient_rank': len(system.rows), 'nullity': 2000-len(system.rows)}


def main():
    path = Path(__file__).with_name('matsumoto_mod3_section_paired_witness.json')
    parent_data = json.loads(path.read_text())
    parent = np.array([[int(v) for v in row] for row in parent_data['matrix_rows']], dtype=np.int64)
    parent_modulus, modulus = 3, 9
    surface = a.covered_fiber()
    left, right = [old.source(s, modulus, surface) for s in (0, -3)]
    for module in (left, right):
        module['mu'] = module['basis'][144:, :] % modulus
    matrix, controls = solve(left, right, parent, parent_modulus, '--progress' in sys.argv)
    value = {'schema': 'matsumoto-section-prescribed-digit-lift/v1',
             'source_parameter': 0, 'target_parameter': -3, 'parent_modulus': parent_modulus,
             'modulus': modulus, 'has_lift': matrix is not None,
             'parent_matrix_sha256': hashlib.sha256(parent.astype(np.uint8).tobytes()).hexdigest(),
             'controls': controls,
             'scope': 'one prescribed residue map; not Z3/integral or geometric equivalence'}
    if matrix is not None:
        width = len(str(modulus-1))
        encode = lambda m: [''.join(f'{int(v):0{width}d}' for v in row) for row in m]
        value.update({'row_width': width, 'matrix_rows': encode(matrix),
                      'inverse_rows': encode(old.inverse(matrix, modulus))})
    print(json.dumps(value, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
