# Final correctness and publication-gate audit

Date: 2026-09-08. Objective: the surviving closed Matsumoto classification
only. Mathematical review and publication readiness are separate below.

## Mathematical review

The requested independent final reader ran with a fresh context. Its permitted inputs
were only the mathematical paper, the primary-source ledger, and the cited
original primary sources. No project code, certificates, reports, prior
confidence labels, or memory were supplied or consulted by that reader.

Initial finding: **minor correction, no substantive gap found**. At the
sentence after equation (12), the paper had listed braid relations and
$J^2=D^2=1$ as enough for the kernel-word checks. This omitted centrality of
$D$. The reader independently verified the actual identities in the closed
group, so the finding affected the claimed relation list, not the theorem.

The corrected sentence explicitly includes $[D,t_i]=1$ and says the smaller
relation set is insufficient. The reader checked that correction and returned
**no substantive gap found; the minor finding is resolved**.

This is an independent mathematical/model review, not peer review and not
a Lean proof of the theorem.

## Independent checks performed by the reader

- The literal identity $J=\Delta$, the four kernel-word identities, and
  all 24 factorwise endpoint equalities in the three short Hurwitz logs.
- A fresh reduced-free-word Artin action on the six-punctured sphere,
  modulo inner automorphism, paired with integral transvection matrices.
  No project-model imports or pre-existing certificates were used.
- The elliptic-cover identification, distinction between $J,DJ,D$,
  the index-four liftable kernel, and the relevant primary-source statements.
- The splitting-indexed Mess abelianization, exact Torelli-image equality,
  normalizer-invariant profiles, primitive content, zero, and sign symmetry.

The independent reader also supplied a countermodel to the old, too-small
relation list. In

$$Q=\langle x_1,\ldots,x_6\mid x_i^2=1,\ x_1\cdots x_6=1\rangle,$$

the Artin action has $J^2=1$ and $D=\operatorname{Inn}(x_1)$, hence $D^2=1$.
However $CA^{-2}B_2c$ acts by the nontrivial inner automorphism of
$x_1x_2x_3x_4$. Map $x_1=x_6=(12)$, $x_2=x_5=(23)$, $x_3=x_4=1$ in
$S_3$ to see nontriviality. This preserves the record of the correction
instead of erasing it after the final read.

## Reviewed mathematical files

Corrected paper TeX SHA-256:
`682e8ef413484edd23302f643e923e6ee1115be6a6602350d031f51e49628d46`.

Corrected 10-page PDF SHA-256 (before inserting a reserved DOI):
`bb8cb99f56a08b1da330235aac4a1f4e9197c787d838df537c699288b6b8f013`.

Primary-source ledger SHA-256:
`dedb3eb78f44f11e1b3cb266fddbde53b6649566486495fbdc8f9ad6063844eb`.

DOI insertion must trigger a rebuild, renewed PDF/metadata checks, and new
release hashes. These are not hashes of an already published version.

## Current publication gates

| Requirement | Evidence/status |
|---|---|
| Standalone 8–15-page paper | 10-page LaTeX/PDF; equations and bibliography resolve |
| Exact words, both signs, zero, allowed conjugation | Explicit in paper; checked in independent read |
| Source theorem locations/hypotheses/roles | `matsumoto-genus2-classification/docs/SOURCE_LEDGER.md` |
| Focused N1–N5 audit | `MATSUMOTO_CLASSIFICATION_NOVELTY_FINAL.md`; priority unconfirmed |
| Withdrawn extension excluded | Active module/JSON/diagram removed from candidate payload; mathematical withdrawal retained |
| Named artifact base | Existing `matsumoto-genus2-classification` worktree, with original repository backed up before cleanup |
| Paper/software licensing | CC BY 4.0 for paper; MIT for software |
| Focused verification | 31 tests; all deterministic artifacts and four full certificate replays passed |
| Clean-copy build | Passed outside research workspace; rebuilt PDF hash matches exactly |
| Clean Git checkout | Fresh clone of temporary snapshot passed PDF build, 31 tests and every focused check; Git tree unchanged afterward (not a release commit) |
| CI | Workflow prepared; hosted GitHub Actions has not run because no public repository exists |
| Final release commit/tag | Not created |
| Public GitHub repository/release | Not created or pushed |
| Reserved DOI | Missing; no reservation is asserted |
| DOI in PDF/README/CFF | Pending an actual reserved identifier |
| Zenodo immutable publication | Not uploaded/published |
| Final confirmation | Still required before publication |

