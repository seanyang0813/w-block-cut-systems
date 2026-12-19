# Key Discovery: Dual-Tree Exponential Non-Uniqueness of Lefschetz-Fibration Decompositions

This document isolates the single most important mathematical result in this
repository, explains what it reveals about smooth 4-manifold topology, and
positions it honestly against the existing literature.

Full proofs live in
[06_dual_tree_exponential_nonuniqueness.md](06_dual_tree_exponential_nonuniqueness.md).
The Lean 4 formalizations live in `Huang/BlockShuttle.lean`,
`Huang/WBlockClassification.lean`, and `Huang/TopologicalInvariants.lean`.

---

## 1. The headline result

Fix any integer \(m \ge 1\), and consider the single, simply-connected,
minimal symplectic genus-two Lefschetz fibration \((X_m, f_m, S_m)\) of type
\((22m, 4m)\) and section square \(S_m^2 = -2m\) (realized by the
Baykur--Korkmaz W-block product \(D_{m,r} = W_1^{m-r}W_2^rW_3^rW_4^{m-r}\) for
any \(0 \le r \le m\)).

> **Theorem (Dual-tree exponential & same-profile non-uniqueness).**
> Let \(\mathcal T_2(\mathcal Y) = (T(\mathcal Y),\, v \mapsto e(P_v) - 2\deg_{T(\mathcal Y)}(v))\)
> be the vertex-weighted dual tree of a complete \(f_m\)-compatible fiber-sum
> splitting system \(\mathcal Y \subset X_m\).
>
> 1. **Ambient invariance:** \(\mathcal T_2(\mathcal Y)\) is an isomorphism
>    invariant under **arbitrary** self-diffeomorphisms \(\Psi \in \operatorname{Diff}(X_m)\)
>    (which need not preserve the fibration, section, gluing maps, or
>    individual hypersurfaces).
> 2. **Full tree realization:** Every finite tree \(T\) on \(2m\) vertices
>    labeled by \(\{W_1, W_2, W_3, W_4\}\) with multiplicity vector
>    \((m-r, r, r, m-r)\) is realized by a complete \(f_m\)-compatible splitting
>    system in \((X_m, f_m, S_m)\) with \(2m\) indecomposable summands and
>    \(2m-1\) connected \(\Sigma_2 \times S^1\) interfaces.
> 3. **Exponential lower bound (even at fixed profile and cardinality):**
>    Because \(e(W_1)=3, e(W_2)=4, e(W_3)=14, e(W_4)=15\) are pairwise
>    distinct, distinct isomorphism classes of colored trees lie in distinct
>    \(\operatorname{Diff}(X_m)\)-orbits. Hence:
>    - **Total count:**
>      \[
>      d_{\mathrm{emb}}(X_m, f_m, S_m)
>      \;\ge\;
>      \sum_{r=0}^m
>      \left\lceil\frac{(2m)^{2m-2}}{\bigl((m-r)!\,r!\bigr)^2}\right\rceil
>      \;\ge\;
>      \frac{(2m)^{2m-2}\binom{2m}{m}}{(m!)^2}
>      \;\sim\;
>      \frac{(16e^2)^m}{8\pi^{3/2}m^{7/2}}
>      \qquad (16e^2 \approx 118.22).
>      \]
>    - **Same summand multiset, same \(\mathcal E_2\), same interface count:**
>      Even holding \(r = m/2\) (even \(m\)) completely fixed still gives
>      \(\sim (16e^2)^m / (4\pi^2 m^4)\) pairwise \(\operatorname{Diff}(X_m)\)-inequivalent
>      complete splitting systems.
>    - **Same dual graph \(P_{2m}\), same summands (\(r=0\)):**
>      Even restricting to path-shaped systems using only \(m\) copies of \(W_1\)
>      and \(m\) copies of \(W_4\) yields exactly
>      \(\frac{1}{2}\bigl(\binom{2m}{m} + \mathbf 1_{2\mid m}\binom{m}{m/2}\bigr) \ge \frac{1}{2}\binom{2m}{m}\)
>      distinct \(\operatorname{Diff}(X_m)\)-orbits (and
>      \(\ge \frac{1}{2}\binom{2m}{m}^2 \sim 16^m / (2\pi m)\) summing over \(r\)).

Exact small-\(m\) values verified by [`src/huang_hurwitz/dual_tree.py`](../src/huang_hurwitz/dual_tree.py):

| \(m\) | prior linear bound (\(m+1\)) | exact paths (\(\sum_r P_{m,r}\)) | Cayley lower bound | exact weighted trees (\(\sum_r N_{m,r}\)) | per-\(r\) tree counts |
|---:|---:|---:|---:|---:|---|
| 1 | 2 | 2 | 2 | 2 | 1, 1 |
| 2 | 3 | 20 | 24 | 28 | 6, 16, 6 |
| 3 | 4 | 200 | 720 | 820 | 51, 359, 359, 51 |

