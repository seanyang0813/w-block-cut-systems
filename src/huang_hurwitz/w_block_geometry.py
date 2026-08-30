"""Geometric bookkeeping for the algebraic W-block classification.

This module deliberately contains no certificate construction.  It records the
topological type data, the numerical indecomposability argument, and the
fiber-sum profiles that are interpreted only after the pure-Hurwitz theorem in
``w_block_transport`` has been established.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from .w_block_transport import WWordCounts, family_formula_word


W_BLOCK_TYPES: Mapping[int, tuple[int, int]] = {
    1: (4, 3),
    2: (6, 2),
    3: (16, 2),
    4: (18, 1),
}

BAYKUR_KORKMAZ_SOURCE = {
    "paper": (
        "R. Inanc Baykur and Mustafa Korkmaz, Small Lefschetz fibrations "
        "and exotic 4-manifolds"
    ),
    "arxiv": "1510.00089v2",
    "url": "https://arxiv.org/abs/1510.00089v2",
    "pdf_sha256": "63297b4a2d54a3ae8605e4486d2d6719b7faca48b020541f7367f5641a3beb3b",
    "source_archive_sha256": "676d5906286dc7e453a3c2e792d9236b9b2553da4d103ec5a616aeee3b73cd39",
    "textual_locations": {
        "W1": "Section 3.2, theorem labeled `thesmallest`",
        "W2_W3_W4": "Section 3.3, `Other small genus-2 Lefschetz fibrations`",
        "type_constraints": "lemma labeled `constraints` (published Lemma 5)",
        "published_indecomposability": (
            "proposition labeled `difftypes` (published Proposition 9)"
        ),
        "published_hat_W6": (
            "Section 5.2 display defining widehat(W)_6=W4 W1"
        ),
    },
}


@dataclass(frozen=True, slots=True)
class DFiberSumProfile:
    m: int
    r: int
    counts: WWordCounts
    block_word: tuple[int, ...]
    nonseparating: int
    separating: int
    boundary_power: int
    section_square: int
    summand_type_multiset: tuple[tuple[int, int], ...]


def _validate_natural(name: str, value: int, *, positive: bool = False) -> None:
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError(f"{name} must be an integer")
    lower = 1 if positive else 0
    if value < lower:
        qualifier = "positive" if positive else "nonnegative"
        raise ValueError(f"{name} must be {qualifier}")


def satisfies_genus2_type_constraints(nonseparating: int, separating: int) -> bool:
    """Baykur--Korkmaz Lemma 5 necessary conditions for a nontrivial fibration."""

    _validate_natural("nonseparating", nonseparating)
    _validate_natural("separating", separating)
    if nonseparating + separating == 0:
        return False
    return (
        (nonseparating + 2 * separating) % 10 == 0
        and 2 * nonseparating - separating >= 3
        and nonseparating + 7 * separating >= 20
    )


def admissible_proper_type_splits(
    nonseparating: int, separating: int
) -> tuple[tuple[tuple[int, int], tuple[int, int]], ...]:
    """List unordered two-summand splits not excluded by the type constraints."""

    _validate_natural("nonseparating", nonseparating)
    _validate_natural("separating", separating)
    splits: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    for left_n in range(nonseparating + 1):
        for left_s in range(separating + 1):
            right = (nonseparating - left_n, separating - left_s)
            left = (left_n, left_s)
            if not satisfies_genus2_type_constraints(*left):
                continue
            if not satisfies_genus2_type_constraints(*right):
                continue
            splits.add(tuple(sorted((left, right))))
    return tuple(sorted(splits))


def indecomposable_by_type_constraints(nonseparating: int, separating: int) -> bool:
    """Whether every nontrivial two-summand fiber-sum split is impossible."""

    return not admissible_proper_type_splits(nonseparating, separating)


def w_block_indecomposability_audit() -> dict[str, Any]:
    """Return the exact arithmetic audit for all four summand types."""

    rows = []
    for label, type_pair in W_BLOCK_TYPES.items():
        splits = admissible_proper_type_splits(*type_pair)
        rows.append(
            {
                "block": f"W{label}",
                "type": list(type_pair),
                "admissible_proper_splits": [
                    [list(left), list(right)] for left, right in splits
                ],
                "indecomposable_by_type_constraints": not splits,
                "literature_status": (
                    "stated in Baykur--Korkmaz Proposition 9"
                    if label in (1, 2, 4)
                    else (
                        "derived here from Baykur--Korkmaz Lemma 5; "
                        "no novelty claimed"
                    )
                ),
            }
        )
    return {
        "source": BAYKUR_KORKMAZ_SOURCE,
        "necessary_conditions": [
            "n+2s is divisible by 10",
            "2n-s >= 3",
            "n+7s >= 20",
        ],
        "reason_two_summands_suffice": (
            "any decomposition into three or more summands first groups into "
            "a nontrivial two-summand decomposition"
        ),
        "rows": rows,
        "all_four_indecomposable": all(
            row["indecomposable_by_type_constraints"] for row in rows
        ),
    }


def d_fiber_sum_profile(m: int, r: int) -> DFiberSumProfile:
    """Return the profile of `D_(m,r)` from the W-block family theorem."""

    _validate_natural("m", m, positive=True)
    _validate_natural("r", r)
    if r > m:
        raise ValueError("r <= m is required")
    counts = WWordCounts(m - r, r, r, m - r)
    block_word = family_formula_word(m, 0, m, r)
    nonseparating = sum(
        counts.as_tuple()[label - 1] * W_BLOCK_TYPES[label][0]
        for label in W_BLOCK_TYPES
    )
    separating = sum(
        counts.as_tuple()[label - 1] * W_BLOCK_TYPES[label][1]
        for label in W_BLOCK_TYPES
    )
    types = tuple(
        sorted(
            type_pair
            for label, type_pair in W_BLOCK_TYPES.items()
            for _ in range(counts.as_tuple()[label - 1])
        )
    )
    return DFiberSumProfile(
        m=m,
        r=r,
        counts=counts,
        block_word=block_word,
        nonseparating=nonseparating,
        separating=separating,
        boundary_power=2 * m,
        section_square=-2 * m,
        summand_type_multiset=types,
    )


def d_profiles_are_pairwise_distinct(m: int) -> bool:
    """Check the type-multiset distinction among `r=0,...,m`."""

    _validate_natural("m", m, positive=True)
    profiles = [d_fiber_sum_profile(m, r) for r in range(m + 1)]
    keys = [profile.summand_type_multiset for profile in profiles]
    return len(set(keys)) == m + 1


def d_family_geometric_audit(max_m_check: int = 12) -> dict[str, Any]:
    """Return theorem-level formulas plus a finite arithmetic sanity check."""

    _validate_natural("max_m_check", max_m_check, positive=True)
    indecomposable = w_block_indecomposability_audit()
    samples = []
    for m in range(1, max_m_check + 1):
        profiles = [d_fiber_sum_profile(m, r) for r in range(m + 1)]
        samples.append(
            {
                "m": m,
                "profile_count": len(profiles),
                "pairwise_distinct_type_multisets": d_profiles_are_pairwise_distinct(m),
                "common_type": [22 * m, 4 * m],
                "common_boundary_power": 2 * m,
                "common_section_square": -2 * m,
                "summand_count": 2 * m,
            }
        )
    return {
        "claim_separation": {
            "arithmetic_and_type_distinction": {
                "level": "exact_external",
                "basis": "exact integer formulas and deterministic tests",
            },
            "W1_W2_W4_indecomposability": {
                "level": "assumption",
                "basis": "Baykur--Korkmaz Proposition 9",
            },
            "W3_indecomposability": {
                "level": "exact_external",
                "basis": "complete integer split audit from published necessary conditions",
            },
            "section_preserving_interpretation": {
                "level": "assumption",
                "basis": "standard mapping-class factorization correspondence",
            },
            "novelty_of_profile_family": {
                "level": "conjecture",
                "basis": "dated negative literature search only",
            },
        },
        "profile_equivalence_definition": (
            "two decompositions have the same type profile when their "
            "multisets of (nonseparating,separating) summand types agree"
        ),
        "scope_warning": (
            "the type arithmetic alone does not classify gluing maps or every "
            "individual neck; the cut-and-cap Euler argument in "
            "docs/04_embedded_system_invariant.md proves that the full "
            "D_(m,r) neck systems are ambiently inequivalent"
        ),
        "indecomposability": indecomposable,
        "symbolic_formulas": {
            "D_m_r": "W1^(m-r) W2^r W3^r W4^(m-r)",
            "type": ["22m", "4m"],
            "boundary_product": "t_delta^(2m)",
            "distinguished_section_square": "-2m",
            "indecomposable_summands": "2m",
            "pairwise_distinct_profiles": "m+1",
            "distinction_witness": (
                "r is the multiplicity of the unique summand type (6,2), "
                "equivalently of (16,2)"
            ),
        },
        "finite_sanity_check_only": {
            "max_m": max_m_check,
            "samples": samples,
        },
    }
