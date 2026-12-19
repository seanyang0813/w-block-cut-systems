"""Constructive marked/raw factor-group normal forms, with ordinary proof.

Source input alphabet: a=B0, b=B2, c, j (signed letters 1..4).
This is NOT a Hurwitz classifier or membership test for arbitrary braids.
The all-word faithfulness argument is in MATSUMOTO_MARKED_NORMAL_FORM.md.
"""
from dataclasses import dataclass
from functools import lru_cache

from .free_group import FreeGroupAutomorphism, FreeWord, reduce_letters
from .braid import BraidWord
from .matsumoto_boundary_kernel import sphere_action
from .matsumoto_capping_stabilizer import inner_loop, sources


def strict(w, rank):
    try:
        w = tuple(w)
    except TypeError as error:
        raise ValueError("expected a finite signed word") from error
    if any(type(x) is not int or not 1 <= abs(x) <= rank for x in w):
        raise ValueError("invalid signed source alphabet")
    return w


def inv(w):
    return tuple(-x for x in reversed(w))


def mixed(w, rank):
    """Unique finite-word normal form in C2*C2*F_(rank-2)."""
    out = []
    for x in strict(w, rank):
        x = abs(x) if abs(x) <= 2 else x
        opposite = x if abs(x) <= 2 else -x
        if out and out[-1] == opposite:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def wred(w):
    return mixed(w, 4)


def ered(w):
    return mixed(w, 6)


def substitute(w, images, reducer):
    return reducer(y for x in strict(w, len(images))
                   for y in (images[x-1] if x > 0 else inv(images[-x-1])))


# W letters j,s,X,Y.  P letters x1,...,x5, with x6=(x1...x5)^-1.
P_IN_W = ((3,), (-3, 4, 3), (-3, -4, 1, 2), (2, -3, -4, 1), (1, 4, 1))
# E letters j0,j1,L1,...,L4; j0,j1 have order two.
E_IN_W = ((1,), (2, 1, 2), (3, 2), (2, 3), (4, 2), (2, 4))


def p_to_w(w):
    return substitute(w, P_IN_W, wred)


def w_to_e(w):
    parity, out = 0, []
    for x in wred(w):
        if x == 1:
            out.append(1 + parity)
        elif x == 2:
            parity ^= 1
        else:
            first = 3 + 2*(abs(x)-3)
            out.append(first + parity if x > 0 else -(first + 1-parity))
            parity ^= 1
    if parity:
        raise ValueError("word is outside the closed-J preimage E")
    return ered(out)


def e_to_w(w):
    return substitute(w, E_IN_W, wred)


@lru_cache(maxsize=1)
def preimage_generators():
    """Literal raw lifts of j0,j1,L1,...,L4, in that order."""
    j = sources()[3]
    R = BraidWord.from_letters((1, 2, 3, 4, 5, 5, 4, 3, 2, 1))
    meridians = []
    for i in (1, 2, 3):
        g = BraidWord.from_letters(-x for x in range(i-1, 0, -1))
        meridians.append(g.multiply(R).multiply(g.inverse()))
    x, x2, x3 = meridians
    d = x.multiply(x2).multiply(x3)
    s = d.inverse().multiply(j)
    y = x.multiply(x2).multiply(x.inverse())
    return (j, s.multiply(j).multiply(s.inverse()), x.multiply(s),
            s.multiply(x), y.multiply(s), s.multiply(y))


def core_generator_braid(index, epsilon):
    """The actual root w j_epsilon w^-1 for a reduced F4 index."""
    index = strict(index, 4)
    if index != reduce_letters(index) or type(epsilon) is not int or epsilon not in (0, 1):
        raise ValueError("invalid canonical core factor index")
    generators = preimage_generators()
    w = BraidWord(())
    for x in index:
        g = generators[abs(x)+1]
        w = w.multiply(g if x > 0 else g.inverse())
    return w.multiply(generators[epsilon]).multiply(w.inverse())


def free_projection(w):
    return reduce_letters((1 if x > 0 else -1)*(abs(x)-2)
                          for x in ered(w) if abs(x) > 2)


