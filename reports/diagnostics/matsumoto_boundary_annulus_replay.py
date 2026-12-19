"""Replay local annulus insertions independently of their Fox producer.

Only shared exact source/free-group and covered-surface primitives are
used. No producer import, search, affine solver or new Smith calculation.
Ordinary geometric interpretation is outside this finite replay.
"""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import numpy as np
import sympy as S

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_mod3_boundary_replay as source_model


RHO = ((0, 0), (1, 0), (0, 1), (1, 1))


def matrix(value, rows, columns):
    if (not isinstance(value, list) or len(value) != rows or
            any(not isinstance(row, list) or len(row) != columns or
                any(type(x) is not int or abs(x) > 1000000 for x in row) for row in value)):
        raise ValueError('malformed integer annulus matrix')
    return np.array(value, dtype=np.int64)


def source_transports(kind, outer):
    u, alpha, beta = (1, 2, 3, 4), (1, 1, 2, 3), (2, 1, 1, 2)
    b0 = u+(5,)+c.inverse(u)
    twists = (b0, alpha+(4,)+c.inverse(alpha), beta+(3,)+c.inverse(beta), (2, 1)*6)
    if kind < 3:
        transport = ((), alpha+(5, 4)+c.inverse(u), beta+(4, 3, 5, 4)+c.inverse(u))[kind]
        h, hi = c.action(outer+transport), c.action(c.inverse(outer+transport))
        base, curve = ((1,), (1, 2), (1, 3), (1, 4)), (1,)
    else:
        basis = ((1, -2), (3, -2), (1, -2, 3), (4,))
        inverse = ((1, -2, -1, 3), (-2, -1, 3), (-1, 3), (4,))
        h, hi = c.compose(c.action(outer), basis), c.compose(inverse, c.action(c.inverse(outer)))
        curve = (1, 2, -1, -2)
        base = tuple(c.reduced(curve+(j,)+c.inverse(curve)) if j in (1, 2) else (j,)
                     for j in range(1, 5))
    images = c.action(outer+twists[kind]+c.inverse(outer))
    if c.compose(h, hi) != c.IDENTITY or c.compose(hi, h) != c.IDENTITY:
        raise ValueError('source transport is not invertible')
    if c.compose(c.compose(h, base), hi) != images:
        raise ValueError('local word homotopy is not the exact source twist')
    if tuple(c.quotient(w, RHO) for w in images) != RHO:
        raise ValueError('wrong native quotient')
    return h, hi, images, c.substitute(curve, h)


def insertion_columns(kind, h, hi):
    """Count actual +/- attaching-disk insertions along each inverse word."""
    result = np.zeros((9, 4), dtype=np.int64)
    shifts = [c.quotient(w, RHO) for w in h]
    for j, word in enumerate(hi):
        position = (0, 0)
        for letter in word:
            shift = shifts[abs(letter)-1]
            following = c.translate(position, shift if letter > 0 else (-shift[0], -shift[1]))
            if kind < 3 and abs(letter) != 1:
                where = position if letter > 0 else following
                result[c.G.index(where), j] += 1 if letter > 0 else -1
            if kind == 3 and abs(letter) in (1, 2):
                result[c.G.index(position), j] += 1
                result[c.G.index(following), j] -= 1
            position = following
        if position != RHO[j]:
            raise ValueError('inverse-word insertion path has the wrong endpoint')
    return result


def regular_columns(columns):
    return np.hstack([np.hstack([c.deck(columns[:, j:j+1], 1, g) for g in c.G])
                      for j in range(4)])


def graph_cycles(edge_boundary):
    """A spanning-tree unit minor certifies the WHOLE integer cycle lattice."""
    parents = list(range(9))
    def root(x):
        while parents[x] != x:
            x = parents[x]
        return x
    tree = []
    for column in range(36):
        nonzero = np.flatnonzero(edge_boundary[:, column])
        if len(nonzero) != 2:
            continue
        a, b = (root(int(x)) for x in nonzero)
        if a != b:
            parents[a] = b
            tree.append(column)
    if len(tree) != 8:
        raise ValueError('boundary graph is not connected')
    free = [i for i in range(36) if i not in tree]
    minor = S.Matrix(edge_boundary[1:, tree].tolist())
    if abs(minor.det()) != 1:
        raise ValueError('boundary spanning-tree minor is not a unit')
    basis = S.zeros(36, 28)
    tree_values = -minor.inv()*S.Matrix(edge_boundary[1:, free].tolist())
    for j, i in enumerate(free):
        basis[i, j] = 1
    for j, i in enumerate(tree):
        basis[i, :] = tree_values[j, :]
    if S.Matrix(edge_boundary.tolist())*basis != S.zeros(9, 28):
        raise ValueError('boundary graph cycle equation failed')
    return basis


