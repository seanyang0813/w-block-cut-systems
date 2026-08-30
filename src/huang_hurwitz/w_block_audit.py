"""Deterministic audit and independent replay for the W-block theorem."""

from __future__ import annotations

import hashlib
import json
from functools import lru_cache
from typing import Any, Mapping

from .certificate import CertificateError, certificate_json
from .factorization import Factorization
from .substitution_transport import (
    EXPANSION_LABELS,
    SOURCE,
    W1_LABELS,
    W2_LABELS,
    W3_LABELS,
    W4_LABELS,
    combined_instance,
    local_instance,
    w4w1_to_w2w3_certificate,
)
from .w_block_geometry import d_family_geometric_audit
from .w_block_transport import (
    INVARIANT_MATRIX,
    KERNEL_VECTOR,
    actual_closed_w4w1_to_w2w3_certificate,
    actual_closed_w_instance,
    block_word_components_upto,
    w_family_3_summand_certificate,
    w_family_4_summand_certificate,
)


SCHEMA = "huang-hurwitz/w-block-classification-audit/v1"
INDEPENDENT_REPLAY_SCHEMA = "huang-hurwitz/w-block-independent-replay/v1"


def _decode_state(data: Any, model: Any) -> Factorization[Any]:
    if not isinstance(data, list):
        raise CertificateError("independent replay state must be a list")
    return Factorization(tuple(model.decode(item) for item in data))


def independent_replay_certificate(
    certificate: Mapping[str, Any], model: Any
) -> dict[str, Any]:
    """Replay a pure-Hurwitz log without calling the certificate replayer.

    This checker parses every recorded state, applies only the local two-factor
    formulas on :class:`Factorization`, and independently recomputes the total
    product before and after every move.
    """

    if certificate.get("group") != dict(model.descriptor()):
        raise CertificateError("certificate group descriptor does not match model")
    steps = certificate.get("steps")
    if not isinstance(steps, list):
        raise CertificateError("certificate steps must be a list")
    current = _decode_state(certificate.get("initial"), model)
    initial_product = current.product(model)
    forward_count = 0
    inverse_count = 0

    for step_number, step in enumerate(steps):
        if not isinstance(step, Mapping):
            raise CertificateError(f"step {step_number} must be an object")
        recorded_before = _decode_state(step.get("before"), model)
        if not current.equal(recorded_before, model):
            raise CertificateError(
                f"independent step {step_number} before-state mismatch"
            )
        before_product = current.product(model)
        if not model.equal(
            model.decode(step.get("product_before")), before_product
        ):
            raise CertificateError(
                f"independent step {step_number} pre-product mismatch"
            )
        index = step.get("index")
        if not isinstance(index, int) or isinstance(index, bool):
            raise CertificateError(
                f"independent step {step_number} index is not an integer"
            )
        kind = step.get("kind")
        try:
            if kind == "forward_hurwitz":
                after = current.forward_hurwitz(index, model)
                forward_count += 1
            elif kind == "inverse_hurwitz":
                after = current.inverse_hurwitz(index, model)
                inverse_count += 1
            else:
                raise CertificateError(
                    f"independent step {step_number} is not pure Hurwitz"
                )
        except (IndexError, TypeError, ValueError) as error:
            if isinstance(error, CertificateError):
                raise
            raise CertificateError(
                f"independent step {step_number} failed: {error}"
            ) from error
        recorded_after = _decode_state(step.get("after"), model)
        if not after.equal(recorded_after, model):
            raise CertificateError(
                f"independent step {step_number} after-state mismatch"
            )
        after_product = after.product(model)
        if not model.equal(
            model.decode(step.get("product_after")), after_product
        ):
            raise CertificateError(
                f"independent step {step_number} post-product mismatch"
            )
        if not model.equal(before_product, after_product):
            raise CertificateError(
                f"independent step {step_number} changed the ordered product"
            )
        if step.get("invariant") != "equal_product" or step.get("verified") is not True:
            raise CertificateError(
                f"independent step {step_number} has invalid checker metadata"
            )
        current = after

    expected = _decode_state(certificate.get("final"), model)
    if not current.equal(expected, model):
        raise CertificateError("independent final state mismatch")
    if not model.equal(current.product(model), initial_product):
        raise CertificateError("independent replay changed the total product")
    return {
        "title": certificate.get("title"),
        "operation_count": len(steps),
        "forward_hurwitz": forward_count,
        "inverse_hurwitz": inverse_count,
        "every_recorded_state_checked": True,
        "every_local_move_checked": True,
        "every_step_product_checked": True,
        "final_endpoint_checked": True,
        "group": dict(model.descriptor()),
        "certificate_sha256": hashlib.sha256(
            certificate_json(certificate).encode("ascii")
        ).hexdigest(),
    }