@lru_cache(maxsize=1)
def actions():
    """Six actual automorphisms of E; returned data are immutable tuples."""
    a, b, c, j, *_ = sources()
    result = {}
    for i, g in enumerate((a, b, c), 1):
        for sign in (1, -1):
            h = g if sign > 0 else g.inverse()
            phi = sphere_action(h)
            delta = h.multiply(j).multiply(h.inverse()).multiply(j.inverse())
            loop = inner_loop(FreeGroupAutomorphism(sphere_action(delta)))
            if len(loop.letters) % 2:
                raise ValueError("source commutator has the wrong covering character")
            jj = wred(p_to_w(loop.letters) + (1,))
            xx = p_to_w(phi[0].letters)
            yy = p_to_w(FreeWord((1, 2, -1)).substitute(phi).letters)
            dd = p_to_w(FreeWord((1, 2, 3)).substitute(phi).letters)
            ww = (jj, wred(inv(dd) + jj), xx, yy)
            result[sign*i] = tuple(w_to_e(substitute(e, ww, wred)) for e in E_IN_W)
    identity = tuple((i,) for i in range(1, 7))
    for i in (1, 2, 3, -1, -2, -3):
        images = result[i]
        if tuple(substitute(e, result[-i], ered) for e in images) != identity:
            raise ValueError("actual E actions are not two-sided inverses")
        if any(ered(e + e) for e in images[:2]):
            raise ValueError("an E involution relation was not preserved")
        if tuple(free_projection(e) for e in images) != ((), (), (1,), (2,), (3,), (4,)):
            raise ValueError("factor-group action does not fix the free quotient")
    return tuple((i, result[i]) for i in (1, 2, 3, -1, -2, -3))


def act(free_word, e_word):
    value = ered(e_word)
    lookup = dict(actions())
    for x in reversed(strict(free_word, 3)):
        value = substitute(value, lookup[x], ered)
    return value


def core_split(e_word):
    """Unique E coordinates: a core word indexed by F4 x {0,1}, then F4."""
    prefix, factors = (), []
    for x in ered(e_word):
        if abs(x) > 2:
            prefix = reduce_letters(prefix + ((1 if x > 0 else -1)*(abs(x)-2),))
        else:
            label = (prefix, x-1)
            if factors and factors[-1] == label:
                factors.pop()
            else:
                factors.append(label)
    return tuple(factors), prefix


def core_word(factors):
    out = ()
    for index, epsilon in factors:
        index = strict(index, 4)
        if index != reduce_letters(index) or type(epsilon) is not int or epsilon not in (0, 1):
            raise ValueError("invalid canonical core factor index")
        w = tuple((1 if x > 0 else -1)*(abs(x)+2) for x in index)
        out = ered(out + w + (epsilon+1,) + inv(w))
    return out


@dataclass(frozen=True)
class MarkedNormalForm:
    core: tuple
    free: tuple[int, ...]


def representative(value):
    """Canonical positive-root raw lift of a marked normal form."""
    if not isinstance(value, MarkedNormalForm):
        raise ValueError("expected a marked normal form")
    core, tail = core_split(core_word(value.core))
    if core != value.core or tail or tuple(value.free) != reduce_letters(strict(value.free, 3)):
        raise ValueError("noncanonical marked normal form")
    result = BraidWord(())
    for index, epsilon in core:
        result = result.multiply(core_generator_braid(index, epsilon))
    for x in value.free:
        g = sources()[abs(x)-1]
        result = result.multiply(g if x > 0 else g.inverse())
    return result


def normal_form(source_word):
    """Faithful all-word canonical key for H_hat, not arbitrary B6 input."""
    f, e = (), ()
    for x in strict(source_word, 4):
        if abs(x) == 4:
            e = ered(e + act(f, (1,)))
        else:
            f = reduce_letters(f + (x,))
    core, tail = core_split(e)
    if tail:
        raise ValueError("a factor word left the torsion-generated core")
    return MarkedNormalForm(core, f)


def core_action(source_letter, index, epsilon):
    if type(source_letter) is not int or abs(source_letter) not in (1, 2, 3):
        raise ValueError("expected a signed a,b,c action")
    result, tail = core_split(act((source_letter,), core_word(((index, epsilon),))))
    if tail:
        raise ValueError("core action has a nonzero free quotient")
    return result


def raw_normal_form(source_word):
    """Marked key plus the exact power of z; the chosen roots have charge15."""
    source_word = strict(source_word, 4)
    value = normal_form(source_word)
    charges = (1, 1, 12, 15)
    charge = sum((1 if x > 0 else -1)*charges[abs(x)-1] for x in source_word)
    representative = 15*len(value.core) + sum((1 if x > 0 else -1)*charges[abs(x)-1]
                                             for x in value.free)
    central, remainder = divmod(charge-representative, 30)
    if remainder:
        raise ValueError("normal form has an inconsistent central framing")
    return value, central
