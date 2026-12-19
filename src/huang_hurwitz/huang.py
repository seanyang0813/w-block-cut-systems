"""Algebraic encodings of Huang's three length-seven factorizations."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any, Mapping

from .braid import BraidWord
from .certificate import CertificateBuilder, render_latex, render_markdown
from .factorization import Factorization
from .flipper_model import FlipperSphereBraidModel
from .genus2 import GenusTwoHyperellipticModel
from .section5 import NAMED_EXPANSIONS


MODEL = GenusTwoHyperellipticModel()
SPHERE = FlipperSphereBraidModel()


def conjugate(conjugator: BraidWord, element: BraidWord) -> BraidWord:
    return MODEL.multiply(
        MODEL.multiply(conjugator, element), MODEL.inverse(conjugator)
    )


@dataclass(frozen=True, slots=True)
class HuangFactorization:
    key: str
    title: str
    labels: tuple[str, ...]
    curve_types: tuple[str, ...]
    factors: Factorization[BraidWord]
    source: str
    assumption_ids: tuple[str, ...]

    def as_dict(self) -> dict[str, Any]:
        return {
            "key": self.key,
            "title": self.title,
            "labels": list(self.labels),
            "curve_types": list(self.curve_types),
            "factors": [MODEL.encode(factor) for factor in self.factors.factors],
            "source": self.source,
            "assumption_ids": list(self.assumption_ids),
        }


HAMADA_LABELS = ("alpha", "D", "sigma", "E", "gamma", "F", "G")
HAMADA_FACTORS = tuple(NAMED_EXPANSIONS[label] for label in HAMADA_LABELS)
HAMADA = HuangFactorization(
    key="hamada",
    title="Hamada equation (2)",
    labels=HAMADA_LABELS,
    curve_types=(
        "separating",
        "nonseparating",
        "separating",
        "nonseparating",
        "separating",
        "nonseparating",
        "nonseparating",
    ),
    factors=Factorization(HAMADA_FACTORS),
    source="Huang Section 4 equation (2) and Section 5 algebraic curve formulas",
    assumption_ids=("GEO-STANDARD-CHAIN",),
)


PHI = MODEL.word(-1, -1, 5)
GAMMA, F_FACTOR, G_FACTOR = (
    NAMED_EXPANSIONS["gamma"],
    NAMED_EXPANSIONS["F"],
    NAMED_EXPANSIONS["G"],
)
ALPHA, D_FACTOR, SIGMA, E_FACTOR = (
    NAMED_EXPANSIONS["alpha"],
    NAMED_EXPANSIONS["D"],
    NAMED_EXPANSIONS["sigma"],
    NAMED_EXPANSIONS["E"],
)

# Three inverse Hurwitz moves across alpha,D,sigma send Z to E, so this is the
# exact mapping-class factor forced by Huang's Figure 8 transformation.
ALPHA_D_SIGMA = MODEL.multiply(MODEL.multiply(ALPHA, D_FACTOR), SIGMA)
Z_FACTOR = conjugate(ALPHA_D_SIGMA, E_FACTOR)

BK_CONJUGATED_FACTORS = (
    GAMMA,
    F_FACTOR,
    G_FACTOR,
    Z_FACTOR,
    ALPHA,
    D_FACTOR,
    SIGMA,
)
BK_FACTORS = tuple(
    conjugate(MODEL.inverse(PHI), factor) for factor in BK_CONJUGATED_FACTORS
)
BAYKUR_KORKMAZ = HuangFactorization(
    key="baykur_korkmaz",
    title="Baykur-Korkmaz equation (1)",
    labels=("e", "x_1", "x_2", "x_3", "d", "B_2", "C"),
    curve_types=(
        "separating",
        "nonseparating",
        "nonseparating",
        "nonseparating",
        "separating",
        "nonseparating",
        "separating",
    ),
    factors=Factorization(BK_FACTORS),
    source="Huang equation (1), with words reconstructed conditionally from Figure 8",
    assumption_ids=(
        "GEO-STANDARD-CHAIN",
        "GEO-FIGURE-ORIENTATION",
        "GEO-FIGURE-CROSSINGS",
        "GEO-BK-FIGURE-3",
        "GEO-BK-FIGURE-8",
        "GEO-BK-UPSTAIRS-LIFT",
    ),
)


# Two inverse moves across D,sigma send P to E. The forward move (F,Q_2)
# produces (gamma,F).
D_SIGMA = MODEL.multiply(D_FACTOR, SIGMA)
P_FACTOR = conjugate(D_SIGMA, E_FACTOR)
Q2_FACTOR = conjugate(MODEL.inverse(F_FACTOR), GAMMA)
XIAO_FACTORS = (
    P_FACTOR,
    D_FACTOR,
    SIGMA,
    F_FACTOR,
    Q2_FACTOR,
    G_FACTOR,
    ALPHA,
)
XIAO = HuangFactorization(
    key="xiao",
    title="Xiao equation (3)",
    labels=("tilde(P)", "tilde(R_3)", "tilde(Q_3)", "tilde(R_2)", "tilde(Q_2)", "tilde(R_1)", "tilde(Q_1)"),
    curve_types=(
        "nonseparating",
        "nonseparating",
        "separating",
        "nonseparating",
        "separating",
        "nonseparating",
        "separating",
    ),
    factors=Factorization(XIAO_FACTORS),
    source="Huang equation (3), with words reconstructed conditionally from Figures 5-9",
    assumption_ids=(
        "GEO-STANDARD-CHAIN",
        "GEO-FIGURE-ORIENTATION",
        "GEO-FIGURE-CROSSINGS",
        "GEO-XIAO-FIGURES-5-7",
        "GEO-XIAO-FIGURE-9",
        "GEO-XIAO-UPSTAIRS-LIFT",
    ),
)


FACTORIZATIONS = (BAYKUR_KORKMAZ, HAMADA, XIAO)


def build_bk_to_hamada_certificate() -> dict[str, Any]:
    builder = CertificateBuilder(
        BAYKUR_KORKMAZ.factors,
        MODEL,
        title="Baykur-Korkmaz to Hamada",
        identity_claim=True,
        metadata={
            "paper": "arXiv:2602.20451v1",
            "source": "Section 4 and Figure 8",
            "initial_labels": list(BAYKUR_KORKMAZ.labels),
            "expected_labels": list(HAMADA.labels),
            "geometric_assumptions": list(BAYKUR_KORKMAZ.assumption_ids),
            "evidence": "exact algebraic replay conditional on geometric assumptions",
        },
    )
    (
        builder.global_conjugation(PHI)
        .inverse_hurwitz(3)
        .inverse_hurwitz(4)
        .inverse_hurwitz(5)
        .cyclic_permutation(3)
    )
    if not builder.current.equal(HAMADA.factors, MODEL):
        raise AssertionError("Baykur-Korkmaz certificate did not reach Hamada")
    return builder.as_dict()


def build_xiao_to_hamada_certificate() -> dict[str, Any]:
    builder = CertificateBuilder(
        XIAO.factors,
        MODEL,
        title="Xiao to Hamada",
        identity_claim=True,
        metadata={
            "paper": "arXiv:2602.20451v1",
            "source": "Section 4 and Figure 9",
            "initial_labels": list(XIAO.labels),
            "expected_labels": list(HAMADA.labels),
            "geometric_assumptions": list(XIAO.assumption_ids),
            "evidence": "exact algebraic replay conditional on geometric assumptions",
        },
    )
    (
        builder.inverse_hurwitz(0)
        .inverse_hurwitz(1)
        .forward_hurwitz(3)
        .cyclic_permutation(6)
    )
    if not builder.current.equal(HAMADA.factors, MODEL):
        raise AssertionError("Xiao certificate did not reach Hamada")
    return builder.as_dict()


def factorization_data() -> dict[str, Any]:
    return {
        "schema": "huang-hurwitz/factorizations/v1",
        "paper": "arXiv:2602.20451v1",
        "model": dict(MODEL.descriptor()),
        "factorizations": [factorization.as_dict() for factorization in FACTORIZATIONS],
    }


def monodromy_checks() -> dict[str, Any]:
    checks = []
    for factorization in FACTORIZATIONS:
        total = factorization.factors.product(MODEL)
        sphere_identity = SPHERE.is_identity(total)
        homology = MODEL.homology_matrix(total)
        upstairs_identity = MODEL.is_identity(total)
        checks.append(
            {
                "key": factorization.key,
                "labels": list(factorization.labels),
                "factor_count": len(factorization.factors.factors),
                "type": [
                    sum(curve_type == "nonseparating" for curve_type in factorization.curve_types),
                    sum(curve_type == "separating" for curve_type in factorization.curve_types),
                ],
                "product_word": MODEL.encode(total),
                "sphere_identity": sphere_identity,
                "homology_matrix": [list(row) for row in homology],
                "upstairs_identity": upstairs_identity,
                "canonical_digest": _digest(MODEL.canonical_key(total)),
                "assumption_ids": list(factorization.assumption_ids),
                "evidence": "exact_external"
                if factorization.key == "hamada"
                else "exact_external_conditional_on_geometry",
            }
        )
        if not (sphere_identity and upstairs_identity):
            raise AssertionError(f"{factorization.title} total monodromy is not identity")
    return {
        "schema": "huang-hurwitz/monodromy-checks/v1",
        "model": dict(MODEL.descriptor()),
        "checks": checks,
    }


def equivalence_artifacts() -> Mapping[str, tuple[dict[str, Any], str, str]]:
    bk = build_bk_to_hamada_certificate()
    xiao = build_xiao_to_hamada_certificate()
    return {
        "bk_to_hamada": (bk, render_markdown(bk, MODEL), render_latex(bk, MODEL)),
        "xiao_to_hamada": (
            xiao,
            render_markdown(xiao, MODEL),
            render_latex(xiao, MODEL),
        ),
    }


def _digest(value: Any) -> str:
    encoded = json.dumps(value, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(encoded.encode("ascii")).hexdigest()
