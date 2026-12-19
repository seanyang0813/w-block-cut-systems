# Evidence index for the research retrospective

## Purpose and reconstruction limits

This directory records how the Huang/Baykur--Korkmaz and Matsumoto projects
actually developed.  It is not a history inferred only from their final
theorems.

The workspace was created without Git metadata, so there is no commit graph to
serve as a complete chronology.  The reconstruction instead uses four kinds
of evidence:

1. the dated [`RESEARCH_LOG.md`](../RESEARCH_LOG.md);
2. the surviving reports, certificates, deterministic audit files, tests, and
   source modules;
3. file modification times as a secondary ordering check; and
4. the original Codex session transcript, whose timestamped progress messages
   preserve discoveries, false starts, and corrections that final reports no
   longer show.

The original local session transcript (path redacted) is external provenance,
not a required input to the mathematical package.
The durable conclusions needed by future sessions are restated in this
directory.

## Primary evidence by episode

| episode | chronological evidence | durable mathematical evidence |
|---|---|---|
| Huang paper acquisition and figure gate | `RESEARCH_LOG.md`, 2026-08-20 | [`docs/MATHEMATICAL_SPEC.md`](../docs/MATHEMATICAL_SPEC.md), [`data/geometric_assumptions.json`](../data/geometric_assumptions.json) |
| exact representation selection and calibration | `RESEARCH_LOG.md`, 2026-08-20--21 | [`docs/REPRESENTATION_COMPARISON.md`](../docs/REPRESENTATION_COMPARISON.md), representation tests |
| Section 5 and the two conditional Huang equivalences | `RESEARCH_LOG.md`, 2026-08-21 | [`reports/xiao_to_hamada.md`](../reports/xiao_to_hamada.md), [`reports/bk_to_hamada.md`](../reports/bk_to_hamada.md), JSON certificates |
| depth-four Xiao geodesics and depth-three closure | `RESEARCH_LOG.md`, 2026-08-21 | [`search/xiao_to_hamada_geodesics.json`](../search/xiao_to_hamada_geodesics.json), [`certificates/search_xiao_depth3_frontier.json`](../certificates/search_xiao_depth3_frontier.json) |
| boundary-sensitive Baykur--Korkmaz/Matsumoto detour | `RESEARCH_LOG.md`, 2026-08-21 | [`reports/BAYKUR_KORKMAZ_MATSUMOTO_BOUNDARY_LIFT.md`](../reports/BAYKUR_KORKMAZ_MATSUMOTO_BOUNDARY_LIFT.md), [`reports/MARKED_LIFT_EQUIVALENCE.md`](../reports/MARKED_LIFT_EQUIVALENCE.md) |
| recognition of equal-product transport | session, 2026-08-21 10:49--11:24 UTC | [`reports/SUBSTITUTION_TRANSPORT_EQUIVALENCE.md`](../reports/SUBSTITUTION_TRANSPORT_EQUIVALENCE.md), 77-move certificate, generated Lean replay |
| premature fixed-\((a,b,r)\) family framing | session, 2026-08-21 23:39--23:49 UTC | superseded early version of [`reports/FAMILY_THEOREM.md`](../reports/FAMILY_THEOREM.md); corrected implementation tests preserve the final theorem |
| arbitrary-word \((k,n,s)\) classification | session and `RESEARCH_LOG.md`, 2026-08-22 | [`reports/FAMILY_THEOREM.md`](../reports/FAMILY_THEOREM.md), [`search/w_block_classification_audit.json`](../search/w_block_classification_audit.json), [`Huang/WBlockFamily.lean`](../Huang/WBlockFamily.lean) |
| ambient cut-system upgrade | session and `RESEARCH_LOG.md`, 2026-08-22 | [`reports/GEOMETRIC_DECOMPOSITION_THEOREM.md`](../reports/GEOMETRIC_DECOMPOSITION_THEOREM.md), [`reports/CUT_AND_CAP_INVARIANT.md`](../reports/CUT_AND_CAP_INVARIANT.md) |
| individual-neck correction and hostile audit | session, 2026-08-22 16:14--16:38 UTC | [`reports/CURRENT_THEOREM_HOSTILE_AUDIT.md`](../reports/CURRENT_THEOREM_HOSTILE_AUDIT.md), [`reports/INDIVIDUAL_NECK_ORBIT_PROOF.md`](../reports/INDIVIDUAL_NECK_ORBIT_PROOF.md) |
| literature-directed selection of Matsumoto | session, 2026-08-22 16:42--17:06 UTC | [`reports/NEXT_THEOREM_DECISION.md`](../reports/NEXT_THEOREM_DECISION.md), [`reports/ADJACENT_RESEARCH_BEAMS.md`](../reports/ADJACENT_RESEARCH_BEAMS.md) |
| Matsumoto double-coset and symplectic reduction | session, 2026-08-22 18:21--18:53 UTC | [`reports/MATSUMOTO_GLUING_MODEL.md`](../reports/MATSUMOTO_GLUING_MODEL.md), [`search/matsumoto_gluing_audit.json`](../search/matsumoto_gluing_audit.json) |
| pointed-model disagreement and repair | session, 2026-08-22 19:14--19:30 UTC | pointed capping calibration in [`docs/MATHEMATICAL_SPEC.md`](../docs/MATHEMATICAL_SPEC.md) and [`reports/MATSUMOTO_GLUING_MODEL.md`](../reports/MATSUMOTO_GLUING_MODEL.md) |
| exact centralizer obstruction for \(d\) | session, 2026-08-22 20:02 UTC | [`reports/MATSUMOTO_TORELLI_STABILIZER.md`](../reports/MATSUMOTO_TORELLI_STABILIZER.md), exact closed-model audit |
| exact point-push recognition and finite quotient | session, 2026-08-22 20:48 UTC | `src/huang_hurwitz/pointed_outer.py`, tests, [`search/matsumoto_gluing_audit.json`](../search/matsumoto_gluing_audit.json) |
| point-push neck collapse and final stopping decision | session, 2026-08-22 20:54--21:02 UTC | [`reports/MATSUMOTO_AMBIENT_NECK_TEST.md`](../reports/MATSUMOTO_AMBIENT_NECK_TEST.md), [`reports/MATSUMOTO_RESEARCH_VERDICT.md`](../reports/MATSUMOTO_RESEARCH_VERDICT.md) |
| intrinsic Matsumoto subgroup centralizer and closed Torelli-orbit classification | session, 2026-08-30 | [`reports/MATSUMOTO_GLOBAL_CONJUGATION_OBSTRUCTION.md`](../reports/MATSUMOTO_GLOBAL_CONJUGATION_OBSTRUCTION.md), [`search/matsumoto_gluing_audit.json`](../search/matsumoto_gluing_audit.json) |

## Evidence-status vocabulary

The retrospective retains the repository's distinction between:

- **human proof**: a conventional mathematical argument;
- **formal**: checked by Lean, with its formalized scope stated explicitly;
- **exact deterministic computation**: finite exact arithmetic or replay with
  complete declared inputs;
- **bounded experiment**: finite search used for discovery or falsification;
- **external theorem**: a cited theorem whose hypotheses must be matched;
- **assumption**: an unresolved source or geometry input; and
- **conjecture**: a claim not established by the available evidence.

Repeated mention never upgrades an evidence level.
