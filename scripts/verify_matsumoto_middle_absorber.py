#!/usr/bin/env python3
"""Independent stdlib source-word replay; no project/producer imports.

The optional raw Hurwitz diagnostic is not a saved move certificate.
"""
import argparse
from collections import deque
from functools import lru_cache
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / 'search/matsumoto_middle_absorber.json'
IDENTITY = tuple((i,) for i in range(1, 7))


def red(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def inv(word):
    return tuple(-x for x in word[::-1])


def conj(a, b):
    return red(a + b + inv(a))


def canonical(data):
    return json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + '\n'


@lru_cache(maxsize=4096)
def artin(word):
    images = list(IDENTITY)
    for x in word:
        i = abs(x) - 1
        a, b = images[i:i + 2]
        images[i:i + 2] = [red(a + b + inv(a)), a] if x > 0 else [b, red(inv(b) + a + b)]
    return tuple(images)


def sources():
    f = (conj((1, 2, 3, 4), (5,)), conj((1, 1, 2, 3), (4,)),
         conj((2, 1, 1, 2), (3,)), (2, 1) * 6) * 2
    return f, f + tuple(conj((-3, -2, -1, -1), w) for w in f)


def expressions():
    u = (3, 1, -3)
    return red(u + (2,) + inv(u)), red(inv(u) + (4,) + u), (3,)


def expand(word):
    if any(type(x) is not int or abs(x) not in (2, 3, 4) for x in word):
        raise ValueError('not a middle-chain word')
    lookup = expressions()
    return red(y for x in word for y in (lookup[x - 2] if x > 0 else inv(lookup[-x - 2])))


def permutation(word):
    images = artin(word)
    result = []
    for word in images:
        counts = [sum(1 if x > 0 else -1 for x in word if abs(x) == i) for i in range(1, 7)]
        if sorted(counts) != [0, 0, 0, 0, 0, 1]:
            raise ValueError('not a braid permutation')
        result.append(counts.index(1) + 1)
    return tuple(result)


@lru_cache(maxsize=1)
def _baseline():
    f, q = sources()
    z = (1, 2, 3, 4, 5) * 6
    positions = (1, 2, 9, 10)
    if artin(sum(f, ())) != artin(z) or artin(sum(q, ())) != artin(z + z):
        raise ValueError('source central products fail')
    if q[9] != (4,):
        raise ValueError('selected source factor is not literally4')
    rows = []

    def record(operation, before, after):
        rows.append(dict(position=len(rows), operation=operation, input=before,
                         output=after, checker=True))

    record('source-central-products', dict(F=f, alpha=(1, 1, 2, 3), Q=q, basis_positions=positions),
           dict(F_product=z, Q_product=z + z))
    basis = tuple(q[i] for i in positions)
    for i, word in zip((2, 3, 4), expressions()):
        value = red(y for x in word for y in (basis[x - 1] if x > 0 else inv(basis[-x - 1])))
        if artin(value) != artin((i,)):
            raise ValueError('literal middle-generator relation failed')
        record('middle-artin-generator-from-monodromy',
               dict(generator=i, expression=word, expanded_raw=value),
               dict(standard_raw=(i,), raw_artin_images=artin(value)))
    perms = tuple(permutation(w) for w in q)
    identity = tuple(range(1, 7))
    image = {identity}
    todo = deque([identity])
    while todo:
        p = todo.popleft()
        for g in perms:
            h = tuple(g[i - 1] for i in p)
            if h not in image:
                image.add(h)
                todo.append(h)
    if len(image) != 48 or any({p[0], p[5]} != {1, 6} for p in image):
        raise ValueError('permutation-image closure failed')
    if any({permutation((i,))[0], permutation((i,))[5]} == {1, 6} for i in (1, 5)):
        raise ValueError('properness witness failed')
    record('properness-by-preserved-pair', dict(pair=(1, 6), generator_permutations=perms),
           dict(permutation_image_size=48, excluded_standard_generators=(1, 5),
                whole_factor_group_classified=False))
    return dict(schema='huang-hurwitz/matsumoto-middle-absorber/v1',
                relation_registry='source-middle-absorber/v1',
                scope=dict(actual_group='B6', contains_standard_middle_B4=True,
                           factor_group_is_proper=True, full_factor_group_classified=False,
                           geometry_formalized=False, new_elementary_Hurwitz_certificate=False),
                steps=rows)


def expected():
    return json.loads(canonical(_baseline()))


def verify(data):
    if canonical(data) != canonical(_baseline()):
        raise ValueError('middle-absorber source replay mismatch')
    return len(data['steps'])


def backwards(plan):
    return tuple(('inverse_hurwitz' if kind == 'forward_hurwitz' else 'forward_hurwitz', i)
                 for kind, i in reversed(plan))


def transport(i, n, sign):
    rotation = tuple(('inverse_hurwitz', j) for _ in range(i) for j in range(n - 1))
    sweep = tuple(('forward_hurwitz', j) for j in range(n - 1))
    plan = rotation + sweep + sweep[::-1] + backwards(rotation)
    return plan if sign > 0 else backwards(plan)


def plan(word, q_length=8, prefix_length=16):
    result = []
    for x in expand(word):
        i = (1, 2, 9, 10)[abs(x) - 1]
        sign = 1 if x > 0 else -1
        result.extend(transport(i, prefix_length, sign))
        result.extend(transport(i, prefix_length + q_length, -sign))
    return tuple(result)


def substitute(word, images):
    return red(y for x in word for y in (images[x - 1] if x > 0 else inv(images[-x - 1])))


def compose(a, b):
    return tuple(substitute(w, a) for w in b)


def multiply(a, b):
    return compose(a[0], b[0]), compose(b[1], a[1])


def inverse(a):
    return a[1], a[0]


def conjugate(a, b):
    return multiply(multiply(a, b), inverse(a))


def value(word):
    return artin(word), artin(inv(word))


def product(factors):
    result = IDENTITY, IDENTITY
    for x in factors:
        result = multiply(result, x)
    return result


def probe(word):
    """Replay every move/product for Q (F^q)^h -> Q F^q in faithful B6."""
    expand(word)  # Validate before evaluating any braid.
    f, q = sources()
    target_block = tuple(conj((1, 2, 3, 4, 5) * 2, w) for w in f)
    target = tuple(value(w) for w in q + target_block)
    current = list(tuple(value(w) for w in q)
                   + tuple(value(conj(tuple(word), w)) for w in target_block))
    total = product(current)
    if total != product(target):
        raise ValueError('initial total product mismatch')
    moves = plan(word)
    for kind, i in moves:
        if not 0 <= i < len(current) - 1:
            raise ValueError('invalid move position')
        a, b = current[i:i + 2]
        out = (conjugate(a, b), a) if kind == 'forward_hurwitz' else (b, conjugate(inverse(b), a))
        if multiply(a, b) != multiply(*out):
            raise ValueError('local ordered product changed')
        current[i:i + 2] = out
        if product(current) != total:
            raise ValueError('whole ordered product changed')
    if tuple(current) != target:
        raise ValueError('wrong raw endpoint')
    return len(moves)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--probe', action='store_true')
    args = parser.parse_args()
    print(f'PASS independent middle-B4 source generation: {verify(json.loads(ARTIFACT.read_text()))} operations', flush=True)
    if args.probe:
        for word in ((3,), (-4,)):
            print(f'PASS raw Hurwitz diagnostic h={word}: {probe(word)} elementary moves', flush=True)
    print('Scope: actual braid generation and finite diagnostics; geometry remains ordinary.')


if __name__ == '__main__':
    main()
