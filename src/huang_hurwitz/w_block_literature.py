"""Frozen primary-literature audit for the Baykur--Korkmaz W-block theorem.

The audit is intentionally a dated search record, not a proof of novelty.
Network searches are not part of deterministic repository regeneration; this
module records the queries, primary sources inspected, and conservative status
assigned after the 2026-08-22 search.
"""

from __future__ import annotations

import json
from typing import Any, Mapping

from .certificate import CertificateError


SCHEMA = "huang-hurwitz/w-block-literature-audit/v1"


def w_block_literature_audit_data() -> dict[str, Any]:
    """Return the dated, deterministic novelty and prior-art audit."""

    data = {
        "schema": SCHEMA,
        "search_date": "2026-08-22",
        "scope": [
            "equal-product and central-factor block transport",
            "the exact relation W4 W1 ~_H W2 W3",
            "classification of arbitrary literal W1,W2,W3,W4 products",
            "section-preserving consequences",
            "nonunique indecomposable fiber-sum decomposition profiles",
        ],
        "query_log": [
            {
                "channel": "exact-expression web and arXiv search",
                "queries": [
                    "\"W_4 W_1\" \"W_2 W_3\" Lefschetz",
                    "\"W4 W1\" \"W2 W3\" Baykur Korkmaz Hurwitz",
                    "\"W_4W_1\" Lefschetz fibration",
                    "\"W_2W_3\" Lefschetz fibration",
                    "\"hat{W}_6\" Lefschetz",
                    "Baykur Korkmaz substitution Hurwitz equivalence W1 W2 W3 W4",
                    "substitution transport Lefschetz fibration",
                ],
                "result": (
                    "no primary source stating the exact two-block relation or "
                    "the arbitrary-word classification was located"
                ),
            },
            {
                "channel": "OpenAlex cited-by snapshot",
                "work": "https://openalex.org/W2238831511",
                "retrieved_count": 5,
                "warning": (
                    "citation databases are incomplete; this count is search "
                    "provenance, not an exhaustiveness claim"
                ),
                "works_screened": [
                    "Minimal number of singular fibers in Lefschetz fibrations over the torus",
                    "Simplifying indefinite fibrations on 4-manifolds",
                    "Nonholomorphic Lefschetz fibrations with (-1)-sections",
                    "Geography of symplectic Lefschetz fibrations and rational blowdowns",
                    "Open Book Series volume 5 issue 1",
                ],
            },
            {
                "channel": "primary-source full-text or source search",
                "result": (
                    "the Baykur--Korkmaz source, the two relevant citing papers, "
                    "and the principal comparison papers below contain no located "
                    "statement of the exact relation or family theorem"
                ),
            },
        ],
        "primary_sources_examined": [
            {
                "key": "BaykurKorkmaz2017",
                "title": "Small Lefschetz fibrations and exotic 4-manifolds",
                "url": "https://arxiv.org/abs/1510.00089v2",
                "checked": [
                    "textual definitions of W1,W2,W3,W4 in Gamma_2^1",
                    "2-chain relation",
                    "Lemma 5 type constraints",
                    "Proposition 9 indecomposability statement",
                    "published hat(W)_6=W4 W1",
                ],
                "finding": (
                    "defines the ingredients and W4 W1, but does not state the "
                    "comparison with W2 W3 or an arbitrary-product classification"
                ),
            },
            {
                "key": "Auroux2005",
                "title": "A stable classification of Lefschetz fibrations",
                "url": "https://arxiv.org/abs/math/0412120v2",
                "checked": [
                    "Section 2, especially Lemma 6",
                    "factorizations of t_delta^k and distinguished sections",
                ],
                "finding": (
                    "central-factor cyclic exchange and commuting a central "
                    "factorization through another block are standard"
                ),
            },
            {
                "key": "BaykurHayano2015",
                "title": "Hurwitz equivalence for Lefschetz fibrations and their multisections",
                "url": "https://arxiv.org/abs/1504.03051v2",
                "checked": ["Theorems 1.1 and 3.1", "framed capping discussion"],
                "finding": (
                    "supplies the standard correspondence used for the "
                    "section-preserving interpretation, not the W-block relation"
                ),
            },
            {
                "key": "Park2017",
                "title": "Unique fiber sum decomposability of genus 2 Lefschetz fibrations",
                "url": "https://arxiv.org/abs/1507.04041v2",
                "checked": ["decomposition question and summand-equivalence scope"],
                "finding": (
                    "closely related decomposition literature, but no W-block "
                    "classification or nonunique D_(m,r) profile family"
                ),
            },
            {
                "key": "Baykur2015",
                "title": "Minimality and fiber sum decompositions of Lefschetz fibrations",
                "url": "https://arxiv.org/abs/1407.5351v3",
                "checked": ["decompositions up to diffeomorphisms of summands"],
                "finding": "related uniqueness framework; no exact W-block result",
            },
            {
                "key": "HamadaKobayashiMonden2019",
                "title": "Nonholomorphic Lefschetz fibrations with (-1)-sections",
                "url": "https://arxiv.org/abs/1609.02420",
                "checked": ["source-wide exact W-expression search"],
                "finding": "cites Baykur--Korkmaz but does not contain the target relation",
            },
            {
                "key": "BaykurKorkmazSimone2023",
                "title": "Geography of symplectic Lefschetz fibrations and rational blowdowns",
                "url": "https://arxiv.org/abs/2201.11728",
                "checked": ["source-wide exact W-expression search"],
                "finding": "cites Baykur--Korkmaz but does not contain the target relation",
            },
            {
                "key": "Huang2026",
                "title": "Equivalent genus-2 factorizations of type (4,3)",
                "url": "https://arxiv.org/abs/2602.20451v1",
                "checked": ["paper and source bundle"],
                "finding": "does not state the W-block relation or family theorem",
            },
        ],
        "five_way_novelty_distinction": {
            "abstract_block_shuttle": {
                "level": "assumption",
                "status": "standard prior art",
                "evidence": (
                    "Auroux Lemma 6 records the central-factor exchange rules; "
                    "the noncentral equal-product version is routine Hurwitz-braid bookkeeping"
                ),
            },
            "specific_W4W1_application": {
                "level": "conjecture",
                "status": "novelty unconfirmed",
                "evidence": "not located in the dated searches or primary sources above",
            },
            "arbitrary_word_family_theorem": {
                "level": "conjecture",
                "status": "novelty unconfirmed",
                "evidence": "not located in the dated searches or primary sources above",
            },
            "iff_classification_and_monoid_presentation": {
                "level": "conjecture",
                "status": "novelty unconfirmed",
                "evidence": "not located in the dated searches or primary sources above",
            },
            "section_preserving_profile_consequence": {
                "level": "conjecture",
                "status": "novelty unconfirmed",
                "evidence": (
                    "section correspondence and decomposition terminology are "
                    "standard, but this W-block profile family was not located"
                ),
            },
        },
        "conclusion": (
            "The abstract transport mechanism is standard. The exact W4W1 "
            "application, arbitrary-word classification, and D_(m,r) profile "
            "consequence are plausible new observations, but a negative search "
            "cannot establish novelty; author or specialist confirmation remains required."
        ),
    }
    return json.loads(json.dumps(data, sort_keys=True))


def verify_w_block_literature_audit(data: Mapping[str, Any]) -> None:
    if data.get("schema") != SCHEMA:
        raise CertificateError("unsupported W-block literature audit schema")
    if data != w_block_literature_audit_data():
        raise CertificateError("W-block literature audit does not match regeneration")