def replay(witness, surface, modules):
    if witness.get('schema') != 'matsumoto-boundary-annulus-witness/v1':
        raise ValueError('unknown annulus witness schema')
    if witness.get('local_track_registry') != 'nonsep-insertion-and-sep-conjugation/v1':
        raise ValueError('unknown local annulus relation registry')
    if witness.get('boundary_exponent') != 2:
        raise ValueError('wrong source boundary exponent')
    cases = witness.get('cases')
    if (not isinstance(cases, list) or len(cases) != 2 or
            any(not isinstance(x, dict) or type(x.get('parameter')) is not int for x in cases) or
            [x.get('parameter') for x in cases] != [0, -3]):
        raise ValueError('wrong source parameters or order')
    d1, face = c.boundaries((c.RELATOR,), RHO)
    cycles = graph_cycles(d1)
    checks = []
    b0 = (1, 2, 3, 4, 5, -4, -3, -2, -1)
    for case, module in zip(cases, modules):
        parameter = case['parameter']
        outer = (1, 1, 2, 3)+(c.inverse(b0)*(-parameter))+(3, 4, -2, -3, -3, -3, -3)+(1, 2, 3, 4, 5)*2
        labels = [(kind, glob) for glob in (outer, ()) for _ in range(2) for kind in range(4)]
        rows, actions, curves, total = [], [], [], c.IDENTITY
        if len(case.get('annulus_first_columns', [])) != 16 or len(case.get('source_curve_words', [])) != 16:
            raise ValueError('wrong number of local tracks')
        for index, (kind, glob) in enumerate(labels):
            h, hi, images, curve = source_transports(kind, glob)
            recorded_word = case['source_curve_words'][index]
            if (not isinstance(recorded_word, list) or
                    any(type(x) is not int or not 1 <= abs(x) <= 4 for x in recorded_word) or
                    list(curve) != recorded_word):
                raise ValueError('source attaching word changed')
            columns = matrix(case['annulus_first_columns'][index], 9, 4)
            if not np.array_equal(columns, insertion_columns(kind, h, hi)):
                raise ValueError('local row does not count the specified annulus insertions')
            row = regular_columns(columns)
            deviations = tuple(c.reduced(w+(-(j+1),)) for j, w in enumerate(images))
            _, difference = c.boundaries(deviations, RHO)
            action = np.eye(36, dtype=np.int64)+difference
            _, attaching = c.boundaries((curve,), RHO)
            if not np.array_equal(difference, integer.multiply(attaching, row)) or np.any(integer.multiply(row, face)):
                raise ValueError('annulus chain square or fixed surface face failed')
            rows.append(row); actions.append(action); curves.append(curve)
            total = c.compose(total, images)
        inner = tuple(c.reduced(c.RELATOR*2+(j,)+c.inverse(c.RELATOR*2)) for j in range(1, 5))
        if total != inner:
            raise ValueError('the ordered FREE monodromy is not Inn(R squared)')
        tail, swept = np.eye(36, dtype=np.int64), np.zeros((144, 36), dtype=np.int64)
        for index in range(15, -1, -1):
            swept[9*index:9*index+9] = integer.multiply(rows[index], tail)
            tail = integer.multiply(actions[index], tail)
        if not np.array_equal(tail-np.eye(36, dtype=np.int64), integer.multiply(face, -2*d1)):
            raise ValueError('closing cap track failed')
        assembled = np.vstack((swept, 2*d1))
        native_sign = case.get('native_sweep_sign')
        if type(native_sign) is not int or native_sign not in (-1, 1):
            raise ValueError('wrong sweep orientation encoding')
        images = matrix(case['mixed_generator_images'], 125, 4)
        expanded = np.hstack([np.column_stack([integer.multiply(op, images[:, j:j+1])[:, 0]
                                               for op in module['ops']]) for j in range(4)])
        raw = integer.multiply(module['basis'], expanded)
        if not np.array_equal(raw, native_sign*assembled):
            raise ValueError('mixed-face images are not the specified ordered annulus assembly')
        actual = source_model.integer_data(parameter, surface)
        if tuple(curves)+(c.RELATOR,) != surface_model.words(parameter):
            raise ValueError('source order changed')
        if np.any(integer.multiply(actual['boundary_matrix'], raw)) or np.any(integer.multiply(raw, face)):
            raise ValueError('mixed-face chain/cocycle failure')
        expected = S.Matrix(actual['raw_boundary'][:, 1:].tolist())*surface['cohomology'].T*cycles
        if S.Matrix(raw.tolist())*cycles != expected:
            raise ValueError('not all native cover sweeps match')
        for g, op in zip(c.G, module['ops']):
            edge_action = c.deck(np.eye(36, dtype=np.int64), 4, g)
            if not np.array_equal(integer.multiply(op, expanded), integer.multiply(expanded, edge_action)):
                raise ValueError('native deck action failed')
        checks.append({'parameter': parameter, 'local_tracks_replayed': 16,
                       'insertion_counts_and_exact_free_actions': True,
                       'ordered_integer_chain_and_native_sweep_checks': True,
                       'primitive_boundary_cycle_basis_rank': 28})
    return checks


def main():
    witness = json.loads(Path(__file__).with_name('matsumoto_boundary_annulus_witness.json').read_text())
    surface = surface_model.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    checks = replay(witness, surface, modules)
    bad_cases = []
    bad = deepcopy(witness); bad['schema'] = 'unregistered'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['local_track_registry'] = 'unregistered'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['boundary_exponent'] = 1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['annulus_first_columns'][0][0][1] += 1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['mixed_generator_images'][0][0] += 1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['mixed_generator_images'] = []; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['source_curve_words'][0] = [1, 1]; bad_cases.append(bad)
    for bad in bad_cases:
        try:
            replay(bad, surface, modules)
        except ValueError:
            pass
        else:
            raise AssertionError('malformed or altered annulus witness accepted')
    print(json.dumps({'schema': 'matsumoto-boundary-annulus-replay/v1', 'checks': checks,
                      'negative_controls_passed': len(bad_cases), 'producer_imported': False,
                      'new_smith_or_affine_solver_used': False,
                      'scope': 'finite integer tracks and source actions, not a formal geometric boundary theorem'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
