#!/usr/bin/env python3
"""Independent integral normalizer replay and primitive outer-IA audit.

Reuses the independent tuple-groupoid/full-Magnus checker, never the
producer or project model. The infinite kernel formula is an ordinary proof.
"""
from fractions import Fraction
from functools import reduce
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import runpy

ROOT = Path(__file__).resolve().parents[1]
K = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_zero_sector.py"))
mul,inv,act,minus,canonical,same = (K[k] for k in ("mul","inverse","act","minus","canonical","same"))
EYE,ZERO,PAIRS = (K[k] for k in ("EYE","ZERO","PAIRS"))


def integral(a):
    if any(Fraction(x).denominator != 1 for row in a for x in row):
        raise ValueError("nonintegral intrinsic IA coordinate")
    return [[int(x) for x in row] for row in a]


def content(matrices):
    return reduce(gcd,(abs(x) for a in matrices for row in integral(a) for x in row),0)


def replay(word,generators):
    state,steps = EYE,[]
    for i,x in enumerate(word):
        if type(x) is not int or not 1 <= abs(x) <= 4:
            raise ValueError("invalid signed source letter")
        generator = generators[abs(x)-1]
        target = mul(state,generator if x > 0 else inv(generator))
        steps.append({"operation":"right-source-matrix-multiply","position":i,"letter":x,
                      "input":integral(state),"output":integral(target),"checker":True})
        state = target
    return state,steps


def verify(data):
    path = ROOT/"search/matsumoto_zero_sector.json"
    base = json.loads(path.read_text())
    K["verify"](base)
    matrices,central = [],[]
    for source in base["source"]:
        a,t = K["encode"](K["old_action"](K["raw_word"](tuple(source["chain_word"]))))
        matrices.append(a)
        central.append(t)
    if any(t != ZERO for t in central) or matrices[3] != EYE:
        raise ValueError("source is not pure-linear")
    q = K["pinv"](K["pmul"](K["pmul"](K["extension"](4),K["pmul"](K["raw"](5),K["extension"](-5))),K["extension"](-4)))
    for i in (3,2,1):
        q = K["pmul"](K["pmul"](K["extension"](i),q),K["extension"](-i))
    p,t = K["encode"](K["old_action"](q))
    normalization = []
    for i,word in enumerate(((1,),(3,1,2,-1,-3),(1,2,1,2,3,3,3))):
        target,steps = replay(word,matrices)
        if mul(mul(p,matrices[i]),inv(p)) != target:
            raise ValueError("positive normalizer word is false")
        normalization.append({"source_index":i,"source_word":list(word),"target":integral(target),"steps":steps})
    square_word = (1,2,3,4,1,-4,-3,-2,-1,-1)
    square,steps = replay(square_word,matrices)
    if square != mul(p,p) or act(p,t) != t:
        raise ValueError("reverse normalizer inclusion or stable vector failed")
    differences = [minus(t,act(a,t)) for a in matrices]
    ds = [integral(x) for x in differences]
    if content(ds) != 1 or ds[1][2][0] != 1:
        raise ValueError("no unit-coordinate augmentation witness")
    inner,pivots = [],[]
    for k in range(5):
        image = [[int(i == k and j == b)-int(j == k and i == b) for b in range(5)] for i,j in PAIRS]
        if canonical(image) != ZERO:
            raise ValueError("inner projection failed")
        inner.append(image)
        j = (k+1)%5
        pivots.append({"row":PAIRS.index(tuple(sorted((k,j)))),"column":j,"value":1 if k < j else -1})
    for j,vector in enumerate(inner):
        for i,pivot in enumerate(pivots):
            if vector[pivot["row"]][pivot["column"]] != (pivot["value"] if i == j else 0):
                raise ValueError("inner lattice has no unimodular pivot block")
    locations = {(p["row"],p["column"]) for p in pivots}
    for i in range(10):
        for j in range(5):
            if (i,j) not in locations:
                unit = [[int(a == i and b == j) for b in range(5)] for a in range(10)]
                if canonical(unit) != unit:
                    raise ValueError("integral complement is not fixed pointwise")
    samples = []
    for exponent in (-16,-8,-4,-3,-2,-1,0,1,2,3,4,8,16,10**12):
        scaled = [[[exponent*x for x in row] for row in a] for a in ds]
        if content(scaled) != abs(exponent):
            raise ValueError("content scaling control failed")
        samples.append({"exponent":exponent,"seed_content":content(scaled),"unit_coordinate":exponent})
    expected = {"schema":"huang-hurwitz/matsumoto-section-power/v1","relation_registry":"matsumoto-integral-outer-IA/v1",
        "base_audit_sha256":sha256(path.read_bytes()).hexdigest(),"normalization":normalization,
        "square":{"source_word":list(square_word),"target":integral(square),"steps":steps},
        "integral_outer_IA":{"inner_generators":inner,"unit_pivots":pivots,"complement_rank":45,
            "statement":"Only the outer-IA kernel is an intrinsic integral lattice; no integral splitting of the full automorphism extension is assumed."},
        "source_differences":ds,"seed_content":1,"primitive_witness":{"source_index":1,"row":2,"column":0,"value":1},"content_samples":samples,
        "kernel_formula":"image(<F,F^(P^n)>) intersect outer_IA = n D_H(T); D_H(T)=span_Z{T-rho(h)T:h in the integral source linear group}",
        "claim_levels":{"finite_integral_algebra":"exact_external","displayed_family_classification":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_SECTION_PUSH_POWER_CLASSIFICATION.md",
        "scope":"Finite integral identities plus an ordinary whole-image kernel/content proof classify the displayed family by |n|. Matrix multiplication logs are not Hurwitz certificates or formal geometric proofs.",
        "not_claimed":["normalization of the full mapping-class factor subgroup by P","a classification of all sections or arbitrary factorwise lifts",
                       "arbitrary ambient section inequivalence","different underlying unsectioned fibrations","a complete Lean theorem or novelty"]}
    same(data,expected)
    return {"normalizer_words":3,"matrix_steps":sum(len(r["steps"]) for r in normalization)+len(steps),"integral_IA_rank":45,"primitive_content":1}


if __name__ == "__main__":
    print("PASS independent integral section-push audit:",verify(json.loads((ROOT/"search/matsumoto_section_power.json").read_text())))
    print("Scope: finite integral data; full-kernel and geometric classification remain ordinary proofs.")
