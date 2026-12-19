# A geometric cubic correction matches the complete finite images

Date: 2026-10-20. Claim level `exact_external`: exact finite algebra with an
ordinary Schreier proof and an independent binary-operator implementation.
This is not an integral class-three, Hurwitz, or fibration-classification
theorem. The standalone publication folder is unchanged.

## 1. Statement

Use the source-locked two-boundary Matsumoto tuple

$$
F=(B_0,B_1,B_2,c)^2,\quad
B_0=(1234)5(1234)^{-1},\quad B_1=(1123)4(1123)^{-1},\quad
B_2=(2112)3(2112)^{-1},\quad c=(21)^6.
$$

Here the digits are the actual positive chain lifts. Let H be its
factor-generated subgroup, Q_i the actual second-boundary pushes whose
based pushing loops are a_i (i=1,...,4), P=Q_1 and R=[Q_1,Q_2]. Put

$$K_0=\langle H,PHP^{-1}\rangle,\qquad
K_1=\langle H,PRH(PR)^{-1}\rangle.$$

Let eta be the two-object standard-Magnus action over F_2, retaining
degrees zero through three in the rank-five free group, the connecting
arc and both boundary units. It is a finite characteristic representation,
not reduction of rational BCH coordinates or just a homology action.

**Theorem.** The complete finite groups eta(K_0), eta(K_1) both have order
2^38 and are conjugate by an actual boundary-labelled mapping-class word.
Specifically, let g be the already supplied 225-primitive geometric
conjugator from the class-two audit. Then

$$
h=[Q_2,[Q_1,Q_3]]\,[Q_2,[Q_2,Q_3]]\,[Q_3,[Q_2,Q_4]],
\qquad g^\sharp=hg
$$

satisfies

$$\eta(g^\sharp)\eta(K_0)\eta(g^\sharp)^{-1}=\eta(K_1).$$

The displayed h has 30 letters in the actual primitive alphabet, so the
supplied g-sharp has 255 letters. These are **mapping-class generator
letters, not Hurwitz moves**. The correction is identity in the INTEGRAL
framed class-two action, and caps to identity when the second boundary is
forgotten. Thus it changes neither that lower action nor the capped
one-section mapping class. The computation does not show that g-sharp
conjugates the integral class-three images.

Consequently this finite subgroup invariant, and every functorial quotient
of it, cannot separate the first mixed pair. This says nothing comparable
about refinements that do not factor through this finite representation.

## 2. Why the finite computation is complete

For either generated finite group G, truncate its action at degree two
to obtain Q. An element of the kernel has identity lower generator
images and zero lower inverse arc. Its remaining data are five cubic
generator corrections and a cubic arc: at most 750 binary coordinates.
Composition adds those coordinates, so the kernel is elementary abelian.
No assertion that all such abstract coordinates are geometric is used.

Enumerate Q by LEFT multiplication using all eight displayed generators
and their inverses. Choose actual representatives t_q from the resulting
spanning tree, with t_1=1. Every directed edge yields the RIGHT Schreier
error

$$e_{s,q}=t_{sq}^{-1}s t_q.$$

These generate the **entire** kernel. To check the orientation, write a
partial word as t_q n and prepend s:

$$s(t_qn)=t_{sq}e_{s,q}n.$$

Inducting from the rightmost letter of any word proves the generation
claim. Since the kernel is elementary abelian, its exact group is the
F_2-span of all these errors, not merely a lower bound from selected
relators. This is the key difference from the inconclusive integer probe.

In both cases the enumeration closes with 4096 quotient states and
65,536 directed signed edges. All edges are processed; there is no
pruning or beam. The lower-state cap is 65,536 and is **not reached**.
Canonicalization is literal equality of all degree-at-most-two based
generator and inverse-arc coefficients. There is no outer normalization
or homological identification. The kernel rank is 26, giving

$$|G|=4096\cdot2^{26}=2^{38}=274877906944.$$

The actual g-sharp is then checked on all eight original generators in
each direction. For every conjugated generator, find its lower coset,
compute its right-kernel error, and test exact membership in the complete
26-dimensional kernel. All sixteen tests succeed. This proves both
whole-group inclusions, not merely equality of orders or of selected
subgroup invariants.

The old g fails six of the eight tests in each direction. That is a
failure of this specified conjugator, not of all conjugators: h repairs it.
An unchanged source expression or an unsuccessful candidate lift is
therefore particularly unsafe evidence of geometric inequivalence here.

## 3. Independent representation and reproducibility

