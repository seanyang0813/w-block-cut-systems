#!/usr/bin/env python3
"""Independent checker: closed binomial formula, chain substitution and flipper.

No project/generator imports. Uses the same external flipper library through
a fresh adapter for negative controls only. It does not prove the infinite
group intersection, Johnson-depth bound or geometric claims in the report.
"""

import json
from math import comb, gcd
from pathlib import Path
import sys

import flipper

ROOT = Path(__file__).resolve().parents[1]


def reduced(letters):
    result = []
    for a in letters:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return tuple(result)


def inv(word):
    return tuple(-a for a in reversed(word))


def conjugate(g, a):
    return reduced(g+a+inv(g))


def decode_word(data, generators):
    if not isinstance(data, list) or any(type(a) is not int or not 1 <= abs(a) <= generators for a in data):
        raise ValueError("malformed signed word")
    result = tuple(data)
    if reduced(result) != result:
        raise ValueError("word is not freely reduced")
    return result


def homology(word):
    basis = ((1,0,0,0), (0,1,0,0), (-1,0,1,0), (0,0,0,1), (0,0,-1,0))
    omega = ((0,1,0,0), (-1,0,0,0), (0,0,0,1), (0,0,-1,0))
    result = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    for a in word:
        v = basis[abs(a)-1]
        form = tuple(sum(v[j]*omega[j][i] for j in range(4)) for i in range(4))
        transvection = tuple(tuple(int(i == j)+(1 if a > 0 else -1)*v[i]*form[j]
                                  for j in range(4)) for i in range(4))
        result = tuple(tuple(sum(result[i][q]*transvection[q][j] for q in range(4))
                             for j in range(4)) for i in range(4))
    return result


def tensor(rows, degree):
    if not isinstance(rows, list):
        raise ValueError("tensor must be a list")
    result = {}
    for row in rows:
        key, value = row.get("indices"), row.get("coefficient")
        if not isinstance(key, list) or len(key) != degree or any(type(i) is not int or i < 0 for i in key):
            raise ValueError("malformed tensor indices")
        if type(value) is not int or value == 0 or tuple(key) in result:
            raise ValueError("malformed or duplicate tensor coefficient")
        result[tuple(key)] = value
    return result


def verify(data):
    if data.get("schema") != "huang-hurwitz/matsumoto-nilpotent/v1":
        raise ValueError("unknown nilpotent audit schema")
    b = conjugate((2,1,1,2), (3,))
    d = (4,3)*6
    e = conjugate(b, d)
    j = reduced(conjugate((1,2,3,4),(5,))+conjugate((1,1,2,3),(4,))+b+(2,1)*6)
    if data.get("source_words") != {"b": list(b), "d": list(d), "e": list(e), "J": list(j)}:
        raise ValueError("incorrect source words")
    for value in data["source_words"].values():
        decode_word(value, 5)
    identity = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    if homology(d) != identity or homology(e) != identity:
        raise ValueError("source Torelli homology check failed")
    rows = data.get("rows")
    if not isinstance(rows, list) or len(rows) != 6:
        raise ValueError("expected six audited degrees")
    u, formal = d, (1,)
    for k, row in enumerate(rows, 1):
        if type(row.get("k")) is not int or row["k"] != k:
            raise ValueError("incorrect degree")
        expected = {(1,)*j+(0,)+(1,)*(k-j-1): (-1)**j*comb(k-1,j) for j in range(k)}
        if tensor(row.get("leading_tensor"), k) != expected:
            raise ValueError("leading tensor disagrees with the independent binomial formula")
        difference = dict(expected)
        for key, value in expected.items():
            shifted = tuple(a+1 for a in key)
            difference[shifted] = difference.get(shifted, 0)-value
        difference = {key: value for key, value in difference.items() if value}
        if tensor(row.get("R_difference_tensor"), k) != difference:
            raise ValueError("incorrect R-difference tensor")
        if type(row.get("difference_content")) is not int or row["difference_content"] != gcd(*difference.values()) or gcd(*difference.values()) != 1:
            raise ValueError("incorrect primitive content")
        coordinate = row.get("witness_coordinate")
        if (coordinate != [0]+[1]*(k-1) or any(type(x) is not int for x in coordinate)
                or type(row.get("witness_coefficient")) is not int or row["witness_coefficient"] != 1):
            raise ValueError("incorrect primitive coordinate")
        if decode_word(row.get("formal_free_word_xy"), 2) != formal or decode_word(row.get("raw_braid_word"), 5) != u:
            raise ValueError("incorrect commutator word")
        if homology(u) != identity:
            raise ValueError("tower word has nontrivial homology")
        if row.get("lower_positive_degrees_zero") is not True or row.get("homology_identity") is not True:
            raise ValueError("invalid checker flag")
        if type(row.get("surface_Johnson_bound_from_ordinary_proof")) is not int or row["surface_Johnson_bound_from_ordinary_proof"] != 2*k:
            raise ValueError("incorrect recorded Johnson-bound formula")
        if row.get("powers") != [{"n": n, "scaled_content": abs(n)} for n in range(-3,4)]:
            raise ValueError("incorrect scale arithmetic")
        if any(type(p["n"]) is not int or type(p["scaled_content"]) is not int for p in row["powers"]):
            raise ValueError("malformed scale arithmetic")
        formal = reduced(formal+(2,)+inv(formal)+(-2,))
        u = reduced(u+e+inv(u)+inv(e))
    surface = flipper.load("SB_6")
    generators = [surface.mapping_class(f"s_{i}").inverse() for i in range(5)]
    def sphere(word):
        result = surface.triangulation.id_encoding()
        for a in word:
            result = result*generators[abs(a)-1]**(1 if a > 0 else -1)
        return result
    if not sphere(j*2).is_identity():
        raise ValueError("source full-twist capping calibration failed")
    u2 = reduced(d+e+inv(d)+inv(e))
    if sphere(u2).is_identity() or sphere(reduced(u2+j+inv(u2)+inv(j))).is_identity():
        raise ValueError("closed negative control failed")
    if data.get("closed_negative_control") != {"v2_nonidentity": True, "v2_does_not_commute_with_J": True}:
        raise ValueError("incorrect negative-control flags")
    if any(value is not True for value in data["closed_negative_control"].values()):
        raise ValueError("malformed negative-control flags")
    return len(rows)


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "search/matsumoto_nilpotent.json"
    count = verify(json.loads(path.read_text()))
    print(f"PASS {count} Magnus leading tensors, exact words, integer contents and closed negative controls")
    print("Scope: finite algebra; no independent proof of the all-degree subgroup/geometry arguments")


if __name__ == "__main__":
    main()
