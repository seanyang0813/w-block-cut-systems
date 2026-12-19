# Requirement-by-requirement audit

Date: 23 October 2026. Full goal completion is **not claimed**.
The goal was blocked at 07:24 UTC and subsequently resumed by the user.
On the first turn of this new resumed run, supported browser discovery and
explicit selection still failed. No real-browser review is claimed.
Current status: **blocked again at 16:31 UTC**, after the same condition
recurred on three consecutive turns of this newly resumed run. The manual
checklist below is available, but no completed review evidence was supplied.

| Requirement | Current evidence | Verdict |
|---|---|---|
| Continue correctness checks | Relative-k input audit; direct integral-head replay; fresh normalization, Hermitian-form, relative-cone, parity, even-transport, surgery and section replays | Scoped audit performed; no new gap in those ordinary arguments found |
| Finish the paper first | Nine-page manuscript; complete ordinary comparison derivation under explicit source/data hypotheses; verification appendix; all nine final rendered pages inspected | Review manuscript finished, not expert-endorsed or unconditional geometry |
| Preserve mathematical scope | Input 1.1 states source/encoded-data hypotheses; Proposition 1.2 derives the integral comparison; no section-disk, unstabilized or all-parameter conclusion | Retained explicitly |
| Correct local/global precision | Norm-line projections are integral on the normalized Z3 lattice, not asserted globally integral; a negative manuscript control rejects the dropped qualifier | Corrected and checked |
| Build the review app after the paper | Reviewed source/PDF checkpoint precedes app regeneration; builder rejects a stale paper hash | Verified, including a deliberately stale build rejection |
| Explain the result to an expert | Three topics, fifteen distinct claims, seventeen occurrences; claim-to-paper/report/evidence links and replay commands | Built and code-level interactions checked |
| Make document navigation usable | Real top-level standalone page, no sandbox frame or remote scripts; all forty-six link occurrences resolve; twenty distinct resources return HTTP 200; served PDF bytes match reviewed hash | Resource/navigation checks pass, not browser QA |
| Explain earlier versus new results | Paper Section 7 and app's Earlier results distinguish W-blocks, closed Matsumoto classification, current relative comparison and withdrawn smooth constancy | Explicit; no old claim silently reinstated |
| Regression checks | Full pytest handle 15698 TERMINAL PASS: 2,229 tests in 1,965.71 seconds; selected artifact checks and full 3,017-job Lean build pass | Completed; no remaining full-suite job |
| Real-browser layout/interaction review | Supported browser discovery returned an empty list; no alternative control backend used; user asked once to connect the browser | Missing; not replaced by simulated DOM or HTTP checks |

The source/encoded-data hypotheses remain visible mathematical assumptions.
The paper's ordinary geometric arguments are not formally verified by Lean.
The extra open section-preserving and unstabilized questions are not quietly
promoted to claims or represented as solved by this deliverable.

The local review app is at
`http://127.0.0.1:8765/review/matsumoto-relative/index.html` while the
loopback server is running. No remote publication has been performed.

## Manual checks for the remaining browser review

This is a procedure, **not a completed test log**. All boxes remain unchecked.
It provides an alternative for a human reviewer when the connected browser
is unavailable; it does not authorize substituting another automation backend.

Open the local app URL above. Record the browser/version, review date, and
window widths tested. Check the following at approximately 736 px and 320 px
wide, using both light and dark appearance if available:

- [ ] The heading and all three topic buttons are visible. Labels, proof
  chains, selected detail and replay commands have no horizontal clipping
  or overlap; normal vertical page scrolling is allowed.
- [ ] In **Proof dependencies**, click every claim, including the old
  smooth-constancy claim. Each click updates the selected detail. Source/data
  assumptions, ordinary proofs, the chosen-map-only obstruction, OPEN section
  matching and WITHDRAWN smooth constancy remain visibly distinct.
- [ ] Switch to **Section marking**. Both before/after drilling schematics
  display; the ranks are 116, 125 and 9; the boundary-cover torsion warning
  remains readable. Click all three claim buttons and verify detail updates.
- [ ] Switch to **Earlier results**. All three rows display and respond.
  The W-block and closed power-twist results are not presented as the same
  theorem or as a proof of unstabilized smooth-total-space constancy.
- [ ] From selected claims, open the paper, proof-report and evidence links.
  Check that the selected paper-page reference agrees with the PDF.
  Markdown/JSON may open or download according to browser settings. OPEN and
  stabilized-DIFF claims intentionally have no fabricated finite certificate.
- [ ] Use Tab and Enter/Space to select topics and claims. Focus remains
  visible and hidden panels do not leave active controls in the tab order.

If these checks pass, report the tested browser/widths and that the manual
review is complete. If something fails, provide the topic/claim, viewport
width and a screenshot. Useful screenshots are the default proof view and
the section-marking view at the narrowest tested width. None of this verifies
the mathematics; it addresses the outstanding app presentation/runtime gate.
