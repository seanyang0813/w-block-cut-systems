"""Frozen literature audit for the embedded W-block decomposition theorem.

Network search is intentionally not part of artifact regeneration.  This file
records the dated queries, primary sources inspected, and a conservative
novelty assessment.  Failure to locate a statement is never treated as proof
of novelty.
"""

from __future__ import annotations

import json
from typing import Any, Mapping

from .certificate import CertificateError


SCHEMA = "huang-hurwitz/geometric-decomposition-literature-audit/v1"


def geometric_decomposition_literature_audit_data() -> dict[str, Any]:
    data = {
        "schema": SCHEMA,
        "search_date": "2026-08-22",
        "scope": [
            "multiple and unique fiber-sum decompositions of Lefschetz fibrations",
            "genus-two decompositions distinguished by summand type",
            "arbitrarily many decompositions of one fibration",
            "embedded fiber-sum neck systems and automorphism orbits",
            "the exact Baykur--Korkmaz D_(m,r) family",
            "individual D-family neck orbit classification",
        ],
        "query_log": [
            {
                "channel": "web and arXiv exact/phrase search",
                "queries": [
                    "arbitrarily many fiber sum decompositions Lefschetz fibrations",
                    "multiple decompositions genus-2 Lefschetz fibration",
                    "more than one way fiber sum Lefschetz fibration genus 2",
                    "inequivalent decompositions Lefschetz fibrations",
                    "(4,3) (18,1) Lefschetz decomposition",
                    "(6,2) (16,2) Lefschetz fiber sum",
                    "W_4 W_1 W_2 W_3 Lefschetz",
                    "individual fiber-sum neck orbits Lefschetz fibration",
                    "Matsumoto fibration twisted fiber sums gluing map genus 2",
                    "Matsumoto factorization stabilizer automorphism group",
                ],
                "finding": (
                    "general nonuniqueness and stabilization results were found, "
                    "but no source stating the exact D_(m,r) family or its "
                    "cut-and-cap Euler orbit obstruction was located"
                ),
            },
            {
                "channel": "primary-source full-text inspection",
                "finding": (
                    "the sources below were checked at their definitions, main "
                    "decomposition theorems, genus-two examples, and problem lists"
                ),
            },
        ],
        "primary_sources_examined": [
            {
                "key": "BaykurKorkmaz2017",
                "title": "Small Lefschetz fibrations and exotic 4-manifolds",
                "url": "https://arxiv.org/abs/1510.00089v2",
                "checked": [
                    "fiber-sum and indecomposability definitions",
                    "W1-W4 types and fundamental groups",
                    "Lemma 5 type constraints",
                    "Proposition 9 total spaces and indecomposability",
                    "hat(W)_6=W4 W1",
                ],
                "finding": (
                    "supplies all four summands and W4 W1, but does not state "
                    "W4 W1~W2 W3 or the resulting multiple decompositions"
                ),
            },
            {
                "key": "Baykur2016",
                "title": "Minimality and fiber sum decompositions of Lefschetz fibrations",
                "url": "https://arxiv.org/abs/1407.5351v3",
                "checked": [
                    "definition of fiber sum and indecomposable fibration",
                    "Theorem 3 on unique decomposition up to diffeomorphism of summands",
                    "genus-two unequal-summand example",
                    "Problem 9 on multiple decompositions at Kodaira dimension one",
                ],
                "finding": (
                    "explicitly notes that uniqueness fails in higher genus via "
                    "stable equivalence, but does not provide the exact unbounded "
                    "genus-two W family; Problem 9 concerns kappa=1"
                ),
            },
            {
                "key": "Park2017",
                "title": "Unique fiber sum decomposability of genus 2 Lefschetz fibrations",
                "url": "https://arxiv.org/abs/1507.04041v2",
                "checked": [
                    "Theorems 2 and 3",
                    "classification by possible genus-two summand types",
                    "Proposition 29 for total type (22,4)",
                    "version-2 TeX source for Z(1), Z(2), and the three lantern substitutions",
                    "EPS-only definitions of k,h,bar(k),bar(h),x,delta",
                ],
                "finding": (
                    "proves uniqueness for selected examples and lists exactly "
                    "(4,3)+(18,1) and (6,2)+(16,2) as possible patterns for a "
                    "type-(22,4) fibration; it does not exhibit the W Hurwitz "
                    "equivalence, simultaneous realization, or D_(m,r) family. "
                    "Its Z(2) is homeomorphic to simply-connected "
                    "CP^2#11CPbar^2, so it is not W3, whose fundamental group "
                    "is Z/2.  The printed words can be source-locked, but the "
                    "six special curves needed for an exact comparison are "
                    "specified only by Figures 3--5; repository rules therefore "
                    "forbid identifying Z(1) with W4 from the paper alone"
                ),
                "source_archive": {
                    "url": "https://arxiv.org/e-print/1507.04041v2",
                    "sha256": "d1bced130e9ce528b456738ca363a3ea17dc0b8316f9f6443d00dabf484519b1",
                    "tex_file": "Decomposability.tex",
                    "figure_files": [
                        "SpecialCurves1.eps",
                        "SpecialCurves2.eps",
                        "SpecialCurves3.eps",
                    ],
                },
            },
            {
                "key": "Auroux2002",
                "title": "Fiber sums of genus 2 Lefschetz fibrations",
                "url": "https://arxiv.org/abs/math/0204285v1",
                "checked": [
                    "Lemma 6 on conjugating central factorizations",
                    "Lemma 7 on fully invariant factors",
                    "gluing maps and untwisted fiber sums",
                ],
                "finding": (
                    "gives the exact central-factor conjugation mechanism used "
                    "to screen any source-locked W5 conjugation family; it does "
                    "not make the Matsumoto factorization fully invariant"
                ),
            },
            {
                "key": "AkhmedovMonden2020",
                "title": (
                    "Genus two Lefschetz fibrations with b_2^+=1 and "
                    "c_1^2=1,2"
                ),
                "url": "https://arxiv.org/abs/1509.01853v3",
                "checked": [
                    "Section 2.4 Matsumoto factorization",
                    "twisted Matsumoto self-sum notation X(2,f)",
                    "fundamental-group-sensitive gluing constructions",
                    "rim-torus interpretation of changing gluing maps",
                ],
                "finding": (
                    "shows that Matsumoto gluing maps are geometrically active "
                    "and can be tracked by fundamental groups and rim tori after "
                    "substitution or surgery; it does not classify double cosets "
                    "or produce two necks in one fixed fibration"
                ),
            },
            {
                "key": "Auroux2005",
                "title": "A stable classification of Lefschetz fibrations",
                "url": "https://arxiv.org/abs/math/0412120v2",
                "checked": ["stable equivalence", "central block exchange"],
                "finding": (
                    "explains a general source of nonunique stabilized "
                    "factorizations, not the embedded W cut systems"
                ),
            },
            {
                "key": "EndoHasegawaKamadaTanaka2015",
                "title": "Charts, signatures, and stabilizations of Lefschetz fibrations",
                "url": "https://arxiv.org/abs/1403.7946v4",
                "checked": ["stabilization theorems and genus-two background"],
                "finding": "general stabilization prior art; no exact W family located",
            },
            {
                "key": "BaykurHayano2016",
                "title": "Hurwitz equivalence for Lefschetz fibrations and their multisections",
                "url": "https://arxiv.org/abs/1504.03051v2",
                "checked": ["Theorems 1.1 and 3.1"],
                "finding": (
                    "supplies the section-preserving factorization correspondence "
                    "used to place all D_(m,r) systems in one fixed fibration"
                ),
            },
        ],
        "prior_art_boundary": {
            "fiber_sum_as_factorization_product": {
                "level": "assumption",
                "status": "standard prior art",
            },
            "nonuniqueness_in_genus_at_least_two": {
                "level": "assumption",
                "status": "standard prior art",
                "evidence": "Baykur 2016, Introduction, via stable equivalence",
            },
            "uniqueness_up_to_diffeomorphism_of_summands": {
                "level": "assumption",
                "status": "established framework",
                "evidence": "Baykur 2016 and Park 2017",
            },
            "two_type_patterns_for_total_22_4": {
                "level": "assumption",
                "status": "explicit prior art",
                "evidence": (
                    "Park 2017 Proposition 29 lists (4,3)+(18,1) and "
                    "(6,2)+(16,2) as possible decomposition patterns"
                ),
            },
            "exact_D_m_r_unbounded_genus2_family": {
                "level": "conjecture",
                "status": "novelty unconfirmed",
                "evidence": "not located in the dated searches or sources above",
            },
            "ambient_cut_system_strengthening": {
                "level": "conjecture",
                "status": "novelty unconfirmed",
                "evidence": (
                    "the cut-and-cap Euler proof is elementary, but this exact "
                    "application was not located"
                ),
            },
            "individual_neck_orbit_formula": {
                "level": "conjecture",
                "status": "novelty unconfirmed",
                "evidence": (
                    "no prior statement of the exact (m+1)^2-2 formula or "
                    "common-prefix/suffix classification was located"
                ),
            },
            "Matsumoto_same_profile_gluing_classification": {
                "level": "conjecture",
                "status": "not located",
                "evidence": (
                    "twisted Matsumoto sums and gluing-sensitive invariants are "
                    "published, but no complete automorphism double-coset or "
                    "fixed-total neck-orbit classification was found"
                ),
            },
        },
        "important_nonclaim": {
            "Baykur_problem_9_answered": False,
            "reason": (
                "the D family has c1^2=10m-8>0 and symplectic Kodaira "
                "dimension 2, whereas Problem 9 asks for kappa=1"
            ),
        },
        "Park_bridge_status": {
            "type_pattern_match": True,
            "Z2_equals_W3": False,
            "obstruction": (
                "Park Z(2) is homeomorphic to CP^2#11CPbar^2 and simply "
                "connected; Baykur--Korkmaz W3 has pi_1=Z/2 and is homeomorphic "
                "to Enriques#2CPbar^2"
            ),
            "exact_word_source_lock": (
                "Park's TeX words are locked to arXiv v2, but k,h,bar(k),bar(h)," 
                "x,delta are figure-only curves and have no independent exact "
                "encoding in this audit"
            ),
            "geometry_gate": (
                "independently encode the six special curves in the same exact "
                "genus-two chart and verify the three lantern relations before "
                "any Hurwitz comparison"
            ),
            "Z1_vs_W4": (
                "open behind the geometry gate; both have type (18,1) and total "
                "space CP^2#12CPbar^2"
            ),
            "Park_X4_vs_hat_W6": (
                "open behind the same geometry gate; matching total type and "
                "homeomorphism geography do not imply fibration isomorphism"
            ),
        },
        "conclusion": (
            "Multiple fiber-sum decompositions are not new in general.  The "
            "potential contribution is the explicit unbounded genus-two, "
            "section-preserving W family and the stronger ambient cut-system "
            "obstruction, including its individual-neck orbit refinement.  "
            "These novelty claims require author or specialist review."
        ),
    }
    return json.loads(json.dumps(data, sort_keys=True))


def verify_geometric_decomposition_literature_audit(
    data: Mapping[str, Any],
) -> None:
    if data.get("schema") != SCHEMA:
        raise CertificateError(
            "unsupported geometric decomposition literature audit schema"
        )
    if data != geometric_decomposition_literature_audit_data():
        raise CertificateError(
            "geometric decomposition literature audit does not match regeneration"
        )
