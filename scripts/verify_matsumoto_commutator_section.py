#!/usr/bin/env python3
"""Independent actual commutator replay and integral module closure.

Uses only stdlib exact rationals plus the previous independent groupoid/
Magnus checker. No producer/model imports or SymPy module calculations.
"""
from fractions import Fraction as Q
from functools import reduce
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import runpy

ROOT = Path(__file__).resolve().parents[1]
PREVIOUS = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_section_power.py"))
K = PREVIOUS["K"]
same,mul,inv,act,minus = (K[k] for k in ("same","mul","inverse","act","minus"))
integral = PREVIOUS["integral"]


def determinant(a):
    rows,det = [list(map(Q,row)) for row in a],Q(1)
    for j in range(len(rows)):
        i = next((i for i in range(j,len(rows)) if rows[i][j]),None)
        if i is None:
            return Q(0)
        if i != j:
            rows[i],rows[j] = rows[j],rows[i]
            det = -det
        scale = rows[j][j]
        det *= scale
        rows[j] = [x/scale for x in rows[j]]
        for i in range(j+1,len(rows)):
            scale = rows[i][j]
            rows[i] = [x-scale*y for x,y in zip(rows[i],rows[j])]
    return det


def solve(a,value):
    n = len(value)
    rows = [list(map(Q,row))+[Q(x)] for row,x in zip(a,value)]
    for j in range(n):
        i = next(i for i in range(j,n) if rows[i][j])
        rows[i],rows[j] = rows[j],rows[i]
        scale = rows[j][j]
        rows[j] = [x/scale for x in rows[j]]
        for i in range(n):
            if i != j:
                scale = rows[i][j]
                rows[i] = [x-scale*y for x,y in zip(rows[i],rows[j])]
    return [row[-1] for row in rows]


def rat(a):
    return [[[Q(x).numerator,Q(x).denominator] for x in row] for row in a]


def matrix_rank(a):
    rows = [list(map(Q,row)) for row in a]
    p = 0
    for j in range(len(rows[0])):
        k = next((k for k in range(p,len(rows)) if rows[k][j]),None)
        if k is None:
            continue
        rows[k],rows[p] = rows[p],rows[k]
        s = rows[p][j]
        rows[p] = [x/s for x in rows[p]]
        for i in range(p+1,len(rows)):
            s = rows[i][j]
            rows[i] = [x-s*y for x,y in zip(rows[i],rows[p])]
        p += 1
    return p


def module(t,matrices,origins):
    seeds = [minus(t,act(a,t)) for a in matrices]
    vectors = []
    for seed,word in origins:
        h = K["EYE"]
        for x in word:
            a = matrices[abs(x)-1]
            h = mul(h,a if x > 0 else inv(a))
        vectors.append(act(h,seeds[seed]))
    columns = [[x for row in v for x in row] for v in vectors]
    b = [list(row) for row in zip(*columns)]
    pivots = []
    for i,row in enumerate(b):
        if matrix_rank([b[j] for j in pivots]+[row]) > len(pivots):
            pivots.append(i)
    if len(pivots) != len(vectors):
        raise ValueError("dependent module origin vectors")
    minor = [b[j] for j in pivots]
    det = determinant(minor)
    if not det:
        raise ValueError("zero module determinant")
    def coords(v):
        flat = [x for row in v for x in row]
        c = solve(minor,[flat[j] for j in pivots])
        if any(sum(x*y for x,y in zip(row,c)) != target for row,target in zip(b,flat)):
            raise ValueError("basis misses a seed or is not invariant")
        if any(x.denominator != 1 for x in c):
            raise ValueError("claimed integral module basis needs denominators")
        return c
    seed_coordinates = [coords(v) for v in seeds]
    actions = []
    for x in (1,2,3,-1,-2,-3):
        a = matrices[abs(x)-1]
        a = a if x > 0 else inv(a)
        cols = [coords(act(a,v)) for v in vectors]
        actions.append({"source_letter":x,"matrix":rat(list(zip(*cols)))})
    return {"rank":len(vectors),"basis":[integral(v) for v in vectors],"integral_module_basis":True,
            "origins":[{"seed_source_index":seed,"source_word":list(word)} for seed,word in origins],
            "pivot_rows":pivots,"pivot_minor_determinant":[det.numerator,det.denominator],
            "seed_coordinates":rat(seed_coordinates),"generator_actions":actions}