The goal is **not complete**. In particular verdict A requires an actual
reserved DOI, and verdict B requires a published record and resolving DOI.
Neither condition currently holds. Passing the mathematical review does not
substitute for those explicit publication gates.

## Local validation and preservation record

The parent research suite passed 233 tests. Every explicit non-search
certificate/artifact target passed, and `lake build Huang HuangTest` passed
(3,017 jobs). Passing regeneration of historical extension data is not
evidence that its withdrawn geometry is valid. The focused export contains
no Lean project and makes no full geometric formalization claim.

All ten pages of the latest PDF were rendered and visually inspected.
No clipped equations, unresolved references, overlapping text or blank DOI
field remains. The bibliography ends on page 10. The PDF rebuild is
byte-identical in the publication folder and the external clean copy.

A temporary, separately initialized verification repository records the
candidate payload at `c0aa7c3c313920108ceafd443486546bd57c1659`. This is
**not** the final publication commit and has no release tag or public remote.
The original named repository's HEAD remains
`77fcec99334c44027c6ae241a963b2651e3979a3`; it is the historical extension
commit and must not be described as the corrected publication version.

`release/matsumoto-genus2-classification-PREPUBLICATION.tar.gz` is a
55-file candidate export, including the 54-file payload manifest. It omits
Git history, environments, exploratory logs and downloaded primary papers.
It is deliberately not called the required final `v1.0.0` archive, which
must be generated after DOI insertion and the final release commit.

Before cleanup, the original local repository including its Git history was
archived locally outside the repository tree.
Obsolete documents, code and figures were moved into recoverable local backup
subfolders. This is local operational evidence,
not part of the public artifact. No irreversible deletion or public push
occurred.

The connected-browser discovery returned an empty browser list. No Zenodo
authentication, draft creation, reservation or upload was possible through
that interface. `check_publication.py --require-doi` correctly fails because
no reserved identifier has been supplied. This administrative gate is not
a new mathematical gap.

## Blocked-publication audit — 2026-09-08 08:09 UTC

The same DOI-reservation dependency has persisted for three consecutive
goal turns, including the turn that finished the clean-checkout audit.
The following two continuations made no publication progress: fresh browser
selection still fails and discovery returns an empty list; no reserved DOI
has been supplied or recorded. There is no live upload or build job to wait
on. The candidate archive was rechecked successfully on the intervening
continuation.

The goal is blocked, not complete. Local preparation is retained unchanged.
Do not repeatedly rebuild identical artifacts or substitute another research
task. Resume when the user provides a real reserved Zenodo DOI or a supported
authenticated browser becomes available. Then insert and check the DOI,
create the final immutable version and release, and obtain final confirmation
before publishing the Zenodo record.

## Resumed publication check — 2026-10-07 07:44 UTC

The user resumed the goal; this starts a fresh blocked audit rather than
reusing the September stopping count. The previous turn ended at the DOI
access impasse, not at a completed publication. No publication progress was
made in this resumed check: the same external dependency remains.

Current evidence: the 54-file payload manifest, CFF validation, PDF metadata
and prepublication archive checksum all pass. No DOI is recorded. The
intended GitHub repository is still not resolvable through the authenticated
GitHub check. Browser selection fails, and plugin discovery returns no
Zenodo plugin. These checks do not establish that no other integration
exists; they establish that no usable Zenodo connection is available here.

The goal remains active on this first resumed blocker occurrence. Required
next input is an actual reserved Zenodo DOI, or a supported authenticated
connection that permits reservation. No release tag, push or upload was
performed, and the checked paper/payload were not changed.
