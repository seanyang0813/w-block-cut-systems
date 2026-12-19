from __future__ import annotations

from hypothesis import given, strategies as st

from huang_hurwitz.factorization import Factorization
from huang_hurwitz.permutation import Permutation, PermutationModel


DEGREE = 5
MODEL = PermutationModel(DEGREE)
permutations = st.permutations(range(DEGREE)).map(lambda values: Permutation(tuple(values)))


@given(st.lists(permutations, min_size=2, max_size=9), st.data())
def test_forward_hurwitz_preserves_product(factors, data):
    factorization = Factorization(tuple(factors))
    index = data.draw(st.integers(min_value=0, max_value=len(factors) - 2))
    moved = factorization.forward_hurwitz(index, MODEL)
    assert MODEL.equal(factorization.product(MODEL), moved.product(MODEL))


@given(st.lists(permutations, min_size=2, max_size=9), st.data())
def test_inverse_hurwitz_preserves_product(factors, data):
    factorization = Factorization(tuple(factors))
    index = data.draw(st.integers(min_value=0, max_value=len(factors) - 2))
    moved = factorization.inverse_hurwitz(index, MODEL)
    assert MODEL.equal(factorization.product(MODEL), moved.product(MODEL))


@given(st.lists(permutations, min_size=2, max_size=9), st.data())
def test_forward_and_inverse_moves_are_mutual_inverses(factors, data):
    factorization = Factorization(tuple(factors))
    index = data.draw(st.integers(min_value=0, max_value=len(factors) - 2))
    assert factorization.equal(
        factorization.forward_hurwitz(index, MODEL).inverse_hurwitz(index, MODEL),
        MODEL,
    )
    assert factorization.equal(
        factorization.inverse_hurwitz(index, MODEL).forward_hurwitz(index, MODEL),
        MODEL,
    )


@given(st.lists(permutations, min_size=0, max_size=8), permutations)
def test_global_conjugation_conjugates_total_product(factors, conjugator):
    factorization = Factorization(tuple(factors))
    moved = factorization.global_conjugate(conjugator, MODEL)
    expected = MODEL.multiply(
        MODEL.multiply(conjugator, factorization.product(MODEL)),
        MODEL.inverse(conjugator),
    )
    assert MODEL.equal(moved.product(MODEL), expected)


@given(st.lists(permutations, min_size=0, max_size=8), st.integers(-30, 30))
def test_cyclic_permutation_conjugates_total_product(factors, amount):
    factorization = Factorization(tuple(factors))
    moved = factorization.cyclic_left(amount)
    normalized = 0 if not factors else amount % len(factors)
    prefix = Factorization(tuple(factors[:normalized])).product(MODEL)
    expected = MODEL.multiply(
        MODEL.multiply(MODEL.inverse(prefix), factorization.product(MODEL)), prefix
    )
    assert MODEL.equal(moved.product(MODEL), expected)


@given(st.lists(permutations, min_size=0, max_size=8), permutations, st.integers(-30, 30))
def test_conjugation_and_cyclic_permutation_preserve_identity(
    prefix_factors, conjugator, amount
):
    prefix = Factorization(tuple(prefix_factors))
    identity_factorization = Factorization(
        prefix.factors + (MODEL.inverse(prefix.product(MODEL)),)
    )
    assert MODEL.equal(identity_factorization.product(MODEL), MODEL.identity())
    assert MODEL.equal(
        identity_factorization.global_conjugate(conjugator, MODEL).product(MODEL),
        MODEL.identity(),
    )
    assert MODEL.equal(
        identity_factorization.cyclic_left(amount).product(MODEL), MODEL.identity()
    )

