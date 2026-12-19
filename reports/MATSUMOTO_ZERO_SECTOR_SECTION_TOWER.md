# Infinitely many second sections in the zero elliptic sector

Date: 2026-10-20. Ordinary source-dependent proof, with independently
checked exact groupoid and rational algebra (`exact_external`). Specialist
review remains outstanding. No novelty claim or complete Lean proof.
This research result is outside the separately delivered publication snapshot.

**Subsequent integral upgrade:** the
[section-push-power classification](MATSUMOTO_SECTION_PUSH_POWER_CLASSIFICATION.md)
now proves Z_m equivalent to Z_n exactly when |m|=|n|. It retains the
intrinsic integral outer-IA lattice and computes the entire kernel image,
closing the power-of-two gap left by the odd-modulus argument below.
Older audit scope fields describe those individual checks, not the
limit of this later ordinary theorem.

## 1. Result and category

Let F=(B0,B1,B2,c)^2 be the source-locked Matsumoto factorization in
Gamma_2^2, of product t_delta+ t_delta-. Let
kappa:Gamma_2^2 -> Gamma_2^1 cap delta_- and forget its center.
There is an explicitly specified framed push P in ker(kappa), along the
based cover loop a1, whose elliptic image Lambda(a1) is **zero integrally**.
Put

$$Z_n=FF^{P^n},\qquad n\in\mathbb Z.$$

> **Theorem.** For any odd prime p, write v_p(0)=infinity.
> If v_p(m) differs from v_p(n), then
> Z_m and Z_n are not Hurwitz equivalent up to arbitrary simultaneous
> conjugation in the full two-boundary mapping class group. The
> inequivalence remains true when the boundary labels may be permuted.
> All kappa(Z_n) are literally the same one-boundary tuple F1 F1.

In particular, Z_0,Z_1,Z_3,Z_9,... are pairwise inequivalent. Consequently
**one fixed oriented sectioned genus-two Matsumoto self-sum admits
infinitely many inequivalent choices of a disjoint additional section**,
all of square -2, under oriented fibration isomorphisms. The underlying
fibration and its first specified section are the same throughout.
Both base and fiber orientations are preserved in this statement.
The displayed tuples have type (12,4) and product
t_delta+^2 t_delta-^2.

This is not a classification when valuations agree, not an arbitrary
ambient four-manifold inequivalence theorem, and not different underlying
unsectioned fibrations. It is a strict improvement over the preceding
[two-section obstruction](MATSUMOTO_TWO_SECTION_OBSTRUCTION.md), whose
mod-two elliptic test vanishes on every loop in this family.

## 2. An actual framed push, not a guessed homology matrix

Start with the six order-two disk meridians x1,...,x6. Their even cover
has free basis a_i=x_i x6, 1<=i<=5. Use the exact free basis
(a1,a2,a3,a4,p), where

$$V=a_1a_2^{-1}a_3a_4^{-1},\quad
U=a_1^{-1}a_2a_3^{-1}a_4,\quad B=VU,\quad p=Va_5.$$

The transported positive second-boundary word is b=p^-1 B; its capping
sets p=B. Change the connecting arc to beta=U^-1 beta_old. A two-basepoint
action is a pair (A,c) with

$$A(p)=p,\qquad A(b)=cbc^{-1},\qquad\beta\longmapsto c\beta.$$

