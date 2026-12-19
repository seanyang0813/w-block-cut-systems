# Actual framing kernels at every nilpotent level

Date: 2026-10-20. Ordinary source-dependent proof (`exact_external`), not a
Lean geometry theorem. Work throughout with boundary-labelled, pointwise
boundary-fixed mapping classes of the genus-two surface with two boundaries.
The finite degree-three computations in Section 5 are separate diagnostics.

Subsequent updates: the
[integral cubic collision](MATSUMOTO_INTEGRAL_CUBIC_COLLISION.md) proves
whole integral based-and-arc subgroup conjugacy, and a
[different push correction](MATSUMOTO_PUSH_CORRECTED_FACTOR_MATCH.md)
also matches all displayed internal factor classes. Earlier statements
below that this cubic comparison is unresolved describe the historical
diagnostic stage, not its present status. Neither positive image result
proves untruncated Hurwitz or sectioned-fibration equivalence.

## 1. Setup and strongest statement

Use the actual two-object action from `two_boundary_groupoid.py`. Its free
group has rank five. In the old basis put

$$
V=a_1a_2^{-1}a_3a_4^{-1},\quad U=a_1^{-1}a_2a_3^{-1}a_4,
\qquad p=Va_5,\quad b=a_5^{-1}U,\quad B=pb=VU\in\gamma_2 F_5.
$$

Both p and b are primitive: each contains a_5 exactly once and no other
occurrence of a_5. An actual mapping class acts by (A,c), where

$$A(p)=p,\qquad A(b)=cbc^{-1},\qquad \beta\longmapsto c\beta.$$

The implementation stores the inverse arc a=c^{-1}. For r>=2, let
N_r=F_5/gamma_(r+1)F_5. Denote the **actual image groups** of the framed
groupoid action, based action and outer action by G_r^fr, G_r^bas, G_r^out.
These are images of genuine mapping classes, not the groups of all
boundary-compatible truncated automorphisms.

**Theorem.** At every finite r>=2 the forgetful image maps have kernels

$$
\begin{aligned}
\ker(G_r^{\rm bas}\to G_r^{\rm out})&=\mathbb Z\operatorname{Inn}_p,\\
\ker(G_r^{\rm fr}\to G_r^{\rm bas})&=\mathbb Z t_{\delta_-},\\
\ker(G_r^{\rm fr}\to G_r^{\rm out})
 &=\langle t_{\delta_+},t_{\delta_-}\rangle\cong\mathbb Z^2.
\end{aligned}
\tag{1}
$$

The last lattice is central, and both displayed twists are primitive
units. In (A,c) notation their images are (Inn_p,p) and (Id,b^{-1}); in
the stored inverse-arc notation they are (Inn_p,p^{-1}) and (Id,b).
Equation (1) is about kernels **between image groups**, not the kernel of
the full mapping-class representation. In particular it does not assert
faithfulness of a finite nilpotent representation.
None of these forgetful maps caps a boundary. The Birman/capping kernel
is a different group and is not identified with this central lattice.

## 2. Proof: the boundary equation one degree higher

We use one elementary free-group lemma. If x is primitive in F and
[w,x] belongs to gamma_(q+1)F, q>=2, then

$$w\in\langle x\rangle\gamma_qF.\tag{2}$$

