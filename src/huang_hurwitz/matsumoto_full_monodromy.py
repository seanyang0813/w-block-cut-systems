"""Source-locked full B6 generation and a Hurwitz position-plan compiler.

The position plan is NOT a certificate. Central-product hypotheses and
the all-word absorption proof are stated in the accompanying report.
"""
from .braid import ArtinBraidModel, BraidWord
from .free_group import reduce_letters
from .neighbors import matsumoto_factorization


REGISTRY = 'source-artin-generation/v1'
BASIS_POSITIONS = (0, 1, 2, 8, 9)
RAW = ArtinBraidModel(6)


def strict_word(word):
    try:
        word = tuple(word)
    except TypeError as error:
        raise ValueError('expected a finite signed five-letter word') from error
    if any(type(x) is not int or not 1 <= abs(x) <= 5 for x in word):
        raise ValueError('invalid signed five-letter alphabet')
    return word


def inverse(word):
    return tuple(-x for x in reversed(word))


def blocks():
    f = matsumoto_factorization().factors
    g = BraidWord((1, 2))
    p = f + tuple(g.multiply(x).multiply(g.inverse()) for x in f)
    return f, p


def generator_expressions():
    """Standard sigma_i, in A,B,C,D,E at P positions 0,1,2,8,9."""
    one, two = (-4, 1, 4), (-5, 2, 5)
    h = reduce_letters(two + one + one + two)
    three = reduce_letters(inverse(h) + (3,) + h)
    return one, two, three, (5, 3, -5), (4, 2, -4)


def expand_chain(word):
    expressions = generator_expressions()
    return reduce_letters(y for x in strict_word(word)
                          for y in (expressions[x-1] if x > 0
                                    else inverse(expressions[-x-1])))


def evaluate_basis(word):
    _, p = blocks()
    basis = tuple(p[i] for i in BASIS_POSITIONS)
    out = RAW.identity()
    for x in strict_word(word):
        value = basis[abs(x)-1]
        out = out.multiply(value if x > 0 else value.inverse())
    return out


def reverse_plan(plan):
    return tuple(('inverse_hurwitz' if kind == 'forward_hurwitz'
                  else 'forward_hurwitz', i) for kind, i in reversed(plan))


def factor_transport(index, length, sign=1):
    """Pure-Hurwitz positions F -> F^(factor[index]^sign), if prod(F) central."""
    if (type(index) is not int or type(length) is not int or length < 1 or
            not 0 <= index < length or type(sign) is not int or sign not in (-1, 1)):
        raise ValueError('invalid central-factor transport parameters')
    rotation = tuple(('inverse_hurwitz', i) for _ in range(index)
                     for i in range(length-1))
    sweep = tuple(('forward_hurwitz', i) for i in range(length-1))
    plan = rotation + sweep + sweep[::-1] + reverse_plan(rotation)
    return plan if sign > 0 else reverse_plan(plan)


def absorption_moves(word, q_length=8, prefix_length=16):
    """Plan R Q^word -> R Q, with R starting with P and both products central.

    Each signed basis letter first conjugates P locally, then conjugates
    the entire P Q in the opposite direction. Neither is a primitive move.
    """
    if type(q_length) is not int or q_length < 0:
        raise ValueError('invalid second block length')
    if type(prefix_length) is not int or prefix_length < 16:
        raise ValueError('the prefix must contain the fixed sixteen-factor P')
    result = []
    for x in expand_chain(word):
        index, sign = BASIS_POSITIONS[abs(x)-1], (1 if x > 0 else -1)
        result.extend(factor_transport(index, prefix_length, sign))
        result.extend(factor_transport(index, prefix_length+q_length, -sign))
    return tuple(result)


def generation_audit():
    f, p = blocks()
    z = RAW.central_full_twist()
    def product(values):
        out = RAW.identity()
        for value in values:
            out = out.multiply(value)
        return out
    if not RAW.equal(product(f), z) or not RAW.equal(product(p), z.power(2)):
        raise ValueError('source central products differ')
    rows = []
    def record(operation, before, after):
        rows.append(dict(position=len(rows), operation=operation,
                         input=before, output=after, checker=True))
    record('source-blocks-and-central-products',
           dict(F=[list(w.letters) for w in f], g=[1, 2],
                P=[list(w.letters) for w in p], basis_positions=BASIS_POSITIONS),
           dict(F_product=list(z.letters), P_product=list(z.power(2).letters)))
    for i, expression in enumerate(generator_expressions(), 1):
        value = evaluate_basis(expression)
        if not RAW.equal(value, BraidWord((i,))):
            raise ValueError('source generation relation failed')
        record('standard-artin-generator-from-monodromy',
               dict(generator=i, expression=expression, expanded_raw=value.letters),
               dict(standard_raw=[i], raw_artin_images=RAW.canonical_key(value)))
    return dict(schema='huang-hurwitz/matsumoto-full-monodromy/v1',
                relation_registry=REGISTRY,
                scope=dict(actual_group='B6', generation_checked_in_faithful_Artin=True,
                           geometric_stabilization_formalized=False,
                           new_elementary_Hurwitz_certificate=False,
                           arbitrary_gluing_classification=False), steps=rows)
