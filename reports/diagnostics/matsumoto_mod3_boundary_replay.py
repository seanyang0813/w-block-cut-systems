"""Replay a finite-field linear witness without importing its search/solver.

The audited surface cohomology and source-word arithmetic are shared inputs.
Boundary sweeps are recomputed by ordered transvections, not the producer's
triangular solve. Registered pairings reconstruct the form independently.
The native-boundary interpretation uses an ordinary section proof, not Lean.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_mod3_pairing as p
import matsumoto_covered_fiber_pairing as a


def integer_data(s,surface):
    source = ((1,),(1,-2,1,-4,3,-2,1),(1,-2,3,-2,1,-4),(1,-2,3,-1,2,-3))
    g = (1,2,3,4,5,-4,-3,-2,-1)
    alpha,beta = (1,1,2,3),(2,1,1,2)
    theta,q = (3,4,-2,-3,-3,-3,-3),(1,2,3,4,5)*2
    fword = (g+alpha+(4,)+c.inverse(alpha)+beta+(3,)+c.inverse(beta)+(2,1)*6)*2
    inner = lambda w:tuple(c.reduced(w+(i,)+c.inverse(w)) for i in range(1,5))
    assert c.action(fword) == inner(c.RELATOR)
    assert c.compose(c.action(fword),c.action(fword)) == inner(c.RELATOR*2)
    h = alpha+(c.inverse(g)*(-s) if s<0 else g*s)+theta+q
    assert c.substitute(c.RELATOR,c.action(h)) == c.RELATOR
    words = tuple(c.substitute(w,c.action(h)) for w in source)*2+source*2+(c.RELATOR,)
    rho = ((0,0),(1,0),(0,1),(1,1))
    d1,d2 = c.boundaries(words,rho)
    c.check_chain(d1,d2)
    # Evaluate source intersections via the separately audited Fox table.
    left = np.block([list(p.fox_blocks(w)) for w in words])
    right = np.block([[p.fox_blocks(w,True)[i] for w in words] for i in range(4)])
    eta = left@p.ETA@right
    qform = np.zeros((153,153),dtype=np.int64)
    for i in range(16):
        qform[9*i:9*i+9,9*i:9*i+9] = -np.eye(9,dtype=np.int64)
        for j in range(i+1,16):
            qform[9*i:9*i+9,9*j:9*j+9] = eta[9*i:9*i+9,9*j:9*j+9].T
    # Object arithmetic intentionally rules out integer-overflow inference.
    classes = np.array(surface["cohomology"].T.tolist(),dtype=object)@d2[:,:144]
    form = np.array((-surface["cup"].inv()).tolist(),dtype=object)
    transport = np.eye(20,dtype=object)
    swept = np.zeros((144,20),dtype=object)
    for i in range(143,-1,-1):
        swept[i,:] = classes[:,i]@form@transport
        transport += np.outer(classes[:,i],swept[i,:])
    assert np.array_equal(transport,np.eye(20,dtype=object))
    assert not np.any(d2[:,:144]@swept)
    assert np.array_equal(qform[:144,:144]@swept,-classes.T@form)
    raw = np.zeros((153,21),dtype=object)
    raw[144:,0] = -1
    raw[:144,1:] = swept
    return {'boundary_matrix':d2,'chain_form':qform,
            'raw_boundary':np.array(raw,dtype=np.int64)}


def source_data(s,surface):
    integer = integer_data(s,surface)
    d2,qform,raw = integer['boundary_matrix'],integer['chain_form'],integer['raw_boundary']
    basis,free = c.kernel(d2)
    boundary = np.array(raw[free]%3,dtype=np.int64)
    assert np.array_equal(basis@boundary%3,np.array(raw%3,dtype=np.int64))
    section = -basis[144:,:]%3
    expected = np.zeros((9,21),dtype=np.int64); expected[:,0] = 1
    assert np.array_equal(section@boundary%3,expected)
    return {"boundary":boundary,"operators":[c.deck(basis,17,h)[free]%3 for h in ((1,0),(0,1))],
            "form":basis.T@qform@basis%3}


def decode(rows):
    if not isinstance(rows,list) or len(rows)!=125 or any(
        not isinstance(row,str) or len(row)!=125 or set(row)-set('012') for row in rows):
        raise ValueError("invalid ternary row encoding")
    return np.array([[int(x) for x in row] for row in rows],dtype=np.int64)


def replay(witness,source,target):
    schema = witness.get('schema')
    if schema not in ('matsumoto-mod3-native-boundary-linear-witness/v1',
                      'matsumoto-mod3-native-boundary-paired-witness/v1'):
        raise ValueError("unknown witness schema")
    if (witness.get('source_parameter'),witness.get('target_parameter'))!=(0,-3):
        raise ValueError("wrong ordered parameters")
    matrix,inverse = decode(witness['matrix_rows']),decode(witness['inverse_rows'])
    digest = hashlib.sha256(matrix.astype(np.uint8).tobytes()).hexdigest()
    if digest!=witness.get('matrix_sha256'): raise ValueError("matrix checksum mismatch")
    identity = np.eye(125,dtype=np.int64)
    if not np.array_equal(matrix@inverse%3,identity) or not np.array_equal(inverse@matrix%3,identity):
        raise ValueError("inverse multiplication failed")
    for x,y in zip(source['operators'],target['operators']):
        if np.any((matrix@x-y@matrix)%3): raise ValueError("deck equivariance failed")
    if not np.array_equal(matrix@source['boundary']%3,target['boundary']):
        raise ValueError("native boundary equality failed")
    paired = not bool(np.any((matrix.T@target['form']@matrix-source['form'])%3))
    if schema=='matsumoto-mod3-native-boundary-paired-witness/v1' and not paired:
        raise ValueError("paired congruence failed")
    return {"two_sided_inverse":True,"deck_generators_checked":2,
            "native_boundary_columns_checked":21,"preserves_intersection_form":paired}


def main():
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name(
        'matsumoto_mod3_native_boundary_linear_witness.json')
    witness = json.loads(path.read_text())
    surface = a.covered_fiber()
    source,target = source_data(0,surface),source_data(-3,surface)
    result = replay(witness,source,target)
    bad = deepcopy(witness); bad['matrix_rows'][0] = '3'+bad['matrix_rows'][0][1:]
    try: replay(bad,source,target)
    except ValueError: pass
    else: raise AssertionError("malformed matrix accepted")
    bad = deepcopy(witness); bad['inverse_rows'][0] = ('1' if bad['inverse_rows'][0][0]!='1' else '2')+bad['inverse_rows'][0][1:]
    try: replay(bad,source,target)
    except ValueError: pass
    else: raise AssertionError("corrupted inverse accepted")
    matrix,inverse = decode(witness['matrix_rows']),decode(witness['inverse_rows'])
    # A scalar multiple is still invertible and equivariant, but changes
    # the prescribed boundary map. Update the checksum to test semantics.
    bad = deepcopy(witness)
    scalar_matrix,scalar_inverse = 2*matrix%3,2*inverse%3
    bad['matrix_rows'] = [''.join(str(int(x)) for x in row) for row in scalar_matrix]
    bad['inverse_rows'] = [''.join(str(int(x)) for x in row) for row in scalar_inverse]
    bad['matrix_sha256'] = hashlib.sha256(scalar_matrix.astype(np.uint8).tobytes()).hexdigest()
    try: replay(bad,source,target)
    except ValueError as error: assert str(error)=='native boundary equality failed'
    else: raise AssertionError("wrong boundary map accepted")
    if witness['schema']=='matsumoto-mod3-native-boundary-paired-witness/v1':
        linear = json.loads(Path(__file__).with_name('matsumoto_mod3_native_boundary_linear_witness.json').read_text())
        linear['schema'] = witness['schema']
        try: replay(linear,source,target)
        except ValueError as error: assert str(error)=='paired congruence failed'
        else: raise AssertionError("nonpaired linear witness accepted as paired")
        negative_count = 4
    else: negative_count = 3
    print(json.dumps({"schema":"matsumoto-mod3-native-boundary-replay/v1",
                      "claim_status":"exact_external: independent matrix replay; ordinary boundary normalization",
                      "solver_imported":False,"negative_controls_passed":negative_count,"result":result,
                      "scope":"paired only if verified above; no 3-adic, integral or ambient equivalence"},indent=2,sort_keys=True))


if __name__ == '__main__': main()
