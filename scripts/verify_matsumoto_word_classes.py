#!/usr/bin/env python3
"""Independent census/formula/source checker, with no model/generator imports.

Reuses arithmetic primitives from the independent graph checker. All 2,555
action rows are rebuilt from closed free-word formulas, not the normalizer.
Actual source equalities use fresh flipper and homology application code.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import groupby, product
import hashlib
import json
from pathlib import Path
import runpy
import sys

import flipper

ROOT = Path(__file__).resolve().parents[1]
HELPERS = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_graph.py"))
reduce_word,inverse,conjugate,decode,homology,artin,IDENTITY = (
    HELPERS[name] for name in ("reduce_word","inverse","conjugate","decode","homology","artin","IDENTITY")
)


def same(value,expected):
    if type(value) is not type(expected):
        raise ValueError("incorrect value type")
    if isinstance(expected,dict):
        if set(value) != set(expected):
            raise ValueError("incorrect object fields")
        for key in expected:
            same(value[key],expected[key])
    elif isinstance(expected,list):
        if len(value) != len(expected):
            raise ValueError("incorrect list length")
        for a,b in zip(value,expected):
            same(a,b)
    elif value != expected:
        raise ValueError("incorrect recorded value")


def split(word):
    left,right = 0,len(word)
    lp,rp = 0,0
    while left < right and abs(word[left]) == 1:
        lp += word[left]
        left += 1
    while right > left and abs(word[right-1]) == 1:
        rp += word[right-1]
        right -= 1
    return lp,word[left:right],rp


def expected_action(middle,k):
    # Distinct derivation: runs in a b,d middle word remain alternating.
    z = (1,2)*k if k >= 0 else (-2,-1)*(-k)
    rows = []
    for key,run in groupby(middle,key=abs):
        w = tuple(run)
        if key == 2:
            rows.append({"kind":"ad","a_power":0,"word":[a//2 for a in w]})
        else:
            expanded = reduce_word(inverse(z)+w+z)
            rows.append({"kind":"bc","a_power":0,"word":list(expanded)})
    return {"syllables":rows,"j_parity":0}


def verify_table(data):
    if data.get("schema") != "huang-hurwitz/matsumoto-word-classes/v1":
        raise ValueError("unknown word-class schema")
    same(data.get('claim_levels'),{'finite_partition_and_actions':'exact_external',
                                 'all_word_classification':'exact_external'})
    same(data.get('proof_reference'),'reports/MATSUMOTO_WORD_CLASSIFICATION_AUDIT.md')
    same(data.get("enumeration"),{"alphabet":[-2,-1,1,2],"max_length":6,"inputs":1457,
                                "pruning":"only adjacent inverse exclusions for reduced input words","state_cap":None})
    words = [w for n in range(7) for w in product((-2,-1,1,2),repeat=n) if all(a != -b for a,b in zip(w,w[1:]))]
    rows = data.get("rows")
    if not isinstance(rows,list) or len(rows) != len(words):
        raise ValueError("incorrect census size")
    classes,middles = defaultdict(list),set()
    for i,(row,w) in enumerate(zip(rows,words)):
        lp,m,rp = split(w)
        key = min(m,inverse(m))
        kind = "empty" if not m else "pure" if all(abs(a)==2 for a in m) else "mixed"
        same(row,{"word":list(w),"left_b_power":lp,"middle":list(m),"right_b_power":rp,
                  "fingerprint":list(key),"stratum":kind})
        classes[key].append(i)
        middles.add(m)
    expected_classes = [{"fingerprint":list(k),"members":classes[k]} for k in sorted(classes)]
    same(data.get("classes"),expected_classes)
    same(data.get("counts"),{"inputs":1457,"classes":183,"empty_classes":1,"pure_classes":6,"mixed_classes":176})
    same(data.get("class_count_formula"),"1 + (3^n - (-1)^n)/4, for reduced input length at most n")
    action = data.get("normalizer_action_grid")
    expected_rows = [(m,k) for m in sorted(middles) for k in range(-3,4)]
    if not isinstance(action,list) or len(action) != len(expected_rows):
        raise ValueError("incorrect normalizer grid size")
    for row,(m,k) in zip(action,expected_rows):
        nf = expected_action(m,k)
        pure = all(abs(a)==2 for a in m)
        inside = all(s["kind"] == "ad" or all(abs(a)==1 for a in s["word"]) for s in nf["syllables"])
        if inside != (pure or k==0):
            raise ValueError("independent action formula falsifies rigidity")
        same(row,{"middle":list(m),"power":k,"normal_form":nf,"lies_in_bd":inside})
    return len(words),len(classes),len(action)


def vec(matrix,v):
    return tuple(sum(matrix[i][k]*v[k] for k in range(4)) for i in range(4))


def plucker(plane):
    a,b = plane
    return tuple(a[i]*b[j]-a[j]*b[i] for i in range(4) for j in range(i+1,4))


def verify_normalizer(data):
    if data.get("schema") != "huang-hurwitz/matsumoto-word-normalizer/v1":
        raise ValueError("unknown normalizer schema")
    same(data.get('claim_levels'),{'finite_equalities_and_planes':'exact_external',
                                 'all_word_normalizer_gate':'exact_external'})
    same(data.get('proof_reference'),'reports/MATSUMOTO_WORD_CLASSIFICATION_AUDIT.md')
    a = conjugate((1,2,3,4),(5,))
    b1 = conjugate((1,1,2,3),(4,))
    b = conjugate((2,1,1,2),(3,))
    c,d = (2,1)*6,(4,3)*6
    j = reduce_word(a+b1+b+c)
    s,p0,iota = (3,),(1,5),(1,2,3,4,5,5,4,3,2,1)
    z = reduce_word(b+c)
    same(data.get("source_words"),{"s":list(s),"p0":list(p0),"iota":list(iota)})
    expected = [("s_fixes_a",conjugate(s,a),a),
                ("s_on_b",conjugate(s,b),conjugate(inverse(z),b)),
                ("s_on_c",conjugate(s,c),conjugate(inverse(z),c)),
                ("s_fixes_d",conjugate(s,d),d),
                ("s_fixes_j",conjugate(s,j),j),
                ("s_kernel_relation",reduce_word(s+inverse(p0)*2),inverse(z)),
                ("p0_fixes_b",conjugate(p0,b),b),
                ("p0_fixes_c",conjugate(p0,c),c)]
    registry = data.get("action_registry",{})
    if registry.get("version") != "matsumoto-closed-action/v1":
        raise ValueError("unknown source action registry")
    surface = flipper.load("SB_6")
    chain = [surface.mapping_class(f"s_{i}").inverse() for i in range(5)]
    @lru_cache(maxsize=256)
    def closed(w):
        value = surface.triangulation.id_encoding()
        for x in w:
            value = value*chain[abs(x)-1]**(1 if x > 0 else -1)
        return tuple(value.identify()),homology(w)
    rows = registry.get("relations")
    if not isinstance(rows,list) or len(rows) != len(expected):
        raise ValueError("incorrect relation inventory")
    for row,(name,left,right) in zip(rows,expected):
        same(row,{"name":name,"left":list(left),"right":list(right),"closed_equal":True})
        if closed(left) != closed(right):
            raise ValueError("source equality failed in actual closed representation")
    plane = ((-1,0,1,0),(0,0,0,1))
    rows = data.get("plane_rows")
    if not isinstance(rows,list) or len(rows) != 11:
        raise ValueError("incorrect plane table size")
    for row,k in zip(rows,range(-5,6)):
        pword = p0*k if k >= 0 else inverse(p0)*(-k)
        selected = tuple(vec(homology(pword),v) for v in plane)
        witness = None
        if k%2==0:
            m = k//2
            bw = b*m if m >= 0 else inverse(b)*(-m)
            witness = tuple(vec(homology(bw),v) for v in plane)
            if plucker(selected) != plucker(witness):
                raise ValueError("integer even-plane witness failed")
        same(row,{"k":k,"plane_basis":[list(v) for v in selected],
                  "required_L_second_column_from_proof":[k,1],
                  "orbit_parity_from_ordinary_proof":k%2==0,
                  "B_witness_exponent":k//2 if k%2==0 else None,
                  "B_witness_plane":[list(v) for v in witness] if witness is not None else None})
    ref = data.get("source_C_certificate",{})
    if ref.get("path") != "certificates/matsumoto_stabilizer_t3.json":
        raise ValueError("unknown action certificate")
    path = ROOT/ref["path"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != ref.get("sha256"):
        raise ValueError("action certificate hash mismatch")
    same(ref.get("inverse_positions"),[6,2,2,6])
    cert = json.loads(path.read_text())
    group = cert.get("group",{})
    if (cert.get("schema")!="huang-hurwitz/factorization-certificate/v1" or
            group.get("kind")!="artin_braid" or type(group.get("strands")) is not int or group["strands"]!=6):
        raise ValueError("incorrect C certificate schema or group")
    f = (a,b1,b,c)*2
    current = f
    total = artin(reduce_word(x for g in f for x in g))
    if total != artin((1,2,3,4,5)*6) or cert.get("identity_claim") is not False:
        raise ValueError("C certificate raw product mismatch")
    def parse_state(value):
        if not isinstance(value,list) or len(value)!=8:
            raise ValueError("expected eight factors")
        parsed=tuple(decode(g,5) for g in value)
        if any(reduce_word(g)!=g for g in parsed):
            raise ValueError("raw braid state is not freely reduced")
        return parsed
    def equal_states(x,y):
        return all(artin(a)==artin(b) for a,b in zip(x,y))
    if not equal_states(parse_state(cert.get("initial")),f):
        raise ValueError("incorrect C certificate source")
    steps = cert.get("steps")
    if not isinstance(steps,list) or len(steps)!=4:
        raise ValueError("expected four elementary steps")
    for step,index in zip(steps,(6,2,2,6)):
        if (step.get("kind")!="inverse_hurwitz" or type(step.get("index")) is not int or step["index"]!=index
                or step.get("verified") is not True or step.get("invariant")!="equal_product"):
            raise ValueError("incorrect C certificate step")
        if not equal_states(parse_state(step.get("before")),current):
            raise ValueError("C before state mismatch")
        x,y=current[index:index+2]
        pair=(y,conjugate(inverse(y),x))
        if artin(reduce_word(x+y))!=artin(reduce_word(pair[0]+pair[1])):
            raise ValueError("C local product changed")
        after=current[:index]+pair+current[index+2:]
        if not equal_states(parse_state(step.get("after")),after):
            raise ValueError("C after state mismatch")
        if (artin(reduce_word(x for g in after for x in g))!=total or
                any(artin(decode(step.get(key),5))!=total for key in ("product_before","product_after"))):
            raise ValueError("C product mismatch")
        current=after
    target=tuple(conjugate(s,g) for g in f)
    if not equal_states(current,target) or not equal_states(current,parse_state(cert.get("final"))):
        raise ValueError("C endpoint mismatch")
    return len(expected),len(rows)


def main():
    table=json.loads((ROOT/"search/matsumoto_word_classes.json").read_text())
    normalizer=json.loads((ROOT/"search/matsumoto_word_normalizer.json").read_text())
    words,classes,actions=verify_table(table)
    verify_normalizer(normalizer)
    print(f"PASS {words} fingerprints, {classes} classes, {actions} action rows, source equalities and four-move replay")
    print("Scope: finite audit; whole-ambient necessity and section interpretation remain ordinary proofs")


if __name__=="__main__":
    main()
