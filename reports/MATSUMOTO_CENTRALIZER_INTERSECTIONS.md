# Source-factor intersections of marked elliptic centralizers

Date: 2026-10-21. Status: ordinary source-dependent proof
(`exact_external`), with independently recomputed exact source controls;
specialist review outstanding. The geometric argument is not formalized
in Lean. The GitHub publication snapshot is unchanged.

## 1. Statement and marking conventions

Follow-up: the [paired-twist theorem](MATSUMOTO_PAIRED_TWIST_RIGIDITY.md)
proves that this factor-centralizer is also self-commensurating and
gives exact common centralizers for distinct free-basis directions.
It leaves the arbitrary proper conjugate-intersection ranks open.

Use the [preceding centralizer theorem](MATSUMOTO_ELLIPTIC_FACTOR_CENTRALIZER.md).
Write a=B_0, b=B_2, c=(21)^6, j=aB_1bc=Delta_6 and
z=j^2=(12345)^6 in B_6, with right twists and x^g=gxg^-1.
Let H_tilde=<a,b,c,j>, and let H_hat=H_tilde/<z> retain BOTH labelled
cap centers. Its elliptic involution j_hat fixes precisely these two
points. Let C=C_{H_hat}(j_hat) and C_tilde=C_{H_tilde}(j).
These are centralizers INSIDE the factor groups, not inside the full
ambient stabilizer or mapping class group.

Put c'=jcj^-1=(45)^6 and u=cc'. For every nonzero integer n,

$$
\begin{array}{c|cc}
 x&C\cap x^nCx^{-n}&C_{\rm tilde}\cap x^nC_{\rm tilde}x^{-n}\\ \hline
 c&\langle\widehat u\rangle&\langle u,z\rangle\cong\mathbb Z^2\\
 a,B_1,b&1&\langle z\rangle .
\end{array}
\tag{1}
$$

The notation in each column means the corresponding image of x.
In particular C is self-normalizing but NOT malnormal. Its c-line
conjugates have the same cyclic pairwise intersection, whereas its
a-line conjugates have trivial pairwise intersections. This does not
give a presentation or a tree structure for the entire factor group.

After forgetting ONE mark, let H_p be the resulting one-pointed factor
group, j_p its elliptic involution, and C_p=C_{H_p}(j_p). For every
x in {a,B_1,b,c} and n!=0 there is instead a uniform formula

$$C_p\cap x_p^nC_px_p^{-n}
=\langle x_p(j_px_pj_p^{-1})\rangle\cong\mathbb Z.\tag{2}$$

The nonseparating intersections therefore enlarge from trivial to
cyclic when one mark is forgotten. These formulas concern factor-group
embeddings, not new inequivalent fibrations or section squares.

## 2. The exact lantern and its geometric support

Set a'=jaj^-1, m=(234)^4 and gamma=(2345)^10. Faithful raw Artin
calculation verifies the ORDERED identity

$$a a'\,\gamma=mz,\qquad a a'=m\,h,\quad h=z\gamma^{-1}.\tag{3}$$

The order a'a does not give the first identity. The standard
six-branched disk cover identifies m with T_{d_+}T_{d_-}, by the
odd three-chain relation, gamma with T_gamma by the even four-chain
relation, and z with T_{delta_+}T_{delta_-}. The corresponding disks
enclose respectively branch points 2,...,5; 2,...,6; and 1,...,6.
Their boundaries are nested/disjoint as required for a multitwist.

The middle four-branch disk lifts to a genus-one surface with two
boundary curves d_+,d_-. Its complement P in Sigma_2^2 has Euler
characteristic -2 and four boundary components d_+,d_-,delta_+,delta_-:
it is a four-holed sphere. Its boundary curves and gamma are distinct
essential or boundary classes in this two-boundary surface.

Margalit's lantern characterization, Theorem 1, applied to (3)
identifies a,a' as the two interior lantern curves filling P. In
particular their geometric intersection is 2 and algebraic intersection
is 0. The unique signed multitwist support identifies the four positive
boundary terms and the negative third interior term. This discharges
the support from an exact relation and the standard cover; no curve
equality is inferred from a figure. Independently, the raw controls
show that a commutes with each of 2,3,4.

Convention warning: Margalit uses LEFT twists. Inverting (3), and
therefore reversing the two-factor order, converts it to his convention.
The support and intersection conclusions are unchanged. His Lemma 1
is the signed-multitwist uniqueness input used below.

