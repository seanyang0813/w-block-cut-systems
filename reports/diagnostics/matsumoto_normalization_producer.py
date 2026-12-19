"""Actual global normalization and nonprimitive normalized boundary witnesses.

The certificate proves the two lattice containments and the boundary Smith
transformations. It does NOT compare global isometry orbits of the two pieces.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form

import matsumoto_covered_fiber_pairing as a
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_prime_power_core as local_solver


def array(matrix):
    if any(x.q!=1 or abs(x)>=2**63 for x in matrix): raise ValueError('nonintegral or oversized exact matrix')
    return np.array(matrix.tolist(),dtype=np.int64)


def sparse(matrix):
    if any(abs(x)>=2**53 for x in matrix):raise ValueError('certificate integer exceeds exact JSON transport bound')
    return {'rows':matrix.rows,'cols':matrix.cols,
            'entries':[[i,j,int(matrix[i,j])] for i in range(matrix.rows) for j in range(matrix.cols) if matrix[i,j]]}


def exponent3(value):
    value=abs(int(value)); exponent=0
    while value and value%3==0: value//=3;exponent+=1
    if value!=1: raise ValueError('index is not a power of three')
    return exponent


def normalize(operators,q):
    size=operators[0].shape[0]
    numerators=[sum((int(q[g,j])*operators[g] for g in range(9)),np.zeros((size,size),dtype=np.int64)) for j in range(9)]
    generators=np.hstack(numerators+[9*np.eye(size,dtype=np.int64)])
    h=hermite_normal_form(S.Matrix(generators.tolist()),D=9**size)
    inverse=h.inv(); inclusion=9*inverse
    assert all(x.q==1 for x in inclusion)
    assert all(x.q==1 for x in inverse*S.Matrix(generators.tolist()))
    coefficients,details=local_solver.affine(generators%9,array(h)%9,9)
    assert coefficients is not None
    assert not np.any((integer.multiply(generators,coefficients)-array(h))%9)
    rows=[{'generator':i,'digits':''.join(str(int(x)) for x in coefficients[i])}
          for i in range(coefficients.shape[0]) if np.any(coefficients[i])]
    actions=[inverse*S.Matrix(d.tolist())*h/9 for d in numerators]
    assert all(x.q==1 for matrix in actions for x in matrix)
    certificate={'dimension':size,'nine_times_normalized_basis':sparse(h),
                 'span_mod9_rows':rows,'normalization_index_power3':exponent3(inclusion.det())}
    return certificate,{'basis':h,'inverse':inverse,'numerators':numerators,'actions':actions,'inclusion':inclusion}


def boundary_operators(module):
    boundary=S.Matrix(module['boundary'].tolist())
    rows=list(boundary.T.rref()[1]); assert len(rows)==21
    left=boundary[rows,:].inv()
    operators=[]
    for op in module['ops']:
        image=S.Matrix(integer.multiply(op,module['boundary']).tolist())
        small=left*image[rows,:]
        assert boundary*small==image
        operators.append(array(small))
    return operators


def build():
    order=json.loads(Path(__file__).with_name('c3x3_conductor_witness.json').read_text())
    q=np.array(order['inverse_numerator_denominator9'],dtype=np.int64)
    surface=a.covered_fiber(); modules=[integer.source(s,surface) for s in (0,-3)]
    r_ops=boundary_operators(modules[0])
    assert all(np.array_equal(x,y) for x,y in zip(r_ops,boundary_operators(modules[1])))
    r_certificate,r_normal=normalize(r_ops,q)
    cases=[]
    for parameter,module in zip((0,-3),modules):
        certificate,normal=normalize(module['ops'],q)
        marked=normal['inverse']*S.Matrix(module['boundary'].tolist())*r_normal['basis']
        assert all(x.q==1 for x in marked)
        # A primitive chart reduces the Smith witness from125 ambient rows
        # to a21-dimensional boundary coordinate matrix, without huge entries.
        boundary_coordinates=hermite_normal_form(S.Matrix(array(marked).T.tolist())).T
        primitive=marked*boundary_coordinates.inv()
        assert all(x.q==1 for x in primitive)
        chart=local_solver.c.rref(array(primitive).T)[1]
        assert len(chart)==21 and abs(primitive[chart,:].det())==1
        diagonal,left,right=a.smith(boundary_coordinates)
        factors=[abs(int(diagonal[i,i])) for i in range(21)]
        assert factors==[1]*18+[3,9,9]
        original=S.Matrix(module['boundary'].tolist()); original_rows=list(original.T.rref()[1])
        original_inverse=original[original_rows,:].inv()
        assert all(x.q==1 for x in original_inverse)
        source_left=np.zeros((21,125),dtype=np.int64);source_left[:,original_rows]=array(original_inverse)
        assert S.Matrix(source_left.tolist())*original==S.eye(21)
        defect=exponent3(S.prod(factors))
        m_index=certificate['normalization_index_power3'];r_index=r_certificate['normalization_index_power3']
        certificate.update({'parameter':parameter,'boundary_smith_left':sparse(left),
                            'boundary_smith_right':sparse(right),'boundary_smith_diagonal':[int(diagonal[i,i]) for i in range(21)],
                            'boundary_coordinate_matrix':sparse(boundary_coordinates),'boundary_primitive_chart_rows':chart,
                            'source_boundary_left_inverse':sparse(S.Matrix(source_left.tolist())),
                            'normalized_boundary_torsion':[3,9,9],'normalized_boundary_defect_power3':defect,
                            'quotient_normalization_index_power3':m_index-r_index-defect,
                            'finite_glue_ambient_power3':194,'finite_glue_submodule_power3':194-m_index})
        cases.append(certificate)
    return {'schema':'matsumoto-global-normalization/v1','boundary_normalization':r_certificate,'cases':cases,
                      'claim_status':'exact_external: integer lattice containments and Smith witnesses; independent replay required',
                      'scope':'normalization and boundary saturation only; no global paired isometry or inequivalence'}


def main():
    value=build()
    if '--summary' in sys.argv:
        print(json.dumps({'bytes':len(json.dumps(value,indent=2,sort_keys=True)),
                          'cases':[{'parameter':x['parameter'],'index_power3':x['normalization_index_power3'],
                                    'torsion':x['normalized_boundary_torsion']} for x in value['cases']]},sort_keys=True))
    elif '--compact' in sys.argv:print(json.dumps(value,separators=(',',':'),sort_keys=True))
    else:print(json.dumps(value,indent=2,sort_keys=True))


if __name__=='__main__': main()
