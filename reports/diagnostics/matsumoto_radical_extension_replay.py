"""Replay extension duals without importing the producer or its elimination solvers.

Native cells, pairing and boundary are reconstructed by the disclosed earlier
independent source replayer. The small certificate is checked by multiplication.
"""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_mod9_obstruction_replay as independent


def digits(value, length):
    if not isinstance(value, str) or len(value) != length or set(value) - set('012345678'):
        raise ValueError('invalid coefficient-nine digits')
    return np.array([int(x) for x in value], dtype=np.int64)


def replay_one(witness, module):
    indices = witness.get('quotient_section_indices')
    if not isinstance(indices, list) or len(indices) != 104 or any(
            type(i) is not int or not 0 <= i < 125 for i in indices) or len(set(indices)) != 104:
        raise ValueError('invalid quotient section indices')
    if witness.get('extension_multiple') != 3 or witness.get('dual_rhs') != 3:
        raise ValueError('unsupported extension multiple or dual normalization')
    functional = digits(witness.get('invariant_radical_functional'), 21)
    dual = digits(witness.get('dual_coefficients'), 208)
    section = np.eye(125, dtype=np.int64)[:, indices]
    change = np.hstack((module['boundary'], section))
    inverse = independent.inverse9(change)
    actions = [inverse @ op @ change % 9 for op in module['ops']]
    for action in actions:
        if np.any(action[21:, :21]):
            raise ValueError('boundary image not an invariant submodule')
        if not np.array_equal(functional @ action[:21, :21] % 9, functional):
            raise ValueError('radical functional is not invariant')
    generators = [actions[c.G.index(g)] for g in ((1, 0), (0, 1))]
    coefficients = np.vstack([(g[21:, 21:] - np.eye(104, dtype=np.int64)).T
                              for g in generators]) % 9
    rhs = 3 * np.concatenate([functional @ g[:21, 21:] for g in generators]) % 9
    if np.any(dual @ coefficients % 9):
        raise ValueError('dual does not annihilate the splitting equations')
    value = int(dual @ rhs % 9)
    if value != 3:
        raise ValueError('dual does not give a nonzero normalized right side')
    return {'parameter': witness['parameter'], 'splitting_equations': 208,
            'splitting_unknowns': 104, 'dual_support_size': int(np.count_nonzero(dual)),
            'all_nine_radical_actions_checked': True, 'dual_times_coefficients_zero': True,
            'dual_times_rhs': value, 'conclusion': 'three times this radical extension is nonzero'}


def replay(witness, modules):
    if witness.get('schema') != 'matsumoto-radical-extension-order-witness/v1' or witness.get('modulus') != 9:
        raise ValueError('wrong extension witness schema/modulus')
    cases = witness.get('witnesses')
    if not isinstance(cases, list) or len(cases) != 2 or [x.get('parameter') for x in cases] != [0, -3]:
        raise ValueError('wrong source parameters')
    return [replay_one(case, modules[case['parameter']]) for case in cases]


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name(
        'matsumoto_radical_extension_order_witness.json')
    witness = json.loads(path.read_text())
    surface = a.covered_fiber()
    modules = {s: independent.source9(s, surface) for s in (0, -3)}
    result = replay(witness, modules)
    bad = deepcopy(witness); bad['witnesses'][0]['dual_coefficients'] = '0' * 208
    controls = [bad]
    bad = deepcopy(witness); bad['witnesses'][0]['invariant_radical_functional'] = '0' * 21
    controls.append(bad)
    bad = deepcopy(witness); bad['witnesses'][0]['quotient_section_indices'][1] = bad['witnesses'][0]['quotient_section_indices'][0]
    controls.append(bad)
    bad = deepcopy(witness); bad['witnesses'][0]['dual_coefficients'] = '9' + bad['witnesses'][0]['dual_coefficients'][1:]
    controls.append(bad)
    for bad in controls:
        try:
            replay(bad, modules)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid extension witness accepted')
    print(json.dumps({'schema': 'matsumoto-radical-extension-order-replay/v1',
                      'claim_status': 'exact_external: independent finite dual; adic upper bound is ordinary proof',
                      'producer_or_elimination_solver_imported': False, 'results': result,
                      'negative_controls_passed': len(controls),
                      'scope': 'extension order only; not an obstruction between the two paired objects'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
