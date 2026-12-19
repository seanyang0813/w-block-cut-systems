# Independent Matsumoto correctness audit

Date: 2026-09-06 (Pacific time).

## Verdict: D. FATAL_ERROR

**The submitted barbell-extension proof contains a false required local
claim.** It cannot support the claim that every $X_n$ is diffeomorphic to
$E(1,1)$. The closed monodromy classification survives the separate audit.
This is a fatal error in the proof package, **not** a proof that no other
extension exists or that the total spaces are nondiffeomorphic.

The failure is exact and source-based. The nontrivial barbell changes the
relative homology class of a proper cocore disk by the other cuff sphere.
The proposed implantation requires four such disk components to remain
fixed. Local straightening of a disk germ cannot make its entire proper
component fixed. This contradicts the primary source's cocore action.

Site construction and deployment are therefore **not authorized by the
goal's correctness gate and were not started**. No external site prototype
was modified, merged, or deployed.

## Claim-by-claim findings

| Claim | Evidence | Primary source | Independent derivation / failure mode tested | Finding |
|---|---|---|---|---|
| Literal $F,B_i,c,d$ and closed capping | Source formulas and a new checker without project-model imports | [Korkmaz, Section 2, Lemma 3.3, Theorem 3.4](https://arxiv.org/abs/math/0103135) | Specialize to $g=2$; distinguish braid equality, closed equality, and homology | Survives in the stated standard chain chart |
| $H\cap\mathcal I_2=\langle\!\langle c\rangle\!\rangle_H$ | Quotient-torus kernel argument, index four, Kurosh plus generator bound | [Kapari](https://arxiv.org/html/2509.11788v2), [Ghaswala](https://uwspace.uwaterloo.ca/items/074c2187-8a60-4680-b5ea-079d861b1396), [Bellingeri--Godelle](https://arxiv.org/abs/math/0503658) | Verify surjectivity before transferring index to kernels; check normality before using normal generators | Survives; not a theorem inferred from Euler arithmetic alone |
| Canonical equivariant Mess image | Splitting-indexed free generators and Torelli-orbit argument | [Bestvina--Bux--Margalit, Theorem 1.5/Section 8](https://arxiv.org/abs/0709.0287) | Right-twist signs, unordered integral splittings, exact commutator image, exact augmentation span | Survives |
| $W_m\sim_{H,\mathrm{conj}}W_n\iff |m|=|n|$ | Exact image $\mathbb Z[O_c]\oplus nI(O_d)$ and constructive sign symmetry | Above group inputs | Normalizer-invariant two-sided mod-two profiles; moved unordered splitting; primitive difference; zero handled separately | Survives as ordinary mathematics, not Lean formalization |
| Source type-IIA matching configuration and framing arithmetic | Published transported disjoint pair, cap comparison, relative local Lefschetz model | [Hamada](https://arxiv.org/abs/1610.08458v2), [Baykur--Hamada](https://arxiv.org/abs/2010.11916), [Baykur](https://arxiv.org/abs/1511.05951) | Individual $-1-1+2=0$ retains signed-section conventions; aggregate square is a separate check | Arithmetic consistent; favorable upstream geometry does not save the extension |
| Four inactive proper disk components | Claimed intersection decomposition in the submitted proof | [Budney--Gabai, Lemmas 5.2 and 5.5](https://arxiv.org/html/1912.09029) | Injective variation $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ forbids preserving any nonzero cocore class | **False required claim** |
| Product-framed $\Phi|_\Sigma=d$ from the barbell | Depends on preservation of those disk components | [Niu, Section 2.1](https://theses.gla.ac.uk/84779/) supplies a barbell, not this impossible relative refinement | Germ control does not imply whole-disk control; a pair map has not been constructed | Submitted proof invalid |
| $\Phi$ implies $X_n\cong^+X_0$ | Explicit boundary maps | Standard quotient gluing | Check $g_0\widehat\Phi^n=g_n$, inverse powers, orientation, and direction $X_n\to X_0$ | Correct conditional implication |
| $X_0\cong^+E(1,1)$ | Identity-sum double-cover model with specified product gluing | [Fintushel--Stern, Section 7](https://arxiv.org/abs/math/0210206) | Identify the elliptic fiber-sum model, not just $e$ and $\sigma$ | Independent identity-member identification retained |
| Equality of previous coarse/gauge/equivariant packages | Source reports and deterministic data inspected at their stated scope | Sources itemized in the gluing audit | No conflicting $n$-dependent invariant; some geometric model identifications not independently reproved | Consistency only; not evidence of a diffeomorphism |

## The fatal deduction in four lines

Let $T_i$ be a proper cocore of cuff $P_i$ in $\mathcal B$.
The source computes

$$[\beta(T_1)-T_1]=[P_2],\qquad[\beta(T_2)-T_2]=-[P_1].$$

For any boundary-fixed representative these differences define an
isotopy-invariant map $H_2(\mathcal B,\partial\mathcal B)\to H_2(\mathcal B)$.
Each claimed inactive disk is $\pm[T_i]$ in the relative group, so its
variation is nonzero. A preserved disk would have zero variation. The
full proof, including independence of the disk position and the distinction
between germs and proper disks, is in
[MATSUMOTO_GPT6_GEOMETRY_AUDIT.md](MATSUMOTO_GPT6_GEOMETRY_AUDIT.md).

## Reproducible independent checks

The new checker is
[`scripts/matsumoto_gpt6_independent_check.py`](../scripts/matsumoto_gpt6_independent_check.py),
with deterministic output
[`search/matsumoto_gpt6_independent_check.json`](../search/matsumoto_gpt6_independent_check.json).

```bash
uv run python scripts/matsumoto_gpt6_independent_check.py
uv run python scripts/matsumoto_gpt6_independent_check.py --check
```

It imports neither `huang_hurwitz` nor the standalone package. It uses fresh
free-group automorphism replay code, SymPy matrices, and bitset mod-two
subspaces. Direct flipper calls give a second adapter, not a second
implementation of flipper. The Mess coefficients and framing arithmetic are
explicitly labeled consequences of symbolic/geometric inputs, not numerical
proofs of those inputs. The new barbell-variation check uses a primary-source
topological input and independently verifies its nonzero/injective arithmetic.

The finite sign replay uses a direct block exchange, distinct from the
existing 120-move shuttle. It is diagnostic evidence, not a shortest-path
claim. Digest rows in this new audit are not represented as standalone full
state certificates; the original export's complete logs remain separate.

Old Python and Lean successes do not contradict this finding. The old
geometric audit populated the required framing, normal-germ, and disk-fixing
descriptions; checking their arithmetic or byte reproducibility did not
check whether the embedded configuration admits the claimed map.

## Scope, investments, and completion boundary

The preceding packaging turn was **progress on the explicit packaging
request**, but not completion of this correctness goal: it added missing
algebraic dependencies and full replay logs, without testing the geometric
converse. This turn returned to the complete 683-line attached objective.

Forecast for this audit pass: 12k / 25k / 40k fresh tokens (low / likely /
stop-and-reassess); trigger: first substantive proof gap. The trigger fired
at the primary-source cocore action, and effort was redirected from any
possible site work to the counterargument and claim correction. Exact fresh
versus cached token telemetry is unavailable; thread goal-token counters
must not be called fresh-token actuals. No paid external compute was used.
At the post-obstruction/checker pivot, the goal counter changed from 364,407
to 526,692 (delta 162,285 under that counter's accounting), while its wall
counter changed from 968 to 2,310 seconds (22 minutes 22 seconds). Neither
the fresh/cached split nor a reliable fresh-token actual is exposed. The
counter delta is recorded separately and is not compared to the fresh-token
forecast as though they measured the same thing. External CPU work was local
verification and the two explicitly interrupted replay attempts; no remote
compute job or GPU search was launched.
The requested shared-ledger template is unavailable because the shared
lesson store's README and INDEX are absent; this local record does not
invent or alter that store's contract.

An initial independent checker compared two bases literally instead of their
spans; this was corrected to a rank test. An initial replay implementation
also spent several minutes expanding redundant inverse total-product actions;
it was interrupted after confirming the live process and traceback, then
changed to evaluate only the forward action needed for equality. A second
profile still exposed costly cancelling substitutions. Replacing those
prefix compositions with direct elementary-generator updates completed the
same three replays in under one second locally. Neither implementation issue
supplies mathematical evidence for or against the theorem.

The audit does not pursue a replacement extension construction, a new
novelty claim, or a website after a fatal verdict. Those would be different
tasks. The full submitted argument is preserved with visible superseding
warnings so the error and earlier false-positive audits remain inspectable.

## Final verification and publication boundary

The final parent `make check` completed successfully: 216 Python tests,
all deterministic artifact/certificate checks including the fresh checker,
and `lake build Huang HuangTest` (3,017 jobs). The corrected standalone
folder's `make verify` also passed: 21 tests, both legacy artifact checks,
four complete certificate comparisons and replays, 33 normalizer identities,
the independent algebra/variation checker, and links in 16 Markdown files.
Copies of all four audit reports, the independent script, and its JSON were
compared between the parent and standalone folder. Passing legacy checks
does not rehabilitate their superseded geometric assertions.

The standalone package now begins with a compact current-results note and
uses corrected README/citation metadata. Historical extension arguments and
the old figure are explicitly labeled withdrawn. The folder remains local;
no GitHub remote was created or pushed, and no website was built.

At the final verification snapshot the goal counter was 603,989 and its
wall counter was 2,806 seconds. Relative to the audit-pass start above,
these are a counter delta of 239,582 and elapsed wall time of 30 minutes
38 seconds. The token delta still does not measure fresh tokens; the
fresh/cached breakdown is unavailable. No external paid compute was used.

## Attached-objective completion map

| Requirement | Evidence / disposition |
|---|---|
| Read the attached objective and use correctness, not packaging, as the goal | The complete 683-line objective was read before this audit; the prior packaging success was explicitly not treated as a proof |
| Independent A1--A12 reconstruction | `MATSUMOTO_GPT6_CLASSIFICATION_AUDIT.md`, with source/bridge table and separate necessity/sufficiency |
| Embedded geometry 3A--3C | Geometry audit's source reconstruction, geometric intersection table, and local individual framing calculation; favorable assumptions are explicit |
| Niu hypotheses and straightening 3D--3E | Primary Section 2.1 checked; hypothesis table; source-based impossibility of the required full-disk refinement |
| Restriction, monodromy extension, orientation 3F--3H | Geometry audit distinguishes the valid abstract slice/correction calculation from the nonexistent submitted pair map |
| All-integer gluing and identity member | `MATSUMOTO_GPT6_GLUE_AUDIT.md`, Sections 1--2 |
| Invariant consistency across exponents | Gluing audit Section 3; no equality of invariants promoted to a diffeomorphism proof |
| A second small implementation | New checker and deterministic JSON; no project-model imports, with the shared flipper-library boundary explicit |
| Optional diagnostic 3D | Not needed to detect the exact obstruction; no visual was made to bolster the invalid theorem |
| Exactly one audit verdict | D. FATAL_ERROR, for the required local claim, not a purported counterexample to all extensions |
| Four named reports and machine-readable evidence | All four required report filenames plus the independent-check JSON and script |
| Correctness gate before site work | Closed by the fatal verdict; no site built or deployed |
| External site prototype | Untouched; no PR merge, repository mutation, or deployment |

The definitive machine-readable current status is in the new independent
audit JSON. The older `PROVED_E_EQUALS_Z` fields are preserved as historical
false-positive assertions and explicitly superseded, not silently changed
to make old tests look like a new proof.

## Remaining HUMAN geometric claims

| Claim | Status after this audit | Needed evidence |
|---|---|---|
| Embedded matching sphere and exact section incidences in the source chart | Favorable input retained for testing the extension, not a machine theorem | Explicit local annular trace/section model if reused |
| Transport preserves the prescribed equatorial normal field | Local Euler arithmetic checked; geometric identification ordinary | Relative framing argument through the actual transport |
| Barbell fixes the four proper transverse disks | Refuted | No relative-boundary straightening can prove it |
| Some other pair diffeomorphism extending $d$ | Open | New ambient construction that handles cocore motion |
| Product-framed monodromy extension of $t_{B_0}$ | Direct framed-fiber-isotopy construction | Standard isotopy extension with a parametrized base disk |
| Standard identity-gluing branched cover gives $E(1,1)$ | Retained in the specified product model | Source-to-pair identification; not numerical invariants alone |
| Full gauge-theory and reduced-equivariant geometric identifications from earlier reports | Not independently renewed in full here | Source-hypothesis checks if used as separate publication theorems |
| $X_n\cong^+E(1,1)$ for every $n$ | Not established by this package | Independent valid unstabilized comparison |
