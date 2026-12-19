"""Integral standard-Magnus action through degree three, with both frames.

Series store augmentation coefficients only, in lexicographic degrees
1, 2, 3. No logarithmic denominators or fixed-width integers are used.
Realizability is asserted only for encoded actual BoundaryAction objects.
"""

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache

from .class_two_groupoid import GroupoidTwo
from .class_two_outer import PAIRS, inverse, multiply
from .two_boundary_groupoid import (
    P, SECOND, TO_OLD, old_action, old_inverse_action,
)

RANK = 5
DIM = 155
ZERO = (0,) * DIM


def _series(value):
    if type(value) is not tuple or len(value) != DIM or any(type(x) is not int for x in value):
        raise ValueError("expected 155 integral Magnus augmentation coordinates")


def augmentation_product(a, b):
    """The positive-degree product (no constant terms)."""
    out = [0] * DIM
    for i in range(5):
        for j in range(5):
            out[5 + 5*i + j] = a[i] * b[j]
            for k in range(5):
                out[30 + 25*i + 5*j + k] = (
                    a[i] * b[5 + 5*j + k] + a[5 + 5*i + j] * b[k]
                )
    return tuple(out)


def product(a, b):
    return tuple(x+y+z for x, y, z in zip(a, b, augmentation_product(a, b)))


def unit_inverse(a):
    square = augmentation_product(a, a)
    cube = augmentation_product(square, a)
    return tuple(-x+y-z for x, y, z in zip(a, square, cube))


def magnus(word):
    """Scan an actual reduced/free word, x_i -> 1+X_i, modulo degree four."""
    value = [0] * DIM
    for x in word.letters:
        if type(x) is not int or not 1 <= abs(x) <= 5:
            raise ValueError("expected a signed rank-five free letter")
        j, sign = abs(x)-1, 1 if x > 0 else -1
        # Descending degrees retain all OLD lower-degree coefficients.
        for i in range(5):
            for k in range(5):
                value[30 + 25*i + 5*k + j] += sign * value[5 + 5*i + k]
            if sign < 0:
                value[30 + 25*i + 5*j + j] += value[i]
        if sign < 0:
            value[30 + 25*j + 5*j + j] -= 1
        for i in range(5):
            value[5 + 5*i + j] += sign * value[i]
        if sign < 0:
            value[5 + 5*j + j] += 1
        value[j] += sign
    return tuple(value)


GENERATORS = tuple(tuple(int(i == j) for i in range(DIM)) for j in range(5))


@lru_cache(maxsize=64)
def _substitution(images):
    """Sparse columns for substitution X_i -> Magnus(image_i)-1."""
    columns = list(images)
    columns += [augmentation_product(a, b) for a in images for b in images]
    columns += [tuple([0]*30 + [a[i]*b[j]*c[k]
                 for i in range(5) for j in range(5) for k in range(5)])
                for a in images for b in images for c in images]
    return tuple(tuple((i, x) for i, x in enumerate(col) if x) for col in columns)


def substitute(value, images):
    out = [0] * DIM
    for x, column in zip(value, _substitution(images)):
        if x:
            for i, y in column:
                out[i] += x * y
    return tuple(out)


P_SERIES = magnus(TO_OLD.apply(P))
B_SERIES = magnus(TO_OLD.apply(SECOND))


@dataclass(frozen=True)
class GroupoidThree:
    images: tuple
    inverse_images: tuple
    inverse_arc: tuple

    def __post_init__(self):
        for images in (self.images, self.inverse_images):
            if type(images) is not tuple or len(images) != RANK:
                raise ValueError("expected five Magnus generator images")
            for image in images:
                _series(image)
        _series(self.inverse_arc)

    def apply(self, value):
        return substitute(value, self.images)

    def compose(self, right):
        return GroupoidThree(
            tuple(self.apply(w) for w in right.images),
            tuple(substitute(w, right.inverse_images) for w in self.inverse_images),
            product(self.inverse_arc, self.apply(right.inverse_arc)),
        )

    def inverse(self):
        return GroupoidThree(self.inverse_images, self.images,
            substitute(unit_inverse(self.inverse_arc), self.inverse_images))

    def valid(self):
        return (all(substitute(w, self.images) == e for w, e in zip(self.inverse_images, GENERATORS))
            and all(substitute(w, self.inverse_images) == e for w, e in zip(self.images, GENERATORS))
            and self.apply(P_SERIES) == P_SERIES
            and self.apply(B_SERIES) == product(product(unit_inverse(self.inverse_arc), B_SERIES), self.inverse_arc))

    def project_two(self):
        def lower(value):
            return (tuple(Fraction(x) for x in value[:5]),
                    tuple(Fraction(value[5+5*i+j]-value[5+5*j+i], 2) for i, j in PAIRS))
        columns = [lower(w) for w in self.images]
        linear = tuple(zip(*(v for v, z in columns)))
        based = multiply(tuple(zip(*(z for v, z in columns))), inverse(linear))
        return GroupoidTwo(linear, based, lower(self.inverse_arc))

    def as_dict(self):
        return {"images": [list(w) for w in self.images],
                "inverse_images": [list(w) for w in self.inverse_images],
                "inverse_arc": list(self.inverse_arc)}


IDENTITY = GroupoidThree(GENERATORS, GENERATORS, ZERO)


def encode_groupoid(element):
    result = GroupoidThree(tuple(magnus(w) for w in old_action(element).images),
        tuple(magnus(w) for w in old_inverse_action(element).images),
        magnus(TO_OLD.apply(element.arc.inverse())))
    if not result.valid():
        raise ValueError("encoded action lost an inverse or boundary framing")
    return result


def fold(word, states):
    value = IDENTITY
    for x in word:
        if type(x) is not int or not 1 <= abs(x) <= len(states):
            raise ValueError("invalid signed geometric primitive")
        value = value.compose(states[abs(x)-1] if x > 0 else states[-x-1].inverse())
    return value
