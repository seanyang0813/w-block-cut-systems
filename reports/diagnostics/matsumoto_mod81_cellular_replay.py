"""Independently replay paired81 and its canonical cellular class filling."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import sympy as S

import matsumoto_cellular_extension_replay as cellular
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_mod81_paired_replay as paired


def replay(witness, original, extension, modules):
    if witness.get('schema') != 'matsumoto-paired81-cellular-class/v1':
        raise ValueError('wrong paired81 cellular schema')
    if witness.get('matrix_sha256') != original['matrix_sha256'] or witness.get('cellular_unit_mod9') != 1:
        raise ValueError('wrong matrix binding or cellular unit')
    finite = [{'form': m['form'] % 81, 'boundary': m['boundary'] % 81,
               'ops': [op % 81 for op in m['ops']]} for m in modules]
    paired.replay(original, finite[0], finite[1])
    source, target = [cellular.codec.decode(case['kappa_generators'], 125, 4) for case in extension['cases']]
    matrix = S.Matrix(paired.decode(original['matrix_rows']).tolist())
    image = S.Matrix.vstack(*((matrix*source)[:, j] for j in range(4)))
    target = S.Matrix.vstack(*(target[:, j] for j in range(4)))
    delta, _, _ = cellular.matrices([S.Matrix(x.tolist()) for x in modules[1]['ops']])
    filling = cellular.digits(witness['class_filling_mod9_rows'], 375, 1)
    if any(int(x) % 9 for x in delta*filling-image+target):
        raise ValueError('paired81 cellular class filling failed')
    dual = cellular.digits([extension['cases'][1]['cohomology_dual_mod9']], 1, 500)
    if int((dual*image)[0]) % 9 != 1:
        raise ValueError('paired81 does not preserve the canonical generator')
    return {'paired_modulus': 81, 'canonical_class_comparison_modulus': 9,
            'cellular_unit_mod9': 1, 'full_paired_native_boundary_replay': True,
            'primal_filling_and_canonical_dual_checked': True}


def main():
    base = Path(__file__).parent
    surface = surface_model.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    extension = json.loads((base/'matsumoto_cellular_extension_witness.json').read_text())
    cellular.replay(extension, surface, modules)
    original = json.loads((base/'matsumoto_mod81_native_boundary_paired_witness.json').read_text())
    witness = json.loads((base/'matsumoto_mod81_cellular_class_witness.json').read_text())
    result = replay(witness, original, extension, modules)
    cases = []
    bad = deepcopy(witness)
    bad['matrix_sha256'] = '0'*64
    cases.append(bad)
    bad = deepcopy(witness)
    delta, _, _ = cellular.matrices([S.Matrix(x.tolist()) for x in modules[1]['ops']])
    row = next(i for i in range(375) if any(int(x) % 9 for x in delta[:, i]))
    bad['class_filling_mod9_rows'][row] = str((int(bad['class_filling_mod9_rows'][row])+1) % 9)
    cases.append(bad)
    bad = deepcopy(witness)
    bad['cellular_unit_mod9'] = 4
    cases.append(bad)
    bad = deepcopy(witness)
    bad['class_filling_mod9_rows'] = bad['class_filling_mod9_rows'][:-1]
    cases.append(bad)
    for bad in cases:
        try:
            replay(bad, original, extension, modules)
        except ValueError:
            pass
        else:
            raise AssertionError('false paired81 cellular certificate accepted')
    print(json.dumps({'schema': 'matsumoto-paired81-cellular-replay/v1', 'result': result,
                      'negative_controls_passed': len(cases), 'affine_or_lifting_solver_used': False,
                      'scope': 'finite paired and class identities; adic/global and homotopy claims are ordinary proofs'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
