# Matsumoto relative comparison: paper and review app

The paper is a completed review manuscript under explicit source and
encoded-data hypotheses, not a published or specialist-endorsed result.
The original-order comparison is now derived in the manuscript rather
than assumed as an unexplained integral isometry.
Evidence labels: `exact_external` for the encoded checks and ordinary
arguments; `assumption` for the stated source/data identifications.
Only the separately specified encoded algebraic components are `formal`.

- [Paper source](PAPER.tex): exact words and native quotient; source/data
  Input 1.1; integral comparison Proposition 1.2 and its arithmetic proof;
  relative Theorem 1.3; section-marked Propositions 6.1--6.2; verification appendix.
- [Reviewed paper checkpoint](PAPER_CHECKPOINT.json) and
  [paper consistency check](check_paper.py).
- [Current scope audit](../../reports/MATSUMOTO_CURRENT_SCOPE_AUDIT.md):
  earlier results, withdrawn claims, new strengthening and remaining gaps.
- [Relative-k input audit](../../reports/MATSUMOTO_RELATIVE_K_INPUT_AUDIT.md):
  direct integral cellular-head replay and the ordinary torsion-detection proof.
- [New source reading](../../reports/SZABO_XIAO_DEGREES_2026_READING.md):
  Szabo's paper and the elementary positive-W-family scope obstruction.
- [Review app](index.html): fifteen selectable claims in three topics,
  with exact paper-page, proof-report and evidence links, plus replay commands.
- [Editable app source](review-map.html) and
  [code-level interaction checker](check_review_app.mjs).
- [Proof and certificate map](SOURCE_MAP.md): precise locations of the
  standing input, ordinary geometric bridges and independent finite replays.
- [Verification checkpoint](VERIFICATION.md), with
  [machine-readable scope and hashes](VERIFICATION.json).
- [Requirement-by-requirement completion audit](COMPLETION_AUDIT.md).

The PDF output is `output/pdf/MATSUMOTO_RELATIVE_COMPARISON.pdf` in the
repository root. No remote publication has been performed.

The nine-page PDF has been rendered and all pages inspected. The app's
three topics and fifteen distinct claims pass source/DOM-contract checks.
It is a top-level standalone document, not the preview renderer's sandboxed
frame; its paper and certificate navigation remains usable locally.
All twenty distinct linked resources have passed loopback HTTP checks.
Browser layout has NOT been reviewed: the supported in-app browser is
unavailable (empty browser list). This is not relabeled visual QA.
A [manual browser checklist](COMPLETION_AUDIT.md#manual-checks-for-the-remaining-browser-review)
lists the exact remaining presentation and interaction checks for a human
reviewer; its unchecked boxes are not test results.

## Build the paper

From the repository root, use Tectonic 0.15.0:

```bash
tmp/review_tools/tectonic --outdir output/pdf --keep-logs review/matsumoto-relative/PAPER.tex
cp output/pdf/PAPER.pdf output/pdf/MATSUMOTO_RELATIVE_COMPARISON.pdf
uv run python review/matsumoto-relative/check_paper.py
```

The app builder requires the reviewed PDF/source hashes in
`PAPER_CHECKPOINT.json` to agree; update that checkpoint only after reviewing
all affected rendered pages. Then build and check the app:

```bash
uv run python review/matsumoto-relative/build_review_app.py
uv run python review/matsumoto-relative/build_review_app.py --check
node review/matsumoto-relative/check_review_app.mjs
```

Open `index.html` directly, or serve the repository on loopback and visit
`http://127.0.0.1:8765/review/matsumoto-relative/index.html`:

```bash
uv run python -m http.server 8765 --bind 127.0.0.1 --directory .
node review/matsumoto-relative/check_review_app.mjs --http
```

The HTTP check tests resource delivery and PDF bytes, not real browser layout.
The inline conversation copy hides repository links because that host has
no repository URL base; the standalone app retains them.

The build initially names the output `PAPER.pdf`; the delivery file uses
the descriptive name above. The local build tool is isolated under
`tmp/review_tools/` and does not change the project's Python/Lean locks.
Official Linux-musl archive SHA-256:
`dfb82876f2986862996e564fa507a9e576e0c1e3bee63c2c1bd677c2543e6407`.

## Evidence boundary

The full geometric theorem is not formalized in Lean. Finite calculations
do not replace the external arithmetic, obstruction theory, surgery or
smoothing arguments. In particular, a failed lift of one residue map does
not show that all section-marked maps fail.
