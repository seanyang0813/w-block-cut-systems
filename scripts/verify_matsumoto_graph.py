#!/usr/bin/env python3
"""Independent normal-form calibration via fresh flipper and integer matrices.

No project/generator imports and no normalization algorithm is imported.
Checks canonical shape and evaluates source and claimed representatives
in the actual closed group. Same external flipper library as the generator.
The all-word embedding and involution proofs remain ordinary mathematics.
"""

from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

import flipper

ROOT = Path(__file__).resolve().parents[1]
ALPHABET = (-5,-4,-3,-2,-1,1,2,3,4,5)


def reduce_word(word):
    result = []
    for a in word:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return tuple(result)


def inverse(word):
    return tuple(-a for a in reversed(word))


def conjugate(g,x):
    return reduce_word(g+x+inverse(g))


def decode(value, rank):
    if not isinstance(value,list) or any(type(a) is not int or not 1 <= abs(a) <= rank for a in value):
        raise ValueError("malformed signed word")
    return tuple(value)


def normal_rep(value, bound):
    if not isinstance(value,dict) or set(value) != {"syllables","j_parity"}:
        raise ValueError("malformed normal form")
    parity = value["j_parity"]
    if type(parity) is not int or parity not in (0,1) or not isinstance(value["syllables"],list):
        raise ValueError("malformed parity or syllables")
    key, result, weight, in_h = [], [], parity, True
    previous = None
    for s in value["syllables"]:
        if not isinstance(s,dict) or set(s) != {"kind","a_power","word"}:
            raise ValueError("malformed syllable")
        kind, exponent = s["kind"], s["a_power"]
        w = decode(s["word"],2)
        if kind not in ("bc","ad") or previous == kind or type(exponent) is not int or reduce_word(w) != w:
            raise ValueError("noncanonical syllable")
        if kind == "bc" and (exponent or not w):
            raise ValueError("invalid free-factor syllable")
        if kind == "ad" and not exponent and not w:
            raise ValueError("identity syllable")
        weight += abs(exponent)+len(w)
        if weight > bound:
            raise ValueError("claimed normal form exceeds the input weight")
        key.append((kind,exponent,w))
        previous = kind
        if kind == "bc":
            result.extend((1 if a > 0 else -1)*(abs(a)+1) for a in w)
        else:
            result.extend((1 if exponent > 0 else -1,) * abs(exponent))
            in_h = in_h and not w
            for a in w:
                sign = 1 if a > 0 else -1
                result.extend((sign*4,) if abs(a) == 1 else (5,sign*4,-5))
    if parity:
        result.append(5)
    return tuple(result),(parity,tuple(key)),in_h


IDENTITY = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))


def matmul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(4)) for j in range(4)) for i in range(4))


def homology(word):
    basis = ((1,0,0,0),(0,1,0,0),(-1,0,1,0),(0,0,0,1),(0,0,-1,0))
    omega = ((0,1,0,0),(-1,0,0,0),(0,0,0,1),(0,0,-1,0))
    answer = IDENTITY
    for a in word:
        v = basis[abs(a)-1]
        f = tuple(sum(v[q]*omega[q][j] for q in range(4)) for j in range(4))
        t = tuple(tuple(int(i == j)+(1 if a > 0 else -1)*v[i]*f[j] for j in range(4)) for i in range(4))
        answer = matmul(answer,t)
    return answer


def artin(word):
    images = [(i,) for i in range(1,7)]
    for a in word:
        i = abs(a)-1
        x,y = images[i:i+2]
        images[i:i+2] = ([conjugate(x,y),x] if a > 0 else [y,conjugate(inverse(y),x)])
    return tuple(images)


