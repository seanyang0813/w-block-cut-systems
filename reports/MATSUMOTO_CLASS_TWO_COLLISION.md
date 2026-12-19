# The first Smith-blind pair has geometrically conjugate class-two subgroup images

Date: 2026-10-20. Ordinary source-dependent proof (`exact_external`),
with independently replayed exact representation and membership data.
Specialist review remains outstanding. This is **not** a Hurwitz
equivalence theorem for the original factorizations, or even for their
ordered tuples in the quotient. No complete Lean or novelty claim.

## 1. What is now settled

Let P=Q1, R=[Q1,Q2] be the calibrated actual boundary pushes and put

$$F_{a,b}=FF^{P^aR^b}.$$

All these tuples cap to the same one-section tuple. Write eta2 for the
actual two-boundary mapping class action in
Out(pi1(Sigma_2^2)/gamma3), using the rank-five free fiber group and
the old basis ai=xi*x6. By the
[mixed graph proof](MATSUMOTO_MIXED_SECTION_GRAPH.md), their complete
generated-subgroup images are

$$K_{a,b}=D_{a,b}\rtimes H,\qquad
D_{a,b}=\{a x+b\phi(x):x\in D_P\}.$$

H here is the **linear source image**; it is not the actual geometric
factor subgroup. With bases (p,q,w) of D_P and (u,v) of D_R,
phi(p)=u, phi(q)=v, phi(w)=-u+2v. Put D0=D_P and
D1={x+phi(x):x in D_P}.

The primitive inner lattice proved in the
[integral power calculation](MATSUMOTO_SECTION_PUSH_POWER_CLASSIFICATION.md)
makes Out(N), N=F5/gamma3, inject into the rational BCH outer-coordinate
group. Indeed a ratio with trivial rational coordinates is integral IA,
and the unit inner pivots force a rational inner representative to be
integral. Rational coordinates below therefore do not weaken the
integral subgroup-conjugacy conclusion; the geometric mapping class
group itself is not asserted faithful in this representation.

> **Theorem.** There is an explicit actual orientation-preserving mapping
> class g fixing both labelled boundary components such that
>
> $$\boxed{\eta_2(g)K_{1,0}\eta_2(g)^{-1}=K_{1,1}.}$$

This settles the complete class-two **generated-subgroup** conjugacy
question for the first Smith-blind pair positively, even with a
geometrically realized conjugator. It does not decide the original
Hurwitz-equivalence or sectioned-fibration problem.

The preceding [prescribed-transport parity theorem](MATSUMOTO_INTEGRAL_TRANSPORT_PARITY.md)
remains correct: no integral conjugator with its specified odd Q-power
linear part works. The new conjugator has a different linear part.
Thus that obstruction must not be promoted to an invariant of the
whole ambient normalizer.

## 2. The actual geometric word

Let G_i be the raw chain lifts, Q_i the calibrated boundary pushes,
and E_i the specified one-boundary extensions from the
[groupoid construction](MATSUMOTO_ZERO_SECTOR_SECTION_TOWER.md). Set

$$p_0=G_1G_5,\qquad q_0=G_2G_4.$$

For i=2,3,4,5, use the **extension**, not the raw lift, in

$$r_0=1234554321,\quad m_i=(i-1)^{-1}\cdots1^{-1},\quad
\tau_i=m_i r_0m_i^{-1}r_0^{-1},\qquad T_i=E(\tau_i).$$

Define, in the displayed order,

$$\begin{aligned}
h={}&[Q_1,Q_2]^6[Q_1,Q_3]^{-2}[Q_2,Q_3][Q_2,Q_4]^2
       T_2T_3T_4^{-2}T_5,\\
g_*={}&Q_1^3Q_2^{-4}Q_4^2p_0^{-4}q_0^{-1}
       (B_2^{-1}B_0^{-1})^2,\\
g={}&h g_*.
\end{aligned} \tag{1}$$

The B_i in (1) are the literal source chain words from F. Products act
rightmost first, and [a,b]=aba^-1b^-1. No factors of h are silently
commuted in the actual mapping class group. Each primitive in (1) is
an actual boundary-preserving mapping class with its inverse and arc
framing previously calibrated. Expanding (1) gives 225 signed geometric
primitives: five raw chain maps, four pushes and five extension maps.

In rational BCH outer coordinates eta2(g)=(L,S), where

$$L=\begin{pmatrix}
-1&1&3&-1&-1\\2&-1&-4&1&1\\-2&0&1&-1&1\\
2&1&1&1&-2\\-2&1&3&0&1
\end{pmatrix}. \tag{2}$$

S is given exactly in the linked artifact. It is the coordinate of
the actual word (1), not an arbitrarily chosen algebraic correction.
Its specific values are summarized by the three source displacements
below. No assertion that the full outer extension splits integrally is
used, nor that the known geometric IA controls generate its entire image.

## 3. Three exact checks and the short whole-subgroup proof

Let A0,A1,A2 be the source linear images of B0,B1,B2; the separating
factor has linear identity. Write d0=p+u, d1=q+v and d2=w-u+2v for
the integral basis of D1.

**Source normalization, in both directions.** Put
J=A0 A1 A2, kappa0=[J,A0], kappa2=[J,A2]. Direct matrix identities give

