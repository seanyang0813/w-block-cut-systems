# Adjacent research beams after the W-decomposition theorem

This note ranks the next problems by mathematical payoff and proximity to the
verified machinery.  It begins with one additional theorem obtained during the
adjacent-problem audit.

## 1. Immediate rigidity theorem at Kodaira dimension one

For a relatively minimal genus-\(2\) Lefschetz fibration of type \((n,s)\),

\[
c_1^2=\frac{n+7s-40}{5}.
\]

If a nontrivial fiber sum has symplectic Kodaira dimension \(1\), the total
space is minimal and \(c_1^2=0\), so

\[
n+7s=40.
\]

Every nontrivial genus-\(2\) summand satisfies the Baykur--Korkmaz inequality

\[
n_i+7s_i\geq20.
\]

It follows immediately that a decomposable \(\kappa=1\) example has exactly
two indecomposable summands, and both satisfy equality.  Solving

\[
n_i+7s_i=20,
\qquad n_i+2s_i\equiv0\pmod {10},
\]

together with the remaining genus-\(2\) constraints leaves only

\[
(n_i,s_i)=(6,2)\quad\text{or}\quad(20,0).
\]

Thus there are only three possible profiles:

| total type | unique two-summand type profile |
|---:|---|
| \((12,4)\) | \((6,2)+(6,2)\) |
| \((26,2)\) | \((6,2)+(20,0)\) |
| \((40,0)\) | \((20,0)+(20,0)\) |

Baykur--Korkmaz Proposition 9 fixes the smooth total-space diffeomorphism type
for either allowed summand type.  Therefore:

> **Genus-2 \(\kappa=1\) type-profile rigidity.**  A decomposable genus-\(2\)
> Lefschetz fibration of symplectic Kodaira dimension one has exactly two
> indecomposable summands, and the total \((n,s)\)-type uniquely determines the
> diffeomorphism-type multiset of those summands.