def verify(data):
    if not isinstance(data,dict) or data.get("schema") != "huang-hurwitz/matsumoto-graph-calibration/v1":
        raise ValueError("unknown graph schema")
    a = conjugate((1,2,3,4),(5,))
    b1 = conjugate((1,1,2,3),(4,))
    b = conjugate((2,1,1,2),(3,))
    c,d = (2,1)*6,(4,3)*6
    j = reduce_word(a+b1+b+c)
    sources = (a,b,c,d,j)
    actual_sources = data.get("source_generators_abcdj")
    if not isinstance(actual_sources,list) or len(actual_sources) != 5 or tuple(decode(v,5) for v in actual_sources) != sources:
        raise ValueError("incorrect source generators")
    enumeration = data.get("enumeration",{})
    if (enumeration.get("alphabet") != list(ALPHABET) or any(type(x) is not int for x in enumeration["alphabet"])
            or type(enumeration.get("max_length")) is not int or enumeration["max_length"] != 3
            or type(enumeration.get("input_count")) is not int or enumeration["input_count"] != 1111
            or enumeration.get("pruning") != "none" or enumeration.get("state_cap") is not None):
        raise ValueError("incorrect enumeration scope")
    surface = flipper.load("SB_6")
    chain = [surface.mapping_class(f"s_{i}").inverse() for i in range(5)]
    sphere_sources, matrices = {}, {}
    for index,g in enumerate(sources,1):
        sphere = surface.triangulation.id_encoding()
        for x in g:
            sphere = sphere * chain[abs(x)-1]**(1 if x > 0 else -1)
        sphere_sources[index],sphere_sources[-index] = sphere,sphere.inverse()
        matrices[index],matrices[-index] = homology(g),homology(inverse(g))

    @lru_cache(maxsize=None)
    def closed(word):
        sphere, matrix = surface.triangulation.id_encoding(),IDENTITY
        for x in word:
            sphere = sphere*sphere_sources[x]
            matrix = matmul(matrix,matrices[x])
        return tuple(sphere.identify()),matrix

    inputs = [w for n in range(4) for w in product(ALPHABET,repeat=n)]
    rows = data.get("rows")
    if not isinstance(rows,list) or len(rows) != len(inputs):
        raise ValueError("incorrect word table size")
    by_nf, by_closed = {},{}
    for row, word in zip(rows,inputs):
        if not isinstance(row,dict) or decode(row.get("word"),5) != word or row.get("closed_equal") is not True:
            raise ValueError("invalid input row")
        rep,key,in_h = normal_rep(row.get("normal_form"),len(word))
        actual = closed(word)
        if closed(rep) != actual:
            raise ValueError("normal form fails actual closed equality")
        commutes = closed(word+(5,)) == closed((5,)+word)
        if type(row.get("centralizes_j")) is not bool or row["centralizes_j"] != commutes or in_h != commutes:
            raise ValueError("incorrect centralizer row")
        if by_nf.setdefault(key,actual) != actual or by_closed.setdefault(actual,key) != key:
            raise ValueError("normal form collision")
    if (type(data.get("distinct_normal_forms")) is not int or data["distinct_normal_forms"] != len(by_nf)
            or type(data.get("distinct_actual_closed_states")) is not int or data["distinct_actual_closed_states"] != len(by_closed)):
        raise ValueError("incorrect state counts")
    involutions = data.get("involutions")
    conjugators = [g for n in range(3) for g in product(ALPHABET,repeat=n)]
    if not isinstance(involutions,list) or len(involutions) != len(conjugators):
        raise ValueError("incorrect involution table size")
    for row,g in zip(involutions,conjugators):
        w = g+(5,)+inverse(g)
        if decode(row.get("g"),5) != g or decode(row.get("involution"),5) != w or row.get("closed_equal") is not True:
            raise ValueError("invalid involution input")
        h,_,_ = normal_rep(row.get("conjugator"),len(g))
        if closed(w) != closed(h+(5,)+inverse(h)):
            raise ValueError("invalid involution conjugator")
    identity = closed(())
    expected_controls = [("j_squared",(5,5)),("j_c_commutator",(5,3,-5,-3))]
    controls = data.get("boundary_controls")
    if not isinstance(controls,list) or len(controls) != 2:
        raise ValueError("incorrect boundary controls")
    for row,(name,word) in zip(controls,expected_controls):
        if row.get("name") != name or decode(row.get("word"),5) != word or row.get("closed_identity") is not True or row.get("raw_B6_identity") is not False:
            raise ValueError("malformed boundary control")
        raw = reduce_word(a for x in word for a in (sources[abs(x)-1] if x > 0 else inverse(sources[abs(x)-1])))
        if closed(word) != identity or artin(raw) == tuple((i,) for i in range(1,7)):
            raise ValueError("incorrect closed/raw distinction")
    control = data.get("zero_homology_control",{})
    w = (4,2,4,-2,-4,2,-4,-2)
    if (decode(control.get("word"),5) != w or control.get("closed_nonidentity") is not True
            or control.get("homology_identity") is not True or closed(w) == identity or closed(w)[1] != IDENTITY):
        raise ValueError("zero homology control failed")
    return len(rows),len(by_nf),len(involutions)


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT/"search/matsumoto_graph_calibration.json"
    words,states,involutions = verify(json.loads(path.read_text()))
    print(f"PASS {words} inputs, {states} actual closed states, {involutions} involutions and boundary controls")
    print("Scope: finite calibration; embedding and all-conjugator theorems remain ordinary proofs")


if __name__ == "__main__":
    main()
