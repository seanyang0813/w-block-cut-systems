# Matsumoto type-\((12,4)\) research verdict

> **New algebraic result, 2026-10-20:** the
> [capping-kernel theorem](MATSUMOTO_CAPPING_KERNEL_STABILIZER.md) now proves
> that $k=[1234554321,t_1]$ is a raw pure-Hurwitz stabilizer, not a factor
> word. It also lifts the full-S classification to the specified two-section
> braid family. It does not restore the withdrawn total-space argument below.

> **Superseding correction, 2026-09-06:** the barbell extension's required
> fixed proper transverse disks contradict Budney--Gabai's cocore variation.
> The extension and unstabilized total-space conclusion below are historical,
> not current proved results. The closed monodromy classification is separate.
> See [the independent correctness audit](MATSUMOTO_GPT6_CORRECTNESS_AUDIT.md).

## Verdict

\[
\boxed{\textbf{the closed normalizer branch closes structurally}}
\]

The audit produces no useful closed Torelli normalizer candidate.  It also
does not produce two ambiently inequivalent prime \((6,2)+(6,2)\) necks in
one fixed fibration or prove a full rigidity theorem for all such
decompositions.

## Strongest theorem proved

Let

\[
F=(B_0B_1B_2c)^2,
\qquad
\mathcal A_F={\phi\in\Gamma_{2,1}:F^\phi\sim_HF\},
\]

and put \(J=B_0B_1B_2c\). Then:

1. The integral-homology image is exactly
   \[
   \rho(\mathcal A_F)=
   \operatorname{Stab}_{\operatorname{Sp}(4,\mathbb Z)}
   \{(x,y,x,y):x,y\in\mathbb Z\}.
   \]
   Hence every self-sum with the untwisted free first-homology rank has a
   gluing representative in \(\mathcal I_{2,1}\).

2. For the separating Torelli twist \(d=(t_4t_3)^6\),
   \[
   d\notin\mathcal A_F,
   \qquad
   F^d\not\sim_HF,
   \qquad
   FF^d\not\sim_HFF.
   \]
   The proof is the Hurwitz-invariant condition that every factor commute,
   after forgetting the section point, with the fixed involution \(J\).

3. If \(v_i\) is the vanishing loop of
   \(f_i\in\{B_0,B_1,B_2,c\}\), then the four explicit Torelli stabilizers
   satisfy
   \[
   [J,f_i]=\operatorname{Push}(v_i^{-1}).
   \]
   These identities are verified exactly in the closed genus-two surface
   group, not only after abelianization.

4. The point push \(k=[1234554321,t_1]\) has pushing loop
   \(x_2x_1^{-1}\). It lies outside the normal closure of the four
   vanishing loops, and a complete degree-two Magnus outer quotient modulo
   (3) proves
   \[
   k\notin M=\langle B_0,B_1,B_2,c\rangle.
   \]
   This finite quotient does not prove \(k\notin\mathcal A_F\).

5. More generally, if two pointed fiber-sum gluing maps differ by any
   Birman point push, then after forgetting the section their fiber maps are
   isotopic. A collar-supported, fiber-preserving diffeomorphism carries one
   native gluing seam to the other. Thus Birman-kernel classes encode
   possible section-splicing distinctions, not ambient distinctions of the
   unsectioned native neck.

6. In the closed group put
   \(H=\langle B_0,B_1,B_2,c\rangle\).  The elliptic involution
   \(J=B_0B_1B_2c\) has quotient a twice-branched torus.  For the induced
   quotient-torus action
   \(\lambda:C_{\Gamma_2}(J)\to\operatorname{SL}(2,\mathbb Z)\),
   \[
   H=\ker\lambda,
   \quad Z(H)=\langle J\rangle,
   \quad N_{\Gamma_2}(H)=C_{\Gamma_2}(J)=\mathcal A_F^{\mathrm{cl}}.
   \]
   Consequently
   \[
   N_{\Gamma_2}(H)\cap\mathcal I_2=H\cap\mathcal I_2.
   \]
   Thus every closed Torelli normalizer already has a factor-word lift in
   the pointed stabilizer; the finite candidate list requested from the
   normalizer is empty.

