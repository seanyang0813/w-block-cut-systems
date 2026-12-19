#!/usr/bin/env python3
"""Independent stdlib Artin replayer. No project or generator imports.

Checks all states, pair and total products, flags and source-locked endpoints.
The permitted operation set contains only elementary forward/inverse moves.
"""

from functools import lru_cache
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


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


def conj(a, b):
    return reduce_word(a + b + inverse(a))


def word(data):
    if not isinstance(data, list) or any(type(a) is not int or not 1 <= abs(a) <= 5 for a in data):
        raise ValueError("invalid B_6 word")
    value = tuple(data)
    if value != reduce_word(value):
        raise ValueError("word is not freely reduced")
    return value


def state(data):
    if not isinstance(data, list) or len(data) != 16:
        raise ValueError("expected 16-factor state")
    return tuple(word(x) for x in data)


@lru_cache(maxsize=16384)
def artin(value):
    # Right-multiply the signed Artin generators; only two images change.
    images = [(i,) for i in range(1, 7)]
    for letter in value:
        i = abs(letter) - 1
        a, b = images[i:i+2]
        images[i:i+2] = ([conj(a, b), a] if letter > 0 else [b, conj(inverse(b), a)])
    return tuple(images)


def product(factors):
    return reduce_word(a for f in factors for a in f)


def equal_states(left, right):
    return len(left) == len(right) and all(artin(a) == artin(b) for a, b in zip(left, right))


def endpoints(n):
    # Reconstruct source words independently, rather than trusting JSON labels.
    b0 = conj((1,2,3,4), (5,))
    b1 = conj((1,1,2,3), (4,))
    b2 = conj((2,1,1,2), (3,))
    f = (b0, b1, b2, (2,1)*6) * 2
    q = (1,2,3,4,5)*2
    p = tuple(conj(q, x) for x in f)
    dn = (4,3)*(6*abs(n))
    if n < 0:
        dn = inverse(dn)
    return tuple(conj(dn, x) for x in f) + p, f + p


def replay(data):
    if data.get("schema") != "huang-hurwitz/factorization-certificate/v1":
        raise ValueError("unknown schema")
    group = data.get("group", {})
    if group.get("kind") != "artin_braid" or type(group.get("strands")) is not int or group["strands"] != 6:
        raise ValueError("incorrect group")
    if data.get("identity_claim") is not False:
        raise ValueError("raw B_6 total product is not identity")
    n = data.get("metadata", {}).get("n")
    if type(n) is not int:
        raise ValueError("invalid exponent")
    initial, target = endpoints(n)
    current = state(data.get("initial"))
    if not equal_states(current, initial):
        raise ValueError("wrong initial endpoint")
    total = artin(product(current))
    steps = data.get("steps")
    if not isinstance(steps, list):
        raise ValueError("steps must be a list")
    for step in steps:
        if not isinstance(step, dict) or step.get("verified") is not True:
            raise ValueError("invalid checker flag or step")
        if step.get("invariant") != "equal_product":
            raise ValueError("unsupported product claim")
        if not equal_states(current, state(step.get("before"))):
            raise ValueError("before state mismatch")
        i = step.get("index")
        if type(i) is not int or not 0 <= i < len(current) - 1:
            raise ValueError("invalid Hurwitz position")
        a, b = current[i:i+2]
        if step.get("kind") == "forward_hurwitz":
            pair = (conj(a, b), a)
        elif step.get("kind") == "inverse_hurwitz":
            pair = (b, conj(inverse(b), a))
        else:
            raise ValueError("unsupported operation")
        if artin(product(pair)) != artin(reduce_word(a+b)):
            raise ValueError("local product changed")
        after = current[:i] + pair + current[i+2:]
        if not equal_states(after, state(step.get("after"))):
            raise ValueError("after state mismatch")
        if any(artin(word(step.get(k))) != total for k in ("product_before", "product_after")):
            raise ValueError("recorded product mismatch")
        if artin(product(after)) != total:
            raise ValueError("total product changed")
        current = after
    if not equal_states(current, state(data.get("final"))) or not equal_states(current, target):
        raise ValueError("wrong final endpoint")
    return len(steps)


def main():
    paths = [Path(p) for p in sys.argv[1:]] or sorted((ROOT / "certificates").glob("matsumoto_absorption_*.json"))
    if not paths:
        raise SystemExit("no absorption certificates found")
    for path in paths:
        count = replay(json.loads(path.read_text()))
        print(f"PASS {path.name}: {count} elementary moves; all states, products and endpoints")


if __name__ == "__main__":
    main()