*(At \(m=2\), the repository previously distinguished **3** systems; the
dual-tree invariant distinguishes **28** — and **16** of them share the exact
same summand multiset \(\{W_1, W_2, W_3, W_4\}\) and the exact same Euler
multiset \(\{3,4,14,15\}\).)*

---

## 2. Supporting results in the same package

1. **All-\(m\) individual-neck orbit classification (`Theorem D`) and all-tree
   single-neck `(e, σ)` / `π₁` refinement (`Theorem E`).** Closes the \(m \le 6\)
   bounded audit by proving for *all* \(m \ge 1\) that the \((m+1)(2m-1)\)
   individual native necks in \(D_{m,r}\) fall into exactly \((m+1)^2 - 2\)
   orbits under \(\operatorname{Diff}(X_m)\), using exact linear functionals
   \(w(n,s) = n + 2s\) and \(f(n,s) = 8s - n\). Allowing arbitrary single cuts
   across all dual trees (`docs/07_single_neck_lattice_and_pi1_separation.md`)
   upgrades the exact `(e, σ)` single-neck count to \(\lfloor(5m^2-2)/2\rfloor\)
   (\(m\ge2\)) and proves `(e, σ)` is incomplete for single splitting
   hypersurfaces starting at \(m=4\) (double split by \(b_1\)) and reaching
   three pairwise \(\operatorname{Diff}(X_m)\)-inequivalent single necks at a
   fixed `(e, σ)` pair for all \(m\ge8\) (separated by complement \(\pi_1\)).
2. **Formal Lean 4 proofs (zero `sorry`, zero extra axioms, zero warnings):**
   - `Huang/BlockShuttle.lean`: universal Hurwitz equivalence/congruence,
     block exchanges, central-block swap & insertion slide, full-twist
     identity, and the equal-product block-shuttle theorem
     \(UPV \sim_H VPU\) in an arbitrary group.
   - `Huang/WBlockClassification.lean`: derives \(W_4W_1 \sim_H W_2W_3\) and
     proves the infinite literal W-block classification
     \(W(A) \sim_H W(B) \iff (k,n,s)(A) = (k,n,s)(B)\).
   - `Huang/TopologicalInvariants.lean`: Lemma 5 indecomposability of
     \(W_1,\ldots,W_4\), exact \(m=1\) prime-profile exhaustiveness for
     \((22,4)\), genus-two \(\kappa=1\) type-profile rigidity for
     \(n+7s=40\), the all-\(m\) neck-collision iff theorem and orbit count
     \((m+1)^2-2\), Vandermonde's identity, and the orbit-stabilizer bound.
   - `Huang/SingleNeckClassification.lean`: exact all-tree single-neck
     `(u, v)` lattice characterization, exact cardinality \(\lfloor(5m^2-2)/2\rfloor\),
     and the all-\(m\ge4\) / \(m\ge8\) complement-\(\pi_1\) separation theorems.
3. **Exact computational artifacts:** Replayable Hurwitz certificates
   (universal 77-move, capped genus-2 77-move, 266-move, 930-move, plus
   on-demand central-block insertion certificates) with pinned SHA-256 hashes
   and independent verification.

---

## 3. What this tells us about 4-manifold topology

1. **Sharp failure of prime-decomposition uniqueness — far beyond cardinality
   or multiset.**
   In 3-manifold topology, prime decomposition (Kneser--Milnor) and JSJ
   torus decomposition are unique up to diffeomorphism. In 4-manifold
   Lefschetz-fibration theory, it was already known from Auroux's relation
   \(U_1^2 \sim_H U_0^3\) that the *number* of indecomposable summands is not
   unique, and from \(W_4W_1 \sim_H W_2W_3\) that the *multiset* of summands
   is not unique. Theorem C shows a strictly deeper failure: **even when the
   number of prime pieces, the exact isomorphism types of every prime piece,
   and even the abstract shape of the splitting graph (a path \(P_{2m}\)) are
   all held fixed, the embedded assembly of those identical pieces inside the
   same smooth 4-manifold is exponentially non-unique.**

2. **The exact algebraic engine: centrality vs. geography.**
   - *Why flexibility explodes:* Each \(W_i\) factors the central boundary
     twist \(t_\delta \in \Gamma_2^1\). Centrality makes fiber summation
     along **any** finite tree associative and commutative up to pure Hurwitz
     equivalence — so the same fixed sectioned 4-manifold inherits the full
     combinatorial entropy of labeled trees.
   - *Why small cases stay rigid:* Genus-two geography (\(n + 7s \ge 20\) per
     nontrivial relatively minimal summand) forces every decomposable
     genus-two \(\kappa = 1\) fibration (\(n + 7s = 40\)) to have exactly
     two summands chosen from \(\{(6,2), (20,0)\}\), uniquely determined by
     total \((n,s)\).

