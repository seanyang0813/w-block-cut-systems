"""Universal Hurwitz block-transport identities.

The functions in this module do not use a presentation-specific relation.  They
only replay the repository's fixed forward/inverse Hurwitz conventions.  In
particular, the full twist in the braid group on *factor positions* sends an
ordered factorization to its simultaneous conjugate by its total product.

There is a second useful consequence.  If two factor blocks ``U`` and ``V``
have the same product, then, for every intervening block ``P``,

``U * P * V`` is pure-Hurwitz equivalent to ``V * P * U``.

``equal_product_block_shuttle_steps`` returns a presentation-independent
elementary replay for that identity.  It is deliberately expressed as ordinary
zero-based Hurwitz moves rather than as an unnamed block operation.
"""

from __future__ import annotations

from typing import Literal, TypeAlias, TypeVar

from .factorization import Factorization
from .group import GroupModel


ElementT = TypeVar("ElementT")
HurwitzStep: TypeAlias = tuple[Literal["forward", "inverse"], int]


def full_twist_forward_positions(
    factor_count: int, *, offset: int = 0
) -> tuple[int, ...]:
    """Positions for ``(sigma_1 ... sigma_(m-1))^m`` in zero-based notation."""

    _validate_factor_count(factor_count)
    _validate_offset(offset)
    if factor_count < 2:
        return ()
    return tuple(
        offset + position
        for _ in range(factor_count)
        for position in range(factor_count - 1)
    )


def full_twist_inverse_positions(
    factor_count: int, *, offset: int = 0
) -> tuple[int, ...]:
    """Inverse replay positions for the factor-position full twist."""

    return tuple(
        reversed(full_twist_forward_positions(factor_count, offset=offset))
    )


def block_exchange_forward_positions(
    left_count: int, right_count: int, *, offset: int = 0
) -> tuple[int, ...]:
    """Move a right block left through a left block by forward Hurwitz moves.

    If ``X`` has ``left_count`` factors and product ``H``, this carries
    ``X*Y`` to ``(H*Y*H^-1)*X`` in ``left_count*right_count`` moves.
    """

    _validate_factor_count(left_count)
    _validate_factor_count(right_count)
    _validate_offset(offset)
    return tuple(
        offset + position
        for right_index in range(right_count)
        for position in range(
            left_count - 1 + right_index,
            right_index - 1,
            -1,
        )
    )


def block_exchange_inverse_positions(
    left_count: int, right_count: int, *, offset: int = 0
) -> tuple[int, ...]:
    """Positions that move a right block left using inverse Hurwitz moves.

    If ``X`` has ``left_count`` factors and ``Y`` has ``right_count`` factors,
    applying *inverse* Hurwitz moves at these positions carries

    ``X*Y`` to ``Y*(product(Y)^-1*X*product(Y))``.

    The numerical positions happen to agree with
    :func:`block_exchange_forward_positions`; the move directions do not.
    Keeping a separately named function prevents a certificate generator from
    silently confusing those two operations.
    """

    return block_exchange_forward_positions(
        left_count, right_count, offset=offset
    )


def equal_product_block_shuttle_steps(
    left_count: int,
    middle_count: int,
    right_count: int,
    *,
    offset: int = 0,
) -> tuple[HurwitzStep, ...]:
    """Replay ``U*P*V -> V*P*U`` when ``product(U)=product(V)``.

    The returned moves are valid in an arbitrary group.  Write the common
    product as ``H``.  The four explicit phases are

    1. move ``V`` left across ``P`` by inverse Hurwitz moves;
    2. move that ``V`` left across ``U`` by forward Hurwitz moves;
    3. undo the factor-position full twist on the conjugated ``V`` block; and
    4. move ``U`` right across the conjugated ``P`` block.

    Factorwise conjugations cancel because both outer blocks have product
    ``H``.  The replay length is

    ``middle_count*right_count + left_count*right_count``
    ``+ right_count*(right_count-1) + left_count*middle_count``.
    """

    _validate_factor_count(left_count)
    _validate_factor_count(middle_count)
    _validate_factor_count(right_count)
    _validate_offset(offset)

    phase_one = tuple(
        ("inverse", position)
        for position in block_exchange_inverse_positions(
            middle_count,
            right_count,
            offset=offset + left_count,
        )
    )
    phase_two = tuple(
        ("forward", position)
        for position in block_exchange_forward_positions(
            left_count,
            right_count,
            offset=offset,
        )
    )
    phase_three = tuple(
        ("inverse", position)
        for position in full_twist_inverse_positions(
            right_count,
            offset=offset,
        )
    )
    phase_four = tuple(
        ("forward", position)
        for position in block_exchange_forward_positions(
            left_count,
            middle_count,
            offset=offset + right_count,
        )
    )
    return phase_one + phase_two + phase_three + phase_four


def apply_forward_positions(
    factorization: Factorization[ElementT],
    positions: tuple[int, ...],
    model: GroupModel[ElementT],
) -> Factorization[ElementT]:
    result = factorization
    for position in positions:
        result = result.forward_hurwitz(position, model)
    return result


def apply_inverse_positions(
    factorization: Factorization[ElementT],
    positions: tuple[int, ...],
    model: GroupModel[ElementT],
) -> Factorization[ElementT]:
    result = factorization
    for position in positions:
        result = result.inverse_hurwitz(position, model)
    return result


def apply_hurwitz_steps(
    factorization: Factorization[ElementT],
    steps: tuple[HurwitzStep, ...],
    model: GroupModel[ElementT],
) -> Factorization[ElementT]:
    """Apply a mixed ordered replay of forward and inverse Hurwitz moves."""

    result = factorization
    for direction, position in steps:
        if direction == "forward":
            result = result.forward_hurwitz(position, model)
        elif direction == "inverse":
            result = result.inverse_hurwitz(position, model)
        else:  # pragma: no cover - static typing excludes this branch
            raise ValueError(f"unknown Hurwitz direction {direction!r}")
    return result


def full_twist_target(
    factorization: Factorization[ElementT], model: GroupModel[ElementT]
) -> Factorization[ElementT]:
    """Return simultaneous conjugation by the factorization's total product."""

    return factorization.global_conjugate(factorization.product(model), model)


def _validate_factor_count(value: int) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise ValueError("factor count must be a nonnegative integer")


def _validate_offset(value: int) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise ValueError("Hurwitz offset must be a nonnegative integer")
