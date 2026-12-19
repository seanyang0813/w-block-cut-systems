"""Prescribed native-boundary module extension over F3, NOT geometric equivalence.

Uses the source cap/section normalization proved in the companion report.
A positive answer is a finite-field linear witness, not a paired isometry,
an integral lift, a chain-homotopy equivalence or an ambient diffeomorphism.
"""
from __future__ import annotations

import hashlib
import json
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a


def source_section():
    alpha,beta = (1,1,2,3),(2,1,1,2)
    factor_word = (a.G_WORD+alpha+(4,)+c.inverse(alpha)
                   +beta+(3,)+c.inverse(beta)+(2,1)*6)*2
    action = c.action(factor_word)
    inner = lambda w:tuple(c.reduced(w+(i,)+c.inverse(w)) for i in range(1,5))
    assert action == inner(c.RELATOR)
    assert action != inner(c.inverse(c.RELATOR))
    assert c.compose(action,action) == inner(c.RELATOR*2)
    for s in (0,-3):
        h = a.ALPHA+(c.inverse(a.G_WORD)*(-s) if s<0 else a.G_WORD*s)+a.THETA+a.Q_WORD
        assert c.substitute(c.RELATOR,c.action(h)) == c.RELATOR
    return {"single_block_boundary_exponent":1,"two_block_boundary_exponent":2,
            "source_free_group_inner_actions_checked":True}


def data(s,surface):
    actual = a.actual_data(s,surface)
    variation,_ = a.boundary_variation(surface,actual)
    d2 = np.array(actual["boundary"].tolist(),dtype=np.int64)
    basis,free = c.kernel(d2)
    raw_boundary = np.zeros((153,21),dtype=np.int64)
    raw_boundary[144:,0] = -1
    raw_boundary[:144,1:] = np.array(variation.tolist(),dtype=np.int64)
    assert not np.any(d2@raw_boundary)
    boundary = raw_boundary[free]%3
    assert np.array_equal(basis@boundary%3,raw_boundary%3)
    # The remaining cap faces are dual to the nine proper section disks.
    section_evaluations = -basis[144:,:]%3
    expected = np.zeros((9,21),dtype=np.int64); expected[:,0] = 1
    assert np.array_equal(section_evaluations@boundary%3,expected)
    ops = [c.deck(basis,17,h)[free]%3 for h in c.G]
    form = basis.T@np.array(actual["ordered_form"].tolist(),dtype=np.int64)@basis%3
    assert not np.any(form@boundary%3) and len(c.rref(boundary)[1]) == 21
    return {"basis":basis,"free":free,"boundary":boundary,"ops":ops,"form":form}


def presentation(module):
    identity = np.eye(125,dtype=np.int64)
    operators = module["ops"]
    j = np.hstack([operators[c.G.index(h)]-identity for h in ((1,0),(0,1))])%3
    j = j[:,c.rref(j)[1]]
    _,pivots = c.rref(np.hstack((j,identity)))
    indices = [p-j.shape[1] for p in pivots if p>=j.shape[1]]
    assert len(indices) == 16 and j.shape[1] == 109
    generators = identity[:,indices]
    covering = np.column_stack([op@generators[:,i]%3 for i in range(16) for op in operators])
    _,pivots = c.rref(covering)
    assert len(pivots) == 125
    reduced,_ = c.rref(np.hstack((covering[:,pivots],identity)))
    inverse = reduced[:,125:]
    assert np.array_equal(covering[:,pivots]@inverse%3,identity)
    relations,_ = c.kernel(covering)
    assert relations.shape == (144,19)
    coordinates = np.zeros((144,21),dtype=np.int64)
    coordinates[pivots,:] = inverse@module["boundary"]%3
    assert np.array_equal(covering@coordinates%3,module["boundary"])
    return {"covering":covering,"pivots":pivots,"inverse":inverse,
            "relations":relations,"boundary_coordinates":coordinates}


class LinearSystem:
    """Incremental exact row echelon system; no floating-point rank test."""
    def __init__(self,unknowns):
        self.unknowns,self.rows,self.inconsistent = unknowns,{},False

    @staticmethod
    def clear(block,pivot,row):
        factors = block[:,pivot].copy()
        for factor in (1,2):
            indices = np.flatnonzero(factors==factor)
            if len(indices):
                add = row if factor==2 else (2*row)%3
                block[indices,:] = (block[indices,:]+add)%3

    def feed(self,coefficients,rhs):
        block = np.column_stack((coefficients,rhs)).astype(np.uint8)%3
        for pivot,row in sorted(self.rows.items()): self.clear(block,pivot,row)
        for pivot in range(self.unknowns):
            choices = np.flatnonzero(block[:,pivot])
            if not len(choices): continue
            assert pivot not in self.rows
            index = int(choices[0])
            row = (block[index,:]*int(block[index,pivot]))%3
            block[index,:] = 0
            self.clear(block,pivot,row)
            self.rows[pivot] = row
        assert not np.any(block[:,:self.unknowns])
        self.inconsistent |= bool(np.any(block[:,-1]))

    def solution(self,free_values=None):
        if self.inconsistent: raise ValueError("inconsistent linear system")
        x = np.zeros(self.unknowns,dtype=np.int64)
        free = [i for i in range(self.unknowns) if i not in self.rows]
        if free_values is not None: x[free] = free_values
        for pivot,row in sorted(self.rows.items(),reverse=True):
            x[pivot] = (int(row[-1])-row[:-1].astype(np.int64)@x)%3
        return x


