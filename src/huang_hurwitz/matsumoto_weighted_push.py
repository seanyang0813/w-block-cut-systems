"""Source recipes for the all-finite-level section obstruction.

Source lower-central depth and weighted FIBER degree are different.
Expanded words grow exponentially; the all-parameter proof uses the
recursion and filtered operators, not expansion at large depth.
"""
from math import comb
from .free_group import FreeWord

FIBER_WEIGHTS = (1,1,1,1,2)


def positive_integer(n):
    if type(n) is not int or n < 1:
        raise ValueError("expected a positive integer, not a Boolean or float")


def depth_for_level(r):
    positive_integer(r)
    return 2*r+1


def source_word(k):
    positive_integer(k)
    a, u = FreeWord.generator(1), FreeWord.generator(2)
    for _ in range(k-1):
        u = a*u*a.inverse()*u.inverse()
    return u


def leading_tensor(k):
    positive_integer(k)
    return {(0,)*(k-1-j)+(1,)+(0,)*j:(-1)**j*comb(k-1,j) for j in range(k)}
