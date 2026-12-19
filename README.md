# W-Block Cut Systems & Genus-2 Lefschetz Fibration Verification

This repository contains **two independent, verified research tracks** on
genus-two Lefschetz fibrations built on a shared exact Hurwitz and
mapping-class verification codebase:

1. **Track 1 — Baykur–Korkmaz W-blocks, dual-tree exponential non-uniqueness,
   and single-neck `π₁` separation** (`docs/00`–`07`, `Huang/*.lean`,
   `src/huang_hurwitz/`). Self-contained algebraic/combinatorial proofs
   formalized in **Lean 4** (zero `sorry`, zero extra axioms, zero warnings),
   paired with replayable Hurwitz certificates and ordinary 4-manifold proofs.
2. **Track 2 — Matsumoto partial conjugations and boundary-relative
   comparison** (`review/matsumoto-relative/`, `docs/MATHEMATICAL_SPEC.md`,
   `reports/`). A closed monodromy classification plus a completed 9-page
   review manuscript deriving a boundary-fixed TOP homeomorphism and stably
   smooth diffeomorphism for a specific `C₃ × C₃` pair under explicit
   source/encoded-data hypotheses.

Every claim below is tagged with its evidence level per [AGENTS.md](AGENTS.md):
`formal` (Lean 4 kernel-checked), `exact_external` (independent exact Python
replay + ordinary mathematical proof), `bounded_search` (finite falsification
check only), `assumption` (cited standard theorem or explicit source/chart
input), or `conjecture` (open).

---

## Main Results & Evidence Scope

### Track 1: Baykur–Korkmaz W-block cut systems

Let `W₁ = P x Q`, `W₂ = R x`, `W₃ = P E Q`, `W₄ = R E` be the four
source-defined genus-two positive factorizations of the central boundary twist
`t_δ ∈ Γ₂¹` (`prod(E) = x` by the 2-chain relation `(t_{c₁} t_{c₂})⁶ = t_c`),
and for `m ≥ 1`, `0 ≤ r ≤ m` let `D_{m,r} = W₁^{m-r} W₂^r W₃^r W₄^{m-r}`
encode the fixed, simply-connected, minimal symplectic `κ = 2` sectioned
genus-two Lefschetz fibration `(X_m, f_m, S_m)` of type `(22m, 4m)` and
section square `-2m`.

| Result | Statement | Evidence | Primary location |
|---|---|---|---|
| **Universal block shuttle** | In any group `G`, `prod(U) = prod(V) ⇒ U P V ~_H V P U` by pure Hurwitz moves (no centrality, no global conjugation). Applied to `W₄W₁` gives `W₄W₁ ~_H W₂W₃` (77 moves). | `formal` (Lean 4) + `exact_external` (77-move replay) | [03_same_fibration_proof.md](docs/03_same_fibration_proof.md), [BlockShuttle.lean](Huang/BlockShuttle.lean) |
| **Infinite W-block classification** | For arbitrary finite literal W-products, `W(A) ~_H W(B) ⇔ (k,n,s)(A) = (k,n,s)(B)`; generated monoid is `ℕ⁴ / ⟨e₁+e₄ = e₂+e₃⟩`. | `formal` (Lean 4) + `bounded_search` (87,381 words `≤ 8`) | [03_same_fibration_proof.md](docs/03_same_fibration_proof.md), [WBlockClassification.lean](Huang/WBlockClassification.lean) |
| **Theorems A–C (Dual-tree exponential non-uniqueness)** | The vertex-weighted dual tree `T_g(Y) = (T(Y), v ↦ e(P_v) + deg(v)(2-2g))` is invariant under arbitrary `Diff(X)`. Every 4-colored tree with counts `(m-r, r, r, m-r)` is realized in `(X_m, f_m, S_m)`, yielding `d_emb(X_m, f_m, S_m) ≥ (2m)^{2m-2} C(2m,m) / (m!)² ~ (16e²)^m / (8π^{3/2} m^{7/2})` (exact `2, 28, 820` for `m = 1, 2, 3`) — remaining exponential even at **fixed summand multiset**, **fixed `E₂`**, **fixed `2m - 1` interfaces**, or **fixed dual graph `P_{2m}`**. | `formal` (combinatorial bounds & central slide) + `exact_external` + `assumption` (Baykur–Hayano, Baykur–Korkmaz, Earle–Eells, Usher) | [00_KEY_DISCOVERY.md](docs/00_KEY_DISCOVERY.md), [06_dual_tree_exponential_nonuniqueness.md](docs/06_dual_tree_exponential_nonuniqueness.md), [TopologicalInvariants.lean](Huang/TopologicalInvariants.lean) |
| **Theorem D (All-`m` sorted-path necks)** | Across `D_{m,r}` (`0 ≤ r ≤ m`), the `(m+1)(2m-1)` native individual necks form exactly `(m+1)² - 2` `Diff(X_m)`-orbits, completely classified by unordered complement `(e, σ)`. Also proves genus-2 `κ = 1` type-profile rigidity (`n + 7s = 40`). | `formal` (arithmetic iff & count) + `exact_external` + `assumption` | [06_dual_tree_exponential_nonuniqueness.md](docs/06_dual_tree_exponential_nonuniqueness.md), [TopologicalInvariants.lean](Huang/TopologicalInvariants.lean) |
| **Theorem E (All-tree single-neck lattice & `π₁` split)** | Literal W-block single cuts across all trees realize exactly `⌊(5m² - 2)/2⌋` unordered `(e, σ)` pairs (`m ≥ 2`), giving a `2.5×` lower-bound upgrade over Theorem D. Moreover, complement `(e, σ)` is **incomplete** for single splitting hypersurfaces starting at `m = 4` (2-way split by `b₁`) and reaching a 3-way split `{ℤ², ℤ/2, 1}` at fixed `(e, σ)` for every `m ≥ 8`. | `formal` (lattice characterization, count, and split arithmetic) + `exact_external` + `assumption` | [07_single_neck_lattice_and_pi1_separation.md](docs/07_single_neck_lattice_and_pi1_separation.md), [SingleNeckClassification.lean](Huang/SingleNeckClassification.lean) |

