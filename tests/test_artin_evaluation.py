"""Cross-check the bounded two-image evaluator against generic substitution."""

from itertools import product

import pytest

from huang_hurwitz.braid import ArtinBraidModel, _artin_generator, _evaluate_artin
from huang_hurwitz.free_group import FreeGroupAutomorphism


@pytest.mark.parametrize('strands,bound',[(3,5),(4,4),(6,3)])
def test_two_image_evaluation_matches_generic_substitution(strands,bound):
    model=ArtinBraidModel(strands)
    alphabet=tuple(range(1,strands))+tuple(range(-strands+1,0))
    for length in range(bound+1):
        for word in product(alphabet,repeat=length):
            if any(a==-b for a,b in zip(word,word[1:])):
                continue
            reference=FreeGroupAutomorphism.identity(strands)
            for letter in word:
                reference=reference.compose(_artin_generator(strands,abs(letter),1 if letter>0 else -1))
            assert model.automorphism(model.word(*word))==reference


def test_action_cache_is_bounded_without_changing_results():
    model=ArtinBraidModel(6)
    expected=model.automorphism(model.word(1,2,-1,-2))
    for n in range(80):
        model.automorphism(model.word(1).power(n))
    assert _evaluate_artin.cache_info().currsize<=64
    assert model.automorphism(model.word(1,2,-1,-2))==expected
