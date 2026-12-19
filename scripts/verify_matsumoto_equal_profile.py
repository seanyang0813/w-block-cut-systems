#!/usr/bin/env python3
"""Independent finite checker: closed binomial formulas and tuple Artin action.

No project/generator imports. The external flipper library is used through
a fresh adapter for one closed negative control. Infinite subgroup-image
and geometric conclusions remain ordinary proofs, not consequences of
merely trusting labels in this file or its input.
"""

from functools import lru_cache
import json
from pathlib import Path
import sys

import flipper

ROOT = Path(__file__).resolve().parents[1]


def reduce_word(letters):
    result = []
    for a in letters:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return tuple(result)


def inverse(word):
    return tuple(-a for a in reversed(word))


def conjugate(g, word):
    return reduce_word(g+word+inverse(g))


def integer(value):
    if type(value) is not int:
        raise ValueError("expected an integer")
    return value


def decode_word(value, rank=5):
    if not isinstance(value, list) or any(type(a) is not int or not 1 <= abs(a) <= rank for a in value):
        raise ValueError("malformed signed word")
    result = tuple(value)
    if reduce_word(result) != result:
        raise ValueError("word is not freely reduced")
    return result


def tensor(value, degree):
    if not isinstance(value, list):
        raise ValueError("expected tensor rows")
    result = {}
    for row in value:
        if not isinstance(row, dict):
            raise ValueError("malformed tensor row")
        indices, coefficient = row.get("indices"), row.get("coefficient")
        if not isinstance(indices, list) or len(indices) != degree or any(type(i) is not int or i < 0 for i in indices):
            raise ValueError("malformed tensor indices")
        if type(coefficient) is not int or coefficient == 0 or tuple(indices) in result:
            raise ValueError("malformed or duplicate tensor coefficient")
        result[tuple(indices)] = coefficient
    return result


@lru_cache(maxsize=256)
def artin(word):
    images = [(i,) for i in range(1, 7)]
    for a in word:
        i = abs(a)-1
        x, y = images[i:i+2]
        images[i:i+2] = ([conjugate(x,y), x] if a > 0 else
                         [y, conjugate(inverse(y),x)])
    return tuple(images)


def homology(word):
    basis = ((1,0,0,0), (0,1,0,0), (-1,0,1,0), (0,0,0,1), (0,0,-1,0))
    omega = ((0,1,0,0), (-1,0,0,0), (0,0,0,1), (0,0,-1,0))
    result = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    for a in word:
        v = basis[abs(a)-1]
        form = tuple(sum(v[q]*omega[q][j] for q in range(4)) for j in range(4))
        transvection = tuple(tuple(int(i == j)+(1 if a > 0 else -1)*v[i]*form[j]
                                  for j in range(4)) for i in range(4))
        result = tuple(tuple(sum(result[i][q]*transvection[q][j] for q in range(4))
                             for j in range(4)) for i in range(4))
    return result