### Track 2: Matsumoto partial conjugations & boundary-relative comparison

| Result | Statement | Evidence | Primary location |
|---|---|---|---|
| **Closed monodromy classification** | For Matsumoto power twists `W_n = F F^{d^n}`, `W_m ~_{H,conj} W_n ⇔ |m| = |n|`; more generally for all `u, v ∈ S = ⟨H, d⟩`, closed Hurwitz+conjugation equivalence of `F F^u` and `F F^v` is classified by a finite deterministic fingerprint `f_S(u)` (with a braid-lift capping-kernel upgrade). | `exact_external` + `assumption` (primary-source inputs; not in Lean 4) | [MATHEMATICAL_SPEC.md](docs/MATHEMATICAL_SPEC.md), [MATSUMOTO_RESEARCH_LOG.md](MATSUMOTO_RESEARCH_LOG.md) |
| **Boundary-relative comparison (`C₃ × C₃` pair)** | Under explicit source/encoded-data hypotheses (`Input 1.1`), derives an integral relative-2-type isometry (`Prop. 1.2`), an even-transport bridge (`Lemma 3.1`), and a boundary-identity homotopy equivalence, boundary-identity **TOP homeomorphism**, and **boundary-collar-fixed diffeomorphism after finitely many `S² × S²` stabilizations** (`Thm. 1.3`) for `(Z₀, Z_{-3})`. | `exact_external` (12 independent diagnostic replayers) + `assumption` (Input 1.1, Conway–Kasprowski, Khan, Freedman–Quinn; not in Lean 4) | [review/matsumoto-relative/README.md](review/matsumoto-relative/README.md), [PAPER.tex](review/matsumoto-relative/PAPER.tex) |
| **Section-marked finite algebra** | Explicit `125×125` mod-3 paired comparison preserving all 21 native boundary classes and all 9 lifted section-disk projections, plus a certified 5,576-equation dual contradiction ruling out a mod-9 lift of **this specific** residue map (not all maps). | `exact_external` (exact finite replay) | [PAPER.tex](review/matsumoto-relative/PAPER.tex#L439-L511) |
| **Open / withdrawn boundaries** | All-orbit mod-9/3-adic section lift, geometric section-disk matching, and unstabilized smooth constancy of `W_n` total spaces are **OPEN** (`conjecture`). An earlier barbell-extension claim of unstabilized smooth constancy is **WITHDRAWN** (contradicts Budney–Gabai's cocore variation). | `conjecture` / **WITHDRAWN** | [MATSUMOTO_CURRENT_SCOPE_AUDIT.md](reports/MATSUMOTO_CURRENT_SCOPE_AUDIT.md) |

---

## Important Boundaries & What Is Not Claimed

- **Prior-art boundary (Track 1):** Unboundedness of prime splitting systems in a single genus-two Lefschetz fibration is already implied by Auroux's published relation `U₁² ~_H U₀³` via interface count. Track 1 isolates the sharper W-block structure: equal interface count, section-preserving `Γ₂¹` lift, literal monoid classification, exponential dual-tree non-uniqueness even at fixed summand multiset and fixed path graph `P_{2m}`, and single-neck `π₁` separation beyond `(e, σ)`. See [05_stabilization_boundary.md](docs/05_stabilization_boundary.md) and [00_KEY_DISCOVERY.md](docs/00_KEY_DISCOVERY.md).
- **Formalization boundary:** Lean 4 formally checks the algebraic, group-theoretic, and combinatorial core of Track 1 (`Huang/*.lean`). Lean does **not** formalize mapping class groups, 4-manifold diffeomorphisms, Lefschetz fibrations, surgery, smoothing, or any part of Track 2.
- **No exhaustive non-W classification or unconfirmed novelty:** Track 1 theorems give exact counts for literal W-block systems/cuts and therefore rigorous **lower bounds** on all decompositions of `(X_m, f_m, S_m)`; they do not classify hypothetical non-W summands or settle Baykur's Problem 9 in general. Specialist review and novelty confirmation remain outstanding for both tracks.

---

## Reading Guide

### Track 1 — W-blocks & dual-tree non-uniqueness
0. [Key discovery, topological meaning, and literature context](docs/00_KEY_DISCOVERY.md)
1. [Definitions and equivalence relation](docs/01_definitions.md)
2. [Source-locked W-blocks and indecomposability](docs/02_W_blocks.md)
3. [Equal-product shuttle and same-fibration proof](docs/03_same_fibration_proof.md)
4. [Embedded-system invariant](docs/04_embedded_system_invariant.md)
5. [Prior-art and stabilization boundary](docs/05_stabilization_boundary.md)
6. [Dual-tree exponential non-uniqueness and all-`m` individual-neck classification](docs/06_dual_tree_exponential_nonuniqueness.md)
7. [All-tree single-neck lattice classification and complement-`π₁` separation](docs/07_single_neck_lattice_and_pi1_separation.md)
8. [W-block conventions and evidence scope](docs/W_BLOCK_SPEC.md)

### Track 2 — Matsumoto classification & relative comparison
- [Boundary-relative comparison manuscript & standalone review app](review/matsumoto-relative/README.md) ([PAPER.tex](review/matsumoto-relative/PAPER.tex), [MATSUMOTO_RELATIVE_COMPARISON.pdf](output/pdf/MATSUMOTO_RELATIVE_COMPARISON.pdf))
- [Current scope audit (claim separation & withdrawn barbell claim)](reports/MATSUMOTO_CURRENT_SCOPE_AUDIT.md)
- [Full mathematical specification](docs/MATHEMATICAL_SPEC.md)
- [Chronological Matsumoto research status archive](MATSUMOTO_RESEARCH_LOG.md)

### Methodology & retrospective
- [Repository verification rules](AGENTS.md)
- [Research playbook](RESEARCH_PLAYBOOK.md) and [research heuristics](RESEARCH_HEURISTICS.md)
- [Project retrospectives](retrospective/README.md) and [verification templates](templates/)

---

## Reproduce & Verify

Prerequisites: Python 3.11, [uv](https://docs.astral.sh/uv/), and [elan/Lake](https://lean-lang.org/lean4/doc/quickstart.html) (pinned in [pyproject.toml](pyproject.toml), [uv.lock](uv.lock), [lean-toolchain](lean-toolchain), and [lake-manifest.json](lake-manifest.json)).

### 1. Lean 4 formalizations (Track 1 — `formal`, 3,025 jobs, ~11s cached)

```bash
lake exe cache get
lake build Huang HuangTest
```

Modules verified with zero `sorry`, zero extra axioms, and zero warnings:
- [Huang/CertificateKernel.lean](Huang/CertificateKernel.lean) — abstract Hurwitz replay & product preservation
- [Huang/BlockShuttle.lean](Huang/BlockShuttle.lean) — `PureHurwitzEquiv`, block exchanges, full-twist identity, universal equal-product shuttle `U P V ~_H V P U`, central-block swap & insertion slide
- [Huang/WBlockFamily.lean](Huang/WBlockFamily.lean) — integer kernel `ℤ(1, -1, -1, 1)`
- [Huang/WBlockClassification.lean](Huang/WBlockClassification.lean) — `W₄W₁ ~_H W₂W₃` and infinite literal W-block iff classification
- [Huang/TopologicalInvariants.lean](Huang/TopologicalInvariants.lean) — Lemma 5 indecomposability, `m = 1` exhaustiveness, `κ = 1` type rigidity, Theorem D all-`m` neck collision iff & `(m+1)² - 2` count, Vandermonde identity, orbit-stabilizer bound
- [Huang/SingleNeckClassification.lean](Huang/SingleNeckClassification.lean) — Theorem E all-tree single-neck `(u, v)` lattice characterization, `⌊(5m² - 2)/2⌋` count, and `m ≥ 4` / `m ≥ 8` complement-`π₁` splits
- [Huang/Generated/SubstitutionTransport.lean](Huang/Generated/SubstitutionTransport.lean) — free-group computation of the 77-move shuttle

### 2. Standalone W-block artifact verification (`exact_external` + `bounded_search`, ~11s)

```bash
uv sync --locked
uv run python -m huang_hurwitz.package_verify
```

Checks pinned SHA-256 hashes of all 8 W-block artifacts, calibrates the closed genus-2 representation, regenerates and independently replays the 77-, 77-, 266-, and 930-move certificates, verifies the 87,381-word length-8 falsification audit, and rechecks the finite geometric tables.

| Artifact | Role | Moves |
|---|---|---:|
| [baykur_korkmaz_w4w1_to_w2w3.json](certificates/baykur_korkmaz_w4w1_to_w2w3.json) | Universal shuttle `W₄W₁ → W₂W₃` from `prod(E) = x` | 77 |
| [w_block_actual_closed_w4w1_to_w2w3.json](certificates/w_block_actual_closed_w4w1_to_w2w3.json) | Independent capped genus-2 mapping-class replay | 77 |
| [w_block_w1w2w4_to_w2_2w3.json](certificates/w_block_w1w2w4_to_w2_2w3.json) | Three-block example `W₁W₂W₄ → W₂²W₃` | 266 |
| [w_block_stress_w1_2w2w4_2_to_w2_3w3_2.json](certificates/w_block_stress_w1_2w2w4_2_to_w2_3w3_2.json) | Stress example `W₁²W₂W₄² → W₂³W₃²` | 930 |

### 3. Python test suites & Matsumoto Appendix A replayers

```bash
# Core W-block, dual-tree, audit-fix, and single-neck suite (80 tests, ~45s)
uv run pytest tests/test_audit_fixes.py tests/test_certificates.py \
  tests/test_classification.py tests/test_dual_tree.py tests/test_geometry.py \
  tests/test_w_block_transport.py tests/test_w_block_geometry.py \
  tests/test_w_block_audit.py tests/test_geometric_decomposition.py \
  tests/test_research_method_repository.py

# Matsumoto relative comparison paper & Appendix A diagnostic replayers (~75s)
uv run python review/matsumoto-relative/check_paper.py
node review/matsumoto-relative/check_review_app.mjs
for s in matsumoto_cellular_head_replay.py matsumoto_normalization_replay.py \
  matsumoto_eisenstein_forms_replay.py matsumoto_mod81_paired_replay.py \
  matsumoto_relative_cellular_replay.py matsumoto_boundary_integral_split_replay.py \
  matsumoto_secondary_parity_gate.py matsumoto_even_transport_algebra.py \
  matsumoto_relative_surgery_gate_replay.py matsumoto_section_exterior_replay.py \
  matsumoto_mod3_section_paired_replay.py matsumoto_section_mod9_obstruction_replay.py; do
  uv run python "reports/diagnostics/$s"
done
```

*(Running the entire 77-file `uv run pytest` suite executes all 2,200+ historical Matsumoto regression tests and takes ~30 minutes; CI runs the fast core suites plus `package_verify` and `lake build Huang HuangTest`.)*

---

## Primary Sources

- R. İ. Baykur and M. Korkmaz, [*Small Lefschetz fibrations and exotic 4-manifolds*](https://arxiv.org/abs/1510.00089v2), Math. Ann. 367 (2017), 1333–1361.
- R. İ. Baykur and K. Hayano, [*Hurwitz equivalence for Lefschetz fibrations and their multisections*](https://arxiv.org/abs/1504.03051v2).
- D. Auroux, [*Fiber sums of genus 2 Lefschetz fibrations*](https://arxiv.org/abs/math/0204285).
- M. Korkmaz, [*Noncomplex smooth 4-manifolds with Lefschetz fibrations*](https://arxiv.org/abs/math/0103135).
- E. Huang, *Equivalent genus-2 factorizations of type (4, 3)*, arXiv:2602.20451v1.
- Additional Matsumoto relative-comparison references (Conway–Kasprowski, Khan, Freedman–Quinn, Kirschmer, Bouc–Romero, Davis, Kasprowski–Powell–Ruppik) are listed in [review/matsumoto-relative/PAPER.tex](review/matsumoto-relative/PAPER.tex).

## License

MIT ([LICENSE](LICENSE)). Cited source papers retain their respective copyrights.
