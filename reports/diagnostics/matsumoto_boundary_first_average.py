"""An explicit exact first average for the next relative-class comparison.

This is an integer G-linear, boundary-fixed map invertible at three.
It is not asserted to be unimodular over Z or paired before correction.
No actual relative-class action is computed by this program.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_normalization_replay as normal
import matsumoto_mod81_paired_replay as paired


def first_average(modules, original, normalization):
    source, target = modules
    finite = [{'form': m['form'] % 81, 'boundary': m['boundary'] % 81,
               'ops': [op % 81 for op in m['ops']]} for m in modules]
    paired.replay(original, finite[0], finite[1])
    saved = paired.decode(original['matrix_rows'])
    left = normal.decode(normalization['cases'][0]['source_boundary_left_inverse'], 21, 125)
    if any(x.q != 1 or abs(x) >= 2**63 for x in left):
        raise ValueError('boundary left inverse is not a safe integer matrix')
    left = np.array(left.tolist(), dtype=np.int64)
    if not np.array_equal(integer.multiply(left, source['boundary']), np.eye(21, dtype=np.int64)):
        raise ValueError('boundary left inverse failed')
    lift = integer.multiply(target['boundary'], left)+integer.multiply(
        saved, np.eye(125, dtype=np.int64)-integer.multiply(source['boundary'], left))
    if not np.array_equal(integer.multiply(lift, source['boundary']), target['boundary']):
        raise ValueError('first lift does not fix the boundary exactly')
    if np.any((lift-saved) % 81):
        raise ValueError('first lift changed the saved residue')
    terms = [integer.multiply(integer.multiply(target['ops'][c.G.index(((-g[0]) % 3, (-g[1]) % 3))], lift), op)
             for g, op in zip(c.G, source['ops'])]
    if any(np.any((term-lift) % 81) for term in terms):
        raise ValueError('first lift is not equivariant modulo81')
    if 9*max(int(np.max(np.abs(term))) for term in terms) >= 2**63:
        raise OverflowError('integer average requires arbitrary precision')
    total = sum(terms, np.zeros((125, 125), dtype=np.int64))
    if np.any(total % 9):
        raise ValueError('first average has a nonintegral entry')
    result = total//9
    if np.any((result-saved) % 9) or len(c.rref(result)[1]) != 125:
        raise ValueError('first average loses the required residue or invertibility')
    if not np.array_equal(integer.multiply(result, source['boundary']), target['boundary']):
        raise ValueError('averaged native boundary changed')
    for a, b in zip(source['ops'], target['ops']):
        if not np.array_equal(integer.multiply(result, a), integer.multiply(b, result)):
            raise ValueError('exact averaged deck equation failed')
    defect = integer.multiply(integer.multiply(result.T, target['form']), result)-source['form']
    if np.any(defect % 9):
        raise ValueError('pairing error is not divisible by nine')
    return result


def main():
    base = Path(__file__).parent
    surface = surface_model.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    original = json.loads((base/'matsumoto_mod81_native_boundary_paired_witness.json').read_text())
    normalization = json.loads((base/'matsumoto_global_normalization_witness.json').read_text())
    result = first_average(modules, original, normalization)
    packed = json.dumps(result.tolist(), separators=(',', ':')).encode('ascii')
    print(json.dumps({'status': 'PASS', 'exact_integer_first_average': True,
                      'all_nine_deck_equations': True, 'native_boundary_exact': True,
                      'retained_modulus': 9, 'invertible_at_three': True,
                      'pairing_defect_divisible_by': 9,
                      'first_average_sha256': hashlib.sha256(packed).hexdigest(),
                      'maximum_entry': int(np.max(np.abs(result))),
                      'scope': 'actual first average, not a paired global integer isomorphism or relative class comparison'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