def verify(source,target,matrix):
    if matrix.shape != (125,125) or np.any((matrix<0)|(matrix>2)):
        raise ValueError("invalid F3 matrix encoding")
    for h in ((1,0),(0,1)):
        i = c.G.index(h)
        if np.any((matrix@source["ops"][i]-target["ops"][i]@matrix)%3):
            raise ValueError("matrix is not G-equivariant")
    if not np.array_equal(matrix@source["boundary"]%3,target["boundary"]):
        raise ValueError("matrix does not preserve the prescribed boundary map")
    if len(c.rref(matrix)[1]) != 125: raise ValueError("matrix is not invertible")
    return {"rank":125,"deck_generators_checked":2,"boundary_columns_checked":21,
            "preserves_intersection_form":not bool(np.any(
                (matrix.T@target["form"]@matrix-source["form"])%3))}


def solve(source,target,progress=False):
    pres = presentation(source)
    system = LinearSystem(2000)
    target_ops = np.array(target["ops"],dtype=np.int64)
    def block(coefficients):
        return np.hstack([np.sum(coefficients[9*j:9*j+9,None,None]*target_ops,axis=0)%3
                          for j in range(16)])
    constraints = [(pres["relations"][:,j],np.zeros(125,dtype=np.int64)) for j in range(19)]
    constraints += [(pres["boundary_coordinates"][:,j],target["boundary"][:,j]) for j in range(21)]
    for i,(coefficients,rhs) in enumerate(constraints):
        system.feed(block(coefficients),rhs)
        if progress and (i+1)%5==0:
            print('linear constraints',i+1,'of40; rank',len(system.rows),file=sys.stderr,flush=True)
        if system.inconsistent:
            return None,{"linear_system_consistent":False,"constraint_block":i}
    nullity = 2000-len(system.rows)
    rng = np.random.default_rng(20261021)
    for trial in range(64):
        free = None if trial==0 else rng.integers(0,3,size=nullity)
        solution = system.solution(free)
        images = solution.reshape(16,125).T
        orbit = np.column_stack([op@images[:,j]%3 for j in range(16) for op in target["ops"]])
        matrix = orbit[:,pres["pivots"]]@pres["inverse"]%3
        assert np.array_equal(matrix@pres["covering"]%3,orbit)
        assert np.array_equal(matrix@source["boundary"]%3,target["boundary"])
        if len(c.rref(matrix)[1]) == 125:
            controls = verify(source,target,matrix)
            return matrix,{"linear_system_consistent":True,"unknowns":2000,
                           "constraint_blocks":40,"coefficient_rank":len(system.rows),
                           "affine_solution_dimension":nullity,"invertible_trial":trial,
                           "verification":controls}
    return None,{"linear_system_consistent":True,"affine_solution_dimension":nullity,
                 "invertible_samples_checked":64,"scope":"bounded sampling; NOT nonexistence"}


def self_check():
    system = LinearSystem(3)
    system.feed(np.array(((1,1,0),(0,1,1))),np.array((1,2)))
    for free in range(3):
        x = system.solution(np.array((free,)))
        assert (x[0]+x[1])%3==1 and (x[1]+x[2])%3==2
    system.feed(np.array(((1,0,2),)),np.array((1,)))
    assert system.inconsistent


def main():
    self_check()
    section = source_section()
    surface = a.covered_fiber()
    source,target = data(0,surface),data(-3,surface)
    matrix,controls = solve(source,target,"--progress" in sys.argv)
    result = {"schema":"matsumoto-mod3-native-boundary-linear-witness/v1",
              "claim_status":"exact_external: finite-field linear algebra and ordinary section normalization",
              "source_parameter":0,"target_parameter":-3,"source_section_controls":section,
              "controls":controls,"has_invertible_witness":matrix is not None,
              "scope":"mod3 linear boundary extension only; NOT integral/paired/geometric equivalence"}
    if matrix is not None:
        bad = matrix.copy(); bad[0,0] = (bad[0,0]+1)%3
        try: verify(source,target,bad)
        except ValueError: pass
        else: raise AssertionError("corrupted witness was accepted")
        reduced,pivots = c.rref(np.hstack((matrix,np.eye(125,dtype=np.int64))))
        assert pivots == list(range(125))
        inverse = reduced[:,125:]
        assert np.array_equal(matrix@inverse%3,np.eye(125,dtype=np.int64))
        assert np.array_equal(inverse@matrix%3,np.eye(125,dtype=np.int64))
        result["matrix_rows"] = [''.join(str(int(x)) for x in row) for row in matrix]
        result["inverse_rows"] = [''.join(str(int(x)) for x in row) for row in inverse]
        result["matrix_sha256"] = hashlib.sha256(matrix.astype(np.uint8).tobytes()).hexdigest()
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__ == "__main__": main()
