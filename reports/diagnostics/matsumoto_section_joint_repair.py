"""Joint marked quotient-skew and actual extension equations at modulus nine.

The residue quotient is allowed to differ from the earlier paired witness.
Any failure remains conditional on this quotient. Success is a finite
matrix proposal requiring source-and-matrix replay, not integral geometry.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_prime_power_core as core
import matsumoto_prime_power_lift as power
from matsumoto_section_mod9_polar import Mod9System, prepare, solve


def frame(module, reduced, marked):
    keep = list(range(72))+list(range(90, 125))
    embed, retract = reduced['decomposition'][:, keep], reduced['inverse'][keep]
    radical = retract@module['boundary']@marked['trivial'] % 9
    gram = embed.T@module['form']@embed % 9
    section = np.eye(107, dtype=np.int64)[:, c.rref(gram)[1]]
    change = np.hstack((radical, section))
    inverse = power.inverse(change, 9)
    ops = [inverse@retract@op@embed@change % 9 for op in module['ops']]
    form = change.T@gram@change % 9
    assert form.shape == (107, 107) and not np.any(form[:3]) and not np.any(form[:, :3])
    assert all(np.array_equal(op[:3, :3], np.eye(3, dtype=np.int64))
               and not np.any(op[3:, :3]) for op in ops)
    power.inverse(form[3:, 3:], 9)
    mu = module['mu']@embed@change % 9
    assert not np.any(module['mu']@reduced['decomposition'][:, 72:90] % 9)
    return {'embed': embed@change % 9, 'retract': inverse@retract % 9,
            'ops': ops, 'form': form[3:, 3:], 'mu': mu, 'keep': keep,
            'change': change, 'inverse': inverse}


def repair(source, target, reduced, marked, linear):
    q0, q1 = [frame(m, r, marked) for m, r in zip((source, target), reduced)]
    assert np.array_equal(q0['mu'][:, :3], q1['mu'][:, :3])
    little = q1['retract']@linear@q0['embed'] % 9
    assert np.array_equal(little[:3, :3], np.eye(3, dtype=np.int64)) and not np.any(little[3:, :3])
    initial = little[3:, 3:]
    h0, h1 = q0['form'], q1['form']
    adjoint = power.inverse(h0, 9)@initial.T@h1@initial % 9
    difference = (adjoint-np.eye(104, dtype=np.int64)) % 9
    term, bound = np.eye(104, dtype=np.int64), 0
    while np.any(term) and bound <= 210:
        term = term@difference % 9
        bound += 1
    if np.any(term):
        return None, {'phase': 'quotient-adjoint-not-nilpotent', 'scope': 'one linear choice only'}
    phi = initial@core.root_correction(adjoint, 9, bound) % 9
    assert np.array_equal(phi.T@h1@phi % 9, h0)
    ops = [op[3:, 3:] for op in q0['ops']]
    for op, other in zip(ops, q1['ops']):
        assert not np.any((phi@op-other[3:, 3:]@phi) % 9)
    # A complete minimal presentation of the 104-dimensional quotient.
    identity = np.eye(104, dtype=np.int64)
    augmentation = np.hstack([ops[c.G.index(g)]-identity for g in ((1, 0), (0, 1))]) % 3
    augmentation = augmentation[:, c.rref(augmentation)[1]]
    pivots = c.rref(np.hstack((augmentation, identity)))[1]
    gen = identity[:, [i-augmentation.shape[1] for i in pivots if i >= augmentation.shape[1]]]
    top = gen.shape[1]
    cover = np.column_stack([op@gen[:, i] % 3 for i in range(top) for op in ops])
    pivots = c.rref(cover)[1]
    inverse = power.inverse(cover[:, pivots], 3)
    coordinates = np.zeros((9*top, 104), dtype=np.int64)
    coordinates[pivots] = inverse
    relations, _ = c.kernel(cover)
    assert np.array_equal(cover@coordinates % 3, identity)
    images_size, t_size = 104*top, 312
    unknowns = images_size+t_size
    system = Mod9System(unknowns)
    for k in range(relations.shape[1]):
        block = np.hstack([np.sum(relations[9*i:9*i+9, k, None, None]*np.array(ops), axis=0) % 3
                           for i in range(top)])
        system.feed(np.hstack((3*block, np.zeros((104, t_size), dtype=np.int64))), np.zeros(104, dtype=np.int64))
    # Only H mod3 matters, and skew-adjointness is imposed on all
    # generator/deck pairings, not only diagonal or homological samples.
    rows = []
    for i in range(top):
        for j in range(top):
            for op in ops:
                row = np.zeros(unknowns, dtype=np.int64)
                row[104*i:104*(i+1)] += h0@op@gen[:, j]
                row[104*j:104*(j+1)] += gen[:, i]@h0@op
                rows.append(3*(row % 3))
        system.feed(np.array(rows), np.zeros(len(rows), dtype=np.int64))
        rows = []

    def product_coefficients(left):
        """Coefficients of vec(left H), for generator images of H mod3."""
        rows = np.zeros((left.shape[0]*104, images_size), dtype=np.int64)
        for i in range(top):
            block = np.zeros((left.shape[0], 104, 104), dtype=np.int64)
            for g, op in enumerate(ops):
                block += np.einsum('ak,b->abk', (left@op) % 3, coordinates[9*i+g])
            rows[:, 104*i:104*(i+1)] = block.reshape(left.shape[0]*104, 104) % 3
        return rows

    gindices = [c.G.index(g) for g in ((1, 0), (0, 1))]
    for g in gindices:
        factor = q1['ops'][g][:3, 3:]@phi % 9
        delta = (factor-q0['ops'][g][:3, 3:]) % 9
        left = -3*product_coefficients(factor)
        right = np.kron(np.eye(3, dtype=np.int64), (ops[g]-identity).T)
        system.feed(np.hstack((left, right)), delta.reshape(-1))
    section_left = q1['mu'][:, 3:]@phi % 9
    section_delta = (q0['mu'][:, 3:]-section_left) % 9
    section_rows = np.hstack((3*product_coefficients(section_left),
                              np.kron(q1['mu'][:, :3], np.eye(104, dtype=np.int64))))
    system.feed(section_rows, section_delta.reshape(-1))
    print(f'joint repair: quotient top {top}, unknowns {unknowns}, unit rank {len(system.rows)}', file=sys.stderr, flush=True)
    solution, controls = system.solution()
    if solution is None:
        return None, {'phase': 'joint-marked-skew-extension', 'quotient_nilpotence_bound': bound,
                      'unknowns': unknowns, 'controls': controls,
                      'scope': 'THIS residue quotient only; not all marked isometries'}
    images = solution[:images_size].reshape(top, 104).T % 3
    orbit = np.column_stack([op@images[:, i] % 3 for i in range(top) for op in ops])
    skew = orbit[:, pivots]@inverse % 3
    assert np.array_equal(skew@cover % 3, orbit)
    assert not np.any((skew.T@h0+h0@skew) % 3)
    for op in ops:
        assert not np.any((skew@op-op@skew) % 3)
    # At modulus9 the exact Cayley map for3H is simply1+3H.
    cayley = (identity+3*skew) % 9
    assert np.array_equal(cayley.T@h0@cayley % 9, h0)
    adjusted = phi@cayley % 9
    block = np.zeros((107, 107), dtype=np.int64)
    block[:3, :3] = np.eye(3, dtype=np.int64)
    block[:3, 3:] = solution[images_size:].reshape(3, 104)
    block[3:, 3:] = adjusted
    for x, y in zip(q0['ops'], q1['ops']):
        assert not np.any((block@x-y@block) % 9)
    assert np.array_equal(q1['mu']@block % 9, q0['mu'])
    small = q1['change']@block@q0['inverse'] % 9
    complete = np.zeros((125, 125), dtype=np.int64)
    keep = q0['keep']
    complete[np.ix_(keep, keep)] = small
    complete[72:90, 72:90] = np.eye(18, dtype=np.int64)
    full = reduced[1]['decomposition']@complete@reduced[0]['inverse'] % 9
    power.inverse(full, 9)
    assert np.array_equal(full@source['boundary'] % 9, target['boundary'])
    assert np.array_equal(target['mu']@full % 9, source['mu'])
    assert np.array_equal(full.T@target['form']@full % 9, source['form'])
    for x, y in zip(source['ops'], target['ops']):
        assert not np.any((full@x-y@full) % 9)
    return full, {'phase': 'joint-marked-skew-extension', 'quotient_nilpotence_bound': bound,
                  'quotient_top': top, 'unknowns': unknowns, 'controls': controls}


def main():
    base = Path(__file__).parent
    marking = json.loads((base/'matsumoto_section_lattice_witness.json').read_text())
    surface = a.covered_fiber()
    source, target = [prepare(s, surface, case) for s, case in zip((0, -3), marking['cases'])]
    marked = core.boundary_split(source, 9)
    reduced = [core.reduce(module, marked, 9) for module in (source, target)]
    target['constraint_top_projection'] = reduced[1]['inverse'][:72].reshape(8, 9, 125).sum(axis=1) % 3
    old = json.loads((base/'matsumoto_mod3_section_paired_witness.json').read_text())
    initial = np.array([[int(x) for x in row] for row in old['linear_rows']], dtype=np.int64)
    linear, first = solve(source, target, initial=initial)
    value = {'schema': 'matsumoto-section-mod9-joint-witness/v1', 'source_parameter': 0,
             'target_parameter': -3, 'modulus': 9, 'linear_controls': first,
             'scope': 'actual finite marked algebra only; no Z3/integral or geometric equivalence'}
    if linear is not None:
        value['linear_rank_mod3'] = len(c.rref(linear)[1])
        if value['linear_rank_mod3'] == 125:
            matrix, controls = repair(source, target, reduced, marked, linear)
            value['repair_controls'] = controls
            value['has_paired_map'] = matrix is not None
            if matrix is not None:
                encode = lambda m: [''.join(str(int(x)) for x in row) for row in m]
                value.update({'matrix_rows': encode(matrix), 'inverse_rows': encode(power.inverse(matrix, 9))})
    print(json.dumps(value, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