3. **A clean, cheap topological invariant.**
   The vertex-weighted dual tree \(\mathcal T_g(\mathcal Y)\) requires zero
   gauge theory, zero fibration markings, and zero gluing double cosets, yet
   separates exponentially many embedded systems under full
   \(\operatorname{Diff}(X_m)\) — strictly stronger than both component count
   and the capped Euler multiset \(\mathcal E_g(\mathcal Y)\).

---

## 4. Literature context & honest impact assessment

| Work | What it established | Relation to this repo |
|---|---|---|
| Lee--Serván, [*Infinitely many Lefschetz pencils on ruled surfaces*](https://arxiv.org/abs/2602.10051) (Feb 2026) | First examples of **infinitely many pairwise inequivalent Lefschetz fibrations** (and pencils) of fixed genus \(2g \ge 4\) on a single 4-manifold (\(X\#4\overline{\mathbb{CP}}^2\) for ruled \(X\) with \(\chi(X)<0\)), via partial conjugations of the Matsumoto--Cadavid--Korkmaz fibration by Torelli elements (distinguished by non-conjugate monodromy subgroups via the Johnson homomorphism); progress on K3 (Kirby) Problem 4.98 and Baykur--Hayano Question 6.4 | **Orthogonal / complementary axis.** Lee--Serván vary the *fibration itself* (non-isomorphic fibrations, genus \(\ge 4\), ruled blow-ups; their Remark 1.4 notes genus-2 inequivalent-but-diffeomorphic fibrations remain constrained, with smallest known genus 3 by Baykur--Hayano). Our theorem fixes *one single genus-2 sectioned fibration* \((X_m,f_m,S_m)\) on a simply-connected minimal \(\kappa=2\) 4-manifold (pure-Hurwitz equivalent in \(\Gamma_2^1\)) and proves exponential ambient non-uniqueness of its *complete fiber-sum splitting systems* inside \(X_m\). |
| Auroux, [*Fiber sums of genus 2 Lefschetz fibrations*](https://arxiv.org/abs/math/0204285) | \(U_1^2 \sim_H U_0^3\) and block-shuttle principles | Already implies unboundedness of prime splitting systems via *interface count*. Our result removes cardinality, summand-multiset, and dual-graph-shape separation. |
| Baykur, [*Minimality and fiber sum decompositions of Lefschetz fibrations*](https://arxiv.org/abs/1407.5351) | First genus \(g>1\) Lefschetz fibrations with *unique* prime decompositions (up to summand diffeomorphisms); poses **Problem 9** | Sharp contrast: where Baykur proves uniqueness for minimal special families, we prove exponential non-uniqueness in \(\operatorname{Diff}(X_m)\) for W-block fiber sums. At \(\kappa=1, g=2\), we prove coarse type-profile rigidity (ruling out summand-type non-uniqueness, leaving finer gluing/neck questions open). |
| Baykur--Korkmaz, [*Small Lefschetz fibrations and exotic 4-manifolds*](https://arxiv.org/abs/1510.00089v2) | Constructs \(W_1, W_2, W_3, W_4\), Lemma 5 geography constraints, Proposition 9 indecomposability, \(\widehat W_6 = W_4W_1\) | Supplies the source-locked blocks and numerical constraints used here. |
| Baykur--Hayano, [*Hurwitz equivalence for Lefschetz fibrations and their multisections*](https://arxiv.org/abs/1504.03051v2) | Marked monodromy correspondence between \(\Gamma_g^1\) Hurwitz classes and sectioned Lefschetz fibrations | Standard theorem upgrading our pure-Hurwitz equivalences to section-preserving fibration isomorphisms. |

### Honest assessment of impact and limits

- **What is genuinely strong and useful:**
  1. A remarkably simple, general ambient-diffeomorphism invariant (\(\mathcal T_g(\mathcal Y)\)) that scales the separation from linear to **exponential** at base \(16e^2 \approx 118.22\) even at fixed summand multiset.
  2. A clean, reusable, warning-free **Lean 4 formalization** of abstract Hurwitz equivalence, the universal block-shuttle theorem, the full infinite W-block classification, and the exact genus-two geography/neck-orbit arithmetic.
  3. Complete reproducibility: pinned SHA-256 certificates, independent replayers, and exact small-\(m\) enumeration.
- **What this does *not* claim or solve:**
  - It is a **targeted structural result** about Lefschetz-fibration decompositions, not a solution to a flagship open problem like smooth 4D Poincaré or exotic \(\mathbb{CP}^2\#k\overline{\mathbb{CP}}^2\).
  - It does **not** settle Baykur's Problem 9 in general (it only rules out coarse summand-type non-uniqueness at \(g=2, \kappa=1\)).
  - It proves an exponential **lower bound** on \(d_{\mathrm{emb}}(X_m,f_m,S_m)\), not an exhaustive classification of all prime decompositions of \(X_m\).
  - It does **not** formalize mapping class groups or 4-manifold diffeomorphisms inside Lean 4 — the geometric bridge relies on the standard cited theorems above.
