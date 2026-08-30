"""Textual Matsumoto factorization used by the capped W-block check.

The formulas here are the genus-two specialization of Korkmaz's textual
definitions.  They are kept separate from the universal boundary-sensitive
proof: this module supplies an independent check in the capped closed
genus-two mapping class group.
"""

from __future__ import annotations

from .braid import ArtinBraidModel, BraidWord
from .factorization import Factorization


MATSUMOTO_SOURCE = {
    "paper": "Mustafa Korkmaz, Noncomplex smooth 4-manifolds with Lefschetz fibrations",
    "arxiv": "math/0103135",
    "url": "https://arxiv.org/abs/math/0103135",
    "source_archive_sha256": (
        "2d8a6af46aa043ab51fc49cd0a3d4dd29c54917b902e71f170bd900033afcc42"
    ),
    "textual_input": (
        "Section 2 beta_k and beta formulas specialized to g=2, followed by "
        "Theorem 3.4"
    ),
}

BAYKUR_KORKMAZ_SOURCE = {
    "paper": (
        "R. Inanc Baykur and Mustafa Korkmaz, "
        "Small Lefschetz fibrations and exotic 4-manifolds"
    ),
    "arxiv": "1510.00089v2",
    "url": "https://arxiv.org/abs/1510.00089v2",
    "source_archive_sha256": (
        "676d5906286dc7e453a3c2e792d9236b9b2553da4d103ec5a616aeee3b73cd39"
    ),
    "textual_inputs": [
        "Equation (6): t_delta1 t_delta2=(t_1 t_2 t_3 t_4 t_5)^6",
        (
            "Section 3.1: W_0=P_1(t_1t_2)^6P_2(t_4t_5)^6, "
            "with each P_i a product of three conjugates of t_3"
        ),
        (
            "Section 3.1: after two 2-chain substitutions, conjugation by "
            "(t_4t_5t_4)^-1 is a lift of Matsumoto's factorization"
        ),
    ],
}

MODEL = ArtinBraidModel(6)


def matsumoto_factorization() -> Factorization[BraidWord]:
    """Return Korkmaz's eight-factor genus-two Matsumoto word."""

    def conjugate(conjugator: BraidWord, factor: BraidWord) -> BraidWord:
        return MODEL.multiply(
            MODEL.multiply(conjugator, factor), MODEL.inverse(conjugator)
        )

    beta_0 = conjugate(MODEL.word(1, 2, 3, 4), MODEL.word(5))
    beta_1 = conjugate(MODEL.word(1, 1, 2, 3), MODEL.word(4))
    beta_2 = conjugate(MODEL.word(2, 1, 1, 2), MODEL.word(3))
    separating_c = MODEL.word(2, 1).power(6)
    block = (beta_0, beta_1, beta_2, separating_c)
    return Factorization(block + block)