The producer stores integer Magnus coefficients reduced modulo two as
155-bit augmentation vectors. The independent checker instead represents
(A,a), with a the inverse arc, by the binary linear operator

$$C_{(A,a)}(f)=a\,A(f)$$

on the 156-dimensional truncated tensor algebra including the constant.
Then C_g C_h=C_(gh). It retains the entire framed action: C(1)=a and
left multiplication by a^{-1} recovers A. Six columns recover the arc
and the five generator images; the other columns follow by substitution.

The second implementation reconstructs the actual primitives from the
earlier independent free/orbifold word checker, uses sparse polynomial
convolution to construct its operators, and uses binary matrix composition.
It independently reconstructs both complete lower quotients and every
Schreier edge. Its Gaussian pivot convention differs from the producer's;
the supplied kernel bases are checked by mutual span/rank, not trusted
because their byte strings match. It also independently checks the
correction's integral class-two identity. It imports no producer, project
group-model classes, SymPy, NumPy or flipper.

Run `make matsumoto-finite-three`. The small deterministic artifact is
`search/matsumoto_finite_three.json`; its edge digests describe a finite
enumeration audit, **not** a full-state elementary-Hurwitz certificate.
Both programs recompute the finite groups rather than trust those digests.
The 225-letter g and all literal source encodings are linked by input hashes
to `search/matsumoto_degree_three.json`.

## 4. Geometric meaning and the remaining obstruction

The correction h is a product of triple disk-push commutators. It is a
genuine motion of the second boundary invisible in the lower action,
not an assumed realization of a solution in an unrestricted tensor space.
It leaves the capped one-section data unchanged. Nevertheless the theorem
compares only finite **generated subgroup images**. It supplies no
ordered-tuple equivalence, Hurwitz path or isomorphism of the original
sectioned fibrations. No Lean proof of these geometric interpretations is
claimed, and the withdrawn total-space assertion is not restored.

The exploratory integer work remains separate. Selected actual-origin
lower lattices reach rational rank 44 in both directions. A joint affine
test on 54 known closed-capping correction directions, against those
particular lower lattices, has a mod-four incompatibility. It is a
discovery-level stopping result, not a whole integral-kernel obstruction:
the tested lattices have not been shown to be the entire kernel.
The data needed to make a negative integer conclusion are still missing.
The exploratory scripts remain in `tmp/`; they are not dependencies of
this finite theorem or the publication export.

The direct integer normal-form attempt was stopped after coefficient
swell. Independent-row restriction together with a nonzero full-rank
minor supplies a determinant multiple for bounded modular HNF, as required
by the [SymPy 1.14 documentation](https://docs.sympy.org/latest/modules/matrices/normalforms.html).
That is an implementation improvement, not mathematical evidence of
whole-kernel generation or geometric realizability.

## 5. Next mathematical gate

Freeze this completed finite mod-two subgroup route for the pair. Do not
increase its search depth or take further quotients hoping to distinguish
objects that an actual conjugator has already matched.

The best unresolved gate is the exact integral source-kernel presentation
or genuinely ordered/peripheral Birman-kernel data. In particular, decide
whether the missing mod-four correction represents a genuine integral
obstruction or merely missing actual-origin relators. Without that gate,
another failed lower-module expression is not a theorem. Moving to degree
four automatically would postpone that structural question rather than
answer it. The broad research objective remains active.

A concrete missing-relator candidate is the conjugation action on the
source homological translations [j,B_0] and [j,B_2]. The exploratory
integer lower module included their mutual commutators but did not
establish a complete presentation containing all translation-action
relations. Prove the actual class-two source presentation, lift its
relators with their central charges, then close that whole relator module.
This would distinguish a real mod-four obstruction from omitted source
relations; it is the next gate, not an already proved presentation.

## 6. Completed verification

- All 53 new targeted tests passed in 21.90 seconds. They cover the two
  implementations, literal small-group controls, cap-failure rejection,
  malformed states/artifacts, and a second mathematically valid kernel
  basis that the independent checker accepts by span rather than bytes.
- The full Python suite passed: 992 tests in 392.51 seconds. Every explicit
  non-search deterministic artifact/certificate target, including the new
  finite-three generator and independent checker, passed. The Lean build
  passed (3,017 jobs).
- These checks do not constitute a Lean formalization of this finite
  Schreier theorem, the source geometry, or the original fibration question.
  Historical extension byte-regeneration does not restore the withdrawn
  total-space claim.
- The deterministic audit is 29,082 bytes. The standalone publication
  payload and archive remain unchanged; no repository was published or
  pushed by this investigation.