def w_block_independent_replay_data() -> dict[str, Any]:
    """Independently replay every retained theorem/example certificate."""

    certificates = (
        (
            "published_77_universal",
            w4w1_to_w2w3_certificate(),
            local_instance().model,
        ),
        (
            "actual_closed_77",
            actual_closed_w4w1_to_w2w3_certificate(),
            actual_closed_w_instance().model,
        ),
        (
            "three_summand",
            w_family_3_summand_certificate(),
            combined_instance().model,
        ),
        (
            "stress",
            w_family_4_summand_certificate(),
            combined_instance().model,
        ),
    )
    return {
        "schema": INDEPENDENT_REPLAY_SCHEMA,
        "checker": (
            "direct Factorization.forward_hurwitz/inverse_hurwitz; does not "
            "call replay_certificate or any search routine"
        ),
        "certificates": {
            name: independent_replay_certificate(certificate, model)
            for name, certificate, model in certificates
        },
    }


def verify_w_block_independent_replay(data: Mapping[str, Any]) -> None:
    if data.get("schema") != INDEPENDENT_REPLAY_SCHEMA:
        raise CertificateError("unsupported W-block independent replay schema")
    if data != w_block_independent_replay_data():
        raise CertificateError("independent replay log does not match regeneration")


def _encoded_actual_blocks() -> dict[str, Any]:
    instance = actual_closed_w_instance()
    return {
        name: [instance.model.encode(factor) for factor in block.factors]
        for name, block in (
            ("W1", instance.w1),
            ("W2", instance.w2),
            ("W3", instance.w3),
            ("W4", instance.w4),
        )
    }


