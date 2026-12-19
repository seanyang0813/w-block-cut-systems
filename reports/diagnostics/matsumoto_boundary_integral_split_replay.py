"""Replay the integral boundary frame directly in the actual raw covers.

No splitting producer, Smith/Hermite, inverse or affine solver is imported
at this layer. Shared actual surface/source primitives remain disclosed.
"""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_mod3_boundary_replay as source_model


def decode(value):
    if (not isinstance(value, list) or len(value) != 21 or
            any(not isinstance(row, list) or len(row) != 21 or
                any(type(x) is not int or abs(x) > 1000000 for x in row) for row in value)):
        raise ValueError('malformed integral boundary frame')
    return np.array(value, dtype=np.int64)


def replay(witness, raw_boundaries):
    if witness.get('schema') != 'matsumoto-native-boundary-integral-split/v1':
        raise ValueError('unknown native boundary splitting schema')
    parameters = witness.get('parameters')
    if (not isinstance(parameters, list) or any(type(x) is not int for x in parameters) or
            parameters != [0, -3] or
            any(type(witness.get(k)) is not int for k in ('boundary_rank', 'free_group_ring_rank', 'trivial_integral_rank')) or
            witness.get('boundary_rank') != 21 or witness.get('free_group_ring_rank') != 2 or
            witness.get('trivial_integral_rank') != 3):
        raise ValueError('wrong integral boundary module or parameters')
    indices = witness.get('free_generator_indices')
    if (not isinstance(indices, list) or len(indices) != 2 or len(set(indices)) != 2 or
            any(type(i) is not int or not 0 <= i < 21 for i in indices)):
        raise ValueError('invalid free boundary generator indices')
    frame, inverse = decode(witness.get('frame')), decode(witness.get('inverse'))
    eye = np.eye(21, dtype=np.int64)
    if not np.array_equal(integer.multiply(frame, inverse), eye) or not np.array_equal(integer.multiply(inverse, frame), eye):
        raise ValueError('two-sided integer boundary inverse failed')
    for raw in raw_boundaries:
        basis = integer.multiply(raw, frame)
        expected = np.hstack([c.deck(raw[:, j:j+1], 17, g) for j in indices for g in c.G])
        if not np.array_equal(basis[:, :18], expected):
            raise ValueError('free columns are not actual native integer deck orbits')
        for g in c.G:
            target = np.zeros((21, 21), dtype=np.int64)
            target[:18, :18] = c.deck(np.eye(18, dtype=np.int64), 2, g)
            target[18:, 18:] = np.eye(3, dtype=np.int64)
            if not np.array_equal(c.deck(basis, 17, g), integer.multiply(basis, target)):
                raise ValueError('actual native integer free-plus-trivial action failed')
    return {'actual_parameters_checked': [0, -3], 'boundary_rank': 21,
            'free_group_ring_rank': 2, 'trivial_integral_rank': 3,
            'integer_two_sided_inverse_checked': True,
            'native_deck_labels_checked_per_piece': 9}


def main():
    surface = a.covered_fiber()
    raw = [source_model.integer_data(s, surface)['raw_boundary'] for s in (0, -3)]
    witness = json.loads(Path(__file__).with_name('matsumoto_boundary_integral_split_witness.json').read_text())
    result = replay(witness, raw)
    bad_cases = []
    bad = deepcopy(witness); bad['schema'] = 'unknown'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['inverse'][0][0] += 1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['free_group_ring_rank'] = 1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['free_generator_indices'][0] = 21; bad_cases.append(bad)
    bad = deepcopy(witness); bad['frame'][0][0] = 0.0; bad_cases.append(bad)
    bad = deepcopy(witness); bad['parameters'] = [-3, 0]; bad_cases.append(bad)
    bad = deepcopy(witness)
    f, inv = decode(bad['frame']), decode(bad['inverse'])
    f[:, [0, 1]] = f[:, [1, 0]]
    inv[[0, 1]] = inv[[1, 0]]
    bad['frame'], bad['inverse'] = f.tolist(), inv.tolist()
    bad_cases.append(bad)
    for bad in bad_cases:
        try:
            replay(bad, raw)
        except ValueError:
            pass
        else:
            raise AssertionError('false integral boundary splitting accepted')
    # A different GL(3,Z) basis of the trivial part is still VALID.
    alternative = deepcopy(witness)
    f, inv = decode(alternative['frame']), decode(alternative['inverse'])
    f[:, [18, 19]] = f[:, [19, 18]]
    inv[[18, 19]] = inv[[19, 18]]
    alternative['frame'], alternative['inverse'] = f.tolist(), inv.tolist()
    replay(alternative, raw)
    print(json.dumps({'schema': 'matsumoto-native-boundary-integral-split-replay/v1',
                      'result': result, 'negative_controls_passed': len(bad_cases),
                      'valid_alternative_trivial_frame_accepted': True,
                      'splitting_or_smith_solver_imported': False,
                      'scope': 'exact boundary module, not an ambient or relative homotopy equivalence'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
