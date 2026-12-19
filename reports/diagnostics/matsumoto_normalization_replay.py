"""Replay the normalization layer without a Hermite/Smith or lifting solver.

Direct integer identities check both span inclusions and unimodular Smith
transformations. Shared disclosed integer source primitives are retained.
Those source/surface primitives still use their earlier audited Smith routines.
"""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import numpy as np
import sympy as S

import c3x3_conductor_replay as order_checker
import matsumoto_covered_fiber_pairing as a
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_mod3_cover as c


def decode(value,rows,columns):
    if not isinstance(value,dict) or value.get('rows')!=rows or value.get('cols')!=columns:
        raise ValueError('wrong sparse dimensions')
    entries=value.get('entries')
    if not isinstance(entries,list): raise ValueError('invalid sparse entries')
    result=S.zeros(rows,columns);previous=(-1,-1)
    for entry in entries:
        if not isinstance(entry,list) or len(entry)!=3 or any(type(x) is not int for x in entry):
            raise ValueError('invalid sparse coefficient')
        i,j,v=entry
        if not(0<=i<rows and 0<=j<columns) or not v or (i,j)<=previous:
            raise ValueError('noncanonical sparse entry')
        result[i,j]=v;previous=(i,j)
    return result


def exponent3(value):
    value=abs(int(value));result=0
    while value and value%3==0:value//=3;result+=1
    if value!=1:raise ValueError('non-three-primary index')
    return result


def boundary_operators(module):
    boundary=S.Matrix(module['boundary'].tolist()); rows=list(boundary.T.rref()[1])
    assert len(rows)==21
    inverse=boundary[rows,:].inv();result=[]
    for op in module['ops']:
        image=S.Matrix(integer.multiply(op,module['boundary']).tolist())
        value=inverse*image[rows,:]
        assert boundary*value==image and all(x.q==1 for x in value)
        result.append(np.array(value.tolist(),dtype=np.int64))
    return result


def normalization(certificate,operators,q,size):
    if certificate.get('dimension')!=size:raise ValueError('wrong normalization dimension')
    h=decode(certificate['nine_times_normalized_basis'],size,size)
    if not h.det():raise ValueError('singular normalized basis')
    numerator=[sum((int(q[g,j])*operators[g] for g in range(9)),np.zeros((size,size),dtype=np.int64)) for j in range(9)]
    generators=np.hstack(numerator+[9*np.eye(size,dtype=np.int64)])
    coefficients=np.zeros((10*size,size),dtype=np.int64); previous=-1
    for row in certificate['span_mod9_rows']:
        index,digits=row.get('generator'),row.get('digits')
        if type(index) is not int or not previous<index<10*size or not isinstance(digits,str) or len(digits)!=size or set(digits)-set('012345678'):
            raise ValueError('invalid modular span row')
        coefficients[index]=[int(x) for x in digits];previous=index
    # H=A*X+9*Y; explicit9I columns of A certify the REVERSE inclusion.
    image=S.Matrix(integer.multiply(generators,coefficients).tolist())
    if any(x%9 for x in image-h):raise ValueError('reverse normalized span failed')
    inverse=h.inv(); coordinates=inverse*S.Matrix(generators.tolist())
    if any(x.q!=1 for x in coordinates):raise ValueError('forward normalized span failed')
    actions=[inverse*S.Matrix(d.tolist())*h/9 for d in numerator]
    if any(x.q!=1 for action in actions for x in action):raise ValueError('maximal-order action not integral')
    inclusion=9*inverse
    if any(x.q!=1 for x in inclusion):raise ValueError('original module not included')
    index=exponent3(inclusion.det())
    if certificate.get('normalization_index_power3')!=index:raise ValueError('wrong normalized index')
    return {'basis':h,'inverse':inverse,'actions':actions,'index':index}


