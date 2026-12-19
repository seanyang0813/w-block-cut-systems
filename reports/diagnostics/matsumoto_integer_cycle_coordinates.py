"""Actual integral cycle coordinates for later global normalization/gluing.

A residue computation only proposes a minor. Its integer determinant is
checked to be a UNIT, so the resulting basis is genuinely global over Z.
No maximal-order isometry or gluing-orbit equivalence is asserted.
"""
from __future__ import annotations

import hashlib
import json

import numpy as np
import sympy as S

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_mod3_boundary_replay as independent


def multiply(left,right):
    if left.shape[1]!=right.shape[0]: raise ValueError('incompatible exact product')
    bound = left.shape[1]*int(np.max(np.abs(left),initial=0))*int(np.max(np.abs(right),initial=0))
    if bound>=2**63: raise OverflowError('integer product bound requires arbitrary precision')
    return left @ right


def source(parameter,surface):
    raw = independent.integer_data(parameter,surface)
    d2 = raw['boundary_matrix']; columns,rows = c.rref(d2)[1],c.rref(d2.T)[1]
    assert len(columns)==len(rows)==28
    minor = S.Matrix(d2[np.ix_(rows,columns)].tolist())
    determinant = int(minor.det())
    if abs(determinant)!=1: raise ValueError('the proposed p-adic coordinates are not an integer basis')
    inverse = minor.inv()
    assert all(x.q==1 for x in inverse)
    assert minor*inverse==S.eye(28)
    free = [i for i in range(153) if i not in columns]
    pivot_rows = -inverse*S.Matrix(d2[np.ix_(rows,free)].tolist())
    if any(x.q!=1 or abs(x)>=2**63 for x in pivot_rows): raise OverflowError('nonintegral or oversized basis coefficient')
    basis = np.zeros((153,125),dtype=np.int64)
    basis[free] = np.eye(125,dtype=np.int64)
    basis[columns] = np.array(pivot_rows.tolist(),dtype=np.int64)
    assert not np.any(multiply(d2,basis))
    assert np.array_equal(basis[free],np.eye(125,dtype=np.int64))
    boundary = raw['raw_boundary'][free]
    assert np.array_equal(multiply(basis,boundary),raw['raw_boundary'])
    ops = [c.deck(basis,17,g)[free] for g in c.G]
    for g,op in zip(c.G,ops): assert np.array_equal(multiply(basis,op),c.deck(basis,17,g))
    gram = multiply(multiply(basis.T,raw['chain_form']),basis)
    assert np.array_equal(gram,gram.T) and not np.any(multiply(gram,boundary))
    for op in ops: assert np.array_equal(multiply(multiply(op.T,gram),op),gram)
    return {'basis':basis,'free':free,'boundary':boundary,'ops':ops,'form':gram,
            'minor_determinant':determinant}


def main():
    surface = a.covered_fiber(); results = []
    for parameter in (0,-3):
        data = source(parameter,surface)
        # Canonical decimal serialization avoids platform-endianness hashes.
        packed = json.dumps({key:(value.tolist() if isinstance(value,np.ndarray) else
                                 [x.tolist() for x in value] if key=='ops' else value)
                             for key,value in data.items()},sort_keys=True,separators=(',',':')).encode()
        results.append({'parameter':parameter,'rank':125,'selected_minor_determinant':data['minor_determinant'],
                        'basis_is_over_Z_not_just_Z3':True,'native_boundary_columns':21,'deck_elements':9,
                        'integer_Gram_and_deck_checks':True,'maximum_cycle_basis_entry':int(np.max(np.abs(data['basis']))),
                        'integer_model_sha256':hashlib.sha256(packed).hexdigest()})
    print(json.dumps({'schema':'matsumoto-integer-cycle-coordinates/v1',
                      'claim_status':'exact_external: full integer basis and native diagram',
                      'results':results,'scope':'integer source preparation; no normalized-form or global isometry claim'},
                     indent=2,sort_keys=True))


if __name__ == '__main__': main()
