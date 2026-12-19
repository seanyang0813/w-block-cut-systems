"""Standard-library-only replay of C3² order/conductor arithmetic.

The Fourier inverse is checked by multiplication, conductor maximality by
all scalar/component integrality conditions, and all unitary residues by
complete enumeration. No producer or Smith-normal-form solver is imported.
"""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
from itertools import product
import json
from pathlib import Path


def multiply(a,b):
    return [[sum(x*y for x,y in zip(row,column)) for column in zip(*b)] for row in a]


def determinant(matrix):
    work = [row[:] for row in matrix]; sign,previous = 1,1
    for j in range(len(work)-1):
        pivot = next((i for i in range(j,len(work)) if work[i][j]),None)
        if pivot is None: return 0
        if pivot!=j: work[j],work[pivot]=work[pivot],work[j]; sign=-sign
        value = work[j][j]
        for i in range(j+1,len(work)):
            for k in range(j+1,len(work)):
                numerator = value*work[i][k]-work[i][j]*work[j][k]
                if numerator%previous: raise ValueError('nonexact determinant division')
                work[i][k] = numerator//previous
            work[i][j] = 0
        previous = value
    return sign*work[-1][-1]


def matrix(value):
    if not isinstance(value,list) or len(value)!=9 or any(
            not isinstance(row,list) or len(row)!=9 or any(type(x) is not int for x in row) for row in value):
        raise ValueError('invalid integer matrix')
    return value


def rank_mod3(matrix):
    work = [[x%3 for x in row] for row in matrix]; rank = 0
    for j in range(len(work[0])):
        pivot = next((i for i in range(rank,len(work)) if work[i][j]),None)
        if pivot is None: continue
        work[rank],work[pivot] = work[pivot],work[rank]
        factor = work[rank][j]
        work[rank] = [x*factor%3 for x in work[rank]]
        for i in range(rank+1,len(work)):
            factor = work[i][j]
            work[i] = [(x-factor*y)%3 for x,y in zip(work[i],work[rank])]
        rank += 1
    return rank


