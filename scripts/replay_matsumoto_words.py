#!/usr/bin/env python3
"""Independent replay of all elementary word-normalization operations.

Reuses only word/free-reduction primitives from the absorption replayer.
Local moves, recorded states and all products are checked as literal reduced
free words. Endpoint B_6 equalities use fresh SB_7 code plus exponent sum:
the seventh puncture and center are retained. No project model/generator
imports; shares external flipper, NOT an independently implemented flipper.
"""

import json
from functools import lru_cache
from pathlib import Path
import runpy
import sys

import flipper

ROOT = Path(__file__).resolve().parents[1]
PRIMITIVES = runpy.run_path(str(ROOT/"scripts/replay_matsumoto_absorption.py"))
word,state,artin,product,equal_states,conj,inverse,reduce_word = (
    PRIMITIVES[name] for name in ("word","state","artin","product","equal_states","conj","inverse","reduce_word")
)

SURFACE=flipper.load('SB_7')
CHAIN=tuple(SURFACE.mapping_class(f's_{i}').inverse() for i in range(5))


@lru_cache(maxsize=128)
def braid_key(value):
    result=SURFACE.triangulation.id_encoding()
    for letter in value:
        g=CHAIN[abs(letter)-1]
        result=result*(g if letter>0 else g.inverse())
    return sum(1 if x>0 else -1 for x in value),tuple(result.identify())


def equal_states(left,right):
    return len(left)==len(right) and all(a==b or braid_key(a)==braid_key(b) for a,b in zip(left,right))


def bd_word(value):
    if not isinstance(value,list) or any(type(a) is not int or abs(a) not in (1,2) for a in value):
        raise ValueError("malformed b,d word")
    result = tuple(value)
    if reduce_word(result) != result:
        raise ValueError("b,d input is not freely reduced")
    return result


def endpoints(metadata):
    u = bd_word(metadata.get("source_word_bd"))
    middle = list(u)
    while middle and abs(middle[0]) == 1:
        middle.pop(0)
    while middle and abs(middle[-1]) == 1:
        middle.pop()
    middle = tuple(middle)
    key = min(middle,inverse(middle))
    if bd_word(metadata.get("target_fingerprint_bd")) != key:
        raise ValueError("incorrect canonical target")
    b0 = conj((1,2,3,4),(5,))
    b1 = conj((1,1,2,3),(4,))
    b,d = conj((2,1,1,2),(3,)),(4,3)*6
    f = (b0,b1,b,(2,1)*6)*2
    def expand(w):
        return reduce_word(a for x in w for a in ((b if abs(x)==1 else d) if x>0 else inverse(b if abs(x)==1 else d)))
    return f+tuple(conj(expand(u),x) for x in f),f+tuple(conj(expand(key),x) for x in f)


def replay(data,*,endpoint_builder=endpoints):
    if not isinstance(data,dict) or data.get("schema") != "huang-hurwitz/factorization-certificate/v1":
        raise ValueError("unknown certificate schema")
    group = data.get("group",{})
    if (group.get("kind") != "disk_braid_sphere_exponent" or type(group.get("strands")) is not int
            or group["strands"] != 6 or group.get('surface')!='SB_7'):
        raise ValueError("expected raw B6")
    if data.get("identity_claim") is not False:
        raise ValueError("Delta^4 is not identity in raw B6")
    initial,target = endpoint_builder(data.get("metadata",{}))
    current = state(data.get("initial"))
    if current!=initial:
        raise ValueError("incorrect source endpoint")
    total = product(current)
    if braid_key(total) != braid_key((1,2,3,4,5)*12):
        raise ValueError("initial product is not Delta^4")
    steps = data.get("steps")
    if not isinstance(steps,list):
        raise ValueError("steps must be a list")
    for step in steps:
        if not isinstance(step,dict) or step.get("verified") is not True:
            raise ValueError("invalid step or verification flag")
        if current!=state(step.get("before")) or word(step.get("product_before")) != total:
            raise ValueError("before state or product mismatch")
        kind = step.get("kind")
        if kind == "global_conjugation":
            g = word(step.get("conjugator"))
            after = tuple(conj(g,x) for x in current)
            expected = conj(g,total)
            invariant = "conjugate_product"
        elif kind in ("forward_hurwitz","inverse_hurwitz"):
            i = step.get("index")
            if type(i) is not int or not 0 <= i < len(current)-1:
                raise ValueError("invalid elementary position")
            a,b = current[i:i+2]
            pair = (conj(a,b),a) if kind == "forward_hurwitz" else (b,conj(inverse(b),a))
            if product(pair) != reduce_word(a+b):
                raise ValueError("local product changed")
            after = current[:i]+pair+current[i+2:]
            expected,invariant = total,"equal_product"
        else:
            raise ValueError("unsupported operation")
        if step.get("invariant") != invariant:
            raise ValueError("incorrect product-preservation category")
        if after!=state(step.get("after")):
            raise ValueError("after state mismatch")
        actual = product(after)
        if actual != expected or word(step.get("product_after")) != actual:
            raise ValueError("after product mismatch")
        current,total = after,actual
    if current!=state(data.get("final")) or not equal_states(current,target):
        raise ValueError("incorrect final endpoint")
    return len(steps)


def main():
    paths = [Path(p) for p in sys.argv[1:]] or sorted((ROOT/"certificates").glob("matsumoto_word_*.json"))
    if not paths:
        raise SystemExit("no word-normalization certificates")
    for path in paths:
        count = replay(json.loads(path.read_text()))
        print(f"PASS {path.name}: {count} elementary/global operations, all states and products")


if __name__ == "__main__":
    main()
