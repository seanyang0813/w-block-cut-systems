"""Exact normalization/conductor and unitary-residue arithmetic for Z[C3²].

This is order arithmetic, NOT an invariant distinguishing the actual lattices.
The independent checker imports no producer and uses only the standard library.
"""
from __future__ import annotations

from collections import Counter
from itertools import product
import json

import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def main():
    group = list(product(range(3),repeat=2))
    characters = [(1,0),(0,1),(1,1),(1,2)]
    powers = [(1,0),(0,1),(-1,-1)]
    fourier = S.Matrix([[1]*9]+[[powers[(a*i+b*j)%3][k] for i,j in group]
                               for a,b in characters for k in (0,1)])
    numerator = 9*fourier.inv()
    assert all(x.q==1 for x in numerator)
    conductor = S.diag(S.Matrix([[9]]),*[S.Matrix([[-3,6],[-6,3]]) for _ in range(4)])
    assert all(x.q==1 for x in fourier.inv()*conductor)
    smith = [abs(int(x)) for x in smith_normal_form(fourier,domain=ZZ).diagonal()]
    assert smith == [1,1,1,3,3,3,3,3,9]
    # Coordinates modulo lambda³: (a mod3, a+b mod9), for z=a+b*zeta.
    finite_unitary = []
    for a in range(3):
        for total in range(9):
            b = total-a
            if (a*a-a*b+b*b)%9==1: finite_unitary.append((a,total))
    root_reductions = {((sign*powers[k][0])%3,sign*sum(powers[k])%9)
                       for sign in (-1,1) for k in range(3)}
    assert set(finite_unitary)==root_reductions and len(root_reductions)==6
    inverse_num = [[int(x) for x in row] for row in numerator.tolist()]
    classes = Counter(); inside = set()
    for signs in product((-1,1),repeat=5):
        for exponents in product(range(3),repeat=4):
            value = [signs[0]]
            for sign,k in zip(signs[1:],exponents): value += [sign*powers[k][0],sign*powers[k][1]]
            coefficients = [sum(a*b for a,b in zip(row,value)) for row in inverse_num]
            belongs = all(x%9==0 for x in coefficients)
            key = ''.join(str(int(sign!=signs[0])) for sign in signs[1:])+'|'+str(
                (exponents[2]-exponents[0]-exponents[1])%3)+str(
                (exponents[3]-exponents[0]-2*exponents[1])%3)
            classes[key] += 1
            assert belongs == (key=='0000|00')
            if belongs:
                integral = tuple(x//9 for x in coefficients)
                assert sum(x*x for x in integral)==1
                inside.add(integral)
    expected = {tuple(sign*int(x) for x in S.eye(9)[:,j]) for j in range(9) for sign in (-1,1)}
    assert inside==expected and len(classes)==144 and set(classes.values())=={18}
    result = {'schema':'c3x3-normalization-conductor/v1','group_positions':[list(x) for x in group],
              'characters':[list(x) for x in characters],'fourier_matrix':fourier.tolist(),
              'inverse_numerator_denominator9':inverse_num,'order_smith':smith,
              'conductor_basis':conductor.tolist(),'order_index':3**7,
              'normalization_residue_size':3**14,'order_residue_size':3**7,
              'eisenstein_unitary_residue_count':len(finite_unitary),
              'normalization_unitary_residue_count':2592,'order_unitary_residue_count':len(inside),
              'unitary_quotient_size':144,'unitary_quotient_structure':{'C2_rank':4,'C3_rank':2},
              'unitary_coset_sizes':dict(sorted(classes.items())),
              'scope':'rank-one order arithmetic only; not a lattice determinant or inequivalence witness'}
    # Convert every symbolic integer explicitly; no floats or implicit JSON coercion.
    result['fourier_matrix'] = [[int(x) for x in row] for row in result['fourier_matrix']]
    result['conductor_basis'] = [[int(x) for x in row] for row in result['conductor_basis']]
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__ == '__main__': main()
