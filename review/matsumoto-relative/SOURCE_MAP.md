# Proof and certificate map

The manuscript retains source/encoded-data hypotheses in Standing Input 1.1
and now DERIVES the integral comparison in Proposition 1.2 and Section 2.
Theorem 1.3 is relative to those stated hypotheses. This table locates the
longer upstream arguments; no matrix replay proves the whole geometry.

| Paper component | Authoritative local argument | Verification boundary |
|---|---|---|
| Literal pieces and canonical section | [Section exterior](../../reports/MATSUMOTO_SECTION_EXTERIOR_GATE.md) | Ordinary handle interpretation; exact free-word/cell controls |
| Original integer paired comparison | [Global paired theorem](../../reports/MATSUMOTO_GLOBAL_PAIRED_BLINDNESS.md) | Ordinary arithmetic proof; no explicit global integer matrix |
| Proposition 1.2 and Section 2 relative first k-class | [Relative two-type](../../reports/MATSUMOTO_RELATIVE_TWO_TYPE_EQUIVALENCE.md) | Integral source cocycles and finite cone replays; ordinary detection/patching |
| Compatible triple and primary stage | [Primary relative pairing](../../reports/MATSUMOTO_PRIMARY_RELATIVE_PAIRING.md) | Integral boundary frame; external finite-group realization clause |
| Secondary parity | [Parity reduction](../../reports/MATSUMOTO_SECONDARY_PARITY_REDUCTION.md) | Exact odd vector and parity algebra; ordinary realization |
| Lemma 3.1 and relative homotopy | [Even transport](../../reports/MATSUMOTO_RELATIVE_HOMOTOPY_EQUIVALENCE.md) | Integral cohomological proof; not an encoded geometric homotopy |
| TOP upgrade | [Relative homeomorphism](../../reports/MATSUMOTO_RELATIVE_HOMEOMORPHISM.md) | Group-homology/SK1 arithmetic checks; ordinary normal invariants and surgery |
| Stable DIFF upgrade | [Relative smoothing](../../reports/MATSUMOTO_RELATIVE_SMOOTH_STABILIZATION.md) | Ordinary relative smoothing and sum-stabilization; no bound |
| Proposition 6.1 | [Marked mod-three comparison](../../reports/MATSUMOTO_MOD3_SECTION_COMPARISON.md) | Direct full matrices and two-sided inverses; geometric source assumptions retained |
| Proposition 6.2 | [Chosen-map lift obstruction](../../reports/MATSUMOTO_SECTION_LIFT_FRONTIER.md) | Independent finite dual replay; one prescribed residue only |

## Minimal relevant replays

Run from the repository root with its pinned environment:

```bash
uv run python reports/diagnostics/matsumoto_cellular_head_replay.py
uv run python reports/diagnostics/matsumoto_relative_cellular_replay.py
uv run python reports/diagnostics/matsumoto_boundary_integral_split_replay.py
uv run python reports/diagnostics/matsumoto_relative_surgery_gate_replay.py
uv run python reports/diagnostics/matsumoto_section_exterior_replay.py
uv run python reports/diagnostics/matsumoto_mod3_section_paired_replay.py
uv run python reports/diagnostics/matsumoto_section_mod9_obstruction_replay.py
node review/matsumoto-relative/check_review_app.mjs
```

The app check exercises source and simulated DOM contracts. It does not
inspect a real browser layout. The diagram's section disks are schematics,
not source vanishing curves. All ordinary geometric arguments still require
specialist review, and the original all-parameter smooth-constancy claim
remains withdrawn.