Source: Dan Margalit, [A lantern lemma](https://doi.org/10.2140/agt.2002.2.1179),
AGT 2 (2002), 1179-1195: Theorem 1 p.1180, conventions p.1182,
curve-slope argument p.1191, Lemma 1 p.1192, chain relations p.1194.
Local PDF: papers/margalit_2002_lantern_lemma.pdf, SHA-256
`d0974366460b80274644a2ebe03488d075762b797a8ccef13c14dd494372eb75`.

## 3. A common elementary reduction

For x'=jxj^-1, put j_n=x^njx^-n. Since j^2 is central,

$$j_nj^{-1}=x^n(x')^{-n}=:r_n,\qquad jr_nj^{-1}=r_n^{-1}.\tag{4}$$

Thus an element of C intersects its x^n-conjugate exactly when it
also centralizes r_n. The preceding theorem makes forgetting all marks
INJECTIVE on the pure ambient j-centralizer. Its closed factor-group
image is

$$N_0\times\langle J\rangle\subset
H^+=F(x_0,\ldots,x_4)\times C_2,
\quad N_0=\langle\!\langle c^2\rangle\!\rangle.$$

It also gives chi(a)=chi(B_1)=chi(b)=chi(c)=1. Therefore a common
centralizer element whose closed image preserves the x-curve has closed
image x^{2k}J^epsilon: in the closed group H=F(a,b,c) x C_2 the
centralizer of a primitive source factor x is <x,J>.

For x=c, r_n=c^n(c')^-n is a signed multitwist on two DISTINCT marked
curves. A centralizer preserves them separately: the nonzero exponents
n and -n prohibit exchanging them. Its closed image consequently lies
in <c,J>. The unique symmetric lift of c^{2k}J^epsilon is
u^k j_hat^epsilon. Since j_hat inverts the infinite-order r_n, epsilon
must vanish. Conversely u commutes with both j and r_n. This proves
the separating case of (1).

## 4. Nonseparating case: a complexity-one calculation

On P, r_n=a^n(a')^-n has curve-slope action, up to a simultaneous sign
change in both off-diagonal entries,

$$M_n=\begin{pmatrix}1+4n^2&2n\\2n&1\end{pmatrix},
\quad\det M_n=1,\quad\operatorname{tr}M_n=2+4n^2>2.\tag{5}$$

This is the four-holed-sphere slope representation, NOT genus-two
homology. It is Margalit's p.1191 calculation with arbitrary powers.
An invariant rational slope would give a rational eigenvalue; integrality
and determinant one force it to be +/-1, contradicting the trace.
The same holds for every positive power. Thus r_n has no periodic
essential interior curve and is pseudo-Anosov on this complexity-one
component. Its ambient canonical reduction system consists of the
essential boundary curves d_+,d_-; boundary framings are not additional
essential reduction curves. A commuting mapping class preserves this pair.

After forgetting both marks, P becomes an annulus. The two d-curves
become the closed a-curve, so the closed image of a common centralizer
lies in <a,J>. In the explicit F_4 quotient of H^+, the element a^2
maps to f_1^-1, of infinite order. The kernel N_0 therefore allows
only k=0 in a^{2k}J^epsilon. Injectivity on the elliptic centralizer
leaves only j_hat^epsilon; (4) excludes epsilon=1. This proves the
trivial intersection for a. The pure source normalizer symmetries
p=15 and q=24 fix j and carry a to B_1 and B_1 to b, proving the
other two cases without new curve encodings.

For the raw column of (1), project to the two-pointed group. The kernel
is <z>. A possible z-power commutator vanishes: a braid commutator has
exponent zero whereas exp(z)=30. Hence the preimage of C is precisely
C_tilde. Taking preimages of the already computed intersections gives
<u,z> or <z>. Independence of u,z follows from infinite order of
u_hat, and they commute, giving the asserted Z^2.

## 5. Why capping one mark changes the answer

The exact correction h in (3) satisfies

$$h=z\gamma^{-1}=R^2z^{-1},\qquad R=1234554321.\tag{6}$$

It is nonidentity and NONCENTRAL before capping. For example it does
not commute with j. Capping delta_- makes gamma isotopic to delta_+,
so h becomes identity, including the remaining boundary framing.
The independent control uses full Aut(F_4), not Out(F_4); z remains
nonidentity there. Thus a_p a'_p=m_p. Geometrically P becomes a pair
of pants, and a_p,a'_p become the two disjoint d-boundary classes.
They are still distinct with the remaining point marked, but become
isotopic after forgetting that last point. The separating pair c,c'
also remains distinct after the first cap.

Consequently every one-pointed r_n is now a signed multitwist on two
distinct curves. Repeating Section 3 forces the closed image of a
common centralizer into <x^2,J>. The one-pointed centralizer kernel
N_1=ker(F_5->Z^2) contains ALL four squared peripheral classes, not
just c^2. The unique symmetric lift of x^2 is x_p x'_p. Formula (4)
again removes the involution, proving (2).

This also resolves the earlier abstract witness k=h_1h_3 EXACTLY:

$$k=mz^{-1}.$$

Its F_4 quotient is f_1^-1, so m and k lie OUTSIDE the raw factor
group even though both centralize j and r_n. After capping, m_p lies
inside H_p as a_p a'_p. Confusing the full ambient centralizer with
the factor-group centralizer would incorrectly refute (1).

The geometric change is a marked-surface support/filling effect, not
a mere central ambiguity. Nevertheless m,k were already full Hurwitz
stabilizers. No new inequivalent fibration, self-intersection datum,
arbitrary two-block theorem or complete incidence graph follows here.

## 6. A general restriction, and a sharp failure of closed detection

There is also a statement for EVERY h in H_hat, without deciding its
intersection explicitly. If h is not in C, then C intersect hCh^-1 is
a free group of rank at most countable. Indeed C=F_infinity x <j_hat>
has a unique nonidentity torsion element. If j_hat belonged to the
intersection, h^-1 j_hat h would be that same unique torsion element
of C, forcing h in C. Projection from C to its free direct factor is
therefore injective on the intersection; Nielsen--Schreier applies.
For the raw groups the corresponding proper intersection is
F_r x <z>: it is a central extension of this free group by <z>, and
choosing lifts of a free basis splits that extension. No effective
rank calculation for arbitrary h is supplied.

Remarkably ALL these marked centralizers have the SAME closed image.
In the preceding notation N_0=<<c^2>> in the even subgroup of F_3.
It is normal in H^+, and also invariant under conjugation by c,
since c fixes c^2. As H is generated by H^+ and c, N_0 x <J> is
normal in the whole closed factor group H. Therefore

$$q(C)=q(hCh^{-1})=N_0\times\langle J\rangle
\quad\hbox{for every }h\in\widehat H.$$

For h=a the actual intersection is trivial by (1), although the
intersection of their closed images is the entire infinite-rank
group. The forgetful map is injective on EACH centralizer separately;
it does not preserve their intersections or identify their embeddings.
Thus the closed involution-centralizer recognition technique loses
exactly the incidence data needed here. This is an obstruction to
that method, not a counterexample to the closed classification.

## 7. Verification boundary

Run `make matsumoto-centralizer-intersections` and
`uv run pytest tests/test_matsumoto_centralizer_intersections.py`.
The fixed audit uses registry centralizer-intersection-controls/v1:
13 operations, eight nonzero-power controls, the ordered raw lantern
and its wrong-order negative control, the exact odd-chain witness,
full framed cap-one actions, p/q transports and an all-n polynomial
identity. It uses only stdlib and earlier independent tuple kernels;
no project/discovery group model is imported. It runs with `python -I -S`.
It is a recomputed fixed identity audit, not a new elementary-Hurwitz log.
Tests also cross-check the lantern with the separate project Artin model
and reject malformed/altered audits, including Boolean integer substitutions.

The infinite intersections still require ordinary geometry: the cover,
lantern characterization, canonical reduction systems and the prior
injective elliptic-centralizer/filling theorem. Finite source powers do
not establish those all-word assertions by sampling. The natural next
question is cycle/incidence geometry of these conjugate centralizers;
the present computations do not justify a tree or block-recovery claim.

Fresh verification completed with 147 targeted tests (1.19s) and
1,739 full Python tests (994.93s). Every explicitly selected non-search
artifact/certificate target passed, followed by the 3,017-job Lean build;
the original terminal handles 45998 and 34655 both returned exit zero.
Production script/test/JSON had frozen before these launches. The
25,847-byte fixed audit has SHA-256
`88ad0e3ba5cb0bf348aa7706397295536fecd46ff037d153a9c77872d1193c25`.
Neither Lean nor those finite checks formalize the geometric proof.
Historical extension-artifact checks do not restore the withdrawn
unstabilized total-space claim.

The subsequent [intrinsic involution/core theorem](MATSUMOTO_INTRINSIC_INVOLUTION_ORBIT.md)
uses the resulting incidence interpretation and the prior centralizer
description, with two separately inspected group-theoretic inputs.
