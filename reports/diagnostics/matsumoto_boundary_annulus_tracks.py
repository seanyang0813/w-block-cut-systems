"""Source-derived annulus tracks, not a boundary-equivalence certificate.

The local tracks are specified before the sweep comparison. All chain
equations use actual integer Fox matrices. Geometric identification of
these tracks with the sectioned boundary remains an ordinary proof gate.
"""
from __future__ import annotations

import hashlib
import json
import sys

import numpy as np
import sympy as S

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_mod3_boundary_replay as source_model
import matsumoto_integer_cycle_coordinates as integer


RHO = surface_model.RHO_F
U = (1, 2, 3, 4)
ALPHA, BETA = (1, 1, 2, 3), (2, 1, 1, 2)
B0 = surface_model.G_WORD
TWISTS = (B0, ALPHA+(4,)+c.inverse(ALPHA),
          BETA+(3,)+c.inverse(BETA), (2, 1)*6)
TRANSPORTS = ((), ALPHA+(5, 4)+c.inverse(U),
              BETA+(4, 3, 5, 4)+c.inverse(U))
NIELSEN = ((1, -2), (3, -2), (1, -2, 3), (4,))
NIELSEN_INV = ((1, -2, -1, 3), (-2, -1, 3), (-1, 3), (4,))
COMMUTATOR = (1, 2, -1, -2)


def fox_column(word, rho):
    result = np.zeros((36, 1), dtype=np.int64)
    position = (0, 0)
    for letter in word:
        shift = rho[abs(letter)-1]
        if letter < 0:
            position = c.translate(position, (-shift[0], -shift[1]))
        result[9*(abs(letter)-1)+c.G.index(position), 0] += 1 if letter > 0 else -1
        if letter > 0:
            position = c.translate(position, shift)
    return result


def jacobian(images, rho):
    return np.hstack([np.hstack([c.deck(fox_column(w, rho), 4, g)
                                for g in c.G]) for w in images])


def local_track(kind, conjugator):
    global_action = c.action(conjugator)
    global_inverse = c.action(c.inverse(conjugator))
    if kind < 3:
        transport = conjugator+TRANSPORTS[kind]
        h, hi = c.action(transport), c.action(c.inverse(transport))
        curve = h[0]
        base = ((1,), (1, 2), (1, 3), (1, 4))
    else:
        h = c.compose(global_action, NIELSEN)
        hi = c.compose(NIELSEN_INV, global_inverse)
        curve = c.substitute(COMMUTATOR, h)
        base = tuple(c.reduced(COMMUTATOR+(j,)+c.inverse(COMMUTATOR))
                     if j in (1, 2) else (j,) for j in range(1, 5))
    if c.compose(h, hi) != c.IDENTITY or c.compose(hi, h) != c.IDENTITY:
        raise ValueError('invalid annulus transport inverse')
    expected_curve = c.substitute(surface_model.SOURCE[kind], global_action)
    if curve != expected_curve:
        raise ValueError('annulus transport misses the exact source attaching word')
    images = c.action(conjugator+TWISTS[kind]+c.inverse(conjugator))
    if c.compose(c.compose(h, base), hi) != images:
        raise ValueError('transported annulus action differs from the source twist')
    if tuple(c.quotient(w, RHO) for w in images) != RHO:
        raise ValueError('a source twist does not preserve the native quotient')
    if c.substitute(c.RELATOR, images) != c.RELATOR:
        raise ValueError('source twist fails to fix the boundary word')
    rho_h = tuple(c.quotient(w, RHO) for w in h)
    eye, zero = np.eye(9, dtype=np.int64), np.zeros((9, 9), dtype=np.int64)
    if kind < 3:
        base_row = np.hstack((zero, eye, eye, eye))
    else:
        base_row = np.hstack((eye-c.deck(eye, 1, rho_h[0]),
                              eye-c.deck(eye, 1, rho_h[1]), zero, zero))
    row = integer.multiply(base_row, jacobian(hi, rho_h))
    action = jacobian(images, RHO)
    _, attaching = c.boundaries((curve,), RHO)
    if not np.array_equal(action-np.eye(36, dtype=np.int64), integer.multiply(attaching, row)):
        raise ValueError('local integer annulus chain square failed')
    _, face = c.boundaries((c.RELATOR,), RHO)
    if np.any(integer.multiply(row, face)):
        raise ValueError('local annulus track does not fix the surface face')
    return {'curve': curve, 'row': row, 'action': action}