Take a free basis beginning with x. Degree two of the commutator first
forces [w] to be an integral multiple of [x]; remove that power of x.
If the remaining word first appears in degree j, 2<=j<q, its leading
free-Lie tensor W satisfies [W,X]=0. In the free associative algebra the
centralizer of a single letter is the polynomial algebra in that letter
(compare coefficients of words with a non-X letter). A homogeneous Lie
element of degree j>1 cannot be a nonzero multiple of X^j: the map killing
all other letters lands in the one-generator Lie algebra, whose higher
degrees vanish. Thus W=0, a contradiction. Induction proves (2).
The standard Magnus/graded-Lie interpretation used here is
[Kawazumi, Sections 1 and 3, especially (3.1) and (3.2)](https://arxiv.org/html/math/0505497v3).

If a based action becomes inner in Out(N_r), write it as Inn_w. It fixes
p, so [w,p] belongs to gamma_(r+1). By (2), w=p^m modulo gamma_r, whose
image is central in N_r. Hence the based action is Inn_(p^m). The first
boundary twist realizes the unit, proving the first line of (1).

Now let an **actual** A act identically on N_r. Elementary commutator
identities imply that it fixes gamma_2 F modulo gamma_(r+2)F: changing
each free generator by an element of gamma_(r+1) changes each commutator
only in degree r+2 or higher. Since B=pb lies in gamma_2 and A(p)=p
exactly, the exact equation A(b)=cbc^{-1} gives

$$[c,b]\in\gamma_{r+2}F.$$

Apply (2) with q=r+1 and x=b. Then c=b^n modulo gamma_(r+1), so the
only possible arc image in the kernel is a power of b. The second
boundary twist supplies the primitive unit. This proves the second line.

For an outer-trivial framed action, remove the corresponding power of
the first boundary twist, then apply the second line. Independence follows
because Inn_(p^m) is nontrivial on N_r for m!=0 (already in degree two),
whereas the second unit is based-trivial and has nonzero primitive arc
homology. Centrality follows from centrality of actual boundary twists.
This completes the proof.

**No new framing directions between levels.** For r>s>=2, the natural
map from the kernel of G_r^fr -> G_s^fr to the kernel of
G_r^out -> G_s^out is an isomorphism. A lift of an outer-kernel element
projects to a boundary unit at level s; subtract the unique corresponding
unit at level r. Uniqueness uses that the maps between the two central
Z^2 lattices in (1) are isomorphisms. Equivalently, the natural map

$$G_r^{\rm fr}\ \longrightarrow
G_r^{\rm out}\mathbin{\times}_{G_s^{\rm out}}G_s^{\rm fr}$$

is an isomorphism. This concerns the actual ambient image groups, not
every subgroup or arbitrary abstract truncated state.

The next-degree step is indispensable. Arbitrary automorphisms satisfying
the boundary equations only modulo gamma_(r+1) need not have the asserted
kernel. The nonprolongable class-two arc control in
[the preceding report](MATSUMOTO_FRAMED_CLASS_TWO_COLLISION.md) illustrates
exactly the missing hypothesis.

## 3. Consequences for Matsumoto subgroups

The Matsumoto product is the actual unit diagonal
z=t_delta+ t_delta-. Its based image is Inn_p at **every** level. Thus any
based subgroup containing a canonical F block is the full preimage of its
outer image inside G_r^bas. Indeed, any two lifts of an outer element
differ by a power of Inn_p, already in that subgroup. Consequently an
actual geometric conjugator of two such outer subgroup images automatically
conjugates their based images, at every r>=2. A multiple of the boundary
unit would not suffice.

The raw factor subgroup commutes with the branched-cover deck involution,
which exchanges the two boundary twists. Its framed-to-outer kernel is
therefore contained in the diagonal of (1); the product z supplies that
whole primitive diagonal. This holds at all r, though its outer image
is no longer just linear once r>=3.

For the two mixed subgroups K_(1,0), K_(1,1), the audited class-two report
proves that their framed-to-outer kernel is exactly the diagonal. This
persists at every r>=2: the natural projection of the ambient Z^2 in (1)
to its class-two counterpart is an isomorphism on the two boundary units.
An element of a higher kernel must project to the old diagonal, hence
already has equal boundary exponents. Conversely z is always present.

This does **not** make framed conjugacy automatic. If an actual conjugator
matches their outer images at a given level, the remaining possible
discrepancy is a character of that common outer subgroup with values in
Z^2/<(1,1)> = Z. To see this without splitting the extension, choose a
lift from each subgroup for every outer element; their quotient is central
and well-defined modulo the common diagonal. Products add these differences.
The framed subgroups agree exactly when this character vanishes. The
outer-image conjugacy at level three was subsequently proved by the
integral cubic collision linked above; the existence question is closed
in this represented quotient, not at the untruncated geometric level.

**Sharper reduction for the previously constructed conjugator g.** For
this particular actual g, the complete framed class-two images already
match. At every r>=2,

$$gK_{(1,0),r}^{\rm fr}g^{-1}=K_{(1,1),r}^{\rm fr}
\quad\Longleftrightarrow\quad
\bar gK_{(1,0),r}^{\rm out}\bar g^{-1}=K_{(1,1),r}^{\rm out}.
\tag{3}$$

Only the reverse implication needs proof. For an element k of the left
conjugated subgroup, choose l in the right subgroup with the same outer
image. Then kl^{-1} belongs to the ambient central Z^2. Its projection
to class two lies in the common framed subgroup and is outer-trivial,
so belongs to that subgroup's diagonal kernel. Since the two unit lattices
map isomorphically, kl^{-1} is already diagonal at level r. That diagonal
is present in the right subgroup. Hence k belongs to it. The same
argument gives the reverse inclusion. No splitting or higher-kernel
presentation is needed for this implication. The unresolved question is
the right-hand side of (3), not a new arc-framing correction. An arbitrary
different outer conjugator need not satisfy the class-two framed hypothesis.

## 4. What this changes about the next investigation

There is no growing, unconstrained arc kernel to search as the nilpotent
level increases. Based data cannot repair an outer-subgroup collision in
this family when the conjugator is actual. In general framing adds the
relative integer-valued character just described, **after** outer-image
conjugacy has been established. For the known g, its complete class-two
match already forces that character to vanish if the higher outer images
match. Thus the substantive next gate is control of the higher **outer**
image or genuinely ordered-tuple information, not another search over
abstract framed-compatible states.

## 5. Independently checked degree-three diagnostics

The new model uses the standard integral expansion a_i -> 1+X_i modulo
terms of degree four: 5+25+125=155 augmentation coefficients, exact Python
integers, the actual inverse automorphism, and the inverse connecting arc.
There are no BCH denominators, floating-point values or fixed-width casts.
All 225 prefixes of the already known actual conjugator reduce to the
previously verified framed class-two calculation.

The literal source c=(21)^6 and the raw capping-kernel control

$$[j,c]=(45)^6(21)^{-6},\qquad j=B_0B_1B_2c,$$

both reduce to identity at class two but are nonidentity at class three.
In the old free basis, the coefficient of X_1 X_2^2 in the augmentation
of the first generator image minus that of a_1 is respectively -1 and +1.
Both whole based cubic tensors have content one. This is a calibrated
noncentral capping-kernel action, not inequivalence of lifted fibrations:
the raw capping-kernel stabilizer theorem still applies.

For the known g, one fixed source expression from the class-two proof,
g B_0 g^{-1} = k_0 B_0, with k_0=[j,B_0], does not persist unchanged at
degree three. Its residual has trivial framed class-two image and cubic
coefficient 29 at X_1^2 X_2 in the first generator image. This is only a
failure of that **expression**. The residual could lie in the new target
kernel; no failure of whole-subgroup conjugacy has been shown.
By the inter-level kernel isomorphism above, these three nonzero cubic
controls are also nontrivial in the actual outer class-three image:
they cannot be new inner/framing artifacts with trivial class-two image.

A second negative control matters: P c P^{-1} and PR c (PR)^{-1} are
still exactly equal in the framed class-three model. Thus the separating
factors of the first mixed pair remain identical there. Detecting c alone
does not distinguish that pair.

In fact this blindness is an all-integer statement at this truncation:
for every a,b in Z, the class-three image of
P^a R^b c R^{-b} P^{-a} equals that of P^a c P^{-a}. Indeed, R has
trivial linear action, whereas c acts trivially on N_2. Direct degree
counting gives [IA_1,IA_2] acting trivially on N_3, so [R,c] is based-
trivial there. Its framed class-two image is also trivial. The primitive
framed-to-based kernel maps injectively to class two, hence the full
framed class-three commutator vanishes. Taking powers proves the claim.
This is an ordinary proof, not an extrapolation from the one finite
pair. No claim that the actual pushes commute is being made.

Reproduce with `make matsumoto-degree-three`. The independent standard-
library checker reconstructs the actual primitives with a separate exact
free/orbifold implementation and uses sparse polynomial convolution,
instead of the producer's dense tensor formulas. The JSON is a finite
diagnostic artifact, **not** an elementary-Hurwitz certificate. Neither
this computation nor the all-level framing theorem identifies the entire
new outer kernel, proves mixed Hurwitz inequivalence, compares underlying
four-manifolds, or formally proves the geometric statements in Lean.

Mandatory next gate: obtain a presentation/positive generators for the
new outer-image kernel before any negative membership claim. Positive
expressions may establish conjugacy without a complete kernel presentation;
failed membership in a merely generated lower bound cannot establish
nonconjugacy. The publication snapshot remains unchanged.

## 6. Completed checks and scope

- The 60 new targeted tests passed in 6.89 seconds, including signed actual
  primitives, separate sparse convolution, boundary units, exact source
  products, malformed artifacts and a nonprolongable truncated-state control.
- The full Python suite passed: 939 tests in 366.80 seconds. All explicit
  non-search deterministic artifact/certificate targets, including the new
  `matsumoto-degree-three` target, passed. The Lean build passed (3,017 jobs).
- Lean does not prove (1), the all-level pullback, (3), the all-integer
  separating-factor statement, or their geometric input. Those remain
  ordinary proofs. Finite verification supports the encoded calculations.
- The standalone publication archive remains byte-identical, SHA-256
  `85c83b7537fb1ddc5b8243ca824906c4f8d13d1e784be48310b58a373d3658cc`.
  No remote or publication change is made by this research pass.