@lru_cache(maxsize=1)
def _classification_audit_cached() -> dict[str, Any]:
    actual = actual_closed_w_instance()
    short_words = block_word_components_upto(8)
    actual_certificate = actual_closed_w4w1_to_w2w3_certificate()
    three = w_family_3_summand_certificate()
    stress = w_family_4_summand_certificate()
    local = w4w1_to_w2w3_certificate()

    return {
        "schema": SCHEMA,
        "claim_levels": {
            "abstract_equal_product_shuttle": "exact_external",
            "specialized_77_move_lean_replay": "formal",
            "integer_kernel_and_converse": "formal",
            "arbitrary_W_word_classification": "exact_external",
            "universal_certificates": "exact_external",
            "actual_capped_mapping_class_check": "exact_external",
            "short_word_enumeration": "bounded_search",
            "source_definitions": "assumption",
            "geometric_section_interpretation": "assumption",
            "novelty": "conjecture",
        },
        "claim_level_note": (
            "values use exactly the five evidence levels fixed by "
            "docs/MATHEMATICAL_SPEC.md; source and correspondence inputs are "
            "primary-literature assumptions, while novelty remains conjectural"
        ),
        "source_lock": {
            "source": SOURCE,
            "literal_words": {
                "W1": list(W1_LABELS),
                "W2": list(W2_LABELS),
                "W3": list(W3_LABELS),
                "W4": list(W4_LABELS),
            },
            "factor_counts": {"W1": 7, "W2": 8, "W3": 18, "W4": 19},
            "type_counts": {
                "W1": [4, 3],
                "W2": [6, 2],
                "W3": [16, 2],
                "W4": [18, 1],
            },
            "transcription_checks": {
                "W3_is_W1_with_c_replaced_by_E": (
                    W3_LABELS == W1_LABELS[:5] + EXPANSION_LABELS + W1_LABELS[6:]
                ),
                "W4_is_W2_with_second_c_replaced_by_E": (
                    W4_LABELS == W2_LABELS[:7] + EXPANSION_LABELS
                ),
                "typographical_issues_found": [],
                "figure_encoding_used": False,
            },
        },
        "common_block_notation": {
            "R": list(W2_LABELS[:7]),
            "P": list(W1_LABELS[:5]),
            "Q": [W1_LABELS[-1]],
            "x": W1_LABELS[5],
            "E": list(EXPANSION_LABELS),
            "product_E_equals_x": True,
            "words": {
                "W1": "P x Q",
                "W2": "R x",
                "W3": "P E Q",
                "W4": "R E",
                "W4W1": "R E P x Q",
                "W2W3": "R x P E Q",
            },
        },
        "local_transport": {
            "statement": (
                "in any group, product(U)=product(V) implies U P V is "
                "pure-Hurwitz equivalent to V P U"
            ),
            "centrality_required": False,
            "global_conjugation_required": False,
            "specialization": "R [E P x] Q -> R [x P E] Q",
            "phase_counts": [5, 12, 0, 60],
            "operation_count": 77,
        },
        "classification": {
            "invariant_matrix_rows_k_n_s": [list(row) for row in INVARIANT_MATRIX],
            "integer_kernel_generator": list(KERNEL_VECTOR),
            "kernel_proof": [
                "d1+d2+d3+d4=0",
                "7d1+6d2+d3=0 after eliminating d4 from n=0",
                "2d1+d2+d3=0 after eliminating d4 from s=0",
                "subtracting gives 5(d1+d2)=0, hence d2=-d1",
                "then d3=-d1 and d4=d1",
            ],
            "theorem": (
                "For arbitrary finite literal W-block words F,G, F~_H G "
                "if and only if (k,n,s)(F)=(k,n,s)(G)."
            ),
            "necessity": {
                "k": "total products are t_delta^k and t_delta has infinite order",
                "n_s": (
                    "Hurwitz moves conjugate individual Dehn twists and preserve "
                    "nonseparating/separating curve type"
                ),
            },
            "normal_form": (
                "sort W1<W2<W3<W4, then replace W2W3 by W4W1 until "
                "W2 or W3 is exhausted, and sort again"
            ),
            "normal_form_count_formula": (
                "q=min(a2,a3); (a1,a2,a3,a4) maps to "
                "(a1+q,a2-q,a3-q,a4+q)"
            ),
            "monoid_presentation": "N^4 / <e1+e4=e2+e3>",
            "formal_arithmetic": {
                "path": "Huang/WBlockFamily.lean",
                "scope": (
                    "the primitive integer kernel and its equal-invariants "
                    "converse; not mapping class groups or the Hurwitz induction"
                ),
            },
        },
        "certificates": {
            "published_77": {
                "path": "certificates/baykur_korkmaz_w4w1_to_w2w3.json",
                "moves": len(local["steps"]),
                "sha256": hashlib.sha256(certificate_json(local).encode("ascii")).hexdigest(),
            },
            "actual_closed_77": {
                "path": "certificates/w_block_actual_closed_w4w1_to_w2w3.json",
                "moves": len(actual_certificate["steps"]),
                "sha256": hashlib.sha256(
                    certificate_json(actual_certificate).encode("ascii")
                ).hexdigest(),
            },
            "three_summand": {
                "path": "certificates/w_block_w1w2w4_to_w2_2w3.json",
                "moves": len(three["steps"]),
                "sha256": hashlib.sha256(certificate_json(three).encode("ascii")).hexdigest(),
            },
            "stress": {
                "path": (
                    "certificates/"
                    "w_block_stress_w1_2w2w4_2_to_w2_3w3_2.json"
                ),
                "moves": len(stress["steps"]),
                "sha256": hashlib.sha256(certificate_json(stress).encode("ascii")).hexdigest(),
            },
        },
        "actual_capped_representation": {
            "scope": "Mod(Sigma_2) after capping the boundary",
            "model": dict(actual.model.descriptor()),
            "uses_homology_only": False,
            "source_lock": dict(actual.source_lock),
            "encoded_blocks": _encoded_actual_blocks(),
            "block_products_are_identity": {
                name: actual.model.is_identity(block.product(actual.model))
                for name, block in (
                    ("W1", actual.w1),
                    ("W2", actual.w2),
                    ("W3", actual.w3),
                    ("W4", actual.w4),
                )
            },
            "77_move_endpoint_verified": True,
            "warning": (
                "this capped check is independent evidence, not the basis for "
                "the section-preserving Gamma_2^1 conclusion"
            ),
        },
        "short_word_falsification": {
            "path": "search/w_block_short_word_classes.json",
            "summary": {
                key: short_words[key]
                for key in (
                    "max_block_count",
                    "words_checked",
                    "count_vectors_checked",
                    "component_count",
                    "invariant_class_count",
                    "every_component_preserves_invariants",
                    "every_component_has_one_normal_form",
                    "every_invariant_class_is_one_component",
                )
            },
            "counterexamples_found": 0,
            "role": "falsification check only; not used in the proof",
        },
        "geometric_audit_path": "search/w_block_geometric_audit.json",
        "independent_replay_path": "search/w_block_independent_replay.json",
        "literature_audit_path": "search/w_block_literature_audit.json",
        "published_consequences": {
            "identified": [
                {
                    "published": "hat(W)_6=W4W1",
                    "alternative": "W2W3",
                    "conclusion": (
                        "section-preserving isomorphism of the type (22,4) "
                        "genus-2 Lefschetz fibrations"
                    ),
                }
            ],
            "not_automatically_covered": [
                "hat(W)_5=W1^phi W3 because W1^phi is not a literal W generator",
                "the other conjugated tilde(W)_i and hat(W)_i blocks",
            ],
            "new_parameterized_consequence": (
                "D_(m,r), 0<=r<=m, have one section-preserving Hurwitz class "
                "with m+1 distinct indecomposable summand-type profiles"
            ),
        },
        "novelty_boundary": {
            "abstract_block_shuttle": "standard; compare Auroux Lemma 6",
            "specific_77_move_application": "no prior statement located; unconfirmed",
            "arbitrary_word_classification": "no prior statement located; unconfirmed",
            "profile_family": "no prior statement located; unconfirmed",
            "negative_search_is_not_a_novelty_proof": True,
        },
    }


def w_block_classification_audit_data() -> dict[str, Any]:
    return json.loads(json.dumps(_classification_audit_cached(), sort_keys=True))


def verify_w_block_classification_audit(data: Mapping[str, Any]) -> None:
    if data.get("schema") != SCHEMA:
        raise CertificateError("unsupported W-block classification audit schema")
    if data != w_block_classification_audit_data():
        raise CertificateError("W-block classification audit does not match regeneration")


def w_block_geometric_audit_data() -> dict[str, Any]:
    return json.loads(json.dumps(d_family_geometric_audit(), sort_keys=True))