def verify(data):
    base_path = ROOT/"search/matsumoto_zero_sector.json"
    integral_path = ROOT/"search/matsumoto_section_power.json"
    PREVIOUS["verify"](json.loads(integral_path.read_text()))
    base = json.loads(base_path.read_text())
    pushes = [K["pair"](tuple(tuple(x) for x in row["images"]),tuple(tuple(x) for x in row["inverse_images"]),tuple(row["arc_image_prefix"])) for row in base["pushes"]]
    state,steps = K["IDENTITY"],[]
    for i,x in enumerate((1,2,-1,-2)):
        gen = pushes[abs(x)-1]
        target = K["pmul"](state,gen if x > 0 else K["pinv"](gen))
        steps.append({"operation":"right-based-push-compose","position":i,"letter":x,"input":K["pdict"](state),"output":K["pdict"](target),"checker":True})
        state = target
    if tuple(K["sub"](w,K["ID"][:4]+(K["B"],)) for w in state[0][:4]) != K["ID"][:4] or K["sub"](K["inv"](state[2]),K["ID"][:4]+(K["B"],)) != (1,2,-1,-2):
        raise ValueError("actual commutator cap or loop is wrong")
    linear,s = K["encode"](K["old_action"](state))
    if linear != K["EYE"] or s == K["ZERO"]:
        raise ValueError("commutator is not a nonzero outer-IA class")
    matrices = [K["encode"](K["old_action"](K["raw_word"](tuple(row["chain_word"]))))[0] for row in base["source"]]
    differences = [minus(s,act(a,s)) for a in matrices]
    ds = [integral(v) for v in differences]
    if PREVIOUS["content"](ds) != 1:
        raise ValueError("augmentation content is not one")
    t = K["encode"](K["old_action"](pushes[0]))[1]
    modules = {"P":module(t,matrices,((1,()),(2,()),(1,(1,)))),"R":module(s,matrices,((1,()),(2,())))}
    combined = modules["P"]["basis"]+modules["R"]["basis"]
    combined_rank = matrix_rank([[x for row in a for x in row] for a in combined])
    if combined_rank != 5:
        raise ValueError("the displayed rational modules are not disjoint")
    witness = next((i,j,k,int(x)) for i,a in enumerate(differences) for j,row in enumerate(a) for k,x in enumerate(row) if abs(x)==1)
    samples = []
    for n in (-16,-8,-4,-2,-1,0,1,2,3,4,8,16,10**12):
        scaled = [[[n*x for x in row] for row in a] for a in ds]
        samples.append({"exponent":n,"kernel_content":PREVIOUS["content"](scaled),"kernel_rank":2 if n else 0})
    expected = {"schema":"huang-hurwitz/matsumoto-commutator-section/v1","relation_registry":"matsumoto-IA-commutator-module/v1",
        "inputs":{path.name:sha256(path.read_bytes()).hexdigest() for path in (base_path,integral_path)},
        "groupoid_steps":steps,"commutator":K["pdict"](state),"based_loop":[1,2,-1,-2],
        "old_images":[list(w) for w in K["old_action"](state)],"linear":integral(linear),"outer_IA":integral(s),
        "factorwise_integral_homology_unchanged":all(mul(mul(linear,a),inv(linear))==a for a in matrices),
        "source_differences":ds,"kernel_seed_content":1,
        "primitive_witness":{"source_index":witness[0],"row":witness[1],"column":witness[2],"value":witness[3]},
        "augmentation_modules":modules,"combined_module_rank":combined_rank,"power_controls":samples,
        "classification":"For the union of displayed P and R power families: common zero; otherwise (integral outer-IA rank, content)=(3,|n|) for P and (2,|n|) for R.",
        "claim_levels":{"exact_algebra_and_module_ranks":"exact_external","section_family_classification":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_HOMOLOGY_INVISIBLE_SECTIONS.md",
        "scope":"Actual groupoid replay and exact rational seed/orbit/closure data; infinite whole-kernel and section deductions remain ordinary proofs, not a full formalization.",
        "not_claimed":["classification of mixed P^a R^b words","classification of all sections or arbitrary factorwise lifts",
                       "arbitrary ambient section inequivalence","new underlying unsectioned fibrations","a complete Lean theorem or novelty"]}
    same(data,expected)
    return {"actual_groupoid_steps":4,"module_ranks":[modules["P"]["rank"],modules["R"]["rank"]],"IA_commutator_content":1}


if __name__ == "__main__":
    print("PASS independent homology-invisible section audit:",verify(json.loads((ROOT/"search/matsumoto_commutator_section.json").read_text())))
    print("Scope: actual groupoid and integral module identities, not a full Lean/geometric proof.")
