"""Integer origin discovery is checked by its full-row witness, never rank."""
import random

import pytest
import sympy as sp

from huang_hurwitz.integral_lattice_witness import integer_preimages


@pytest.mark.parametrize("seed", range(24))
def test_planted_multiple_right_sides(seed):
    rng = random.Random(seed)
    m, n, k = rng.randint(1, 5), rng.randint(1, 8), rng.randint(1, 4)
    a = sp.Matrix(m, n, [rng.randint(-5, 5) for _ in range(m*n)])
    x = sp.Matrix(n, k, [rng.randint(-7, 7) for _ in range(n*k)])
    y = a*x
    witness = integer_preimages(a, y)
    assert witness.shape == (n, k)
    assert all(v.is_Integer for v in witness)
    assert a*witness == y


@pytest.mark.parametrize("entries,target", [([4, 6], 2), ([6, 10, 15], 1), ([16, 24, 36], 4)])
def test_composite_denominator_congruences(entries, target):
    a, y = sp.Matrix([entries]), sp.Matrix([target])
    assert a*integer_preimages(a, y) == y


@pytest.mark.parametrize("a,y", [
    (sp.diag(2, 2), sp.Matrix([1, 0])),
    (sp.Matrix([[6, 10]]), sp.Matrix([1])),
    (sp.zeros(3, 2), sp.Matrix([0, 1, 0])),
    (sp.Matrix([[2], [4]]), sp.Matrix([2, 5])),
])
def test_nonmembers_are_rejected(a, y):
    with pytest.raises(ValueError):
        integer_preimages(a, y)


def test_zero_and_empty_lattices():
    for n in (0, 3):
        a, y = sp.zeros(4, n), sp.zeros(4, 2)
        assert integer_preimages(a, y) == sp.zeros(n, 2)


@pytest.mark.parametrize("rows,columns", [([0, 0], [0, 1]), ([True], [0]), ([3], [0]), ([0], [3]), ([0], []), ([0], [1])])
def test_invalid_pivot_witnesses(rows, columns):
    with pytest.raises(ValueError):
        integer_preimages(sp.diag(2, 3), sp.Matrix([2, 3]), rows, columns)


@pytest.mark.parametrize("a,y", [
    ([[1]], sp.Matrix([1])),
    (sp.Matrix([1]), sp.zeros(2, 1)),
    (sp.Matrix([sp.Rational(1, 2)]), sp.Matrix([1])),
    (sp.Matrix([1]), sp.Matrix([sp.Float(1)])),
])
def test_noninteger_or_incompatible_inputs(a, y):
    with pytest.raises(ValueError):
        integer_preimages(a, y)
