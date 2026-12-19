"""Independent weighted-gradient replay of the saved mod9 parent's mod27 failure.

Checks a native-boundary LINEAR obstruction to this prescribed parent only.
The separately verified mod81 map shows that the objects themselves do match.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_mod81_paired_replay as independent


def replay(witness,left,right,parent):
    if witness.get('schema') != 'matsumoto-prime-power-prescribed-lift/v1': raise ValueError('wrong schema')
    if (witness.get('source_parameter'),witness.get('target_parameter')) != (0,-3): raise ValueError('wrong parameters')
    if len(witness.get('stages',[])) != 1: raise ValueError('wrong stage count')
    stage = witness['stages'][0]
    if stage.get('modulus') != 27 or stage.get('parent_modulus') != 9 or stage.get('has_lift') is not False:
        raise ValueError('wrong obstruction stage')
    digest = hashlib.sha256(parent.astype(np.uint8).tobytes()).hexdigest()
    if stage.get('parent_matrix_sha256') != digest: raise ValueError('wrong parent checksum')
    inverse = independent.inverse(parent,9)
    assert np.array_equal(parent @ inverse % 9,np.eye(125,dtype=np.int64))
    assert np.array_equal(parent @ left['boundary'] % 9,right['boundary']%9)
    assert np.array_equal(parent.T @ right['form'] @ parent % 9,left['form']%9)
    for x,y in zip(left['ops'],right['ops']): assert not np.any((parent @ x-y @ parent)%9)
    control = stage['controls']; indices,pivots = control['source_generator_indices'],control['cover_pivot_columns']
    for values,length,bound in ((indices,16,125),(pivots,125,144)):
        if not isinstance(values,list) or len(values)!=length or len(set(values))!=length or any(
                type(i) is not int or not 0<=i<bound for i in values): raise ValueError('invalid generator or cover indices')
    if control.get('phase') != 'boundary' or control.get('index') != 5 or control.get('equations_used') != 3125:
        raise ValueError('unsupported equation layout')
    encoded = control['dual_coefficients']
    if not isinstance(encoded,str) or len(encoded)!=3125 or set(encoded)-set('012'):
        raise ValueError('bad field dual encoding')
    dual = np.array([int(x) for x in encoded],dtype=np.int64)
    gen = np.eye(125,dtype=np.int64)[:,indices]
    cover = np.column_stack([op @ gen[:,i] % 27 for i in range(16) for op in left['ops']])
    cinverse = independent.inverse(cover[:,pivots],27)
    free = [i for i in range(144) if i not in pivots]
    relations = np.zeros((144,19),dtype=np.int64); relations[free] = np.eye(19,dtype=np.int64)
    relations[pivots] = -cinverse @ cover[:,free] % 27
    assert not np.any(cover @ relations % 27)
    coordinates = np.zeros((144,21),dtype=np.int64); coordinates[pivots] = cinverse @ left['boundary'] % 27
    assert np.array_equal(cover @ coordinates % 27,left['boundary'])
    initial = parent @ gen % 9
    orbit = np.column_stack([op @ initial[:,i] % 27 for i in range(16) for op in right['ops']])
    gradient = np.zeros((125,16),dtype=np.int64); total,offset = 0,0
    for phase,columns in (('relation',relations),('boundary',coordinates[:,:6])):
        for j in range(columns.shape[1]):
            weights = dual[offset:offset+125]; offset += 125
            residual = orbit @ columns[:,j] % 27
            if phase == 'boundary': residual = (residual-right['boundary'][:,j])%27
            assert not np.any(residual%9)
            total = (total+int(weights @ (-(residual//9)%3)))%3
            for i in range(16):
                for k,op in enumerate(right['ops']):
                    gradient[:,i] += int(columns[9*i+k,j]%3) * ((op%3).T @ weights)
            gradient %= 3
    if offset != 3125 or np.any(gradient) or total != 1: raise ValueError('dual contradiction failed')
    return {'equations':3125,'gradient_zero':True,'weighted_rhs':1,'dual_support':int(np.count_nonzero(dual)),
            'conclusion':'this prescribed9 matrix has no boundary-linear27 lift; objects not distinguished'}


def main():
    base = Path(__file__).parent
    witness = json.loads((base/'matsumoto_mod27_prescribed_lift_obstruction.json').read_text())
    saved = json.loads((base/'matsumoto_mod9_native_boundary_paired_witness.json').read_text())
    parent = np.array([[int(x) for x in row] for row in saved['matrix_rows']],dtype=np.int64)
    surface = a.covered_fiber(); left,right = independent.source(0,27,surface),independent.source(-3,27,surface)
    result = replay(witness,left,right,parent)
    cases = []
    bad = deepcopy(witness); bad['stages'][0]['controls']['dual_coefficients'] = '0'*3125; cases.append(bad)
    bad = deepcopy(witness); bad['stages'][0]['parent_matrix_sha256'] = '0'*64; cases.append(bad)
    bad = deepcopy(witness); bad['stages'][0]['controls']['cover_pivot_columns'][1] = bad['stages'][0]['controls']['cover_pivot_columns'][0]; cases.append(bad)
    bad = deepcopy(witness); bad['stages'][0]['controls']['dual_coefficients'] = '3'+bad['stages'][0]['controls']['dual_coefficients'][1:]; cases.append(bad)
    for bad in cases:
        try: replay(bad,left,right,parent)
        except ValueError: pass
        else: raise AssertionError('invalid prescribed-parent obstruction accepted')
    print(json.dumps({'schema':'matsumoto-mod27-prescribed-obstruction-replay/v1',
                      'claim_status':'exact_external: independent finite dual, prescribed map only',
                      'producer_or_lifting_solver_imported':False,'negative_controls_passed':4,
                      'result':result,'scope':'no object nonisometry or ambient conclusion'},indent=2,sort_keys=True))


if __name__ == '__main__': main()
