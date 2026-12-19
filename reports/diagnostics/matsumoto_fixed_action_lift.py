"""Exact actual81 controls for lifting fixed-quotient orthogonal actions.

This verifies constructive lemma instances, not a new local detector or a
global integer isometry. Actual Z3 fixed points are analyzed by ordinary proof.
"""
from __future__ import annotations

import hashlib
import json

import numpy as np
import sympy as S

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_prime_power_lift as power
import matsumoto_prime_power_core as core
import matsumoto_mod81_paired_replay as independent
import matsumoto_mod3_boundary_replay as integer_source


def augmentation(matrix):
    assert matrix.shape == (72,72)
    return matrix.reshape(8,9,8,9)[:,:,:,0].sum(axis=1) % 81


def check_target(gram,target):
    if gram.shape!=(72,72) or target.shape!=(8,8) or not np.issubdtype(target.dtype,np.integer):
        raise ValueError('invalid target shape or coefficient type')
    if np.any(target<0) or np.any(target>=81):
        raise ValueError('target coefficient out of range')
    augmented = gram.reshape(8,9,8,9)[:,0,:,:].sum(axis=2) % 81
    if not np.array_equal(target.T @ augmented @ target % 81,augmented):
        raise ValueError('target is not orthogonal for the unscaled augmentation form')
    return augmented


def integer_fixed_cycles(parameter,surface):
    raw = integer_source.integer_data(parameter,surface)
    transfer = S.kronecker_product(S.eye(17),S.ones(9,1))
    edge_transfer = S.kronecker_product(S.eye(4),S.ones(9,1))
    moved = S.Matrix(raw['boundary_matrix'].tolist()) @ transfer
    base = moved[[0,9,18,27],:]
    assert moved == edge_transfer @ base
    diagonal,_,right = a.smith(base)
    assert [abs(int(diagonal[i,i])) for i in range(4)] == [1,1,3,3]
    fixed_dimension_mod3 = 17-len(c.rref(np.array(base.tolist(),dtype=np.int64))[1])
    assert fixed_dimension_mod3 == 15
    cycles = right[:,4:]
    assert cycles.shape == (17,13) and base @ cycles == S.zeros(4,13)
    gram = cycles.T @ transfer.T @ S.Matrix(raw['chain_form'].tolist()) @ transfer @ cycles
    assert gram == gram.T and all(x%9==0 for x in gram)
    divided = gram/9
    smith,_,change = a.smith(divided)
    assert [abs(int(smith[i,i])) for i in range(13)] == [1]*8+[0]*5
    quotient = change[:,:8].T @ divided @ change[:,:8]
    assert abs(quotient.det()) == 1 and any(x%2 for x in quotient.diagonal())
    assert all((-1)**i * quotient[:i,:i].det()>0 for i in range(1,9))
    return {'parameter':parameter,'integer_fixed_cycle_rank':13,'radical_rank':5,
            'quotient_rank':8,'base_boundary_smith':[1,1,3,3],
            'fixed_Gram_divisible_by9':True,'divided_quotient_unimodular':True,
            'divided_quotient_odd':True,'divided_quotient_negative_definite':True,
            'kernel_extracted_over_integers_not_mod3':True,
            'finite_H2_fixed_dimension_mod3':fixed_dimension_mod3}