| Source | L A_i L^-1 | L^-1 A_i L |
|---|---|---|
| A0 | kappa0 A0 | kappa0^-1 A0 |
| A1 | kappa0^6 kappa2^3 A0^-1 A2 A0 | kappa2^-1 A2 |
| A2 | kappa0^-1 A0^-1 A2^-1 J^-1 | kappa0 kappa2^-2 A2^-1 J^-1 A0^-1 |

These are identities of the **linear images**, not mapping-class
identities. They prove LHL^-1=H without a completeness claim about any
normalizer search. All six words are independently multiplied and checked.

**Entire kernel transport.** For rho(L)T=(wedge^2 L)T L^-1 modulo inner
maps, exact identities give

$$\rho(L)(p,q,w)=(d0,d1,d2)
\begin{pmatrix}4&2&1\\-5&-2&-1\\2&1&1\end{pmatrix}. \tag{3}$$

The coefficient matrix has determinant one. Thus rho(L)D0=D1
integrally, not merely as rational spans or congruence images.

**Affine source membership.** The actual coordinate S in (2) satisfies

$$S-\rho(A0)S=0,\qquad
S-\rho(A1)S=-d0,\qquad
S-\rho(A2)S=-d1. \tag{4}$$

The cocycle identity extends (4) to every a in H, since D1 is an
integral H-module. It also extends to inverses. Therefore the conjugate
of any pure-linear source element lies in D1 semidirect H.

For completeness, in any affine semidirect product, a pair (L,S) with
LHL^-1=H and rho(L)D0=D1 conjugates D0 semidirect H to D1 semidirect H
if and only if S-rho(a)S belongs to D1 for every a in H. One containment
follows on the translation and source generators. For the reverse
containment, the conjugated translation subgroup already supplies all
of D1; canceling the displacement of each conjugated source element
then supplies every (a,0). Equations (3)--(4) prove the required
conditions, completing the theorem.

This is an ordinary whole-group argument from finite exact identities.
It does not enumerate either infinite subgroup and does not depend on
the discovery search finding every possible conjugator.

## 4. What the computation certifies

Run `make matsumoto-class-two-collision`. The
[artifact](../search/matsumoto_class_two_collision.json) hashes its four
prerequisite audits and records:

- the states of 14 actual geometric primitives and checked inverses;
- all 225 ordered representation compositions, with exact input/output
  states, positions and checker flags;
- six positive source-normalizer word replays, covering both directions;
- the full integral basis transport and its determinant-one inverse;
- all three integral affine-displacement memberships in (4).

The [independent checker](../scripts/verify_matsumoto_class_two_collision.py)
reconstructs the geometric primitives using standard-library tuple
groupoids, including boundary and arc data. It derives their quadratic
actions using all Magnus coefficients, rather than the producer's BCH
word scan. It replays the compositions, checks source words and solves
the affine memberships using independent exact elimination. It imports
neither the producer/model classes, NumPy nor SymPy.

The 225-step log is a **representation multiplication log**, not an
elementary-Hurwitz certificate and not a full-state free-groupoid replay
of all 225 global prefixes. Actual realizability comes from the exact
geometric primitives and their composition. The all-subgroup conclusion
uses the short proof in Section 3; no complete Lean formalization is claimed.

## 5. Why this changes the research direction

Any functorial further quotient of this class-two representation inherits
the conjugacy, with the image of the same actual g. Thus no finer
congruence modulus applied to this **generated-subgroup invariant** can
separate this pair. Increasing such a modulus is now a mathematically
excluded strategy, not just a computation that has not yet succeeded.

This does **not** prove conjugacy of the full geometric factor-generated
subgroups. Nor does it identify the ordered tuples, their Nielsen or
Hurwitz classes, the marked fibrations, arbitrary sections, or ambient
embeddings. Ordered-tuple information in this quotient may still differ.
The original F_(1,0) versus F_(1,1) equivalence problem remains open.

The subsequent [framed collision proof](MATSUMOTO_FRAMED_CLASS_TWO_COLLISION.md)
restores the based action, connecting arc and both boundary-framing
units, and certifies conjugacy by the same actual g there too. Its
actual-image kernel proof is distinct from the larger abstract truncated
centralizer. Thus those restored subgroup invariants also inherit the
collision. The next distinct gate is a higher surface-group quotient
or genuinely ordered-tuple information, not another congruence modulus.

Discovery was guided by finite mod-four/mod-eight overgroups and an
adapted affine Gamma(2) source calculation. Those prototypes do not enter
the verifier and are not treated as exhausted Hurwitz searches or a
complete geometric normalizer classification. The final positive
certificate removes any reliance on their completeness.

### Completed verification

All **37 new targeted tests** passed in 11.97s, including altered
geometric primitives, signed words, representation inputs/outputs,
positions, false checker flags, normalizer directions, module inverses,
affine memberships, unknown fields and booleans substituted for integers.
Both producer-side and independent checks reject the malformed data.

The full Python suite passed **809 tests in 315.09s**. All explicit
non-search artifact/certificate targets passed, including the new
`matsumoto-class-two-collision` target. The complete **3,017-job Lean
build** passed; it does not formalize this new subgroup/geometric-word
argument. Regenerating historical extension artifacts does not restore
the withdrawn total-space claim.

The artifact has 225 geometric-representation and 178 source-matrix
composition steps. Every step is independently checked, but none is
presented as a Hurwitz move. Relative links in the changed research
notes passed. The standalone publication manifest and ZIP hash are
unchanged; the older nested Git repository's complete dirty status is
also unchanged. No remote write, public release or correspondence occurred.
