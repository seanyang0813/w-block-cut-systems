"""Allow the mod3 core representative to change in the actual marked mod9 solve.

Complete modular linear constraints, then a marked adjoint/polar repair.
Failure is conditional on the chosen linear map/top, not nonisometry.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_mod3_boundary_extension as ext
import matsumoto_covered_fiber_pairing as a
import matsumoto_prime_power_lift as power
import matsumoto_prime_power_core as core
from matsumoto_section_lattice_replay import decode


class Mod9System:
    """Unit echelon elimination, then the COMPLETE divided prime system."""
    def __init__(self, unknowns):
        self.unknowns, self.rows, self.residual = unknowns, {}, []

    @staticmethod
    def clear(block, pivot, row):
        factors = block[:, pivot].copy()
        for factor in range(1, 9):
            indices = np.flatnonzero(factors == factor)
            if len(indices):
                add = ((9-factor)*row) % 9
                block[indices] = (block[indices]+add) % 9

    def feed(self, coefficients, rhs):
        # Reduce SIGNED coefficients first: uint8(-3)%9 is1, not6.
        block = (np.column_stack((coefficients, rhs)) % 9).astype(np.uint8)
        for pivot, row in sorted(self.rows.items()):
            self.clear(block, pivot, row)
        for pivot in range(self.unknowns):
            if pivot in self.rows:
                continue
            choices = np.flatnonzero(block[:, pivot] % 3)
            if not len(choices):
                continue
            index = int(choices[0])
            row = block[index]*pow(int(block[index, pivot]), -1, 9) % 9
            block[index] = 0
            self.clear(block, pivot, row)
            self.rows[pivot] = row
        # Nonunit equations must be retained, not discarded as zero mod3.
        nonzero = np.any(block, axis=1)
        if np.any(nonzero):
            self.residual.append(block[nonzero].copy())

    def solution(self):
        # Unit pivots need not be triangular over Z/9: earlier nonunit
        # entries can survive. Normalize the WHOLE unit minor before
        # solving the divided rows; residue-only back substitution is wrong.
        pivots = sorted(self.rows)
        if pivots:
            unit = np.array([self.rows[p] for p in pivots], dtype=np.int64)
            unit = power.inverse(unit[:, pivots], 9)@unit % 9
            assert np.array_equal(unit[:, pivots], np.eye(len(pivots), dtype=np.int64))
        else:
            unit = np.zeros((0, self.unknowns+1), dtype=np.int64)
        divided = ext.LinearSystem(self.unknowns)
        for block in self.residual:
            work = block.copy()
            for pivot, row in zip(pivots, unit):
                self.clear(work, pivot, row)
            if np.any(work[:, :self.unknowns] % 3):
                raise ValueError('unit elimination incomplete')
            if np.any(work[:, self.unknowns] % 3):
                return None, {'consistent': False, 'stage': 'unit-residual', 'unit_rank': len(self.rows)}
            divided.feed(work[:, :self.unknowns]//3, work[:, self.unknowns]//3)
            if divided.inconsistent:
                return None, {'consistent': False, 'stage': 'divided', 'unit_rank': len(self.rows),
                              'divided_rank': len(divided.rows)}
        result = divided.solution()
        assert not np.any(result[pivots])
        result[pivots] = (unit[:, -1]-unit[:, :-1]@result) % 9
        return result, {'consistent': True, 'unit_rank': len(self.rows), 'divided_rank': len(divided.rows)}


def prepare(parameter, surface, marking):
    module = power.source(parameter, 9, surface)
    module['mu'] = module['basis'][144:] % 9
    module['W'] = np.array(decode(marking['adjoint_lifts'], 125, 8).tolist(), dtype=np.int64) % 9
    indices = c.rref(module['form'])[1]
    section = np.eye(125, dtype=np.int64)[:, indices]
    gram = section.T@module['form']@section % 9
    module['projection'] = power.inverse(gram, 9)@section.T@module['form'] % 9
    module['presentation'] = power.presentation(module, 9)
    return module


def solve(source, target, transported=None, initial=None):
    pres = source['presentation']
    gen = pres['generators']
    operators = np.array(target['ops'])
    system = Mod9System(2000)

    def block(columns):
        return np.hstack([np.sum(columns[9*i:9*i+9, None, None]*operators, axis=0) % 9 for i in range(16)])

    if initial is not None:
        top = target['constraint_top_projection']
        for i in range(16):
            coefficient = np.zeros((8, 2000), dtype=np.int64)
            coefficient[:, 125*i:125*(i+1)] = 3*top
            system.feed(coefficient, 3*(top@initial@gen[:, i] % 3))
    for phase, columns in (('relation', pres['relations']), ('boundary', pres['coordinates'])):
        for j in range(columns.shape[1]):
            rhs = np.zeros(125, dtype=np.int64) if phase == 'relation' else target['boundary'][:, j]
            system.feed(block(columns[:, j]), rhs)
        print(f'{phase} unit rank {len(system.rows)}', file=sys.stderr, flush=True)
    for i in range(16):
        coefficient = np.zeros((9, 2000), dtype=np.int64)
        coefficient[:, 125*i:125*(i+1)] = target['mu']
        system.feed(coefficient, source['mu']@gen[:, i] % 9)
    if transported is None:
        coordinates = np.zeros((144, 8), dtype=np.int64)
        coordinates[pres['pivots']] = pres['inverse']@source['W'] % 9
        for i in range(8):
            system.feed(target['projection']@block(coordinates[:, i]) % 9,
                        target['projection']@target['W'][:, i] % 9)
    else:
        for i in range(16):
            coefficient = np.zeros((125, 2000), dtype=np.int64)
            coefficient[:, 125*i:125*(i+1)] = source['form']
            system.feed(coefficient, transported@gen[:, i] % 9)
    solution, controls = system.solution()
    if solution is None:
        return None, controls
    images = solution.reshape(16, 125).T
    matrix = power.matrix_from_images(target, pres, images, 9)
    for x, y in zip(source['ops'], target['ops']):
        assert not np.any((matrix@x-y@matrix) % 9)
    assert np.array_equal(matrix@source['boundary'] % 9, target['boundary'])
    assert np.array_equal(target['mu']@matrix % 9, source['mu'])
    if transported is None:
        assert np.array_equal(target['projection']@matrix@source['W'] % 9,
                              target['projection']@target['W'] % 9)
    else:
        assert np.array_equal(source['form']@matrix % 9, transported)
    return matrix, controls


def main():
    # Small torsion-aware controls for the new modular elimination.
    for coefficients, rhs, consistent in (([[3, 0], [0, 1]], [6, 4], True),
                                          ([[3, 0]], [1], False),
                                          ([[3], [1]], [3, 2], False),
                                          ([[3], [1]], [6, 2], True),
                                          ([[3, 1], [1, 0]], [4, 2], True),
                                          ([[-3, 0], [0, 1]], [3, 4], True)):
        system = Mod9System(len(coefficients[0]))
        for row, value in zip(coefficients, rhs):
            system.feed(np.array([row]), np.array([value]))
        answer, _ = system.solution()
        assert (answer is not None) == consistent
        if answer is not None:
            assert np.array_equal(np.array(coefficients)@answer % 9, np.array(rhs) % 9)
    base = Path(__file__).parent
    marking = json.loads((base/'matsumoto_section_lattice_witness.json').read_text())
    surface = a.covered_fiber()
    source, target = [prepare(s, surface, case) for s, case in zip((0, -3), marking['cases'])]
    reduced = core.reduce(target, core.boundary_split(target, 9), 9)
    target['constraint_top_projection'] = reduced['inverse'][:72].reshape(8, 9, 125).sum(axis=1) % 3
    old = json.loads((base/'matsumoto_mod3_section_paired_witness.json').read_text())
    initial = np.array([[int(x) for x in row] for row in old['linear_rows']], dtype=np.int64)
    print('actual marked9 linear solve', file=sys.stderr, flush=True)
    linear, first = solve(source, target, initial=initial)
    value = {'schema': 'matsumoto-section-mod9-polar-proposal/v1', 'modulus': 9,
             'source_parameter': 0, 'target_parameter': -3, 'stages': [first],
             'scope': 'conditional construction; finite algebra only, not Z3/integral or geometry'}
    if linear is not None:
        value['linear_rank_mod3'] = len(c.rref(linear)[1])
        print('marked linear controls '+str(first)+' rank '+str(value['linear_rank_mod3']), file=sys.stderr, flush=True)
        if value['linear_rank_mod3'] == 125:
            power.inverse(linear, 9)
            transported = linear.T@target['form']@linear % 9
            adjoint, second = solve(source, source, transported=transported)
            value['stages'].append(second)
            print('marked adjoint controls '+str(second), file=sys.stderr, flush=True)
            if adjoint is not None:
                identity = np.eye(125, dtype=np.int64)
                difference = (adjoint-identity) % 9
                term, bound = identity.copy(), 0
                while np.any(term) and bound <= 125:
                    term = term@difference % 9
                    bound += 1
                value['adjoint_nilpotent'] = not bool(np.any(term))
                if value['adjoint_nilpotent']:
                    root = core.root_correction(adjoint, 9, bound)
                    matrix = linear@root % 9
                    inverse = power.inverse(matrix, 9)
                    assert np.array_equal(matrix.T@target['form']@matrix % 9, source['form'])
                    assert np.array_equal(target['mu']@matrix % 9, source['mu'])
                    assert np.array_equal(matrix@source['boundary'] % 9, target['boundary'])
                    for x, y in zip(source['ops'], target['ops']):
                        assert not np.any((matrix@x-y@matrix) % 9)
                    encode = lambda m: [''.join(str(int(x)) for x in row) for row in m]
                    value.update({'has_paired_map': True, 'adjoint_nilpotence_bound': bound,
                                  'linear_rows': encode(linear), 'adjoint_rows': encode(adjoint),
                                  'matrix_rows': encode(matrix), 'inverse_rows': encode(inverse)})
    print(json.dumps(value, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
