"""Independent full coefficient81 paired native-boundary matrix replay.

Imports no prime-power/core producer or lifting/repair elimination solver.
Reconstructs integer cells, form and native boundary using the disclosed
earlier independent source replayer; inverses use direct unit elimination.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_mod3_boundary_replay as independent


def inverse(matrix,modulus):
    size = matrix.shape[0]
    if matrix.shape != (size,size): raise ValueError('nonsquare inverse input')
    work = np.hstack((matrix%modulus,np.eye(size,dtype=np.int64)))
    for j in range(size):
        choices = np.flatnonzero(work[j:,j] % 3)
        if not len(choices): raise ValueError('nonunit inverse pivot')
        i = j+int(choices[0]); work[[i,j]] = work[[j,i]]
        work[j] = work[j] * pow(int(work[j,j]),-1,modulus) % modulus
        factors = work[:,j].copy(); factors[j] = 0
        work = (work-factors[:,None]*work[j]) % modulus
    result = work[:,size:]
    if not np.array_equal(matrix @ result % modulus,np.eye(size,dtype=np.int64)):
        raise ValueError('direct inverse equation failed')
    if not np.array_equal(result @ matrix % modulus,np.eye(size,dtype=np.int64)):
        raise ValueError('reverse direct inverse equation failed')
    return result


def source(s,modulus,surface):
    raw = independent.integer_data(s,surface)
    d2 = raw['boundary_matrix']
    residue,free = c.kernel(d2)
    columns,rows = c.rref(d2)[1],c.rref(d2.T)[1]
    assert len(columns) == len(rows) == 28 and len(free) == 125
    basis = np.zeros((153,125),dtype=np.int64); basis[free] = np.eye(125,dtype=np.int64)
    basis[columns] = -inverse(d2[np.ix_(rows,columns)],modulus) @ d2[np.ix_(rows,free)] % modulus
    assert not np.any(d2 @ basis % modulus) and np.array_equal(basis%3,residue)
    boundary = raw['raw_boundary'][free] % modulus
    assert np.array_equal(basis @ boundary % modulus,raw['raw_boundary']%modulus)
    ops = [c.deck(basis,17,g)[free] % modulus for g in c.G]
    for g,op in zip(c.G,ops): assert np.array_equal(basis @ op % modulus,c.deck(basis,17,g)%modulus)
    form = basis.T @ raw['chain_form'] @ basis % modulus
    assert np.array_equal(form,form.T) and not np.any(form @ boundary % modulus)
    for op in ops: assert np.array_equal(op.T @ form @ op % modulus,form)
    return {'boundary':boundary,'ops':ops,'form':form}


def decode(rows):
    if not isinstance(rows,list) or len(rows) != 125 or any(
            not isinstance(row,str) or len(row) != 250 or not row.isascii() or not row.isdigit() for row in rows):
        raise ValueError('bad coefficient81 decimal-width-two encoding')
    matrix = np.array([[int(row[2*j:2*j+2]) for j in range(125)] for row in rows],dtype=np.int64)
    if np.any(matrix>=81): raise ValueError('coefficient out of range')
    return matrix


def encode(matrix):
    return [''.join(f'{int(x):02d}' for x in row) for row in matrix]


def replay(witness,left,right):
    if witness.get('schema') != 'matsumoto-mod81-core-construction/v1' or witness.get('modulus') != 81:
        raise ValueError('wrong paired81 schema/modulus')
    if witness.get('row_decimal_width') != 2 or (witness.get('source_parameter'),witness.get('target_parameter')) != (0,-3):
        raise ValueError('wrong encoding or source parameters')
    if witness.get('has_paired_map') is not True: raise ValueError('no positive paired map asserted')
    matrix,back = decode(witness['matrix_rows']),decode(witness['inverse_rows'])
    digest = hashlib.sha256(matrix.astype(np.uint8).tobytes()).hexdigest()
    if witness.get('matrix_sha256') != digest: raise ValueError('matrix checksum mismatch')
    identity = np.eye(125,dtype=np.int64)
    if not np.array_equal(matrix @ back % 81,identity) or not np.array_equal(back @ matrix % 81,identity):
        raise ValueError('two-sided inverse failed')
    for x,y in zip(left['ops'],right['ops']):
        if np.any((matrix @ x-y @ matrix)%81): raise ValueError('deck intertwining failed')
    if not np.array_equal(matrix @ left['boundary'] % 81,right['boundary']):
        raise ValueError('native boundary failed')
    if not np.array_equal(matrix.T @ right['form'] @ matrix % 81,left['form']):
        raise ValueError('paired congruence failed')
    return {'modulus':81,'dimension':125,'two_sided_inverse':True,'deck_elements_checked':9,
            'native_boundary_columns_checked':21,'full_paired_congruence':True,
            'matrix_sha256':digest}


def main():
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name(
        'matsumoto_mod81_native_boundary_paired_witness.json')
    witness = json.loads(path.read_text())
    surface = a.covered_fiber(); left,right = source(0,81,surface),source(-3,81,surface)
    result = replay(witness,left,right)
    cases = []
    bad = deepcopy(witness); bad['matrix_rows'][0] = '81'+bad['matrix_rows'][0][2:]
    cases.append((bad,'coefficient out of range'))
    bad = deepcopy(witness); bad['inverse_rows'][0] = f'{(int(bad["inverse_rows"][0][:2])+1)%81:02d}'+bad['inverse_rows'][0][2:]
    cases.append((bad,'two-sided inverse failed'))
    matrix,back = decode(witness['matrix_rows']),decode(witness['inverse_rows'])
    bad = deepcopy(witness)
    altered = 4*matrix%81; altered_inverse = pow(4,-1,81)*back%81
    bad.update({'matrix_rows':encode(altered),'inverse_rows':encode(altered_inverse),
                'matrix_sha256':hashlib.sha256(altered.astype(np.uint8).tobytes()).hexdigest()})
    cases.append((bad,'native boundary failed'))
    # A boundary-fixing equivariant invertible change that FAILS the pairing.
    # Orbit-sum rank-one self-adjoints avoid trusting a producer decomposition.
    identity = np.eye(125,dtype=np.int64); form = left['form']
    for j in range(125):
        orbit = [op[:,j] for op in left['ops']]
        adjoint = sum((np.outer(v,v) @ form for v in orbit),np.zeros((125,125),dtype=np.int64)) % 81
        change = (identity+3*adjoint)%81
        if np.array_equal(change.T @ form @ change % 81,form): continue
        assert np.array_equal(change @ left['boundary'] % 81,left['boundary'])
        assert all(not np.any((change @ op-op @ change)%81) for op in left['ops'])
        altered = matrix @ change % 81; altered_inverse = inverse(change,81) @ back % 81
        bad = deepcopy(witness)
        bad.update({'matrix_rows':encode(altered),'inverse_rows':encode(altered_inverse),
                    'matrix_sha256':hashlib.sha256(altered.astype(np.uint8).tobytes()).hexdigest()})
        cases.append((bad,'paired congruence failed'))
        break
    assert len(cases) == 4
    for bad,message in cases:
        try: replay(bad,left,right)
        except ValueError as error: assert str(error) == message,(str(error),message)
        else: raise AssertionError('false paired81 witness accepted')
    print(json.dumps({'schema':'matsumoto-mod81-native-paired-replay/v1',
                      'claim_status':'exact_external: independent finite matrix replay; adic consequence ordinary',
                      'producer_or_lifting_solver_imported':False,'negative_controls_passed':len(cases),
                      'result':result,'scope':'paired native-boundary coefficient81 algebra; no integral or ambient map'},
                     indent=2,sort_keys=True))


if __name__ == '__main__': main()
