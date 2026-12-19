"""A proper source monodromy group containing the standard middle B4.

The finite generation witness and position compiler are not an elementary
Hurwitz certificate or a formalization of the geometric interpretation.
"""
from collections import deque

from .braid import ArtinBraidModel, BraidWord
from .free_group import reduce_letters
from .matsumoto_full_monodromy import factor_transport
from .neighbors import matsumoto_factorization


RAW = ArtinBraidModel(6)
REGISTRY = 'source-middle-absorber/v1'
BASIS_POSITIONS = (1, 2, 9, 10)  # B1, B2, literal4, alpha^-1 B2 alpha.


def inverse(word):
    return tuple(-x for x in reversed(word))


def blocks():
    f = matsumoto_factorization().factors
    alpha = BraidWord((1, 1, 2, 3))
    r = tuple(alpha.inverse().multiply(x).multiply(alpha) for x in f)
    return f, f + r


def generator_expressions():
    """sigma2,sigma3,sigma4 in the ordered four-factor basis."""
    u = (3, 1, -3)
    return (
        reduce_letters(u + (2,) + inverse(u)),
        reduce_letters(inverse(u) + (4,) + u),
        (3,),
    )


def middle_word(word):
    try:
        word = tuple(word)
    except TypeError as error:
        raise ValueError('expected a finite signed middle-chain word') from error
    if any(type(x) is not int or abs(x) not in (2, 3, 4) for x in word):
        raise ValueError('middle chain uses only signed2,3,4')
    return word


def expand_middle(word):
    lookup = generator_expressions()
    return reduce_letters(y for x in middle_word(word)
                          for y in (lookup[x - 2] if x > 0
                                    else inverse(lookup[-x - 2])))


def evaluate_basis(word):
    try:
        word = tuple(word)
    except TypeError as error:
        raise ValueError('expected a signed four-factor word') from error
    if any(type(x) is not int or not 1 <= abs(x) <= 4 for x in word):
        raise ValueError('invalid four-factor word')
    _, q = blocks()
    basis = tuple(q[i] for i in BASIS_POSITIONS)
    out = RAW.identity()
    for x in word:
        b = basis[abs(x) - 1]
        out = out.multiply(b if x > 0 else b.inverse())
    return out


def absorption_moves(word, q_length=8, prefix_length=16):
    """Plan R B^h -> R B if R starts Q and both products are central."""
    if type(q_length) is not int or q_length < 0:
        raise ValueError('invalid second block length')
    if type(prefix_length) is not int or prefix_length < 16:
        raise ValueError('prefix must start with the fixed sixteen-factor Q')
    moves = []
    for x in expand_middle(word):
        index = BASIS_POSITIONS[abs(x) - 1]
        sign = 1 if x > 0 else -1
        moves.extend(factor_transport(index, prefix_length, sign))
        moves.extend(factor_transport(index, prefix_length + q_length, -sign))
    return tuple(moves)


def permutation(word):
    out = list(range(1, 7))
    for x in word:
        i = abs(x) - 1
        out[i], out[i + 1] = out[i + 1], out[i]
    return tuple(out)


def permutation_image(words):
    generators = tuple(permutation(w) for w in words)
    identity = tuple(range(1, 7))
    seen = {identity}
    todo = deque([identity])
    while todo:
        p = todo.popleft()
        for g in generators:
            h = tuple(g[i - 1] for i in p)
            if h not in seen:
                seen.add(h)
                todo.append(h)
    return seen


def generation_audit():
    f, q = blocks()
    z = RAW.central_full_twist()

    def product(values):
        out = RAW.identity()
        for value in values:
            out = out.multiply(value)
        return out

    if not RAW.equal(product(f), z) or not RAW.equal(product(q), z.power(2)):
        raise ValueError('actual source central products failed')
    if q[9].letters != (4,):
        raise ValueError('the selected factor is not literally4')
    rows = []

    def record(operation, before, after):
        rows.append(dict(position=len(rows), operation=operation,
                         input=before, output=after, checker=True))

    record('source-central-products',
           dict(F=[list(w.letters) for w in f], alpha=[1, 1, 2, 3],
                Q=[list(w.letters) for w in q], basis_positions=BASIS_POSITIONS),
           dict(F_product=z.letters, Q_product=z.power(2).letters))
    for i, expression in zip((2, 3, 4), generator_expressions()):
        value = evaluate_basis(expression)
        if not RAW.equal(value, BraidWord((i,))):
            raise ValueError('literal middle-generator equality failed')
        record('middle-artin-generator-from-monodromy',
               dict(generator=i, expression=expression, expanded_raw=value.letters),
               dict(standard_raw=[i], raw_artin_images=RAW.canonical_key(value)))
    perms = tuple(permutation(w.letters) for w in q)
    image = permutation_image(tuple(w.letters for w in q))
    if len(image) != 48 or any({p[0], p[5]} != {1, 6} for p in image):
        raise ValueError('source permutation upper bound failed')
    record('properness-by-preserved-pair',
           dict(pair=[1, 6], generator_permutations=perms),
           dict(permutation_image_size=48, excluded_standard_generators=[1, 5],
                whole_factor_group_classified=False))
    return dict(schema='huang-hurwitz/matsumoto-middle-absorber/v1',
                relation_registry=REGISTRY,
                scope=dict(actual_group='B6', contains_standard_middle_B4=True,
                           factor_group_is_proper=True,
                           full_factor_group_classified=False,
                           geometry_formalized=False,
                           new_elementary_Hurwitz_certificate=False), steps=rows)