def source_tracks(parameter, surface):
    outer = ALPHA+(c.inverse(B0)*(-parameter) if parameter < 0 else B0*parameter)
    outer += surface_model.THETA+surface_model.Q_WORD
    tracks = [local_track(kind, conjugator)
              for conjugator in (outer, (),) for _ in range(2) for kind in range(4)]
    tail = np.eye(36, dtype=np.int64)
    swept = np.zeros((144, 36), dtype=np.int64)
    for i in range(15, -1, -1):
        swept[9*i:9*i+9] = integer.multiply(tracks[i]['row'], tail)
        tail = integer.multiply(tracks[i]['action'], tail)
    _, all_faces = c.boundaries(tuple(t['curve'] for t in tracks)+(c.RELATOR,), RHO)
    d1, face = c.boundaries((c.RELATOR,), RHO)
    cap = -2*d1
    if not np.array_equal(tail-np.eye(36, dtype=np.int64), integer.multiply(face, cap)):
        raise ValueError('closing Inn(R squared) track is not the source monodromy')
    mixed = np.vstack((swept, -cap))
    if np.any(integer.multiply(all_faces, mixed)):
        raise ValueError('assembled mixed faces are not actual integral cycles')
    if np.any(integer.multiply(mixed, face)):
        raise ValueError('assembled mixed-face cochain fails the surface cocycle equation')
    raw = source_model.integer_data(parameter, surface)
    if not np.array_equal(all_faces, raw['boundary_matrix']):
        raise ValueError('annulus construction changed the source factor order')
    diagonal, _, basis = surface_model.smith(surface['edge_boundary'])
    if sum(bool(diagonal[i, i]) for i in range(9)) != 8:
        raise ValueError('wrong boundary cover one-cycle rank')
    cycles = basis[:, 8:]
    actual = S.Matrix(mixed.tolist())*cycles
    expected = S.Matrix(raw['raw_boundary'][:, 1:].tolist())*surface['cohomology'].T*cycles
    if actual == expected:
        sign = 1
    elif actual == -expected:
        sign = -1
    else:
        raise ValueError('source annulus track disagrees with the independently normalized native sweeps')
    native_mixed = sign*mixed
    module = integer.source(parameter, surface)
    coordinates = native_mixed[module['free']]
    if not np.array_equal(integer.multiply(module['basis'], coordinates), native_mixed):
        raise ValueError('mixed faces do not lie in the whole integral cycle lattice')
    for g, op in zip(c.G, module['ops']):
        edge_action = c.deck(np.eye(36, dtype=np.int64), 4, g)
        if not np.array_equal(integer.multiply(op, coordinates), integer.multiply(coordinates, edge_action)):
            raise ValueError('mixed faces fail native deck equivariance')
    return {'tracks': tracks, 'mixed_raw': native_mixed,
            'mixed_coordinates': coordinates, 'native_sweep_sign': sign,
            'maximum_mixed_coefficient': int(np.max(np.abs(native_mixed)))}


def main():
    if c.compose(NIELSEN, NIELSEN_INV) != c.IDENTITY:
        raise ValueError('invalid separating Nielsen basis')
    surface = surface_model.covered_fiber()
    results = []
    cases = []
    for parameter in (0, -3):
        result = source_tracks(parameter, surface)
        columns = [0, 9, 18, 27]
        cases.append({'parameter': parameter, 'native_sweep_sign': result['native_sweep_sign'],
                      'source_curve_words': [list(t['curve']) for t in result['tracks']],
                      'annulus_first_columns': [t['row'][:, columns].tolist() for t in result['tracks']],
                      'mixed_generator_images': result['mixed_coordinates'][:, columns].tolist()})
        packed = json.dumps(result['mixed_coordinates'].tolist(), separators=(',', ':')).encode('ascii')
        results.append({'parameter': parameter, 'local_tracks': 16,
                        'native_sweep_sign': result['native_sweep_sign'],
                        'maximum_mixed_coefficient': result['maximum_mixed_coefficient'],
                        'mixed_coordinates_sha256': hashlib.sha256(packed).hexdigest(),
                        'all_local_annulus_chain_squares': True,
                        'all_local_surface_faces_fixed': True,
                        'closing_boundary_exponent': 2,
                        'integral_mixed_cycles_and_surface_cocycle': True,
                        'all_native_cover_sweeps_matched': True,
                        'all_nine_deck_labels_matched': True})
    if sys.argv[1:] == ['--witness']:
        print(json.dumps({'schema': 'matsumoto-boundary-annulus-witness/v1',
                          'local_track_registry': 'nonsep-insertion-and-sep-conjugation/v1',
                          'boundary_exponent': 2, 'cases': cases,
                          'scope': 'integer source tracks; no relative equivalence or geometric formalization'},
                         sort_keys=True, indent=2))
        return
    if sys.argv[1:]:
        raise ValueError('only --witness or no arguments are supported')
    print(json.dumps({'schema': 'matsumoto-boundary-annulus-tracks/v1',
                     'claim_status': 'exact_external integer source tracks; ordinary boundary interpretation requires review',
                     'results': results,
                     'scope': 'source annulus-chain reconstruction, not a boundary equivalence or a computed difference class'},
                    sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
