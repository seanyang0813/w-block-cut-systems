"""Record the canonical cellular action of the existing paired81 witness."""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np
import sympy as S

import matsumoto_cellular_extension_replay as cellular
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_mod81_paired_replay as paired
import matsumoto_prime_power_core as solver


def build():
    base = Path(__file__).parent
    extension = json.loads((base/'matsumoto_cellular_extension_witness.json').read_text())
    original = json.loads((base/'matsumoto_mod81_native_boundary_paired_witness.json').read_text())
    surface = surface_model.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    cellular.replay(extension, surface, modules)
    finite = [{'form': m['form'] % 81, 'boundary': m['boundary'] % 81,
               'ops': [op % 81 for op in m['ops']]} for m in modules]
    paired.replay(original, finite[0], finite[1])
    classes = [cellular.codec.decode(case['kappa_generators'], 125, 4) for case in extension['cases']]
    matrix = paired.decode(original['matrix_rows']) % 9
    image = integer.multiply(matrix, np.array((classes[0] % 9).tolist(), dtype=np.int64)) % 9
    image = S.Matrix.vstack(*(S.Matrix(image.tolist())[:, j] for j in range(4)))
    target = S.Matrix.vstack(*(classes[1][:, j] for j in range(4)))
    delta, _, _ = cellular.matrices([S.Matrix(x.tolist()) for x in modules[1]['ops']])
    filling, details = solver.affine(np.array((delta % 9).tolist(), dtype=np.int64),
                                     np.array(((image-target) % 9).tolist(), dtype=np.int64), 9)
    assert filling is not None
    return {'schema': 'matsumoto-paired81-cellular-class/v1',
            'matrix_sha256': original['matrix_sha256'], 'cellular_unit_mod9': 1,
            'class_filling_mod9_rows': [str(int(x)) for x in filling[:, 0]],
            'producer_elimination_ranks': details['unit_ranks'],
            'scope': 'saved81 point preserves canonical class modulo9; adic/global conclusions use ordinary proof'}


if __name__ == '__main__':
    print(json.dumps(build(), sort_keys=True, indent=None if '--compact' in sys.argv else 2,
                     separators=(',', ':') if '--compact' in sys.argv else None))