This rules out extending the W argument to \(\kappa=1\) merely by finding two
different summand-type profiles.  Any genuine nonuniqueness there must live in
different fibration structures on the same summand manifolds, different gluing
classes, or inequivalent embedded necks.  It gives a negative answer only to
the genus-\(2\), summand-diffeomorphism-profile specialization of
[Baykur's Problem 9](https://arxiv.org/abs/1407.5351v3); it does not settle
higher genus or same-profile embedded/gluing nonuniqueness.

The deterministic arithmetic is in
[`genus2_kappa_one_decomposition_audit.json`](../search/genus2_kappa_one_decomposition_audit.json).

## 2. General substitution-square amplification lemma

The W construction is an instance of a reusable principle.

> **Amplification lemma.** Let \(A,B,C,D\) be indecomposable sectioned
> genus-\(g\) Lefschetz-fibration blocks with central boundary products.  Assume
> \[
> AD\sim_HBC
> \]
> before capping.  Then, for every \(m\geq1\) and \(0\leq r\leq m\),
> \[
> A^{m-r}B^rC^rD^{m-r}\sim_HA^mD^m.
> \]
> If an invariant \(J\) of capped summands satisfies
> \[
> \{J(A),J(D)\}\neq\{J(B),J(C)\}
> \]
> as multisets, the resulting \(m+1\) prime decomposition profiles are
> distinct.  When \(J=e\), the cut-and-cap argument upgrades them to distinct
> ambient-diffeomorphism orbits of full neck systems.

The proof is one local substitution followed by central block exchanges and
induction.  Distinctness follows because the free abelian group on the possible
\(J\)-values is torsion-free: different values of \(r\) cannot give the same
multiset unless the two two-element multisets above were already equal.

This lemma identifies exactly what to search for in neighboring papers: not
arbitrary long Hurwitz coincidences, but a **substitution square** with
geometrically distinct opposite pairs.

## 3. Beam 1 — identify the Park/Baykur--Korkmaz type-(22,4) bridge

Priority: secondary supporting task, behind a precise geometry gate.

[Park, Proposition 29](https://arxiv.org/abs/1507.04041v2) lists exactly

\[
(4,3)+(18,1)
\quad\text{and}\quad
(6,2)+(16,2)
\]

as the possible two-summand patterns for his type-\((22,4)\) fibration
\(X(4)\).  These are precisely the two sides of

\[
W_1W_4\sim_HW_2W_3.
\]

The first source check rules out a literal identification of the
\((16,2)\) blocks.  Park's \(Z(2)\) is homeomorphic to the simply connected
\(\mathbb{CP}^2\#11\overline{\mathbb{CP}}^2\), while \(W_3\) has
\(\pi_1=\mathbb Z/2\) and is homeomorphic to an Enriques surface blown up
twice.  The agreement is therefore numerical, not factorization-level.  The
\((18,1)\) comparison remains open: both \(Z(1)\) and \(W_4\) live on
\(\mathbb{CP}^2\#12\overline{\mathbb{CP}}^2\).

The arXiv-v2 TeX source does print the words for \(Z(1)\), \(Z(2)\), and the
three lantern substitutions.  It does **not** algebraically encode the special
curves \(k,h,\bar k,\bar h,x,\delta\): they are supplied by
`SpecialCurves1.eps`, `SpecialCurves2.eps`, and `SpecialCurves3.eps`.  The
downloaded source archive has SHA-256
`d1bced130e9ce528b456738ca363a3ea17dc0b8316f9f6443d00dabf484519b1`.
Thus the next step is an independent curve-coordinate audit, not a blind
Hurwitz search.

Starting experiment:

1. independently encode the six figure-only curves in the repository's exact
   genus-\(2\) model;
2. verify all three printed lantern relations in that representation;
3. only then test \(Z(1)\) against \(W_4\), with section lifts tracked;
4. encode Park's full \(X(4)=W_2Z(2)\) word and compare it directly with
   \(\widehat W_6\), without assuming summand correspondence;
5. determine whether Park's \(X(4)\) already realizes both patterns or merely
   permits them numerically.

Payoff: this would either identify two published constructions, explain why
Park's two numerical possibilities are both realized, or isolate an exact
invariant separating two type-\((22,4)\) fibrations on homeomorphic manifolds.

## 4. Beam 2 — same-profile \(\kappa=1\) gluing and neck orbits

Priority: highest conceptual payoff; harder than Beam 1.

The rigidity theorem reduces the entire genus-\(2\), \(\kappa=1\) search to
three profiles. The initially attractive mixed profile

\[
(6,2)+(20,0)
\]

has different side types, but the standard candidate built from Matsumoto's
\(W_2\) and the type-\((20,0)\) block \(W_5\) collapses for a structural
reason. Subject to independently locking the standard five-chain/Humphries
identification, \(W_5\) contains a generating set and factors the central
boundary twist. Auroux's Lemma 6 then gives

\[
W_5^\phi\sim_HW_5
\]

for every \(\phi\), with the moves supported entirely on that side. Thus
\(W_2W_5^\phi\sim_HW_2W_5\) relative to the native neck, and the \(W_5\)
automorphism image makes the ordinary gluing double-coset set a singleton.
This family should not be searched further unless the source-chain gate
fails.

The smallest surviving profile is therefore

\[
(12,4)=(6,2)+(6,2),
\]

using two Matsumoto blocks. Published twisted Matsumoto sums show that these
gluing maps can affect fundamental groups and rim-torus data, but no source in
the focused audit classifies them or produces inequivalent necks in one fixed
total fibration.

The first exact tasks are:

1. define and compute the factorization automorphism subgroup of \(W_2\) in
   the faithful genus-\(2\) representation;
2. prove the labeled, section-preserving gluing classification by
   \[
   \operatorname{Aut}(W_2)\backslash
   \operatorname{Mod}(\Sigma_2)/
   \operatorname{Aut}(W_2);
   \]
3. use peripheral fundamental groups and rim-torus data to select a small set
   of gluing maps \(\phi\) for \(W_2(W_2)^\phi\);
4. retain only collisions in the total sectioned-fibration class, then compare
   complement fundamental-group
   systems, peripheral maps, rim-torus data, and section lifts;
5. convert any distinction into a symbolic invariant before claiming
   inequivalence.

A positive example would address the geometric content left open by the
type-profile rigidity.  Failure would point toward a genuine gluing-rigidity
theorem.

## 5. Beam 3 — census of substitution squares

Priority: medium-high; best use of the existing exact engine.

Search published textual factorizations for quadruples \((A,B,C,D)\) satisfying
the amplification lemma.  Apply filters in this order:

1. every block has a source-locked boundary product;
2. all four are known or provably indecomposable;
3. \(AD\sim_HBC\) has a short conceptual block proof;
4. \(\{e(A),e(D)\}\neq\{e(B),e(C)\}\);
5. the resulting total fibrations occupy a geometrically interesting geography
   line, rather than merely producing another infinite formal family.

Best source pools are lantern/chain substitutions in Baykur--Korkmaz, Park,
Endo--Gurtas, and Hamada.  Matsumoto, Hamada, and Xiao should not be searched
blindly; they become relevant only when their published words expose two
paired replacement sites.

## 6. Beam 4 — individual necks inside the D family: resolved

This beam produced an exact refinement rather than another search problem.
Index a neck by \((r,j)\), with \(j\) blocks to its left. Cutting only this
neck and capping the two sides gives the unordered pair

\[
\mathcal C_{m,r,j}=\{(e_L,\sigma_L),(e_R,\sigma_R)\}.
\]

This is an ambient-diffeomorphism invariant and recovers the two side
\((n,s)\)-types. The arbitrary-W theorem supplies sufficiency whenever these
types collide, by applying pure Hurwitz moves separately on the two sides.
The result is:

> Among all \((m+1)(2m-1)\) neck occurrences there are exactly
> \((m+1)^2-2\) ambient-diffeomorphism orbits. The only collisions are the
> common \(W_1^j\) prefixes and common \(W_4^j\) suffixes, for
> \(1\leq j<m\). Within any one \(\mathcal Y_{m,r}\), all \(2m-1\) necks are
> pairwise inequivalent.

The formula and complete collision list are audited through \(m=6\) in
[`individual_neck_orbit_audit.json`](../search/individual_neck_orbit_audit.json).
The general proof is symbolic; the finite table is only falsification.

## 7. Beam 5 — infinitely many decompositions on one fixed X

Priority: high payoff, low immediate tractability.

The current result proves

\[
\sup_X d_{\mathrm{emb}}(X)=\infty
\]

along a sequence \(X_m\).  It does not give one \(X\) with infinitely many
prime cut systems.  Such a result would require an operation changing the
decomposition while leaving all total topological data—including section
square and number of critical points—fixed.  Candidate mechanisms are powers
of a nontrivial gluing double-coset parameter, rim-torus twists, or partial
conjugations invisible in the total Hurwitz class.

This beam should wait until Beam 2 produces an invariant that can take
infinitely many values.

## Recommended sequence

1. Begin the primary \(\kappa=1\) Matsumoto self-sum problem by defining
   \(\operatorname{Aut}(W_2)\) and the exact gluing double-coset relation.
2. Use fundamental-group and rim-torus data to choose targeted
   \(W_2(W_2)^\phi\) comparisons; do not infer inequivalence from bounded
   search.
3. As the secondary beam, attack \(m=1\) exhaustiveness and discharge Park's
   six-curve geometry gate only where it supplies a classification input.
4. Keep the substitution-square amplification lemma available for a
   source-driven second application; stop if it only
   reproduces standard stabilization.
5. The individual-neck beam is complete for the native D systems; defer the
   single-\(X\) infinity question until a stronger gluing invariant is available.