def replay(witness):
    if witness.get('schema')!='c3x3-normalization-conductor/v1': raise ValueError('unknown arithmetic schema')
    group = list(product(range(3),repeat=2)); characters = [(1,0),(0,1),(1,1),(1,2)]
    if witness.get('group_positions')!=[list(g) for g in group] or witness.get('characters')!=[list(g) for g in characters]:
        raise ValueError('wrong group or character convention')
    roots = [(1,0),(0,1),(-1,-1)]
    expected = [[1]*9]
    for a,b in characters:
        evaluated = [roots[(a*i+b*j)%3] for i,j in group]
        expected += [[v[0] for v in evaluated],[v[1] for v in evaluated]]
    fourier,inverse,conductor = [matrix(witness[key]) for key in (
        'fourier_matrix','inverse_numerator_denominator9','conductor_basis')]
    if fourier!=expected: raise ValueError('Fourier evaluation differs from the declared characters')
    identity9 = [[9*int(i==j) for j in range(9)] for i in range(9)]
    if multiply(fourier,inverse)!=identity9 or multiply(inverse,fourier)!=identity9:
        raise ValueError('Fourier inverse failed')
    if abs(determinant(fourier))!=3**7: raise ValueError('wrong order index')
    # Invariant factors divide9 by the inverse equations. Rank3 modulo3
    # and total3-valuation7 force five3 factors and one9 factor.
    if rank_mod3(fourier)!=3 or witness.get('order_smith')!=[1,1,1,3,3,3,3,3,9]:
        raise ValueError('wrong independently derived order Smith data')
    expected_conductor = [[0]*9 for _ in range(9)]; expected_conductor[0][0]=9
    for i in range(4):
        offset = 1+2*i
        expected_conductor[offset][offset],expected_conductor[offset][offset+1] = -3,6
        expected_conductor[offset+1][offset],expected_conductor[offset+1][offset+1] = -6,3
    if conductor!=expected_conductor or any(x%9 for row in multiply(inverse,conductor) for x in row):
        raise ValueError('conductor basis or containment failed')
    if abs(determinant(conductor))!=3**14: raise ValueError('wrong conductor index')
    if any(row[0]!=1 for row in inverse): raise ValueError('isolated trivial integrality condition failed')
    component_tests = 0
    trace_rows = [(2,-1),(-1,2),(-1,-1)]
    for i,(ca,cb) in enumerate(characters):
        for j,(ga,gb) in enumerate(group):
            if tuple(inverse[j][1+2*i:3+2*i])!=trace_rows[(ca*ga+cb*gb)%3]:
                raise ValueError('isolated component trace integrality condition failed')
        for a,b in product(range(9),repeat=2):
            trace_condition = all((x*a+y*b)%9==0 for x,y in trace_rows)
            # Inverse of lambda³ multiplication [[-3,6],[-6,3]], determinant27.
            ideal_condition = (3*a-6*b)%27==0 and (6*a-3*b)%27==0
            if trace_condition!=ideal_condition: raise ValueError('conductor maximality component failed')
            component_tests += 1
    finite_roots = set()
    for a,total in product(range(3),range(9)):
        b = total-a
        if (a*a-a*b+b*b)%9==1: finite_roots.add((a,total))
    six = {(sign*a%3,sign*(a+b)%9) for sign in (-1,1) for a,b in roots}
    if finite_roots!=six or len(six)!=6: raise ValueError('unitary Eisenstein residues failed')
    counts = Counter(); inside = 0
    for sign_bits in product((0,1),repeat=5):
        signs = [(-1)**x for x in sign_bits]
        for exponents in product(range(3),repeat=4):
            value = [signs[0]]
            for sign,k in zip(signs[1:],exponents): value += [sign*x for x in roots[k]]
            coefficients = [sum(x*y for x,y in zip(row,value)) for row in inverse]
            belongs = all(x%9==0 for x in coefficients)
            key = ''.join(str(x^sign_bits[0]) for x in sign_bits[1:])+'|'+str(
                (exponents[2]-exponents[0]-exponents[1])%3)+str(
                (exponents[3]-exponents[0]-2*exponents[1])%3)
            counts[key] += 1
            if belongs!=(key=='0000|00'): raise ValueError('unitary quotient kernel failed')
            if belongs:
                if sum((x//9)**2 for x in coefficients)!=1: raise ValueError('integral unit is not signed group element')
                inside += 1
    checks = {'order_index':3**7,'normalization_residue_size':3**14,'order_residue_size':3**7,
              'eisenstein_unitary_residue_count':6,'normalization_unitary_residue_count':2592,
              'order_unitary_residue_count':18,'unitary_quotient_size':144}
    if any(witness.get(k)!=v for k,v in checks.items()): raise ValueError('arithmetic cardinality mismatch')
    if witness.get('unitary_quotient_structure')!={'C2_rank':4,'C3_rank':2}: raise ValueError('wrong quotient structure')
    if witness.get('unitary_coset_sizes')!=dict(sorted(counts.items())) or len(counts)!=144 or set(counts.values())!={18}:
        raise ValueError('wrong complete coset table')
    return {'Fourier_inverse_both_sides':True,'order_index':3**7,'conductor_index':3**14,
            'maximality_trace_residue_cases':component_tests,'unitary_residues_enumerated':sum(counts.values()),
            'order_unitary_residues':inside,'unitary_cosets':len(counts),
            'scope':'order arithmetic only, not a determinant invariant of the actual lattice pair'}


def main():
    witness = json.loads(Path(__file__).with_name('c3x3_conductor_witness.json').read_text())
    result = replay(witness)
    cases = []
    bad=deepcopy(witness);bad['inverse_numerator_denominator9'][0][0]+=1;cases.append(bad)
    bad=deepcopy(witness);bad['conductor_basis'][0][0]=3;cases.append(bad)
    bad=deepcopy(witness);bad['unitary_coset_sizes']['0000|00']=17;cases.append(bad)
    bad=deepcopy(witness);bad['characters'][3]=[2,1];cases.append(bad)
    for bad in cases:
        try: replay(bad)
        except ValueError: pass
        else: raise AssertionError('false conductor certificate accepted')
    print(json.dumps({'schema':'c3x3-conductor-independent-replay/v1','claim_status':'exact_external: standard-library exact replay',
                      'producer_or_Smith_solver_imported':False,'negative_controls_passed':len(cases),
                      'result':result},indent=2,sort_keys=True))


if __name__ == '__main__': main()