7. The closed Torelli gluing orbit of the untwisted self-sum is classified.
   With \(D\) the central hyperelliptic involution and
   \(H_\phi=\langle H,\phi H\phi^{-1}\rangle\),
   \[
   C_{\Gamma_2}(H)=\langle J,D\rangle\cong C_2^2,
   \qquad
   C_{\Gamma_2}(H_\phi)=\langle D\rangle\cong C_2
   \quad(\phi\in\mathcal I_2\setminus H).
   \]
   Consequently, for every \(\phi\in\mathcal I_2\),
   \[
   FF^\phi\sim_{H,\mathrm{conj}}FF
   \iff \phi\in H\cap\mathcal I_2.
   \]
   The separating twist \(d\) lies outside \(H\), so its twisted self-sum is
   not isomorphic to the untwisted genus-two Lefschetz fibration.

Items 2, 5, 6, and 7 eliminate the natural test branches for complementary
reasons: \(d\) changes the unmarked gluing but fails the same-fibration gate
even after global conjugation, \(k\) disappears as an unmarked gluing and
leaves the native neck unchanged, and the normalizer theorem proves that no
third closed Torelli direction remains there.

## Proof and verification dependencies

The mathematical proof uses:

* Korkmaz's textual braid words and the Baykur--Korkmaz one-boundary
  relation;
* the Birman exact sequence for \(\Gamma_{2,1}\to\Gamma_2\);
* the elementary fact that Hurwitz moves preserve membership of every
  factor in a fixed centralizer;
* Dehn's word algorithm for the closed genus-two surface group;
* the standard isotopy-extension theorem for glued manifolds; and
* Lee--Serván's interpretation of point-push-conjugated blocks as section
  data in an untwisted self-sum;
* Kapari's generators and Ghaswala's presentation for the liftable group of
  the twice-branched torus cover; and
* Bellingeri--Godelle's calculation of the center quotient of the two-strand
  torus braid group; and
* Ivanov's irreducible-subgroup theorem and McCarthy's pseudo-Anosov
  centralizer theorem.

The repository independently checks the encoded algebra with faithful
braid, closed mapping-class, pointed triangulation, and pointed
outer-automorphism models. It also replays every stored Hurwitz certificate
and exhausts the declared finite degree-two quotient. These computations do
not formalize the covering-space normalizer and subgroup-centralizer proofs,
the collar-isotopy argument, or an ambient four-manifold classification.

## What was not proved

The earlier open-question list now has the following status:

* the old question \(k\in\mathcal A_F\) is now resolved POSITIVELY by
  the capping-kernel theorem linked above; it is no longer an open branch;
* diffeomorphism of the original unstabilized underlying four-manifolds
  remains OPEN here. The proposed section-completed pair extension was
  withdrawn; `MATSUMOTO_EXTENSION_SUBGROUP.md` does not resolve it;
* classification of all Torelli double cosets or all prime
  \((6,2)+(6,2)\) decompositions; and
* ambient uniqueness of every such neck.

In particular, failure of the displayed candidates is not promoted to a
global rigidity theorem.

## Literature and status

Auroux's factor-stabilizer lemma and the point-push mechanism are standard.
Lee--Serván explicitly separate point-push section data from the underlying
self-sum. The exact Matsumoto centralizer obstructions and restricted-kernel
calculation should be read as a structural analysis of this example; no
novelty claim is made without specialist comparison.

## Stop boundary

The requested normalizer calculation is complete: it yields no candidate
outside the monodromy subgroup. The pointed question
\(k\in\mathcal A_F\) was subsequently resolved positively by the
capping-kernel theorem; its original geometric role was section-splicing
data, not an arbitrary ambient neck distinction.
The arbitrary-global-equivalence test for the separating twist is also now
closed: it gives a different Lefschetz fibration, not a second neck in the
untwisted one. The subsequently proposed section-completed barbell failed
the fixed-proper-disk audit and does NOT establish that the original
unstabilized total spaces agree. Additional normalizer word balls are
not justified. See
[`MATSUMOTO_CLOSED_NORMALIZER.md`](MATSUMOTO_CLOSED_NORMALIZER.md) for the
normalizer argument and its corrected index-four Birman-kernel distinction,
and
[`MATSUMOTO_GLOBAL_CONJUGATION_OBSTRUCTION.md`](MATSUMOTO_GLOBAL_CONJUGATION_OBSTRUCTION.md)
for the intrinsic obstruction.
