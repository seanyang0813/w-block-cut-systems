"""Exact survey of published manipulations recognized by block transport."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Mapping

from .block_transport import (
    apply_forward_positions,
    apply_inverse_positions,
    full_twist_forward_positions,
    full_twist_inverse_positions,
    full_twist_target,
)
from .braid import ArtinBraidModel, BraidWord
from .certificate import (
    CertificateBuilder,
    CertificateError,
    certificate_json,
    replay_certificate,
)
from .factorization import Factorization
from .marked_lift_equivalence import (
    BK_TO_MATSUMOTO_INVERSE_POSITIONS,
    MATSUMOTO_TO_BK_FORWARD_POSITIONS,
    marked_lift_equivalence_certificate,
)
from .neighbors import (
    MATSUMOTO_BRAID_MODEL,
    NEIGHBOR_BLOCK_RELATIONS,
    baykur_korkmaz_matsumoto_rewrite_certificate,
    matsumoto_factorization,
)
from .substitution_transport import (
    ExactFreeGroupModel,
    FreeElement,
    substitution_transport_audit_data,
)


SCHEMA = "huang-hurwitz/published-block-transport-survey/v2"
SAKALLI_VAN_HORN_MORRIS_SOURCE = {
    "paper": (
        "Sumeyra Sakalli and Jeremy Van Horn-Morris, Singular fibers in "
        "algebraic fibrations of genus 2 and their monodromy factorizations"
    ),
    "arxiv": "2303.01554v1",
    "url": "https://arxiv.org/abs/2303.01554v1",
    "source_archive_sha256": (
        "270ba28498c8bb5752dadb597bf6884b145d54b6ee74a014e67b4dc404d0e9a8"
    ),
    "textual_inputs": [
        "Theorem 1.2: phi_1=1234, phi_2=11234, phi_3=12345, phi_4=112345",
        "Lemma 6.2: phi_1^k(phi_1) is pure-Hurwitz equivalent to phi_1",
        "Lemma 8.2: phi_3^k(phi_3) is pure-Hurwitz equivalent to phi_3",
        "Lemma 8.3: phi_2^k(phi_2) is pure-Hurwitz equivalent to phi_2",
        "Lemma 8.4: phi_4^k(phi_4) is pure-Hurwitz equivalent to phi_4",
    ],
}
HAMADA_SOURCE = {
    "paper": (
        "Noriyuki Hamada, Sections of the Matsumoto-Cadavid-Korkmaz "
        "Lefschetz fibration"
    ),
    "arxiv": "1610.08458",
    "url": "https://arxiv.org/abs/1610.08458",
    "downloaded_pdf_sha256": (
        "b0a5a0d42035948cdd4dde982bb132660cc0e2719e14d9f530ca8551d5d404b8"
    ),
}
AUROUX_SOURCE = {
    "paper": "Denis Auroux, A stable classification of Lefschetz fibrations",
    "journal": "Geometry & Topology 9 (2005), 203-217",
    "doi": "10.2140/gt.2005.9.203",
    "url": "https://msp.org/gt/2005/9-1/gt-v9-n1-p06-p.pdf",
    "textual_input": (
        "Lemma 6 gives pure-Hurwitz block exchange for a central total"
    ),
}
BAYKUR_HAMADA_SOURCE = {
    "paper": "R. Inanc Baykur and Noriyuki Hamada, Lefschetz fibrations with arbitrary signature",
    "journal": "Journal of the European Mathematical Society 26 (2024), 2837-2895",
    "doi": "10.4171/JEMS/1326",
    "url": "https://ems.press/content/serial-article-files/47810",
    "downloaded_pdf_sha256": (
        "a9298a9c7dd4f76bb4c1771fc00e82b0e73f7af47ceccee2ec4959c18434ad6a"
    ),
    "textual_inputs": [
        "Appendix A.1, equation (27) and its three displayed Hurwitz arrows",
        "Appendix A.2, equation (28) and its three displayed Hurwitz arrows",
    ],
}

APPENDIX_A1_INVERSE_POSITIONS = (4, 5, 6, 4, 5, 4)
APPENDIX_A2_INVERSE_POSITIONS = (
    0,
    1,
    2,
    3,
    4,
    6,
    7,
    8,
    9,
    10,
    0,
    1,
    2,
    3,
    6,
    7,
    8,
    9,
    1,
    2,
    7,
    8,
)


@dataclass(frozen=True, slots=True)
class PublishedRotationFamily:
    key: str
    strands: int
    letters: tuple[int, ...]
    conjugation_order: int
    source_lemma: str

    def model(self) -> ArtinBraidModel:
        return ArtinBraidModel(self.strands)

    def base(self) -> Factorization[BraidWord]:
        model = self.model()
        return Factorization(tuple(model.word(letter) for letter in self.letters))


PUBLISHED_ROTATION_FAMILIES = (
    PublishedRotationFamily("phi1", 5, (1, 2, 3, 4), 5, "Lemma 6.2"),
    PublishedRotationFamily("phi2", 5, (1, 1, 2, 3, 4), 4, "Lemma 8.3"),
    PublishedRotationFamily("phi3", 6, (1, 2, 3, 4, 5), 6, "Lemma 8.2"),
    PublishedRotationFamily("phi4", 6, (1, 1, 2, 3, 4, 5), 5, "Lemma 8.4"),
)


def rotation_full_twist_certificate(
    family: PublishedRotationFamily,
) -> dict[str, Any]:
    """Replay one universal full twist ``F -> product(F)(F)``."""

    model = family.model()
    base = family.base()
    positions = full_twist_forward_positions(len(base.factors))
    builder = CertificateBuilder(
        base,
        model,
        title=f"Hurwitz full-twist realization of {family.key} rotation",
        metadata={
            "claim_status": "exact_external",
            "source": SAKALLI_VAN_HORN_MORRIS_SOURCE,
            "source_lemma": family.source_lemma,
            "identity": (
                "(sigma_1 ... sigma_(m-1))^m sends F to "
                "product(F)*F*product(F)^-1"
            ),
            "factor_position_braid": list(positions),
            "indices": "zero-based",
        },
    )
    for position in positions:
        builder.forward_hurwitz(position)
    certificate = builder.as_dict()
    replay = replay_certificate(certificate, model)
    if not replay.final.equal(full_twist_target(base, model), model):
        raise AssertionError(f"{family.key} full-twist certificate has wrong endpoint")
    return certificate


def _free_product(
    model: ExactFreeGroupModel, factors: tuple[FreeElement, ...]
) -> FreeElement:
    return Factorization(factors).product(model)


def _conjugate(
    model: ExactFreeGroupModel,
    conjugator: FreeElement,
    element: FreeElement,
) -> FreeElement:
    return model.multiply(
        model.multiply(conjugator, element), model.inverse(conjugator)
    )


def _append_inverse_positions(
    builder: CertificateBuilder[FreeElement], positions: tuple[int, ...]
) -> None:
    for position in positions:
        builder.inverse_hurwitz(position)


@lru_cache(maxsize=1)
def _appendix_a1_certificate_cached() -> dict[str, Any]:
    """Replay the three algebraic Hurwitz arrows in Appendix A.1.

    The later disjointness/cyclic step and the figure-based boundary slide are
    intentionally outside this certificate.
    """

    names = (
        "B_0,1",
        "B_1,1",
        "B_2,1",
        "C_1",
        "B_0,2",
        "B_1,2",
        "B_2,2",
        "C_2",
    )
    model = ExactFreeGroupModel(
        names,
        "free group on the eight factors in Baykur-Hamada equation (27)",
    )
    factors = tuple(model.generator(index) for index in range(1, 9))
    b01, b11, b21, c1, b02, b12, b22, c2 = factors
    source = Factorization(factors)

    b02_conjugator = model.inverse(_free_product(model, (b12, b22, c2)))
    b12_conjugator = model.inverse(_free_product(model, (b22, c2)))
    b22_conjugator = model.inverse(c2)
    expected = Factorization(
        (
            b01,
            b11,
            b21,
            c1,
            c2,
            _conjugate(model, b22_conjugator, b22),
            _conjugate(model, b12_conjugator, b12),
            _conjugate(model, b02_conjugator, b02),
        )
    )
    builder = CertificateBuilder(
        source,
        model,
        title="Baykur-Hamada Appendix A.1 positional Hurwitz replay",
        metadata={
            "claim_status": "exact_external",
            "source": BAYKUR_HAMADA_SOURCE,
            "scope": (
                "the three displayed algebraic arrows before the disjointness "
                "and boundary-slide identifications"
            ),
            "source_labels": list(names),
            "target_labels": [
                "B_0,1",
                "B_1,1",
                "B_2,1",
                "C_1",
                "C_2",
                "B'_2,2",
                "B'_1,2",
                "B'_0,2",
            ],
            "positions": list(APPENDIX_A1_INVERSE_POSITIONS),
            "indices": "zero-based",
        },
    )
    _append_inverse_positions(builder, APPENDIX_A1_INVERSE_POSITIONS)
    if not builder.current.equal(expected, model):
        raise AssertionError("Appendix A.1 replay missed the published conjugates")
    certificate = builder.as_dict()
    if not replay_certificate(certificate, model).final.equal(expected, model):
        raise AssertionError("Appendix A.1 certificate failed replay")
    return certificate


def baykur_hamada_appendix_a1_certificate() -> dict[str, Any]:
    return json.loads(certificate_json(_appendix_a1_certificate_cached()))


@lru_cache(maxsize=1)
def _appendix_a2_certificate_cached() -> dict[str, Any]:
    """Replay all three algebraic Hurwitz arrows in Appendix A.2."""

    names = (
        "d'",
        "w",
        "a",
        "a'",
        "x",
        "b",
        "b'",
        "y",
        "c",
        "c'",
        "z",
        "d",
    )
    model = ExactFreeGroupModel(
        names,
        "free group on the twelve factors in Baykur-Hamada Appendix A.2",
    )
    factors = tuple(model.generator(index) for index in range(1, 13))
    d_prime, w, a, a_prime, x, b, b_prime, y, c, c_prime, z, d = factors
    source = Factorization(factors)

    a2 = _conjugate(
        model,
        model.inverse(_free_product(model, (w, a, a_prime, x, b))),
        d_prime,
    )
    a1 = _conjugate(
        model,
        model.inverse(_free_product(model, (a, a_prime, x, b))),
        w,
    )
    a0 = _conjugate(
        model,
        model.inverse(_free_product(model, (x, b))),
        a_prime,
    )
    a2_prime = _conjugate(
        model,
        model.inverse(_free_product(model, (y, c, c_prime, z, d))),
        b_prime,
    )
    a1_prime = _conjugate(
        model,
        model.inverse(_free_product(model, (c, c_prime, z, d))),
        y,
    )
    a0_prime = _conjugate(
        model,
        model.inverse(_free_product(model, (z, d))),
        c_prime,
    )
    expected = Factorization(
        (a, x, b, a0, a1, a2, c, z, d, a0_prime, a1_prime, a2_prime)
    )
    builder = CertificateBuilder(
        source,
        model,
        title="Baykur-Hamada Appendix A.2 positional Hurwitz replay",
        metadata={
            "claim_status": "exact_external",
            "source": BAYKUR_HAMADA_SOURCE,
            "scope": (
                "all three displayed algebraic arrows; the subsequent curve "
                "relabeling and boundary slide remain geometric inputs"
            ),
            "source_labels": list(names),
            "target_labels": [
                "a",
                "x",
                "b",
                "A_0",
                "A_1",
                "A_2",
                "c",
                "z",
                "d",
                "A'_0",
                "A'_1",
                "A'_2",
            ],
            "positions": list(APPENDIX_A2_INVERSE_POSITIONS),
            "indices": "zero-based",
        },
    )
    _append_inverse_positions(builder, APPENDIX_A2_INVERSE_POSITIONS)
    if not builder.current.equal(expected, model):
        raise AssertionError("Appendix A.2 replay missed the published conjugates")
    certificate = builder.as_dict()
    if not replay_certificate(certificate, model).final.equal(expected, model):
        raise AssertionError("Appendix A.2 certificate failed replay")
    return certificate


def baykur_hamada_appendix_a2_certificate() -> dict[str, Any]:
    return json.loads(certificate_json(_appendix_a2_certificate_cached()))


def published_block_survey_data() -> dict[str, Any]:
    return json.loads(json.dumps(_survey_cached(), sort_keys=True))


@lru_cache(maxsize=1)
def _survey_cached() -> dict[str, Any]:
    families: dict[str, Any] = {}
    total_rotation_targets = 0
    for family in PUBLISHED_ROTATION_FAMILIES:
        model = family.model()
        base = family.base()
        total = base.product(model)
        positions = full_twist_forward_positions(len(base.factors))
        moved = apply_forward_positions(base, positions, model)
        target = full_twist_target(base, model)
        if not moved.equal(target, model):
            raise AssertionError(f"full-twist identity failed for {family.key}")
        if not model.equal(
            total.power(family.conjugation_order), model.central_full_twist()
        ):
            raise AssertionError(f"published rotation period failed for {family.key}")

        rotations = []
        for exponent in range(1, family.conjugation_order):
            signed_exponent = (
                exponent
                if exponent <= family.conjugation_order // 2
                else exponent - family.conjugation_order
            )
            current = base
            operations: list[dict[str, int | str]] = []
            if signed_exponent > 0:
                for _ in range(signed_exponent):
                    for position in positions:
                        current = current.forward_hurwitz(position, model)
                        operations.append({"kind": "forward_hurwitz", "index": position})
            else:
                inverse_positions = full_twist_inverse_positions(len(base.factors))
                for _ in range(-signed_exponent):
                    for position in inverse_positions:
                        current = current.inverse_hurwitz(position, model)
                        operations.append({"kind": "inverse_hurwitz", "index": position})
            expected = base.global_conjugate(total.power(exponent), model)
            if not current.equal(expected, model):
                raise AssertionError(
                    f"structural rotation path failed for {family.key}^{exponent}"
                )
            if expected.equal(base, model):
                raise AssertionError(
                    f"declared nontrivial rotation closed early for {family.key}"
                )
            rotations.append(
                {
                    "exponent": exponent,
                    "signed_full_twist_power": signed_exponent,
                    "operation_count": len(operations),
                    "distinct_from_base": True,
                    "endpoint_verified": True,
                }
            )
            total_rotation_targets += 1

        certificate = rotation_full_twist_certificate(family)
        certificate_bytes = certificate_json(certificate).encode("ascii")
        families[family.key] = {
            "source_lemma": family.source_lemma,
            "model": dict(model.descriptor()),
            "standard_generator_word": list(family.letters),
            "factor_count": len(base.factors),
            "total_word": model.encode(total),
            "conjugation_order": family.conjugation_order,
            "total_to_order_is_artin_full_twist": True,
            "one_rotation_full_twist_positions": list(positions),
            "one_rotation_operation_count": len(positions),
            "one_rotation_endpoint_verified": True,
            "certificate": f"certificates/published_full_twist_{family.key}.json",
            "certificate_sha256": hashlib.sha256(certificate_bytes).hexdigest(),
            "all_nontrivial_rotations": rotations,
        }

    matsumoto = matsumoto_factorization()
    reconstructed = replay_certificate(
        baykur_korkmaz_matsumoto_rewrite_certificate(),
        MATSUMOTO_BRAID_MODEL,
        block_registry=NEIGHBOR_BLOCK_RELATIONS,
    ).final
    pure_moved = apply_forward_positions(
        matsumoto,
        MATSUMOTO_TO_BK_FORWARD_POSITIONS,
        MATSUMOTO_BRAID_MODEL,
    )
    if not pure_moved.equal(reconstructed, MATSUMOTO_BRAID_MODEL):
        raise AssertionError("pure-Hurwitz Matsumoto/Baykur-Korkmaz path failed")
    reversed_path = apply_inverse_positions(
        reconstructed,
        BK_TO_MATSUMOTO_INVERSE_POSITIONS,
        MATSUMOTO_BRAID_MODEL,
    )
    if not reversed_path.equal(matsumoto, MATSUMOTO_BRAID_MODEL):
        raise AssertionError("inverse pure-Hurwitz lift path failed")
    lift_certificate = marked_lift_equivalence_certificate()
    appendix_a1_certificate = baykur_hamada_appendix_a1_certificate()
    appendix_a2_certificate = baykur_hamada_appendix_a2_certificate()
    substitution_audit = substitution_transport_audit_data()

    family_by_key = {family.key: family for family in PUBLISHED_ROTATION_FAMILIES}
    cross_family_checks = []
    for left_key, left_power, right_key, right_power in (
        ("phi1", 10, "phi2", 8),
        ("phi3", 6, "phi4", 5),
    ):
        left_family = family_by_key[left_key]
        right_family = family_by_key[right_key]
        left_model = left_family.model()
        right_model = right_family.model()
        if left_family.strands != right_family.strands:
            raise AssertionError("cross-family comparison changed braid groups")
        left_base = left_family.base()
        right_base = right_family.base()
        left_long = Factorization(left_base.factors * left_power)
        right_long = Factorization(right_base.factors * right_power)
        products_equal = left_model.equal(
            left_long.product(left_model), right_long.product(right_model)
        )
        if not products_equal:
            raise AssertionError(
                f"published total equality failed for {left_key}/{right_key}"
            )
        # A factor-position full twist preserves a factorization up to a common
        # conjugation. Here the total is central, so this specific mechanism has
        # the displayed word as a singleton orbit.
        pattern_detected = left_long.equal(right_long, left_model)
        if pattern_detected:
            raise AssertionError(
                f"cross-family nonapplication disappeared for {left_key}/{right_key}"
            )
        cross_family_checks.append(
            {
                "comparison": (
                    f"{left_key.replace('phi', 'phi_')}^{left_power} versus "
                    f"{right_key.replace('phi', 'phi_')}^{right_power}"
                ),
                "products_equal_in_faithful_braid_group": products_equal,
                "braid_group": f"B_{left_family.strands}",
                "factor_count": len(left_long.factors),
                "factorwise_equal": False,
                "full_twist_block_pattern_detected": pattern_detected,
                "conclusion": (
                    "equal total products are insufficient; the universal "
                    "full-twist identity does not give this cross-family "
                    "Hurwitz equivalence"
                ),
            }
        )

    return {
        "schema": SCHEMA,
        "claim_status": {
            "universal_identity": "exact_external",
            "equal_product_block_shuttle": "exact_external",
            "four_rotation_families": "exact_external",
            "baykur_korkmaz_matsumoto_application": "exact_external",
            "baykur_korkmaz_substitution_transport": "exact_external",
            "baykur_hamada_appendix_position_replays": "exact_external",
            "baykur_hamada_geometric_identifications": "assumption",
            "hamada_application": "assumption",
            "literature_novelty_absence": "conjecture",
        },
        "conventions": {
            "product": "ordered left-to-right; mapping classes act rightmost first",
            "forward_hurwitz": "(a,b)->(a*b*a^-1,a)",
            "indices": "zero-based",
        },
        "universal_identity": {
            "statement": (
                "For F=(g_1,...,g_m) with H=product(F), the factor-position "
                "full twist (sigma_1...sigma_(m-1))^m sends F to H*F*H^-1"
            ),
            "forward_positions": "(0,1,...,m-2) repeated m times",
            "move_count": "m*(m-1)",
            "context_stability": (
                "adding fixed prefix/suffix blocks only offsets the move positions"
            ),
        },
        "equal_product_block_shuttle": {
            "statement": (
                "If product(U)=product(V), then U*P*V is pure-Hurwitz "
                "equivalent to V*P*U for every intervening factor block P"
            ),
            "move_count": "n*m+k*m+m*(m-1)+k*n for lengths k,n,m",
            "standard_context": AUROUX_SOURCE,
            "novelty": (
                "the abstract identity is treated as standard Hurwitz-braid "
                "bookkeeping; no novelty is claimed for it"
            ),
        },
        "sakalli_van_horn_morris": {
            "source": SAKALLI_VAN_HORN_MORRIS_SOURCE,
            "families": families,
            "nontrivial_rotation_targets_verified": total_rotation_targets,
            "interpretation": (
                "all four published rotation lemmas and every occurrence of a "
                "rotated phi_i block inside a compound factorization follow from "
                "one universal pure-Hurwitz identity"
            ),
        },
        "baykur_korkmaz_matsumoto": {
            "identity": "M=A*A and R=A*(H*A*H^-1), H=product(A)",
            "matsumoto_to_reconstructed_positions": list(
                MATSUMOTO_TO_BK_FORWARD_POSITIONS
            ),
            "operation_count": 12,
            "pure_hurwitz_equivalent": True,
            "global_conjugation_used": False,
            "endpoint_verified_in_faithful_b6": True,
            "certificate": (
                "certificates/baykur_korkmaz_matsumoto_marked_equivalence.json"
            ),
            "certificate_sha256": hashlib.sha256(
                certificate_json(lift_certificate).encode("ascii")
            ).hexdigest(),
            "distance_bounds": {
                "lower": 7,
                "upper": 12,
                "lower_basis": "existing exhaustive pure-Hurwitz depth-6 closure",
                "upper_basis": "explicit twelve-move pure-Hurwitz replay",
                "exact_distance_claimed": False,
            },
        },
        "baykur_korkmaz_substitution_transport": {
            "source": substitution_audit["source"],
            "identity": (
                "W_4*W_1=R*E*P*x*Q and W_2*W_3=R*x*P*E*Q, "
                "with product(E)=x"
            ),
            "published_pair_operation_count": substitution_audit["certificates"]
            ["published_W4W1_to_W2W3"]["operation_count"],
            "published_pair_certificate": substitution_audit["certificates"]
            ["published_W4W1_to_W2W3"],
            "survey_order_operation_count": substitution_audit["certificates"]
            ["survey_W1W4_to_W2W3"]["operation_count"],
            "survey_order_certificate": substitution_audit["certificates"]
            ["survey_W1W4_to_W2W3"],
            "pure_hurwitz_equivalent": True,
            "figure_encoding_used": False,
            "metric_claim": "none; neither path is claimed shortest",
            "literature_novelty": "conjecture",
        },
        "baykur_hamada_appendix": {
            "source": BAYKUR_HAMADA_SOURCE,
            "appendix_a1": {
                "algebraic_arrow_count": 3,
                "operation_count": len(APPENDIX_A1_INVERSE_POSITIONS),
                "inverse_positions": list(APPENDIX_A1_INVERSE_POSITIONS),
                "certificate": (
                    "certificates/published_baykur_hamada_appendix_a1.json"
                ),
                "certificate_sha256": hashlib.sha256(
                    certificate_json(appendix_a1_certificate).encode("ascii")
                ).hexdigest(),
                "endpoint_verified_in_universal_free_group": True,
                "remaining_input": (
                    "the final disjointness/cyclic step and identification after "
                    "sliding boundary components are not certified here"
                ),
            },
            "appendix_a2": {
                "algebraic_arrow_count": 3,
                "operation_count": len(APPENDIX_A2_INVERSE_POSITIONS),
                "inverse_positions": list(APPENDIX_A2_INVERSE_POSITIONS),
                "certificate": (
                    "certificates/published_baykur_hamada_appendix_a2.json"
                ),
                "certificate_sha256": hashlib.sha256(
                    certificate_json(appendix_a2_certificate).encode("ascii")
                ).hexdigest(),
                "endpoint_verified_in_universal_free_group": True,
                "remaining_input": (
                    "the relabeling of curves and the boundary slide into the "
                    "earlier pencil are figure-dependent and not certified here"
                ),
            },
            "interpretation": (
                "the displayed Hurwitz algebra is positional block transport; "
                "the topology still resides in the curve identifications"
            ),
        },
        "cross_family_nonapplications": cross_family_checks,
        "hamada": {
            "source": HAMADA_SOURCE,
            "equations_7_to_10": {
                "status": "conditional_block_transport_analogy",
                "observation": (
                    "once Hamada's figure-dependent Delta-actions on a_i,b_i are "
                    "accepted, the final conversion to a repeated square uses the "
                    "same conjugation-through-a-block motif"
                ),
                "not_discharged": (
                    "the core identification of Delta as the half twist and its "
                    "actions on the named curves still depends on Figures 9 and 10; "
                    "the displayed word is not a literal unchanged-block full-twist "
                    "instance"
                ),
            },
            "theorem_7_section_lifts": {
                "status": "not_collapsed_by_this_lemma",
                "reason": (
                    "the displayed procedures mix lantern-bred section blocks and "
                    "end with a reference-fiber readjustment, not merely H-conjugation "
                    "of one unchanged factor block"
                ),
            },
        },
        "scope": {
            "what_collapses": (
                "product-conjugated copies of unchanged blocks, transport between "
                "equal-product blocks, and published arrows that only rotate factors "
                "through contiguous blocks"
            ),
            "what_does_not": (
                "finding the block decomposition, checking figure-defined curves, "
                "proving lantern/chain relations, or identifying different curves "
                "after boundary slides"
            ),
        },
    }


def verify_published_block_survey(data: Mapping[str, Any]) -> None:
    if data.get("schema") != SCHEMA:
        raise CertificateError(
            f"unsupported published block survey schema {data.get('schema')!r}"
        )
    if data != published_block_survey_data():
        raise CertificateError(
            "published block survey does not match exact regeneration"
        )