def replay(witness,modules,q):
    if witness.get('schema')!='matsumoto-global-normalization/v1':raise ValueError('unknown normalization schema')
    cases=witness.get('cases')
    if not isinstance(cases,list) or len(cases)!=2 or [x.get('parameter') for x in cases]!=[0,-3]:
        raise ValueError('wrong normalization cases')
    r_ops=boundary_operators(modules[0])
    assert all(np.array_equal(x,y) for x,y in zip(r_ops,boundary_operators(modules[1])))
    boundary=normalization(witness['boundary_normalization'],r_ops,q,21)
    if boundary['index']!=14:raise ValueError('unexpected boundary normalization index')
    results=[];boundary_coordinate_frames=[]
    for certificate,module in zip(cases,modules):
        source_left=decode(certificate['source_boundary_left_inverse'],21,125)
        if source_left*S.Matrix(module['boundary'].tolist())!=S.eye(21):raise ValueError('original boundary is not certified primitive')
        assert len(c.rref(module['form'])[1])==104
        normal=normalization(certificate,module['ops'],q,125)
        marked=normal['inverse']*S.Matrix(module['boundary'].tolist())*boundary['basis']
        if any(x.q!=1 for x in marked):raise ValueError('normalized boundary not integral')
        scaled_form=normal['basis'].T*S.Matrix(module['form'].tolist())*normal['basis']/9
        if any(x.q!=1 for x in scaled_form) or scaled_form*marked!=S.zeros(125,21):
            raise ValueError('normalized paired radical check failed')
        coordinates=decode(certificate['boundary_coordinate_matrix'],21,21)
        if not coordinates.det():raise ValueError('singular boundary coordinates')
        primitive=marked*coordinates.inv()
        if any(x.q!=1 for x in primitive):raise ValueError('saturated radical frame not integral')
        chart=certificate['boundary_primitive_chart_rows']
        if not isinstance(chart,list) or len(chart)!=21 or len(set(chart))!=21 or any(type(i) is not int or not 0<=i<125 for i in chart):
            raise ValueError('invalid primitive boundary chart')
        if abs(primitive[chart,:].det())!=1:raise ValueError('radical chart not primitive')
        primitive_left=primitive[chart,:].inv()
        left=decode(certificate['boundary_smith_left'],21,21)
        right=decode(certificate['boundary_smith_right'],21,21)
        if abs(left.det())!=1 or abs(right.det())!=1:raise ValueError('boundary Smith change is not unimodular')
        diagonal=left*coordinates*right
        given=certificate['boundary_smith_diagonal']
        if not isinstance(given,list) or len(given)!=21 or any(type(x) is not int for x in given):raise ValueError('invalid Smith diagonal')
        if diagonal!=S.diag(*given):raise ValueError('boundary Smith equation failed')
        factors=[abs(x) for x in given]
        if factors!=[1]*18+[3,9,9] or certificate.get('normalized_boundary_torsion')!=[3,9,9]:raise ValueError('wrong normalized boundary torsion')
        # Locate the defect as a Gamma-module, not only as an abelian group.
        smith_inverse=left.inv()
        for j,action in enumerate(normal['actions']):
            induced=left*primitive_left*(action*primitive)[chart,:]*smith_inverse
            desired=S.eye(21) if j==0 else S.zeros(21)
            if any(x.q!=1 for x in induced) or any((induced[i,k]-desired[i,k])%factors[i]
                                                  for i in range(21) for k in range(21)):
                raise ValueError('boundary torsion is not supported on the trivial Gamma factor')
        boundary_coordinate_frames.append(coordinates)
        defect=exponent3(S.prod(factors)); kindex=normal['index']-boundary['index']-defect
        ranks=[int(S.trace(normal['actions'][j])) for j in (0,1,3,5,7)]
        if ranks!=[13,28,28,28,28]:raise ValueError('wrong actual rational component ranks')
        ambient=2*ranks[0]+3*sum(r//2 for r in ranks[1:])
        delta=9*normal['actions'][0]
        for j in (1,3,5,7):delta-=3*normal['actions'][j]+6*normal['actions'][j+1]
        if any(x.q!=1 for x in normal['basis']*delta/9):raise ValueError('conductor image is not in the original module')
        if normal['index']!=91 or defect!=5 or kindex!=72 or ambient!=194:raise ValueError('unexpected actual normalization invariants')
        for field,value in [('normalized_boundary_defect_power3',defect),('quotient_normalization_index_power3',kindex),
                            ('finite_glue_ambient_power3',ambient),('finite_glue_submodule_power3',ambient-normal['index'])]:
            if certificate.get(field)!=value:raise ValueError('wrong derived normalization invariant')
        results.append({'parameter':certificate['parameter'],'normalization_index_power3':normal['index'],
                        'boundary_normalization_index_power3':boundary['index'],'normalized_boundary_torsion':[3,9,9],
                        'quotient_normalization_index_power3':kindex,'glue_ambient_power3':ambient,
                        'glue_submodule_power3':ambient-normal['index'],'both_lattice_span_inclusions_checked':True,
                        'nine_times_normalized_pairing_integral':True,'conductor_image_in_original_module':True,
                        'boundary_torsion_supported_on_trivial_Gamma_factor':True,
                        'unimodular_boundary_Smith_identity_checked':True})
    comparison=boundary_coordinate_frames[1]*boundary_coordinate_frames[0].inv()
    if any(x.q!=1 for x in comparison) or abs(comparison.det())!=1:
        raise ValueError('saturated boundary overlattices do not match with the prescribed mark')
    for result in results:result['common_marked_saturated_boundary_checked']=True
    return results


def main():
    base=Path(__file__).parent
    order=json.loads((base/'c3x3_conductor_witness.json').read_text());order_checker.replay(order)
    q=np.array(order['inverse_numerator_denominator9'],dtype=np.int64)
    witness=json.loads((base/'matsumoto_global_normalization_witness.json').read_text())
    surface=a.covered_fiber();modules=[integer.source(s,surface) for s in (0,-3)]
    result=replay(witness,modules,q)
    cases=[]
    bad=deepcopy(witness);bad['cases'][0]['span_mod9_rows']=[];cases.append(bad)
    bad=deepcopy(witness);bad['cases'][0]['boundary_smith_diagonal'][-1]=3;cases.append(bad)
    bad=deepcopy(witness);bad['cases'][0]['normalization_index_power3']=90;cases.append(bad)
    bad=deepcopy(witness);bad['cases'][0]['nine_times_normalized_basis']['entries'][0][2]=0.5;cases.append(bad)
    for bad in cases:
        try:replay(bad,modules,q)
        except ValueError:pass
        else:raise AssertionError('false global normalization witness accepted')
    print(json.dumps({'schema':'matsumoto-global-normalization-replay/v1',
                      'claim_status':'exact_external: direct lattice-span and Smith-identity replay',
                      'normalization_Hermite_Smith_or_lifting_solver_used':False,'negative_controls_passed':len(cases),'results':result,
                      'scope':'normalization and boundary saturation; no global isometry or inequivalence'},indent=2,sort_keys=True))


if __name__=='__main__':main()
