"""Reusable W_1/W_2/W_3/W_4 substitution-transport infrastructure.

This module stays on the algebraic side:

* It records the exact block decomposition used for the Baykur–Korkmaz words.
* It proves the EPx ~ xPE shuttle formula by explicit Hurwitz operations.
* It gives an explicit algorithm for the W-family certificates, including
  the request-form `W1^(a-r) W2^(b+r) W3^r W4^(c-r) -> W1^a W2^b W4^c`.
* It provides a bounded block-word connectivity audit (length <= 8 blocks).
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from functools import lru_cache
import itertools
import json
import math
from typing import Any, Mapping, Sequence

from .block_transport import (
    block_exchange_forward_positions,
    equal_product_block_shuttle_steps,
)
from .certificate import (
    CertificateBuilder,
    certificate_json,
    replay_certificate,
)
from .factorization import Factorization
from .substitution_transport import combined_instance, w4w1_to_w2w3_certificate

W1_LABEL = 1
W2_LABEL = 2
W3_LABEL = 3
W4_LABEL = 4
BLOCK_LABELS = (W1_LABEL, W2_LABEL, W3_LABEL, W4_LABEL)

W1_COUNT_WEIGHT = 4
W2_COUNT_WEIGHT = 6
W3_COUNT_WEIGHT = 16
W4_COUNT_WEIGHT = 18
KERNEL_VECTOR = (1, -1, -1, 1)
INVARIANT_MATRIX = (
    (1, 1, 1, 1),
    (4, 6, 16, 18),
    (3, 2, 2, 1),
)


@dataclass(frozen=True, slots=True)
class WWordCounts:
    w1: int
    w2: int
    w3: int
    w4: int

    def as_tuple(self) -> tuple[int, int, int, int]:
        return (self.w1, self.w2, self.w3, self.w4)

    @property
    def total_blocks(self) -> int:
        return self.w1 + self.w2 + self.w3 + self.w4

    @property
    def invariant_k(self) -> int:
        return self.total_blocks

    @property
    def invariant_n(self) -> int:
        return (
            W1_COUNT_WEIGHT * self.w1
            + W2_COUNT_WEIGHT * self.w2
            + W3_COUNT_WEIGHT * self.w3
            + W4_COUNT_WEIGHT * self.w4
        )

    @property
    def invariant_s(self) -> int:
        return 3 * self.w1 + 2 * self.w2 + 2 * self.w3 + 1 * self.w4

    @property
    def abcs(self) -> tuple[int, int, int]:
        """Return the integral family chart `(a,b,c)`.

        Here `a = w1 + w3`, `b = w2 - w3`, `c = w4 + w3`,
        which is the inverse parameterization of
        `W1^(a-r) W2^(b+r) W3^r W4^(c-r)`.

        For an arbitrary nonnegative count vector, `b` can be negative.  The
        feasible parameter interval is then
        `max(0,-b) <= r <= min(a,c)`.  This is why arbitrary invariant classes
        cannot be normalized by blindly setting `r=0`.
        """

        return (self.w1 + self.w3, self.w2 - self.w3, self.w4 + self.w3)

    @property
    def substitution_r(self) -> int:
        """Return the r-value in the `(a,b,c,r)` parameterization."""

        return self.w3

    def same_invariants_as(self, other: "WWordCounts") -> bool:
        return (
            self.invariant_k == other.invariant_k
            and self.invariant_n == other.invariant_n
            and self.invariant_s == other.invariant_s
        )


def _validate_nonnegative(name: str, value: int) -> None:
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError(f"{name} must be an integer")
    if value < 0:
        raise ValueError(f"{name} must be nonnegative")


def _validate_symbol(word: int) -> None:
    if word not in BLOCK_LABELS:
        raise ValueError(f"invalid block symbol {word!r}")


def block_counts(word: Sequence[int]) -> WWordCounts:
    for symbol in word:
        _validate_symbol(symbol)
    return WWordCounts(*_count_vector(word))


def _count_vector(word: Sequence[int]) -> tuple[int, int, int, int]:
    w1 = word.count(W1_LABEL)
    w2 = word.count(W2_LABEL)
    w3 = word.count(W3_LABEL)
    w4 = word.count(W4_LABEL)
    return (w1, w2, w3, w4)


def invariant_vector(word: Sequence[int]) -> tuple[int, int, int]:
    counts = block_counts(word)
    return (counts.invariant_k, counts.invariant_n, counts.invariant_s)


def invariant_kernel_generator() -> tuple[int, int, int, int]:
    return KERNEL_VECTOR


def invariant_matrix() -> tuple[tuple[int, ...], ...]:
    """Return the `(k,n,s)` matrix with columns `W1,...,W4`."""

    return INVARIANT_MATRIX


def difference_invariant_kernel(
    left: Sequence[int], right: Sequence[int]
) -> int | None:
    """Return t such that left-right = t*(1,-1,-1,1), or None."""

    l = block_counts(left).as_tuple()
    r = block_counts(right).as_tuple()
    diff = tuple(li - ri for li, ri in zip(l, r, strict=True))
    t = diff[0]
    if diff[1] == -t and diff[2] == -t and diff[3] == t:
        return t
    return None


def check_invariant_class_same(left: Sequence[int], right: Sequence[int]) -> bool:
    return invariant_vector(left) == invariant_vector(right)


def classify_counts(total: int, invariant_n: int, invariant_s: int) -> tuple[int, int, int]:
    """Recover the integral family chart `(a,b,c)` from `(k,n,s)`.

    Solve:
      k = a+b+c
      n = 4a+6b+18c
      s = 3a+2b+c

    with unique integer solution when it exists.  The result is an affine
    chart, not necessarily a nonnegative count vector: `b<0` occurs, for
    example, in the invariant class containing the single block `W3`.
    """

    for value_name, value in {"k": total, "n": invariant_n, "s": invariant_s}.items():
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError(f"{value_name} must be an integer")
    if total < 0:
        raise ValueError("k must be nonnegative")
    numerator = invariant_n + 12 * invariant_s - 30 * total
    if numerator % 10 != 0:
        raise ValueError("no integer solution for (a,b,c)")
    a = numerator // 10
    b = invariant_s - total - 2 * a
    c = total - a - b
    return (a, b, c)


def _block_lengths(instance=None) -> tuple[int, int, int, int]:
    inst = instance or combined_instance()
    return (
        len(inst.w1.factors),
        len(inst.w2.factors),
        len(inst.w3.factors),
        len(inst.w4.factors),
    )


@dataclass(frozen=True, slots=True)
class ActualClosedWInstance:
    """Source-locked capped W-blocks in the faithful genus-2 model."""

    model: Any
    w1: Factorization[Any]
    w2: Factorization[Any]
    w3: Factorization[Any]
    w4: Factorization[Any]
    expansion: Factorization[Any]
    common_factor: Any
    source: Factorization[Any]
    target: Factorization[Any]
    source_lock: Mapping[str, Any]


def _multiply_elements(model: Any, elements: Sequence[Any]) -> Any:
    result = model.identity()
    for element in elements:
        result = model.multiply(result, element)
    return result


def _conjugate_element(model: Any, conjugator: Any, element: Any) -> Any:
    return _multiply_elements(
        model, (conjugator, element, model.inverse(conjugator))
    )


@lru_cache(maxsize=1)
def actual_closed_w_instance() -> ActualClosedWInstance:
    """Build the actual capped genus-2 specialization of all four W-blocks.

    `W1` uses only the algebraic chain formulas printed in Baykur--Korkmaz,
    arXiv:1510.00089v2, Section 3.2.  `W2` uses Korkmaz's textual beta formulas
    specialized to genus two, as already source-locked by
    :func:`huang_hurwitz.matsumoto.matsumoto_factorization`.  No curve is
    inferred from a figure.  Capping is deliberate: the boundary-sensitive
    theorem is proved universally in `Gamma_2^1`, while this instance supplies
    an independent exact mapping-class representation check.
    """

    from .genus2 import GenusTwoHyperellipticModel
    from .matsumoto import (
        BAYKUR_KORKMAZ_SOURCE,
        MATSUMOTO_SOURCE,
        matsumoto_factorization,
    )

    model = GenusTwoHyperellipticModel()
    word = model.word

    c = word(1, 2).power(6)
    d = word(3, 4).power(6)
    e = _conjugate_element(model, word(4, 3), c)
    x1 = _conjugate_element(model, word(4, 3, 3, 4), word(2))
    x2 = _conjugate_element(model, word(1, 1, 3), x1)
    x3 = _conjugate_element(model, word(1, 1, 3), x2)
    x4_conjugator = model.inverse(word(2, 1, 1, 2))
    x4 = _conjugate_element(model, x4_conjugator, word(3))

    w1 = Factorization((e, x1, x2, x3, d, c, x4))
    w2 = matsumoto_factorization()
    expansion_factors = tuple(
        word(generator) for _ in range(6) for generator in (1, 2)
    )
    expansion = Factorization(expansion_factors)
    w3 = Factorization((e, x1, x2, x3, d) + expansion_factors + (x4,))
    w4 = Factorization(w2.factors[:7] + expansion_factors)

    if not model.equal(expansion.product(model), c):
        raise AssertionError("actual capped 2-chain expansion is not t_c")
    if not model.equal(w2.factors[-1], c):
        raise AssertionError("actual Matsumoto separating factor is not t_c")
    for name, block in (("W1", w1), ("W2", w2), ("W3", w3), ("W4", w4)):
        if not model.is_identity(block.product(model)):
            raise AssertionError(f"actual capped {name} product is not identity")

    source = Factorization(w4.factors + w1.factors)
    target = Factorization(w2.factors + w3.factors)
    return ActualClosedWInstance(
        model=model,
        w1=w1,
        w2=w2,
        w3=w3,
        w4=w4,
        expansion=expansion,
        common_factor=c,
        source=source,
        target=target,
        source_lock={
            "W1_and_W3": BAYKUR_KORKMAZ_SOURCE,
            "W2": MATSUMOTO_SOURCE,
            "W4": (
                "Baykur--Korkmaz textual W2 with its second t_c replaced by "
                "the textual (t_c1 t_c2)^6 expansion"
            ),
            "figure_encoding_used": False,
        },
    )


def block_word_to_factorization(
    blocks: Sequence[int], instance=None
) -> Factorization[Any]:
    inst = instance or combined_instance()
    block_factors = (inst.w1.factors, inst.w2.factors, inst.w3.factors, inst.w4.factors)
    for symbol in blocks:
        _validate_symbol(symbol)
    factors = []
    for symbol in blocks:
        factors.extend(block_factors[symbol - 1])
    return Factorization(tuple(factors))


def _validate_int(name: str, value: int) -> None:
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError(f"{name} must be an integer")


def family_formula_word(a: int, b: int, c: int, r: int) -> tuple[int, ...]:
    """Return `W1^(a-r) W2^(b+r) W3^r W4^(c-r)` as symbols."""

    _validate_nonnegative("a", a)
    _validate_int("b", b)
    _validate_nonnegative("c", c)
    _validate_nonnegative("r", r)
    r_min = max(0, -b)
    r_max = min(a, c)
    if not r_min <= r <= r_max:
        raise ValueError(
            f"max(0, -b) <= r <= min(a, c) is required (got r={r}, "
            f"valid interval [{r_min}, {r_max}])"
        )
    return (
        (W1_LABEL,) * (a - r)
        + (W2_LABEL,) * (b + r)
        + (W3_LABEL,) * r
        + (W4_LABEL,) * (c - r)
    )


def feasible_family_interval(
    total: int, invariant_n: int, invariant_s: int
) -> tuple[int, int, int, int, int]:
    """Return `(a,b,c,r_min,r_max)` for a realizable invariant class.

    Nonnegative count vectors in the class are exactly

    `W1^(a-r) W2^(b+r) W3^r W4^(c-r)`

    for integral `r_min <= r <= r_max`, where
    `r_min=max(0,-b)` and `r_max=min(a,c)`.
    """

    a, b, c = classify_counts(total, invariant_n, invariant_s)
    r_min = max(0, -b)
    r_max = min(a, c)
    if r_min > r_max:
        raise ValueError("the invariant triple has no nonnegative W-count vector")
    return (a, b, c, r_min, r_max)


def canonical_counts(counts: WWordCounts) -> WWordCounts:
    """Return the unique inverse-saturated count vector in the class.

    Replacing `W2 W3` by `W4 W1` decreases the family parameter.  Repeating it
    `min(#W2,#W3)` times reaches the unique endpoint with `#W2=0` or `#W3=0`.
    """

    for name, value in zip(
        ("w1", "w2", "w3", "w4"), counts.as_tuple(), strict=True
    ):
        _validate_nonnegative(name, value)
    substitutions = min(counts.w2, counts.w3)
    return WWordCounts(
        counts.w1 + substitutions,
        counts.w2 - substitutions,
        counts.w3 - substitutions,
        counts.w4 + substitutions,
    )


def sorted_block_word(counts: WWordCounts) -> tuple[int, ...]:
    """Return `W1^a1 W2^a2 W3^a3 W4^a4`."""

    for name, value in zip(
        ("w1", "w2", "w3", "w4"), counts.as_tuple(), strict=True
    ):
        _validate_nonnegative(name, value)
    return (
        (W1_LABEL,) * counts.w1
        + (W2_LABEL,) * counts.w2
        + (W3_LABEL,) * counts.w3
        + (W4_LABEL,) * counts.w4
    )


def canonical_block_word(word: Sequence[int]) -> tuple[int, ...]:
    """Canonical normal form for an arbitrary finite W-block word."""

    return sorted_block_word(canonical_counts(block_counts(word)))


def canonical_family_word_from_counts(counts: WWordCounts) -> tuple[int, ...]:
    """Backward-compatible alias for the arbitrary-class normal form."""

    return sorted_block_word(canonical_counts(counts))


def local_epx_to_xep_certificate() -> dict[str, Any]:
    """Construct EPx ~ xEP from explicit Hurwitz shuttle moves.

    No precomputed certificate is imported; this is the symbolic proof.
    """

    from .substitution_transport import local_instance

    instance = local_instance()
    # local_instance().model has 25 generators: R(1..7), P(8..12), q(13), x(14), E_prefix(15..25).
    model = instance.model
    e = instance.expansion.factors
    p = tuple(model.generator(i) for i in range(8, 13))
    x = instance.common_factor
    source = Factorization(e + p + (x,))
    target = Factorization((x,) + p + e)
    builder = CertificateBuilder(
        source,
        model,
        title="Baykur-Korkmaz local lemma EPx ~_H xPE",
        metadata={
            "claim_status": "exact_external",
            "source_lemma": "EPx -> xPE from the equal-product shuttle formula",
            "source": "Baykur-Korkmaz W4W1W relation",
            "steps_formula": "n*m + k*m + m*(m-1) + k*n",
            "indices": "zero-based",
        },
    )
    for direction, index in equal_product_block_shuttle_steps(12, 5, 1):
        if direction == "forward":
            builder.forward_hurwitz(index)
        else:
            builder.inverse_hurwitz(index)
    if not builder.current.equal(target, model):
        raise AssertionError("EPx local shuttle certificate missed target")
    certificate = builder.as_dict()
    replay = replay_certificate(certificate, model)
    if not replay.final.equal(target, model):
        raise AssertionError("EPx shuttle certificate failed replay")
    return certificate


def w4w1_to_w2w3_symbolic_certificate(instance=None) -> dict[str, Any]:
    """Construct `W4 W1 ~ W2 W3` from Hurwitz-moves only."""

    inst = instance or combined_instance()
    builder = CertificateBuilder(
        Factorization(inst.w4.factors + inst.w1.factors),
        inst.model,
        title="W4 W1 to W2 W3 by symbolic shuttle",
        metadata={
            "claim_status": "exact_external",
            "source": (
                "Baykur-Korkmaz 4-chain definition and relation "
                "(t_{c1}t_{c2})^6 = t_c"
            ),
            "boundary_total": inst.model.encode(inst.boundary_total),
            "formula_steps": "5*1 + 12*1 + 1*0 + 12*5 = 77",
        },
    )

    # W4 = R + E, W1 = P + x + Q, so the E x shuttle is at offset |R|=7.
    for direction, index in equal_product_block_shuttle_steps(12, 5, 1, offset=7):
        if direction == "forward":
            builder.forward_hurwitz(index)
        else:
            builder.inverse_hurwitz(index)
    expected = Factorization(inst.w2.factors + inst.w3.factors)
    if not builder.current.equal(expected, inst.model):
        raise AssertionError("symbolic W4W1 shuttle missed W2W3")
    certificate = builder.as_dict()
    replay = replay_certificate(certificate, inst.model)
    if not replay.final.equal(expected, inst.model):
        raise AssertionError("symbolic W4W1 shuttle failed replay")
    return certificate


@lru_cache(maxsize=1)
def _actual_closed_w4w1_certificate_cached() -> dict[str, Any]:
    instance = actual_closed_w_instance()
    builder = CertificateBuilder(
        instance.source,
        instance.model,
        title="Capped actual genus-2 W4 W1 to W2 W3",
        metadata={
            "claim_status": "exact_external",
            "scope": "actual capped Mod(Sigma_2) representation check",
            "boundary_claim": (
                "not inferred from capping; the Gamma_2^1 statement is the "
                "universal specialization of the same elementary replay"
            ),
            "source_lock": dict(instance.source_lock),
            "model_uses_homology_only": False,
            "indices": "zero-based",
        },
    )
    for direction, index in equal_product_block_shuttle_steps(12, 5, 1, offset=7):
        if direction == "forward":
            builder.forward_hurwitz(index)
        else:
            builder.inverse_hurwitz(index)
    if not builder.current.equal(instance.target, instance.model):
        raise AssertionError("actual capped 77-move replay missed W2W3")
    certificate = builder.as_dict()
    replay = replay_certificate(certificate, instance.model)
    if replay.steps_checked != 77 or not replay.final.equal(
        instance.target, instance.model
    ):
        raise AssertionError("actual capped W-block certificate failed replay")
    return certificate


def actual_closed_w4w1_to_w2w3_certificate() -> dict[str, Any]:
    """Return a JSON-safe copy of the actual capped 77-move certificate."""

    return json.loads(certificate_json(_actual_closed_w4w1_certificate_cached()))


def _find_symbol_offset(
    word: Sequence[int],
    lengths: tuple[int, int, int, int],
    position: int,
) -> int:
    """Return starting factor index for a block-symbol at position."""

    if position < 0 or position >= len(word):
        raise IndexError("block position is outside the word")
    return sum(lengths[word[idx] - 1] for idx in range(position))


def _append_adjacent_swap(
    instance,
    builder: CertificateBuilder[Any],
    word: list[int],
    left_position: int,
) -> None:
    """Swap symbols at `left_position` and `left_position+1` by block exchange."""

    if left_position < 0 or left_position + 1 >= len(word):
        raise IndexError("swap index out of bounds")
    left = word[left_position]
    right = word[left_position + 1]
    lengths = _block_lengths(instance)
    left_length = lengths[left - 1]
    right_length = lengths[right - 1]
    offset = _find_symbol_offset(word, lengths, left_position)
    for _, index in enumerate(
        block_exchange_forward_positions(left_length, right_length, offset=offset)
    ):
        builder.forward_hurwitz(index)
    word[left_position], word[left_position + 1] = (
        word[left_position + 1],
        word[left_position],
    )


def _append_w4w1_relation(
    instance,
    builder: CertificateBuilder[Any],
    word: list[int],
    relation_position: int,
    *,
    inverse: bool = False,
) -> None:
    """Apply W4W1->W2W3 (`inverse=False`) or W2W3->W4W1 (`inverse=True`)."""

    if relation_position < 0 or relation_position + 1 >= len(word):
        raise IndexError("relation position is out of bounds")
    expected = (W4_LABEL, W1_LABEL) if not inverse else (W2_LABEL, W3_LABEL)
    if (word[relation_position], word[relation_position + 1]) != expected:
        raise ValueError("relation window is not the expected adjacent pair")

    offset = _find_symbol_offset(word, _block_lengths(instance), relation_position)
    steps = equal_product_block_shuttle_steps(12, 5, 1, offset=offset + 7)
    if inverse:
        steps = tuple(reversed(steps))
    for direction, index in steps:
        if inverse:
            direction = "inverse" if direction == "forward" else "forward"
        if direction == "forward":
            builder.forward_hurwitz(index)
        else:
            builder.inverse_hurwitz(index)
    if inverse:
        word[relation_position : relation_position + 2] = (W4_LABEL, W1_LABEL)
    else:
        word[relation_position : relation_position + 2] = (W2_LABEL, W3_LABEL)


def _find_adjacent_pair(word: Sequence[int], pair: tuple[int, int]) -> int:
    """Return first index where `pair` occurs in adjacent positions."""

    for index in range(len(word) - 1):
        if word[index] == pair[0] and word[index + 1] == pair[1]:
            return index
    raise ValueError(f"adjacent pair {pair} was not found")


def _sort_blocks_by_family_chart(
    instance,
    builder: CertificateBuilder[Any],
    word: list[int],
    target_counts: WWordCounts,
) -> None:
    """Sort to canonical family-chart order `W1^a W2^b W3^c W4^d`."""

    target = tuple(
        (W1_LABEL,) * target_counts.w1
        + (W2_LABEL,) * target_counts.w2
        + (W3_LABEL,) * target_counts.w3
        + (W4_LABEL,) * target_counts.w4
    )
    _stable_reorder_to_target(instance, builder, word, target)


def _stable_reorder_to_target(
    instance,
    builder: CertificateBuilder[Any],
    word: list[int],
    target: Sequence[int],
) -> None:
    """Reorder `word` to `target` using adjacent block swaps only."""

    if len(word) != len(target):
        raise ValueError("source and target lengths differ")
    for index, target_symbol in enumerate(target):
        if target_symbol not in BLOCK_LABELS:
            raise ValueError("target contains invalid symbols")
        if word[index] == target_symbol:
            continue
        found_at = word.index(target_symbol, index)
        for pos in range(found_at - 1, index - 1, -1):
            _append_adjacent_swap(instance, builder, word, pos)


def _append_normalize_to_canonical(
    instance: Any,
    builder: CertificateBuilder[Any],
    word: list[int],
) -> tuple[int, ...]:
    """Emit the deterministic reduction of `word` to its canonical form."""

    counts = block_counts(word)
    _stable_reorder_to_target(instance, builder, word, sorted_block_word(counts))
    substitutions = min(counts.w2, counts.w3)
    for _ in range(substitutions):
        counts = block_counts(word)
        relation_position = _find_adjacent_pair(word, (W2_LABEL, W3_LABEL))
        _append_w4w1_relation(
            instance, builder, word, relation_position, inverse=True
        )
        next_counts = WWordCounts(
            counts.w1 + 1,
            counts.w2 - 1,
            counts.w3 - 1,
            counts.w4 + 1,
        )
        _stable_reorder_to_target(
            instance, builder, word, sorted_block_word(next_counts)
        )

    expected = canonical_block_word(word)
    if tuple(word) != expected:
        raise AssertionError("deterministic W-block normalization missed normal form")
    return expected


def _append_inverse_certificate_steps(
    builder: CertificateBuilder[Any], certificate: Mapping[str, Any]
) -> None:
    """Append the exact inverse of a pure-Hurwitz certificate."""

    for step in reversed(certificate.get("steps", [])):
        kind = step.get("kind")
        index = step.get("index")
        if not isinstance(index, int) or isinstance(index, bool):
            raise ValueError("a Hurwitz certificate step needs an integer index")
        if kind == "forward_hurwitz":
            builder.inverse_hurwitz(index)
        elif kind == "inverse_hurwitz":
            builder.forward_hurwitz(index)
        else:
            raise ValueError("only pure-Hurwitz steps can be inverted here")


def w_block_equivalence_certificate(
    source: Sequence[int],
    target: Sequence[int],
    *,
    instance: Any | None = None,
) -> dict[str, Any]:
    """Construct a pure-Hurwitz certificate iff two W-words share `(k,n,s)`.

    Both endpoints are deterministically reduced to the unique sorted normal
    form with `#W2=0` or `#W3=0`.  The target reduction is then replayed in
    reverse.  Every block swap and every `W2 W3 -> W4 W1` substitution expands
    into elementary zero-based Hurwitz moves.
    """

    source_word = tuple(source)
    target_word = tuple(target)
    source_counts = block_counts(source_word)
    target_counts = block_counts(target_word)
    if not source_counts.same_invariants_as(target_counts):
        raise ValueError("W-block words have different (k,n,s) invariants")
    kernel_parameter = difference_invariant_kernel(source_word, target_word)
    if kernel_parameter is None:
        raise AssertionError("equal invariants escaped the primitive kernel")

    inst = instance or combined_instance()
    normal_form = canonical_block_word(source_word)
    if canonical_block_word(target_word) != normal_form:
        raise AssertionError("equal invariant triples produced different normal forms")

    builder = CertificateBuilder(
        block_word_to_factorization(source_word, instance=inst),
        inst.model,
        title=f"W-block normal-form certificate {source_word} -> {target_word}",
        metadata={
            "claim_status": "exact_external",
            "source_block_word": source_word,
            "target_block_word": target_word,
            "source_counts": source_counts.as_tuple(),
            "target_counts": target_counts.as_tuple(),
            "invariants": {
                "k": source_counts.invariant_k,
                "n": source_counts.invariant_n,
                "s": source_counts.invariant_s,
            },
            "count_difference_kernel_parameter": kernel_parameter,
            "kernel_generator": KERNEL_VECTOR,
            "canonical_block_word": normal_form,
            "algorithm": (
                "stable-sort blocks; repeatedly apply W2W3->W4W1 until "
                "W2 or W3 is exhausted; reverse the target reduction"
            ),
            "primitive_operations": [
                "forward_hurwitz",
                "inverse_hurwitz",
            ],
            "global_conjugation_used": False,
            "indices": "zero-based",
        },
    )
    source_working = list(source_word)
    reached = _append_normalize_to_canonical(
        inst, builder, source_working
    )
    if reached != normal_form:
        raise AssertionError("source reduction reached the wrong normal form")

    target_builder = CertificateBuilder(
        block_word_to_factorization(target_word, instance=inst),
        inst.model,
        title="temporary target-to-normal-form W-block reduction",
    )
    target_working = list(target_word)
    target_reached = _append_normalize_to_canonical(
        inst, target_builder, target_working
    )
    if target_reached != normal_form:
        raise AssertionError("target reduction reached the wrong normal form")
    _append_inverse_certificate_steps(builder, target_builder.as_dict())

    expected = block_word_to_factorization(target_word, instance=inst)
    if not builder.current.equal(expected, inst.model):
        raise AssertionError("W-block equivalence construction missed target")
    certificate = builder.as_dict()
    replay = replay_certificate(certificate, inst.model)
    if not replay.final.equal(expected, inst.model):
        raise AssertionError("W-block normal-form certificate failed replay")
    return certificate


def w_family_family_certificate(
    a: int,
    b: int,
    c: int,
    r: int,
    r_target: int = 0,
    *,
    instance=None,
) -> dict[str, Any]:
    """Certificate for the one-parameter family relation with fixed `(a,b,c)`.

    Source: `W1^(a-r) W2^(b+r) W3^r W4^(c-r)`
    Target: `W1^(a-r_target) W2^(b+r_target) W3^(r_target) W4^(c-r_target)`.

    The construction works in either direction by reducing both endpoints to
    the canonical normal form and reversing the target reduction.
    """

    _validate_nonnegative("a", a)
    _validate_int("b", b)
    _validate_nonnegative("c", c)
    _validate_nonnegative("r", r)
    _validate_nonnegative("r_target", r_target)
    r_min = max(0, -b)
    r_max = min(a, c)
    if not r_min <= r <= r_max:
        raise ValueError(
            f"max(0, -b) <= r <= min(a, c) is required (got r={r}, "
            f"valid interval [{r_min}, {r_max}])"
        )
    if not r_min <= r_target <= r_max:
        raise ValueError(
            f"max(0, -b) <= r_target <= min(a, c) is required "
            f"(got r_target={r_target}, valid interval [{r_min}, {r_max}])"
        )
    source_word = family_formula_word(a, b, c, r)
    target_word = family_formula_word(a, b, c, r_target)
    certificate = w_block_equivalence_certificate(
        source_word, target_word, instance=instance
    )
    certificate["title"] = (
        f"Family transport W1^{a-r} W2^{b+r} W3^{r} W4^{c-r} "
        f"-> W1^{a-r_target} W2^{b+r_target} W3^{r_target} W4^{c-r_target}"
    )
    certificate["metadata"]["family_formula"] = {
        "a": a,
        "b": b,
        "c": c,
        "r": r,
        "r_target": r_target,
    }
    return certificate


def w_block_neighbors(word: Sequence[int]) -> list[tuple[int, ...]]:
    """Adjacent swaps and one substitution step on block words."""

    for symbol in word:
        _validate_symbol(symbol)
    neighbors: set[tuple[int, ...]] = set()
    if not word:
        return []
    n = len(word)
    for i in range(n - 1):
        swapped = list(word)
        swapped[i], swapped[i + 1] = swapped[i + 1], swapped[i]
        if tuple(swapped) != tuple(word):
            neighbors.add(tuple(swapped))
        if word[i : i + 2] == (W4_LABEL, W1_LABEL):
            substituted = list(word)
            substituted[i : i + 2] = (W2_LABEL, W3_LABEL)
            neighbors.add(tuple(substituted))
        if word[i : i + 2] == (W2_LABEL, W3_LABEL):
            substituted = list(word)
            substituted[i : i + 2] = (W4_LABEL, W1_LABEL)
            neighbors.add(tuple(substituted))
    return sorted(neighbors)


def block_word_components_upto(total_blocks: int = 8) -> dict[str, Any]:
    """Exhaustively enumerate block-word components with swaps + substitutions.

    This is a bounded combinatorial audit only (not part of the theorem proof).
    """

    if not isinstance(total_blocks, int) or isinstance(total_blocks, bool):
        raise ValueError("total_blocks must be an integer")
    if total_blocks < 0:
        raise ValueError("total_blocks must be nonnegative")

    return json.loads(json.dumps(_block_word_components_cached(total_blocks)))


@lru_cache(maxsize=None)
def _block_word_components_cached(total_blocks: int) -> dict[str, Any]:
    components: list[dict[str, Any]] = []
    invariant_component_counts: dict[tuple[int, int, int], int] = {}
    invariant_word_counts: dict[tuple[int, int, int], int] = {}
    visited: set[tuple[int, ...]] = set()
    count_vectors_seen: set[tuple[int, int, int, int]] = set()

    for k in range(total_blocks + 1):
        for base_word in itertools.product(BLOCK_LABELS, repeat=k):
            word = tuple(base_word)
            if word in visited:
                continue
            queue = deque([word])
            component: set[tuple[int, ...]] = set()
            while queue:
                current = queue.popleft()
                if current in visited:
                    continue
                visited.add(current)
                component.add(current)
                for neighbor in w_block_neighbors(current):
                    if len(neighbor) == k and neighbor not in visited:
                        queue.append(neighbor)
            if not component:
                continue
            invariants = invariant_vector(next(iter(component)))
            normal_form = canonical_block_word(next(iter(component)))
            same_invariant = all(
                invariant_vector(item) == invariants for item in component
            )
            same_normal_form = all(
                canonical_block_word(item) == normal_form for item in component
            )
            component_count_vectors = {_count_vector(item) for item in component}
            count_vectors_seen.update(component_count_vectors)
            invariant_component_counts[invariants] = (
                invariant_component_counts.get(invariants, 0) + 1
            )
            invariant_word_counts[invariants] = (
                invariant_word_counts.get(invariants, 0) + len(component)
            )
            representative = min(component)
            components.append({
                "representative": list(representative),
                "size": len(component),
                "invariant": list(invariants),
                "canonical_normal_form": list(normal_form),
                "count_vector_count": len(component_count_vectors),
                "all_same_invariant": same_invariant,
                "all_same_normal_form": same_normal_form,
                "block_count": k,
            })

    components.sort(key=lambda item: tuple(item["representative"]))
    invariant_classes = [
        {
            "invariant": list(invariant),
            "component_count": invariant_component_counts[invariant],
            "word_count": invariant_word_counts[invariant],
        }
        for invariant in sorted(invariant_component_counts)
    ]
    expected_count_vectors = sum(
        math.comb(k + 3, 3) for k in range(total_blocks + 1)
    )

    return {
        "schema": "huang-hurwitz/w-block-family-audit/v2",
        "claim_status": "bounded_search",
        "move_set": [
            "swap any adjacent block symbols",
            "W4 W1 -> W2 W3",
            "W2 W3 -> W4 W1",
        ],
        "canonicalization": "none; full literal block words are BFS states",
        "pruning": "visited-state deduplication only",
        "state_cap": None,
        "max_block_count": total_blocks,
        "words_checked": sum(4**k for k in range(total_blocks + 1)),
        "count_vectors_checked": len(count_vectors_seen),
        "expected_count_vectors": expected_count_vectors,
        "component_count": len(components),
        "invariant_class_count": len(invariant_component_counts),
        "every_component_preserves_invariants": all(
            item["all_same_invariant"] for item in components
        ),
        "every_component_has_one_normal_form": all(
            item["all_same_normal_form"] for item in components
        ),
        "every_invariant_class_is_one_component": all(
            count == 1 for count in invariant_component_counts.values()
        ),
        "components": components,
        "invariant_classes": invariant_classes,
    }


def verify_block_word_components_upto(report: Mapping[str, Any]) -> None:
    if report.get("schema") != "huang-hurwitz/w-block-family-audit/v2":
        raise ValueError("wrong block family audit schema")
    maximum = report.get("max_block_count")
    if not isinstance(maximum, int) or isinstance(maximum, bool) or maximum < 0:
        raise ValueError("max_block_count must be a nonnegative integer")
    expected = block_word_components_upto(maximum)
    if report != expected:
        raise ValueError("block family audit does not match exact regeneration")


def w_family_3_summand_certificate() -> dict[str, Any]:
    """Explicit certificate for `W1 W2 W4 -> W2^2 W3`.

    This is produced by the same deterministic normal-form algorithm as the
    arbitrary classification theorem.
    """

    return json.loads(certificate_json(_w_family_3_summand_cached()))


@lru_cache(maxsize=1)
def _w_family_3_summand_cached() -> dict[str, Any]:
    certificate = w_block_equivalence_certificate(
        (W1_LABEL, W2_LABEL, W4_LABEL),
        (W2_LABEL, W2_LABEL, W3_LABEL),
    )
    certificate["title"] = "W1 W2 W4 -> W2^2 W3"
    certificate["metadata"]["required_concrete_artifact"] = True
    return certificate


def w_family_4_summand_certificate() -> dict[str, Any]:
    """Explicit certificate for `W1^2 W2 W4^2 -> W2^3 W3^2`.

    The historical function name is retained for compatibility; the word has
    five summand blocks.  This is the requested stress certificate.
    """

    return json.loads(certificate_json(_w_family_stress_cached()))


@lru_cache(maxsize=1)
def _w_family_stress_cached() -> dict[str, Any]:
    certificate = w_block_equivalence_certificate(
        (W1_LABEL, W1_LABEL, W2_LABEL, W4_LABEL, W4_LABEL),
        (W2_LABEL, W2_LABEL, W2_LABEL, W3_LABEL, W3_LABEL),
    )
    certificate["title"] = "W1^2 W2 W4^2 -> W2^3 W3^2"
    certificate["metadata"]["required_stress_artifact"] = True
    return certificate
