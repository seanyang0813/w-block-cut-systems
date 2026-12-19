from __future__ import annotations

import random

import pytest

from huang_hurwitz.braid import BraidWord
from huang_hurwitz.free_group import FreeWord
from huang_hurwitz.pointed_genus2 import PointedGenusTwoModel
from huang_hurwitz.pointed_outer import (
    BOUNDARY_WORD,
    PointedOuterAutomorphismModel,
    closed_surface_words_equal,
    lift_even_orbifold_word,
    reduce_closed_surface_word,
)


OUTER = PointedOuterAutomorphismModel()
FLIPPER = PointedGenusTwoModel()


def test_independent_outer_model_calibration():
    assert OUTER.calibration_report() == {
        "rank": 4,
        "generator_inverses": True,
        "generators_fix_boundary_word": True,
        "adjacent_braid_relations": True,
        "far_commutations": True,
        "full_twist_is_inner_by_boundary": True,
        "palindrome_square_is_inner_by_boundary": True,
        "palindrome_is_nonidentity": True,
        "closed_centrality_relator_survives": True,
    }


def test_outer_model_has_the_declared_boundary_word():
    assert BOUNDARY_WORD.letters == (1, -2, 3, -4, -1, 2, -3, 4)
    for index in range(1, 6):
        assert OUTER.automorphism(OUTER.word(index)).apply(
            BOUNDARY_WORD
        ) == BOUNDARY_WORD


def test_outer_and_flipper_models_agree_on_deterministic_word_pairs():
    rng = random.Random(20260822)
    words = [OUTER.identity()]
    for _ in range(48):
        words.append(
            BraidWord.from_letters(
                rng.choice((-1, 1)) * rng.randrange(1, 6)
                for _ in range(rng.randrange(0, 28))
            )
        )
    for index, left in enumerate(words):
        right = words[(17 * index + 11) % len(words)]
        assert OUTER.equal(left, right) == FLIPPER.equal(left, right)


def test_pointed_relations_are_strictly_finer_than_closed_relations():
    palindrome = OUTER.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    commutator = OUTER.multiply(
        OUTER.multiply(
            OUTER.multiply(palindrome, OUTER.word(1)),
            OUTER.inverse(palindrome),
        ),
        OUTER.word(-1),
    )
    assert not OUTER.is_identity(palindrome)
    assert OUTER.is_identity(palindrome.power(2))
    assert not OUTER.is_identity(commutator)
    assert not FLIPPER.is_identity(commutator)
    assert OUTER.closed_point_push_homology(commutator) == (-1, 1, 0, 0)


def test_even_orbifold_curve_lift_is_exact_and_rejects_bad_letters():
    assert lift_even_orbifold_word((1, 2)).letters == (1, -2)
    assert lift_even_orbifold_word((5, 6)).letters == (-1, 2, -3, 4)
    with pytest.raises(ValueError, match="generators 1 through 6"):
        lift_even_orbifold_word((1, 7))


def test_closed_surface_dehn_algorithm_and_inner_conjugator_check():
    assert reduce_closed_surface_word(BOUNDARY_WORD).letters == ()
    assert closed_surface_words_equal(
        FreeWord.from_letters((1, -2, 3, -4)),
        FreeWord.from_letters((-4, 3, -2, 1)),
    )

    palindrome = OUTER.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    point_push = OUTER.multiply(
        OUTER.multiply(
            OUTER.multiply(palindrome, OUTER.word(1)),
            OUTER.inverse(palindrome),
        ),
        OUTER.word(-1),
    )
    assert OUTER.closed_inner_conjugator_matches(
        point_push, FreeWord.from_letters((2, -1))
    )
    assert not OUTER.closed_inner_conjugator_matches(
        point_push, FreeWord.from_letters((-1, 2))
    )
    with pytest.raises(TypeError, match="FreeWord"):
        reduce_closed_surface_word((1, 2))  # type: ignore[arg-type]
