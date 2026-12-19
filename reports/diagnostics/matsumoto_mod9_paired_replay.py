"""Independent complete paired Z/9 witness replay; imports no lift/repair solver."""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_mod9_obstruction_replay as r


def replay(witness,source,target,parent,parent_inverse):
    if witness.get('schema')!='matsumoto-mod9-radical-extension-repair/v1' or witness.get('modulus')!=9:
        raise ValueError('unknown paired schema/modulus')
    if (witness.get('source_parameter'),witness.get('target_parameter'))!=(0,-3):
        raise ValueError('wrong paired parameters')
    matrix,inverse=r.decode9(witness['matrix_rows']),r.decode9(witness['inverse_rows'])
    digest=hashlib.sha256(matrix.astype(np.uint8).tobytes()).hexdigest()
    if witness.get('matrix_sha256')!=digest:raise ValueError('paired matrix checksum mismatch')
    identity=np.eye(125,dtype=np.int64)
    if not np.array_equal(matrix@inverse%9,identity) or not np.array_equal(inverse@matrix%9,identity):
        raise ValueError('paired inverse failed')
    for x,y in zip(source['ops'],target['ops']):
        if np.any((matrix@x-y@matrix)%9):raise ValueError('paired deck action failed')
    if not np.array_equal(matrix@source['boundary']%9,target['boundary']):
        raise ValueError('paired native boundary failed')
    if not np.array_equal(matrix.T@target['form']@matrix%9,source['form']):
        raise ValueError('paired congruence failed')
    checksum=hashlib.sha256(parent.astype(np.uint8).tobytes()).hexdigest()
    if witness.get('comparison_mod3_matrix_sha256')!=checksum:raise ValueError('wrong comparison parent')
    residue=matrix%3
    difference=(residue-parent)%3
    if np.any(target['form']@difference%3) or np.any(difference@source['boundary']%3):
        raise ValueError('comparison difference is not a radical shear')
    shear=(residue@parent_inverse-identity)%3
    if np.any(shear@shear%3):raise ValueError('radical shear is not square-zero')
    rank=len(c.rref(shear)[1])
    if rank!=witness.get('mod3_radical_shear_rank'):raise ValueError('wrong shear rank')
    if rank!=3 or np.array_equal(residue,parent):raise ValueError('expected changed reduction not established')
    return {'two_sided_inverse_mod9':True,'deck_elements_checked':9,
            'native_boundary_columns_checked':21,'full_paired_congruence_mod9':True,
            'comparison_mod3_radical_shear_rank':rank,'comparison_shear_square_zero':True,
            'original_mod3_matrix_not_the_reduction':True}


def main():
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name(
        'matsumoto_mod9_native_boundary_paired_witness.json')
    witness=json.loads(path.read_text())
    old=json.loads(Path(__file__).with_name('matsumoto_mod3_native_boundary_paired_witness.json').read_text())
    parent=np.array([[int(x) for x in row] for row in old['matrix_rows']],dtype=np.int64)
    pinverse=np.array([[int(x) for x in row] for row in old['inverse_rows']],dtype=np.int64)
    surface=a.covered_fiber();source,target=r.source9(0,surface),r.source9(-3,surface)
    result=replay(witness,source,target,parent,pinverse)
    bad=deepcopy(witness);bad['matrix_rows'][0]='9'+bad['matrix_rows'][0][1:]
    try:replay(bad,source,target,parent,pinverse)
    except ValueError:pass
    else:raise AssertionError('invalid digit accepted')
    bad=deepcopy(witness);bad['inverse_rows'][0]=str((int(bad['inverse_rows'][0][0])+1)%9)+bad['inverse_rows'][0][1:]
    try:replay(bad,source,target,parent,pinverse)
    except ValueError:pass
    else:raise AssertionError('wrong inverse accepted')
    bad=deepcopy(witness)
    matrix,inverse=4*r.decode9(witness['matrix_rows'])%9,7*r.decode9(witness['inverse_rows'])%9
    bad['matrix_rows']=[''.join(str(int(x)) for x in row) for row in matrix]
    bad['inverse_rows']=[''.join(str(int(x)) for x in row) for row in inverse]
    bad['matrix_sha256']=hashlib.sha256(matrix.astype(np.uint8).tobytes()).hexdigest()
    try:replay(bad,source,target,parent,pinverse)
    except ValueError as error:assert str(error)=='paired native boundary failed'
    else:raise AssertionError('wrong boundary scalar accepted')
    linear=json.loads(Path(__file__).with_name('matsumoto_mod9_prescribed_lift_obstruction.json').read_text())['controls']
    bad=deepcopy(witness)
    bad['matrix_rows'],bad['inverse_rows']=linear['linear_lift_matrix_rows'],linear['linear_lift_inverse_rows']
    bad['matrix_sha256']=hashlib.sha256(r.decode9(bad['matrix_rows']).astype(np.uint8).tobytes()).hexdigest()
    try:replay(bad,source,target,parent,pinverse)
    except ValueError as error:assert str(error)=='paired congruence failed'
    else:raise AssertionError('linear-only mod9 witness accepted as paired')
    print(json.dumps({'schema':'matsumoto-mod9-native-paired-replay/v1',
                      'claim_status':'exact_external: independent complete matrix replay; source geometry ordinary',
                      'lifting_or_repair_solver_imported':False,'negative_controls_passed':4,'result':result,
                      'scope':'actual mod9 paired boundary data only; no3-adic/integral/ambient conclusion'},indent=2,sort_keys=True))


if __name__=='__main__':main()