def formula(power, q, prime):
    # Separate implementation: (1+X)^power and leading [x,y]^q.
    first = {(0,): power} if power else {}
    second = {(0,0): power*(power-1)//2, (0,1): q, (1,0): -q}
    second = {key: coefficient for key, coefficient in second.items() if coefficient}
    modular = {key: coefficient % prime for key, coefficient in second.items() if coefficient % prime}
    difference = dict(modular)
    for key, coefficient in modular.items():
        shifted = tuple(i+1 for i in key)
        difference[shifted] = difference.get(shifted, 0)-coefficient
    difference = {key: coefficient % prime for key, coefficient in difference.items() if coefficient % prime}
    return first, second, modular, difference


def verify(data):
    if not isinstance(data, dict) or data.get("schema") != "huang-hurwitz/matsumoto-equal-profile/v1":
        raise ValueError("unknown equal-profile schema")
    if integer(data.get("coefficient_prime")) != 3:
        raise ValueError("expected coefficient prime 3")
    b = conjugate((2,1,1,2), (3,))
    d = (4,3)*6
    e = conjugate(b, d)
    expected_sources = {"b": b, "d": d, "e": e}
    source = data.get("source_words")
    if not isinstance(source, dict) or set(source) != set(expected_sources):
        raise ValueError("incorrect source keys")
    if any(decode_word(source[key]) != word for key, word in expected_sources.items()):
        raise ValueError("incorrect source words")
    f = (conjugate((1,2,3,4),(5,)), conjugate((1,1,2,3),(4,)), b, (2,1)*6)*2
    commutator = reduce_word(d+e+inverse(d)+inverse(e))
    rows = data.get("rows")
    if not isinstance(rows, list) or len(rows) != 2:
        raise ValueError("expected two concrete words")
    identity = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    full_product = artin((1,2,3,4,5)*12)
    for q, row in enumerate(rows):
        if not isinstance(row, dict) or integer(row.get("commutator_power")) != q:
            raise ValueError("incorrect commutator power")
        formal = reduce_word((1,1,1)+(1,2,-1,-2)*q)
        u = reduce_word(d*3+commutator*q)
        if decode_word(row.get("formal_free_word_xy"), 2) != formal or decode_word(row.get("raw_braid_word")) != u:
            raise ValueError("incorrect representative word")
        first, second, modular, diff = formula(3,q,3)
        if tensor(row.get("integer_degree_one"),1) != first or tensor(row.get("integer_degree_two"),2) != second:
            raise ValueError("incorrect integral tensors")
        if tensor(row.get("mod3_degree_two"),2) != modular or tensor(row.get("mod3_R_difference"),2) != diff:
            raise ValueError("incorrect mod-3 tensors")
        if row.get("Mess_polynomial_from_ordinary_proof") != [3] or any(type(a) is not int for a in row["Mess_polynomial_from_ordinary_proof"]):
            raise ValueError("incorrect recorded polynomial")
        factors = row.get("factorization")
        if not isinstance(factors, list) or len(factors) != 16:
            raise ValueError("expected sixteen factors")
        expected_factors = f+tuple(conjugate(u,a) for a in f)
        parsed = tuple(decode_word(a) for a in factors)
        if parsed != expected_factors or artin(reduce_word(a for factor in parsed for a in factor)) != full_product:
            raise ValueError("incorrect factorization or total product")
        if homology(u) != identity or row.get("homology_identity") is not True or row.get("raw_product_Delta4") is not True:
            raise ValueError("incorrect representation or checker flag")
    grid = data.get("arithmetic_grid")
    parameters = [(p,n,q) for p in (3,5,7) for n in (-2*p,-p,p,2*p) for q in (1,p-1,p,p+1)]
    if not isinstance(grid, list) or len(grid) != len(parameters):
        raise ValueError("incorrect arithmetic grid size")
    for row, (p,n,q) in zip(grid, parameters):
        if not isinstance(row, dict) or tuple(integer(row.get(key)) for key in ("prime","power","commutator_power")) != (p,n,q):
            raise ValueError("incorrect grid parameters")
        first, _, modular, difference = formula(n,q,p)
        if (tensor(row.get("integer_degree_one"),1) != first or
                tensor(row.get("mod_p_degree_two"),2) != modular or
                tensor(row.get("mod_p_R_difference"),2) != difference):
            raise ValueError("grid tensor disagrees with binomial formula")
    surface = flipper.load("SB_6")
    generators = [surface.mapping_class(f"s_{i}").inverse() for i in range(5)]
    actual = surface.triangulation.id_encoding()
    for a in commutator:
        actual = actual * generators[abs(a)-1]**(1 if a > 0 else -1)
    if actual.is_identity():
        raise ValueError("actual closed negative control failed")
    control = data.get("closed_control")
    if not isinstance(control, dict) or set(control) != {"conjugator_difference_is_nontrivial_commutator"} or control["conjugator_difference_is_nontrivial_commutator"] is not True:
        raise ValueError("incorrect closed control")
    return len(rows)


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "search/matsumoto_equal_profile.json"
    count = verify(json.loads(path.read_text()))
    print(f"PASS {count} exact representatives, 48 arithmetic rows, raw products and closed control")
    print("Scope: finite algebra; exact subgroup image and inequivalence require the ordinary proof")


if __name__ == "__main__":
    main()