Here A is an explicitly invertible automorphism of F5. Such a pair is an
automorphism of the fundamental groupoid fixing both oriented boundary
loops, and is realized by a boundary-fixed mapping class. We use the
bounded Dehn--Nielsen--Baer theorem, for example
[Wang, Theorem 1 and Section 4, arXiv:2604.18815v1](https://arxiv.org/html/2604.18815v1#S4).
The pair retains arc data that a single based automorphism loses.

For completeness, realization in this two-boundary case can be seen
directly from the classical peripheral-preserving DNB statement. First
realize the peripheral-preserving outer action. Since A fixes p exactly,
correct its based action by a power of the first boundary twist; the
centralizer of p is cyclic. If the resulting arc prefix is d, then
d^-1 c centralizes b, hence is a power of b. A power of the second
boundary twist changes that prefix without changing A. This realizes
the required pair. Both p and b are root-free (each contains its p
letter once in this free basis). Injectivity follows from the Alexander
method applied to a filling system of loops and the connecting arc.

Let G_i be the actual lifted braid generators, derived from
x_i -> x_i x_(i+1) x_i, x_(i+1) -> x_i before capping. Let E_i extend
the **capped** action of G_i on a1,...,a4 by fixing p and beta. The capped
action fixes B, so (E_i,1) is an actual boundary-fixed groupoid action,
not an arbitrary matrix extension. Define

$$A_0=E_1E_2E_3E_4,\qquad
P=A_0(G_5E_5^{-1})^{-1}A_0^{-1}. \tag{1}$$

Direct free-word substitution proves that P caps to the identity
automorphism of F4, and that cap(c^-1)=a1. This is the stated actual
framed boundary push, with the pushing convention fixed by that formula.
Other choices of its tangent framing differ by t_delta- and hence do
not change any conjugated factor tuple. Three intermediate transports
likewise recover the precise loops a4,a3,a2 before a1; they are recorded
with both inverse actions in the audit.

For framing calibration, the two positive boundary twists are

$$(\operatorname{Inn}_p,p),\qquad(\operatorname{id},b^{-1}).$$

Their product is exactly (G1 G2 G3 G4 G5)^6, including the arc action.
The second twist is not the identity groupoid action even though its
based automorphism is identity. Braid relations and exact inverse/cap
identities are independently checked. No figure-only curve identification
or normalizer word-ball inference is used.

## 3. A natural finite nonabelian invariant

For any odd q, the characteristic quotient

$$N_q=F_5/(\gamma_3F_5\,F_5^q)$$

is the free class-two exponent-q group. Here F5^q means the subgroup
generated by **all** qth powers. In BCH coordinates its elements are
(v,z) in V plus Lambda^2 V, V=(Z/q)^5, with multiplication

$$(v,z)(w,t)=(v+w,z+t+\tfrac12v\wedge w).$$

An automorphism is described by its linear matrix L and central columns
Q. Normalize T=Q L^-1. Inner automorphisms add w -> v wedge w to T.
The quotient C=Hom(V,Lambda^2 V)/{v wedge -} is free of rank 45: eliminate
the five coordinates with input (i+1) mod 5 and output
e_i wedge e_((i+1) mod 5), with their ordered-pair signs. This is valid
over every Z/q with q odd; it does not require a field.

In these coordinates the outer-action multiplication is

$$(L,T)(M,S)=(LM,T+\rho(L)S),\qquad
\rho(L)S=(\Lambda^2L)SL^{-1}. \tag{2}$$

The canonical projection onto C is understood in the second formula.
Thus every boundary mapping class acts naturally in Out(N_q), including
maps interchanging boundaries. Hurwitz moves preserve the generated
image group; a global conjugator conjugates it. Its **order** is
therefore an invariant in the full geometric category used here.
No faithful representation or sufficiency claim is made.

## 4. The exact identities responsible for the infinite result

Use the OLD basis a1,...,a5 for these logarithmic coordinates, not the
new groupoid basis. Let the image of P over Z[1/2] be (L,T). Exact
substitution gives

$$L=I+N,\quad
N=(-1,1,-1,1,-1)^T(0,1,1,1,1),\quad N^2=0,\quad\rho(L)T=T. \tag{3}$$

The four source factors have images (A_i,0). This also follows from the
geometric deck involution, whose old-basis outer action is (-I,0): it
commutes with every lifted braid, while acting by -1 on C, so their
outer central parts vanish when 2 is invertible.

For an entirely explicit check, with wedge rows ordered
(12,13,14,15,23,24,25,34,35,45), the canonical matrix is

$$2T=\begin{pmatrix}
-2&0&-2&-2&0\\
0&2&4&2&0\\
0&-2&-2&0&0\\
0&0&0&0&0\\
0&-2&0&-1&-1\\
0&2&1&2&1\\
0&0&1&1&2\\
0&-1&0&0&-1\\
0&-1&-2&-1&0\\
0&1&1&0&0
\end{pmatrix}.$$

For A=A_B1, put D=T-rho(A)T. Its row-12, input-a1 coefficient is
**5**, and its row-14, input-a1 coefficient is **1**. Thus D is nonzero
modulo every prime. All these statements are finite
exact rational identities, independently checked by full degree-two
Magnus expansion rather than the producer's BCH scan. They are not
inferred from the sampled tower levels.

Equations (2)-(3) immediately give, for every integer n,

$$P^n\longmapsto(I+nN,nT). \tag{4}$$

Its conjugation of B1 has outer central component

$$n\bigl(T-\rho(L^n A L^{-n})T\bigr)
  =n\rho(L^n)D. \tag{5}$$

**Proof of the theorem.** Suppose k=v_p(n)<v_p(m) for an odd prime p,
and use q=p^(k+1).
Since q divides m, (4) makes P^m identity in Out(N_q). Hence the image
of Z_m is exactly the finite source group H_q, consisting of pure-linear
states. In contrast, (5) is nonzero modulo q: D is nonzero modulo p,
rho(L^n) is invertible over Z/q, and n has valuation exactly k.
Consequently Z_n contains a generator with nonzero outer central part,
outside H_q. Its finite image strictly contains H_q, so has strictly
larger order. The invariant of Section 3 rules out every generalized
Hurwitz equivalence. This proves all parameters at once. **End proof.**

Notice the quantifiers: no higher finite-group enumeration is needed,
and equality of valuations is not asserted to be sufficient. In particular,
different odd parts of |m| and |n| imply inequivalence for nonzero exponents;
this does not settle comparisons differing by a power of two. Signs are
already harmless: simultaneous conjugation by P^-n changes Z_n to
F^(P^-n) F, and central-product block exchange changes this to Z_-n.
Thus Z_n and Z_-n are equivalent in the stated sectioned category.

## 5. Why this is not just the old homology obstruction

There is an additional exact identity on ordinary rank-five homology:

$$[A_J,A_{B0}]=L^2,\qquad J=B0B1B2c. \tag{6}$$

This is explicitly **not** asserted as a mapping-class equality. For odd
q, L^q=I and (6) puts L in the source homology image, since
L=(L^2)^((q+1)/2). Thus the ordinary boundary-homology monodromy images
of **all** Z_n are identical modulo every odd integer q. The earlier
mod-two image order is also always eight, since Lambda(a1)=0.
The new separation uses the class-two **outer** action, not these
ordinary homology images or a preferred downstairs marking.

As a small independent calibration, at q=3 the pure-linear source image
has order 216. Its augmentation span {T-rho(h)T:h in H3} has dimension
three; L belongs to H3 and fixes T. Therefore the full joined image has
order 216 times 3^3 = 5,832. The arithmetic audit also lists six tower
levels, but they corroborate (3)-(5), not prove the infinite assertion.

## 6. Geometric deduction and exact scope

All Z_n cap to F1 F1 and have the same two-boundary multitwist product.
The standard sectioned-monodromy correspondence
([Baykur--Hayano](https://arxiv.org/abs/1504.03051)) identifies these with
two sectioned fibrations; forgetting the second section gives one fixed
sectioned fibration. Choose those one-section identifications to transport
all additional sections to that fixed object. Any isomorphism identifying
two resulting section pairs would give a generalized Hurwitz equivalence,
contradicting the theorem. Boundary permutations are already allowed by
the natural invariant. There is no assertion about arbitrary ambient
diffeomorphisms not preserving the fibration.

The odd-prime argument alone did not classify equal-valuation cases;
the later integral proof linked above now classifies this displayed
power family. Neither proof classifies all section choices or the entire
two-boundary stabilizer. It does not
restore the withdrawn smooth total-space extension argument. No claim
that the construction is new in the literature is needed or made.

## 7. Reproducibility and verification boundary

Run `make matsumoto-zero-sector`. The
[audit](../search/matsumoto_zero_sector.json) contains actual forward,
inverse and arc images, all four pushing loops, source words, rational
matrices, a complete 216-element linear group, its augmentation basis,
actual positive/negative power samples and six arithmetic tower levels.
It is a finite exact audit, **not an elementary-Hurwitz certificate**.

The [independent checker](../scripts/verify_matsumoto_zero_sector.py)
imports no producer or project model. It rebuilds the groupoid with tuple
words, computes all 25 quadratic Magnus coefficients, and verifies the
augmentation span by independent Gaussian elimination. Existing independent
word/orbifold primitives are shared and that dependency is explicit.
The bounded DNB realization, characteristic-quotient argument and section
correspondence remain ordinary mathematics, not Lean theorems.

### Completed checks

The 47 new targeted tests passed in 5.21s. The full Python suite passed
**618 tests in 238.67s**. All explicit non-search artifact/certificate
targets passed, including `matsumoto-zero-sector`, followed by the
**3,017-job Lean build**. Lean does not formalize the new groupoid
realization, valuation argument or geometric section theorem.
The actual framed source relation F=t_delta+ t_delta- was also checked
directly in the new groupoid action, not just after capping.

An initial test fixture expected -1 for the first displayed difference
coefficient; both implementations instead gave 5. The fixture was
corrected to that exact value, which is a unit modulo three. The full
checked difference also has coefficient 1 at row-14, input-a1; this is
what permits every odd prime in the theorem. No finite table is being
used in place of the all-parameter proof.

The publication archive/manifest and the older dirty nested Git worktree
were unchanged. No public release or correspondence occurred.