def controls(parameter,surface):
    modulus = 81
    module = power.source(parameter,modulus,surface)
    native = independent.source(parameter,modulus,surface)
    for key in ('boundary','form'): assert np.array_equal(module[key],native[key])
    assert all(np.array_equal(x,y) for x,y in zip(module['ops'],native['ops']))
    marked = core.boundary_split(module,modulus)
    reduced = core.reduce(module,marked,modulus)
    gram = reduced['projective_gram']; inverse = power.inverse(gram,modulus)
    augmented = gram.reshape(8,9,8,9)[:,0,:,:].sum(axis=2) % modulus
    power.inverse(augmented,modulus)
    identity = np.eye(8,dtype=np.int64)
    fixed = np.kron(identity,np.ones((9,1),dtype=np.int64))
    assert np.array_equal(fixed.T @ gram @ fixed % modulus,9*augmented%modulus)
    vectors = [identity[:,i] for i in range(8)]
    vectors += [identity[:,i]+sign*identity[:,j] for i in range(8) for j in range(i+1,8) for sign in (1,-1)]
    vectors = [v for v in vectors if int(v @ augmented @ v)%3]
    assert len(vectors)>=2
    regular = [c.deck(np.eye(72,dtype=np.int64),8,g) for g in c.G]
    def reflection(v):
        return (identity-2*pow(int(v @ augmented @ v % modulus),-1,modulus)*np.outer(v,v @ augmented))%modulus
    results = []
    for seed in range(6):
        target = reflection(vectors[seed%len(vectors)])
        if seed%2: target = target @ reflection(vectors[(seed+1)%len(vectors)]) % modulus
        assert np.array_equal(check_target(gram,target),augmented)
        initial = np.kron(target,np.eye(9,dtype=np.int64))
        ratio = inverse @ initial.T @ gram @ initial % modulus
        assert np.array_equal(augmentation(ratio),identity)
        assert all(not np.any((ratio @ op-op @ ratio)%modulus) for op in regular)
        # I^5 is contained in3A, hence I^20 vanishes modulo81.
        correction = core.root_correction(ratio,modulus,20)
        lift = initial @ correction % modulus
        assert np.array_equal(lift.T @ gram @ lift % modulus,gram)
        assert np.array_equal(augmentation(lift),target)
        assert np.array_equal(lift @ fixed % modulus,fixed @ target % modulus)
        assert all(not np.any((lift @ op-op @ lift)%modulus) for op in regular)
        block = np.eye(125,dtype=np.int64); block[:72,:72] = lift
        full = reduced['decomposition'] @ block @ reduced['inverse'] % modulus
        back = independent.inverse(full,modulus)
        assert np.array_equal(full @ back % modulus,np.eye(125,dtype=np.int64))
        assert np.array_equal(full @ native['boundary'] % modulus,native['boundary'])
        assert np.array_equal(full.T @ native['form'] @ full % modulus,native['form'])
        assert all(not np.any((full @ op-op @ full)%modulus) for op in native['ops'])
        norm_columns = reduced['decomposition'][:,:72] @ fixed % modulus
        assert np.array_equal(full @ norm_columns % modulus,norm_columns @ target % modulus)
        results.append({'parameter':parameter,'seed':seed,'modulus':modulus,
                        'nonidentity_fixed_action_mod3':not bool(np.array_equal(target%3,identity%3)),
                        'target_augmentation_retained':True,'native_boundary_fixed':True,
                        'full_pairing_preserved':True,'deck_elements_checked':9,
                        'full_matrix_sha256':hashlib.sha256(full.astype(np.uint8).tobytes()).hexdigest()})
    assert any(x['nonidentity_fixed_action_mod3'] for x in results)
    return results


def main():
    good = np.eye(8,dtype=np.int64); out_of_range = good.copy(); out_of_range[0,0] = 81
    for bad in (np.eye(7,dtype=np.int64),out_of_range,np.zeros((8,8),dtype=np.int64),np.eye(8,dtype=float)):
        try: check_target(np.eye(72,dtype=np.int64),bad)
        except ValueError: pass
        else: raise AssertionError('invalid target accepted')
    surface = a.covered_fiber()
    results = controls(0,surface)+controls(-3,surface)
    print(json.dumps({'schema':'matsumoto-fixed-action-lifting-controls/v1',
                      'claim_status':'exact_external: actual finite construction controls; surjectivity proof ordinary',
                      'actual_cases':len(results),'augmentation_ideal_nilpotence_bound_mod81':20,
                      'negative_target_controls':4,
                      'integer_fixed_cycle_controls':[integer_fixed_cycles(s,surface) for s in (0,-3)],
                      'results':results,
                      'scope':'not a global integer map or classification of all finite fixed points'},indent=2,sort_keys=True))


if __name__ == '__main__': main()
