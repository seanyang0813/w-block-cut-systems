"""Exact two-basepoint surface actions, including both boundary framings.

In the new free basis (a1,a2,a3,a4,p), p is the first boundary and
b=p^-1 B the transported second boundary, B the genus-two boundary word.
An element is (A,c): A fixes p, A(b)=c b c^-1, and the connecting arc
beta maps to c beta. Mapping-class realization uses bounded DNB.
"""

from dataclasses import dataclass
from functools import lru_cache

from .free_group import FreeGroupAutomorphism, FreeWord
from .pointed_outer import (
    BOUNDARY_WORD, _generator_automorphism, _orbifold_artin_generator,
    _orbifold_substitute, _rewrite_even_orbifold_word,
)


def word(value):
    return FreeWord.from_letters(value)


F = tuple(FreeWord.generator(i) for i in range(1, 6))
IDENTITY = FreeGroupAutomorphism(F)
V = word((1, -2, 3, -4))
U = word((-1, 2, -3, 4))
P = F[4]
B = BOUNDARY_WORD
SECOND = P.inverse()*B
TO_NEW = FreeGroupAutomorphism(F[:4]+(V.inverse()*P,))
TO_OLD = FreeGroupAutomorphism(F[:4]+(V*F[4],))
CAP = F[:4]+(B,)


@dataclass(frozen=True)
class BoundaryAction:
    forward: FreeGroupAutomorphism
    backward: FreeGroupAutomorphism
    arc: FreeWord

    def __post_init__(self):
        if self.forward.rank != 5 or self.backward.rank != 5:
            raise ValueError("expected rank-five inverse actions")
        if self.forward.compose(self.backward) != IDENTITY or self.backward.compose(self.forward) != IDENTITY:
            raise ValueError("actions are not exact two-sided inverses")
        if self.forward.apply(P) != P:
            raise ValueError("first boundary is not fixed")
        if self.forward.apply(SECOND) != self.arc*SECOND*self.arc.inverse():
            raise ValueError("second boundary or connecting arc is inconsistent")

    @classmethod
    def identity(cls):
        return cls(IDENTITY, IDENTITY, word(()))

    def compose(self, right):
        return BoundaryAction(self.forward.compose(right.forward), right.backward.compose(self.backward),
                              self.forward.apply(right.arc)*self.arc)

    def inverse(self):
        return BoundaryAction(self.backward, self.forward, self.backward.apply(self.arc.inverse()))

    def cap_images(self):
        return tuple(x.substitute(CAP) for x in self.forward.images[:4])

    def push_loop(self):
        if self.cap_images() != F[:4]:
            raise ValueError("not in the actual one-boundary capping kernel")
        return self.arc.inverse().substitute(CAP)

    def as_dict(self):
        return {"images": [list(x.letters) for x in self.forward.images],
                "inverse_images": [list(x.letters) for x in self.backward.images],
                "arc_image_prefix": list(self.arc.letters)}


def _raw_old(letter):
    if type(letter) is not int or not 1 <= abs(letter) <= 5:
        raise ValueError("expected a signed source chain generator")
    orb = _orbifold_artin_generator(abs(letter), 1 if letter > 0 else -1)
    return FreeGroupAutomorphism(tuple(_rewrite_even_orbifold_word(_orbifold_substitute((i, 6), orb)) for i in range(1, 6))), orb


@lru_cache(maxsize=None)
def raw_generator(letter):
    old, orb = _raw_old(letter)
    old_inverse, _ = _raw_old(-letter)
    # Original arc is the lift of x6; beta_new=u^-1 beta_old.
    original_arc = _rewrite_even_orbifold_word(_orbifold_substitute((6,), orb)+(6,))
    arc_old = old.apply(U).inverse()*original_arc*U
    return BoundaryAction(TO_NEW.compose(old).compose(TO_OLD),
                          TO_NEW.compose(old_inverse).compose(TO_OLD), TO_NEW.apply(arc_old))


@lru_cache(maxsize=None)
def extension_generator(letter):
    if type(letter) is not int or not 1 <= abs(letter) <= 5:
        raise ValueError("expected a signed capped chain generator")
    sign = 1 if letter > 0 else -1
    forward = _generator_automorphism(abs(letter), sign)
    backward = _generator_automorphism(abs(letter), -sign)
    if forward.apply(B) != B:
        raise AssertionError("the capped boundary word changed")
    return BoundaryAction(FreeGroupAutomorphism(forward.images+(P,)),
                          FreeGroupAutomorphism(backward.images+(P,)), word(()))


def raw_word(value):
    result = BoundaryAction.identity()
    for x in value:
        result = result.compose(raw_generator(x))
    return result


def extension_word(value):
    result = BoundaryAction.identity()
    for x in value:
        result = result.compose(extension_generator(x))
    return result


@lru_cache(maxsize=1)
def push_basis():
    residual = raw_generator(5).compose(extension_generator(-5))
    # E4 residual E4^-1 pushes along -a4; invert, then transport down
    # the standard chain. No geometric word-ball identification is used.
    q4 = extension_generator(4).compose(residual.inverse()).compose(extension_generator(-4))
    result = {4: q4}
    for i in (3, 2, 1):
        result[i] = extension_generator(i).compose(result[i+1]).compose(extension_generator(-i))
    for i in range(1, 5):
        if result[i].push_loop() != F[i-1]:
            raise AssertionError("the precise based pushing loop was not recovered")
    return tuple(result[i] for i in range(1, 5))


def positive_boundary_twists():
    first = FreeGroupAutomorphism(tuple(P*x*P.inverse() for x in F))
    first_inverse = FreeGroupAutomorphism(tuple(P.inverse()*x*P for x in F))
    return BoundaryAction(first, first_inverse, P), BoundaryAction(IDENTITY, IDENTITY, SECOND.inverse())


def old_action(element):
    return TO_OLD.compose(element.forward).compose(TO_NEW)


def old_inverse_action(element):
    return TO_OLD.compose(element.backward).compose(TO_NEW)


def old_deck():
    return FreeGroupAutomorphism(tuple(x.inverse() for x in F))
