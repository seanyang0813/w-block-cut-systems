"""Lift one prescribed native-boundary paired F3[G] witness to Z/9[G].

All source cells, pairings and boundary columns are retained. Failure
would concern THIS reduction only, not all possible mod-nine isometries.
No3-adic/integral or geometric equivalence is inferred from success.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_mod3_boundary_extension as b
import matsumoto_covered_fiber_pairing as a


def inverse9(matrix):
    n = matrix.shape[0]
    assert matrix.shape == (n,n)
    reduced,pivots = c.rref(np.hstack((matrix,np.eye(n,dtype=np.int64))))
    assert pivots == list(range(n))
    initial = reduced[:,n:]
    inverse = initial@(2*np.eye(n,dtype=np.int64)-matrix@initial)%9
    assert np.array_equal(matrix@inverse%9,np.eye(n,dtype=np.int64))
    assert np.array_equal(inverse@matrix%9,np.eye(n,dtype=np.int64))
    return inverse


def kernel9(matrix):
    residue,free = c.kernel(matrix)
    columns = c.rref(matrix)[1]
    rows = c.rref(matrix.T)[1]
    assert len(columns) == len(rows)
    out = np.zeros_like(residue)
    out[free,:] = np.eye(len(free),dtype=np.int64)
    if columns:
        minor = matrix[np.ix_(rows,columns)]
        out[columns,:] = -inverse9(minor)@matrix[np.ix_(rows,free)]%9
    # A modular rank by itself would NOT justify a flat kernel lift.
    assert not np.any(matrix@out%9)
    assert np.array_equal(out%3,residue)
    return out,free


def data9(s,surface):
    actual = a.actual_data(s,surface)
    variation,_ = a.boundary_variation(surface,actual)
    d2 = np.array(actual['boundary'].tolist(),dtype=np.int64)
    basis,free = kernel9(d2)
    assert basis.shape == (153,125)
    raw = np.zeros((153,21),dtype=np.int64)
    raw[144:,0] = -1
    raw[:144,1:] = np.array(variation.tolist(),dtype=np.int64)
    boundary = raw[free]%9
    assert np.array_equal(basis@boundary%9,raw%9)
    operators = [c.deck(basis,17,g)[free]%9 for g in c.G]
    for g,op in zip(c.G,operators):
        assert np.array_equal(basis@op%9,c.deck(basis,17,g)%9)
    gram = basis.T@np.array(actual['ordered_form'].tolist(),dtype=np.int64)@basis%9
    assert np.array_equal(gram,gram.T) and not np.any(gram@boundary%9)
    for op in operators: assert np.array_equal(op.T@gram@op%9,gram)
    sections = -basis[144:,:]%9
    expected = np.zeros((9,21),dtype=np.int64);expected[:,0] = 1
    assert np.array_equal(sections@boundary%9,expected)
    return {'basis':basis,'free':free,'ops':operators,'boundary':boundary,'form':gram}


def presentation9(source):
    identity = np.eye(125,dtype=np.int64)
    j = np.hstack([source['ops'][c.G.index(g)]-identity for g in ((1,0),(0,1))])%3
    j = j[:,c.rref(j)[1]]
    pivots = c.rref(np.hstack((j,identity)))[1]
    generators = identity[:,[i-j.shape[1] for i in pivots if i>=j.shape[1]]]
    assert generators.shape == (125,16)
    covering = np.column_stack([op@generators[:,i]%9 for i in range(16) for op in source['ops']])
    relations,_ = kernel9(covering)
    assert relations.shape == (144,19)
    pivots = c.rref(covering)[1]
    inv = inverse9(covering[:,pivots])
    coordinates = np.zeros((144,21),dtype=np.int64)
    coordinates[pivots,:] = inv@source['boundary']%9
    assert np.array_equal(covering@coordinates%9,source['boundary'])
    return {'generators':generators,'covering':covering,'relations':relations,
            'pivots':pivots,'inverse':inv,'boundary_coordinates':coordinates}


def rhs9(residual):
    residual = np.array(residual,dtype=np.int64)%9
    assert not np.any(residual%3)
    return -residual//3%3


class DualSystem(b.LinearSystem):
    """Retain a row-combination dual for an inconsistent affine system."""
    def __init__(self,unknowns,equations):
        super().__init__(unknowns)
        self.equations,self.offset,self.dual = equations,0,None

    def feed(self,coefficients,rhs):
        count = len(rhs)
        block = np.zeros((count,self.unknowns+1+self.equations),dtype=np.uint8)
        block[:,:self.unknowns] = coefficients%3
        block[:,self.unknowns] = rhs%3
        block[np.arange(count),self.unknowns+1+self.offset+np.arange(count)] = 1
        self.offset += count
        for pivot,row in sorted(self.rows.items()):self.clear(block,pivot,row)
        for pivot in range(self.unknowns):
            choices = np.flatnonzero(block[:,pivot])
            if not len(choices):continue
            assert pivot not in self.rows
            index = int(choices[0])
            row = block[index]*int(block[index,pivot])%3
            block[index] = 0
            self.clear(block,pivot,row)
            self.rows[pivot] = row
        assert not np.any(block[:,:self.unknowns])
        bad = np.flatnonzero(block[:,self.unknowns])
        if len(bad):
            row = block[int(bad[0])]
            self.dual = row[self.unknowns+1:self.unknowns+1+self.offset]*int(row[self.unknowns])%3
            self.inconsistent = True

    def solution(self,free_values=None):
        if self.inconsistent:raise ValueError('inconsistent affine system')
        x = np.zeros(self.unknowns,dtype=np.int64)
        free = [i for i in range(self.unknowns) if i not in self.rows]
        if free_values is not None:x[free] = free_values
        for pivot,row in sorted(self.rows.items(),reverse=True):
            x[pivot] = (int(row[self.unknowns])-row[:self.unknowns].astype(np.int64)@x)%3
        return x


def matrix_from_images(target,pres,images):
    orbit = np.column_stack([op@images[:,i]%9 for i in range(16) for op in target['ops']])
    matrix = orbit[:,pres['pivots']]@pres['inverse']%9
    assert np.array_equal(matrix@pres['covering']%9,orbit)
    return matrix


def solve(source,target,parent,progress=False):
    pres = presentation9(source)
    gen = pres['generators']
    initial = parent@gen%3
    orbit = np.column_stack([op@initial[:,i]%9 for i in range(16) for op in target['ops']])
    operators = np.array(target['ops'])%3
    system = DualSystem(2000,7304)
    linear = None
    def obstruction(phase,index):
        assert system.dual is not None
        details = {'consistent':False,'phase':phase,'index':index,
                   'scalar_correction_unknowns':2000,'equations_used':system.offset,
                   'coefficient_rank':len(system.rows),'dual_rhs_value':1,
                   'source_generator_indices':[int(x) for x in np.argmax(gen,axis=0)],
                   'cover_pivot_columns':pres['pivots'],
                   'dual_coefficients':''.join(str(int(x)) for x in system.dual),
                   'dual_support_size':int(np.count_nonzero(system.dual)),
                   'scope':'THIS chosen mod-three parent only; not all mod-nine isometries'}
        if linear is not None:
            details['linear_lift_preserves_pairing'] = bool(np.array_equal(
                linear.T@target['form']@linear%9,source['form']))
            details['linear_lift_matrix_rows'] = [''.join(str(int(x)) for x in row) for row in linear]
            inv = inverse9(linear)
            details['linear_lift_inverse_rows'] = [''.join(str(int(x)) for x in row) for row in inv]
        return None,details
    def coefficient(x):
        return np.hstack([np.sum(x[9*i:9*i+9,None,None]*operators,axis=0)%3 for i in range(16)])
    for phase,columns in (('relation',pres['relations']),('boundary',pres['boundary_coordinates'])):
        for i in range(columns.shape[1]):
            right = orbit@columns[:,i]%9
            if phase=='boundary':right = (right-target['boundary'][:,i])%9
            system.feed(coefficient(columns[:,i]%3),rhs9(right))
            if system.inconsistent:
                return obstruction(phase,i)
        if progress:print(phase,'equations pass; rank',len(system.rows),file=sys.stderr,flush=True)
    linear_images = (initial+3*system.solution().reshape(16,125).T)%9
    linear = matrix_from_images(target,pres,linear_images)
    assert np.array_equal(linear%3,parent)
    assert np.array_equal(linear@source['boundary']%9,target['boundary'])
    for x,y in zip(source['ops'],target['ops']):assert np.array_equal(linear@x%9,y@linear%9)
    beta3 = target['form']%3
    for i in range(16):
        coefficients,right = [],[]
        for j in range(16):
            for index in range(9):
                op = target['ops'][index]
                residual = (initial[:,i]@target['form']@op@initial[:,j]
                            -gen[:,i]@source['form']@source['ops'][index]@gen[:,j])%9
                row = np.zeros(2000,dtype=np.int64)
                row[125*i:125*i+125] += beta3@(op%3)@initial[:,j]
                row[125*j:125*j+125] += initial[:,i]@beta3@(op%3)
                coefficients.append(row%3);right.append(rhs9(residual))
        system.feed(np.array(coefficients),np.array(right))
        if system.inconsistent:
            return obstruction('paired',i)
        if progress:print('paired generator',i+1,'of16; rank',len(system.rows),file=sys.stderr,flush=True)
    corrections = system.solution().reshape(16,125).T
    images = (initial+3*corrections)%9
    matrix = matrix_from_images(target,pres,images)
    assert np.array_equal(matrix%3,parent)
    assert np.array_equal(matrix@source['boundary']%9,target['boundary'])
    assert np.array_equal(matrix.T@target['form']@matrix%9,source['form'])
    for x,y in zip(source['ops'],target['ops']): assert np.array_equal(matrix@x%9,y@matrix%9)
    inverse9(matrix)
    return matrix,{'consistent':True,'scalar_correction_unknowns':2000,
                   'coefficient_rank':len(system.rows),'affine_solution_dimension':2000-len(system.rows),
                   'relation_equation_blocks':19,'boundary_equation_blocks':21,'group_ring_gram_equations':2304}


def self_check():
    matrix = np.array(((1,3),(0,2)),dtype=np.int64)
    inverse9(matrix)
    kernel9(np.array(((1,3,4),(0,1,5)),dtype=np.int64))
    try:kernel9(np.array(((3,),),dtype=np.int64))
    except AssertionError:pass
    else:raise AssertionError('nonflat torsion kernel was accepted')


def main():
    self_check();b.source_section()
    path = Path(__file__).with_name('matsumoto_mod3_native_boundary_paired_witness.json')
    parent_witness = json.loads(path.read_text())
    parent = np.array([[int(x) for x in row] for row in parent_witness['matrix_rows']],dtype=np.int64)
    assert hashlib.sha256(parent.astype(np.uint8).tobytes()).hexdigest()==parent_witness['matrix_sha256']
    surface = a.covered_fiber()
    source,target = data9(0,surface),data9(-3,surface)
    assert np.array_equal(parent@source['boundary']%3,target['boundary']%3)
    assert np.array_equal(parent.T@target['form']@parent%3,source['form']%3)
    matrix,controls = solve(source,target,parent,'--progress' in sys.argv)
    result = {'schema':'matsumoto-mod9-native-boundary-paired-lift/v1','modulus':9,
              'claim_status':'exact_external: finite affine equations; separate dual replay supplied',
              'source_parameter':0,'target_parameter':-3,
              'parent_matrix_sha256':parent_witness['matrix_sha256'],'controls':controls,
              'has_lift':matrix is not None,
              'scope':'chosen mod-three parent lift only; no3-adic/integral or ambient equivalence'}
    if matrix is not None:
        inverse = inverse9(matrix)
        result['matrix_rows'] = [''.join(str(int(x)) for x in row) for row in matrix]
        result['inverse_rows'] = [''.join(str(int(x)) for x in row) for row in inverse]
        result['matrix_sha256'] = hashlib.sha256(matrix.astype(np.uint8).tobytes()).hexdigest()
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__=='__main__':main()
