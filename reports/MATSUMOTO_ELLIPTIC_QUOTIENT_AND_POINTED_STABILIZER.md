# Peripheral geometry and the full one-section Matsumoto stabilizer

**Subsequent centralizer corollary:** the
[section-marking rigidity audit](MATSUMOTO_MARKED_CENTRALIZER_RIGIDITY.md#why-the-one-pointed-centralizer-is-also-trivial)
combines this report's full point-push normalizer with forgetful
injectivity on the centralizer. It proves that the entire one-pointed
factor centralizer is trivial, and the one-boundary factor centralizer
is exactly its boundary twist. This does not say that point pushes
centralize the factors or classify arbitrary two-section gluings.

**Later full stabilizer theorem:** the
[marked-centralizer proof](MATSUMOTO_FULL_TWO_BOUNDARY_STABILIZER.md)
now determines the full two-boundary stabilizer as the braid stabilizer
times boundary twists. This is NOT the unrestricted preimage of the
closed stabilizer; the nonsymmetric counterexamples below still apply.

**Subsequent two-boundary resolution:** the
[boundary-homology obstruction](MATSUMOTO_TWO_SECTION_OBSTRUCTION.md)
answers Section 8's proposed full-kernel inclusion negatively. Certain
second-boundary pushes enlarge the finite monodromy image from order 8
to order 32, distinguishing two-section data while retaining exactly
the same one-section fibration. The one-section theorems below are
unchanged; the nonsymmetric two-boundary extension is not valid.

Date: 2026-10-20. Status: ordinary source-dependent proofs with independent
exact word/action checks; specialist review remains outstanding. Claim level
`exact_external`, not a complete Lean formalization or a novelty assertion.
The frozen publication snapshot is not changed by this research report.

## 1. Results and the precise groups

Retain F=(a,B_1,b,c)^2, j=aB_1bc=Delta_6, z=j^2, the closed factor
group H, and its full closed pure-Hurwitz stabilizer M=N_G(H), G=Gamma_2.
The [previous theorem](MATSUMOTO_CAPPING_KERNEL_STABILIZER.md) proves

$$
\widetilde A=N_{B_6}(\widetilde H)=q^{-1}(M),\qquad
\ker(q)\subset\widetilde A,
\qquad q:B_6\longrightarrow G.
$$

Distinguish Gamma_(2,1), with one marked point, from Gamma_2^1, with
one pointwise-fixed boundary circle. Let ell_p and ell_1 be the maps from
the six-branched-disk cover after capping respectively both boundaries
and retaining one center, or only the other boundary. Let F_p,F_1 be the
images of the fixed tuple, H_p,H_1 their factor groups, and A_p,A_1 their
**full** pure-Hurwitz stabilizers in these groups.

> **Theorem A.** Both ell_p:B_6->Gamma_(2,1) and
> ell_1:B_6->Gamma_2^1 are surjective. For *=p,1, if f_* forgets the
> point or caps the last boundary and forgets its center, then
>
> $$
> A_*=N_{\Gamma_*}(H_*)=f_*^{-1}(M).
> $$
>
> In particular the whole one-point Birman kernel, and the whole framed
> one-boundary capping kernel, consists of pure-Hurwitz stabilizers of
> the corresponding fixed tuple.

This removes the braid-image qualification for **one** marked point or
**one** boundary. It does not assert that B_6 is the full two-boundary
group. The two-boundary result remains restricted to the specified braid
family, exactly as before.

The comparison maps also have explicit source kernels. With R=1234554321,

$$
\ker\ell_1=\langle\!\langle R^2z^{-1}\rangle\!\rangle_{B_6},
\qquad
\ker\ell_p=\langle\!\langle z,R^2\rangle\!\rangle_{B_6}.
$$

Thus the usual Artin presentation of B_6 becomes the full one-boundary
presentation by adjoining R^2=z, and the full one-pointed presentation
by adjoining R^2=z=1. This structural consequence is not claimed as a
new mapping-class-group presentation.

> **Theorem B.** With explicit peripheral marking and source-compatible
> actions, the kernel F_4 in the previous quotient is the fundamental
> group of the elliptic quotient torus with three punctures. Filling its
> three actual peripheral classes gives
>
> $$
> \widetilde A/\widetilde H\cong
> \pi_1(T\setminus\overline{\mathcal W})\rtimes SL(2,\mathbb Z),
> \qquad
> A_p/H_p\cong A_1/H_1\cong\mathbb Z^2\rtimes SL(2,\mathbb Z).
> $$
>
> The latter action is the standard integral linear action, not just an
> abstract isomorphism of the kernel with a rank-two abelian group.

Here T=Sigma_2/J is the retained elliptic-involution quotient, and
overline(W) consists of the three images of the six hyperelliptic fixed
points, paired by J. Markings and basepoint paths are choices throughout;
no canonical universal-elliptic-family or configuration-space identification
is asserted.

## 2. Exact peripheral marking, rather than rank recognition

The previous based-sphere coinvariant is

$$
Q=\langle X,Y,t\mid t^2=1\rangle
 =\langle X,Y,Z\mid(XYZ)^2=1\rangle,
\qquad Z=Y^{-1}X^{-1}t.
$$

Give all X,Y,Z,t odd parity. The even group K has free basis

$$
f_1=X^2,\quad f_2=XY,\quad f_3=YX^{-1},\quad f_4=tX^{-1}.
$$

Geometrically Q is a sphere with three punctures and one order-two cone.
The index-two cover is torsion-free, has Euler characteristic -3, and has
one preimage of each odd peripheral puncture. It is therefore an oriented
genus-one surface with three punctures. The actual positive peripheral
words, not merely three guessed homology classes, are

$$
\mu_1=f_1,\qquad\mu_2=f_3f_2,\qquad
\mu_3=f_2^{-1}f_4f_3^{-1}f_1^{-1}f_4^{-1}.
$$

Put h_1=f_1f_3, h_2=f_4. Direct free reduction gives

$$
\mu_1\mu_2\mu_3=[h_1,h_2].
$$

The tuple (h_1,h_2,mu_1,mu_2) is an **actual free basis**: its inverse is

$$
f_1=\mu_1,\quad f_2=h_1^{-1}\mu_1\mu_2,\quad
f_3=\mu_1^{-1}h_1,\quad f_4=h_2.
$$

Both substitutions are checked in both directions. In this marking
mu_3=mu_2^-1 mu_1^-1 [h_1,h_2]. Killing all three peripherals leaves
exactly the presentation <h_1,h_2 | [h_1,h_2]=1>. Thus the quotient
really is Z^2, before using any exponent vectors. This is the reason
later coordinates decide equality in the filled quotient.

### Matching the actual elliptic quotient

The based sphere P=pi_1(S^2 minus six points,infinity)=F_5 has the
order-two action of the half-product j, since j^2=z acts trivially there.
Write j_bar for this order-two based action, not the infinite-order raw
braid. The orbifold group P semidirect C_2(j_bar) describes the quotient of that
six-punctured sphere by the induced half-turn: three punctures and two
order-two cones. Choose the cone over infinity to be j_bar. Killing it gives
Q=P/<<j_*(gamma)gamma^-1>>. This is the previously proved literal map

$$
\psi(x_1)=X,\quad\psi(x_2)=Y,\quad\psi(x_3)=Z,
\quad\psi(x_4)=tZt,\quad\psi(x_5)=XYX^{-1},\quad\psi(x_6)=X.
$$

The hyperelliptic covering character sends the meridians to odd parity
and j to even parity. Its even cover before killing the cone is the
elliptic quotient orbifold, with its two J-branch values still marked as
cones. Normal closure in the whole orbifold group kills both lifts of
the cone over infinity, hence passes to the **ordinary underlying**
elliptic quotient T. The other cone has odd character and becomes an
ordinary point upstairs. The three punctures remain. This gives the
identified K=pi_1(T minus overline(W)), with the displayed meridian map.
No figure-only curve matching is used.

The six source puncture squares x_i^2 map to positive K-conjugates of
mu_1,mu_2,mu_3,mu_3,mu_2,mu_1 respectively. The audit checks all six
conjugacies explicitly, in addition to their vanishing after filling.

## 3. The actual SL(2,Z) action and its filling

For p=15 and q_0=24 the source-derived action on X,Y,Z is precisely
the three-strand Artin action:

$$
p:(X,Y,Z)\mapsto(XYX^{-1},X,Z),\qquad
q_0:(X,Y,Z)\mapsto(X,YZY^{-1},Y).
$$

It positively permutes the three peripheral conjugacy classes by
(12),(23). In the f basis the exact action is

$$
\begin{array}{c|cccc}
 &f_1&f_2&f_3&f_4\\\hline
p&f_2f_3&f_2&f_1f_2^{-1}&f_4f_1f_2^{-1}\\
q_0&f_1&f_4f_3^{-1}&f_1^{-1}f_4^{-1}f_2^{-1}&f_4.
\end{array}
$$

Conjugation by t on K is the deck action. Direct substitution gives
(pq_0)^3=Ad_t on K, hence sixth power identity; the braid relation is
also exact on K. Positive conjugacy witnesses are supplied for all nine
peripheral images under p,q_0 and the deck action.

In the **proved group quotient** after filling, the f vectors in the
(h_1,h_2) basis are (0,0),(-1,0),(1,0),(0,1). Consequently

$$
p\mapsto\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
q_0\mapsto\begin{pmatrix}1&0\\-1&1\end{pmatrix},\qquad
\operatorname{Ad}_t\mapsto-I.
$$

These are the same section-generator matrices as the retained closed
lambda map. The actual pointed generator actions are also checked to
intertwine Lambda with these matrices on all four cover generators.
The section exists already before filling because the raw
relation (pq_0)^6=cjcj^-1 lies in the factor group. Filling therefore
passes the earlier semidirect product to the stated integral affine
group Z^2 semidirect SL(2,Z). This is a stabilizer/factor-group quotient,
not a claim about a new moduli space or an invariant separating fibrations.

## 4. Surjectivity onto the full one-pointed group

Here is the missing group-level gate in the earlier pointed report.
Put R=1234554321 and, for 2<=i<=5, let

$$
m_i=\sigma_{i-1}^{-1}\cdots\sigma_1^{-1},\qquad
\tau_i=(m_iRm_i^{-1})R^{-1}.
$$

Their based sphere actions are Inn(x_i x_1^-1), with even inner loops,
so all four braids lie in the closed capping kernel. In the cover basis
a_i=x_i x_6, capping the other boundary gives

$$
a_5=a_1^{-1}a_2a_3^{-1}a_4,\qquad
B=a_1a_2^{-1}a_3a_4^{-1}a_1^{-1}a_2a_3^{-1}a_4.
$$

B is the remaining boundary word; killing B gives the closed surface
group Pi. The exact pushing loops are

$$
v_1=a_2a_1^{-1},\quad v_2=a_3a_1^{-1},\quad v_3=a_4a_1^{-1},\quad
v_4=a_1^{-1}a_2a_3^{-1}a_4a_1^{-1}.
$$

They are checked against **all four** induced generator images modulo
B, using an independently implemented six-cone Artin action and explicit
relator reductions. The sign convention is the inner-conjugator
convention, not an unstated opposite convention for geometric pushes.

They freely generate even before killing B. Indeed put
A=v_1v_2^-1v_3v_4^-1. Then

$$
a_1=A,\quad a_2=v_1A,\quad a_3=v_2A,\quad a_4=v_3A.
$$

These substitutions and their inverses hold exactly in F_4. In
particular the v_i generate Pi; a determinant-one calculation alone
would not have proved that.

Now use the ordinary Birman exact sequence
1->Pi->Gamma_(2,1)->Gamma_2->1. The chain map B_6->Gamma_2 is onto,
and the four displayed kernel elements generate the entire Pi kernel.
Thus ell_p is onto. The boundary-capping sequence has kernel generated
by t_delta, and ell_1(z)=t_delta. Surjectivity onto Gamma_(2,1), together
with this explicit central generator, proves ell_1 onto Gamma_2^1.

This is the **six-branch, two-boundary cover followed by capping one
boundary**, not the standard five-branch B_5 injection into Gamma_2^1.
There is no conflict with the symmetric-subgroup properness theorem for
that other cover, nor any surjectivity conclusion for Gamma_2^2.

### The exact single-cap kernel and its pants interpretation

There is a literal raw braid identity

$$
R^2=z^2(2345)^{-10}.
$$

It is checked by two faithful six-strand Artin implementations. Let gamma
bound the regular neighborhood of the four-chain 2,3,4,5. The even-chain
relation gives t_gamma=(2345)^10. Its complementary subsurface is the
pair of pants with the two original boundaries delta_+,delta_-: downstairs
it is the annulus outside the disk containing the last five branch points,
with one remaining branch point. Thus

$$
h:=R^2z^{-1}=t_{\delta_+}t_{\delta_-}t_\gamma^{-1}.
$$

This is a standard boundary-pushing/framing multitwist, not a new
section invariant. Capping delta_- makes gamma isotopic to delta_+,
so h becomes identity. It is not identity or central in raw B_6: its
exponent is -10, whereas the braid center has exponents in 30Z. In the
faithful boundary-cover image it is not a pure boundary multitwist either,
since that would centralize the entire braid image. In the old quotient
K its class is mu_1: its based inner loop is x_1^2. The other peripheral
classes are transported by the displayed p,q_0 actions.

The positive unit of boundary framing is also checked in **Aut(F_4)**,
not only its outer quotient: both z and R^2 act as Inn(B), where B is
the remaining positive boundary word. They are not the identity
automorphism; both become identity in the marked-point outer action.
This rules out losing a nonzero or multiple framing exponent.

Here is the all-word kernel proof. Put J_h=<<h>> in B_6 and
L=ker(ell_p). The even cover description gives Pi=P_even/C, where C
is the normal closure of all six puncture squares x_i^2. For 1<=i<=6,
the actual conjugate m_i h m_i^-1 has inner loop x_i^2 (with m_1=1
and x_6=(x_1...x_5)^-1). Since J_h is normal and N maps onto P_even,
its inner-loop image is normal in P_even and contains these six normal
generators. Conversely J_h lies in L. Hence gamma(J_h)=C. The missing
kernel of gamma is <z>, so

$$
L=J_h\langle z\rangle.
$$

Now B_6/J_h maps onto Gamma_2^1. Its kernel over Gamma_(2,1) is central
cyclic, generated by z. That generator maps to the infinite-order positive
boundary twist in Gamma_2^1, so no nonidentity element of this cyclic
kernel can disappear. The surjection is therefore injective. This proves
the two explicit kernel formulas and presentations above, without a
bounded normal-closure search or an assumed homological generating claim.

The peripheral loops being filled are auxiliary elliptic-quotient loops,
not Dehn twists around three extra sections. The pants formula identifies
one of their actual braid representatives and explains why forgetting
the second boundary kills it. It does not identify the full Birman kernel
of the **entire** two-boundary group with its braid-model intersection.

## 5. Full stabilizers and the exact factor-kernel intersection

For either surjective ell_*, if g lies over M, lift g to a braid b.
Then q(b) is in M, hence b is in the earlier raw stabilizer. Therefore
g stabilizes F_*. Conversely a pure-Hurwitz stabilizer normalizes its
factor group, whose closed image must normalize H. These inclusions give
exactly Theorem A, including the full normalizer assertion.

For Theorem B's filled quotient, let C be the normal closure in P_even
of the six puncture loops x_i^2. The cover description gives
Pi=P_even/C. Let D be the normal closure of the three mu_i in K.
The literal source peripheral images above show psi(C)=D: the image is
normal because psi:P_even->K is onto, contains all three mu_i, and its
six normal generators are positive conjugates of them. We have the
commuting diagram of actual group quotients

```text
 P_even = pi1(Sigma_2 minus W)  ----psi---->  K = pi1(T minus Wbar)
                | fill six punctures                | fill three punctures
                v                                   v
        Pi = pi1(Sigma_2)        --Lambda-->      pi1(T) = Z^2.
```

The previous theorem proved gamma(H_tilde intersect ker(q))=ker(psi),
not merely containment. Consequently

$$
H_p\cap\operatorname{Push}(\Pi)
=\operatorname{Push}(\ker\Lambda).
$$

For example, psi^-1(D)=C ker(psi) follows directly by lifting an element
of D through C, and proves equality in this intersection, not just a
necessary coordinate test. The point-push kernel is therefore reduced
modulo the factor group to Pi/ker(Lambda)=Z^2. Equivalently the image of
ker(ell_p) in the old K quotient is D, so A_p/H_p is the filling of
A_tilde/H_tilde, giving the affine quotient with the matrices above.
The extra kernel from Gamma_2^1 to Gamma_(2,1) is already in H_1 since
t_delta=prod(F_1). Thus A_1/H_1 has the same quotient.

In the cover a basis, Lambda has vectors
(0,0),(1,0),(1,1),(-1,1). These are the previously verified vanishing
quotient vectors (0,0),(1,0),(0,1),(-2,1) after the integral change
T=[[1,1],[0,1]]. This is a coordinate consistency check after the
group quotient proof, not a replacement for that proof.

Using the [retained closed identity](MATSUMOTO_CLOSED_NORMALIZER.md)
M intersect I_2=H intersect I_2,
Theorem A also computes the former pointed Torelli target:

$$
A_p\cap\mathcal I_{2,1}
=\operatorname{Forget}^{-1}(H\cap\mathcal I_2),\qquad
(A_p\cap\mathcal I_{2,1})/(H_p\cap\mathcal I_{2,1})\cong\mathbb Z^2.
$$

Thus the full surface point-pushing kernel is in the stabilizer, although
only ker(Lambda) is in its smaller factor group. The older candidate
[R,1] is one instance, not a remaining obstruction.

## 6. What this improves geometrically

For arbitrary conjugators phi,eta in the **full** Gamma_2^1 whose capped
images lie in S, the previous closed full-S fingerprint classifies
F_1 F_1^phi versus F_1 F_1^eta. Necessity caps an equivalence. For
sufficiency lift phi,eta through the now-proved surjective braid map
and use the retained two-boundary braid-family theorem, then cap the
other boundary. The two words have boundary product t_delta^2 and the
specified section has square -2. The external sectioned-monodromy
correspondence therefore gives isomorphisms preserving that section and
both base/fiber orientations. The marked-point statement is separate
and does not by itself retain the framing exponent.

In particular changing the one-section gluing by **any** point push,
or any framed one-boundary kernel element, cannot create a new class
of these conjugated F blocks. Searching more such pushes for a new
one-section obstruction is therefore the wrong direction. This does
not classify arbitrary factor-by-factor lifts or arbitrary sections on
the same four-manifold. No new unstabilized smooth-total-space comparison
or arbitrary ambient neck statement follows.

## 7. Verification and source boundary

Run `make matsumoto-peripheral`. The generated
[finite audit](../search/matsumoto_peripheral.json) is independently
checked by [the stdlib tuple checker](../scripts/verify_matsumoto_peripheral.py),
which imports no producer or project model and does not use flipper.
It verifies two actual free-basis inverse pairs; nine action-peripheral
and six source-peripheral positive conjugacies; the braid, deck and
filling relations; four exact pointed-inner actions; both lifted
boundary words; and the change of filled coordinates. Version
`matsumoto-elliptic-marking/v2` additionally fixes the four-chain identity,
checks positive boundary framing in Aut(F_4), and supplies the six actual
conjugates realizing all puncture-square normal generators. These fixed
word equalities are not elementary Hurwitz logs; their all-kernel
consequence uses the ordinary argument above.

It does **not** formally prove the covering interpretation, the Birman
exact sequences, the all-group stabilizer deduction or the geometric
correspondence. Those are ordinary proofs above using these inputs:

- The retained closed H/M description and positive raw capping-kernel
  theorem, with their existing source locks and generation certificate.
- Bestvina--Bux--Margalit, [Theorem 6.3](https://margalit.droppages.net/papers/cdi.pdf):
  the ordinary Birman exact sequence. The boundary-capping sequence is
  the standard collar-rotation extension: capping retains the center,
  and winding the collar is precisely the central boundary twist.
- Ghaswala--McLeay, [Theorems 1.1, 1.2 and 2.2](https://arxiv.org/pdf/1804.10609v2):
  the boundary-cover model and the necessity of distinguishing its
  symmetric subgroup from the whole two-boundary group.
- The retained Dehn--Nielsen--Baer interpretation of the
  [pointed outer-action model](../src/huang_hurwitz/pointed_outer.py),
  and [Baykur--Hayano](https://arxiv.org/abs/1504.03051) for the specified
  sectioned monodromy correspondence.

No novelty assessment is needed for this conclusion: it resolves a
previously open category/lift issue in this investigation and identifies
exactly which section-splicing searches cannot help. The publication
snapshot remains at its separately verified scope.

### Completed regression, 2026-10-20 at 14:47 UTC

All 49 new targeted tests passed in 0.91s, including malformed registry,
peripheral, marking, framing, matrix, action and normal-generator controls.
The initial full regression passed 543 tests; after adding the exact
single-cap kernel controls the final full suite passed **551 tests in
234.90s**. Every explicit non-search artifact/certificate target passed;
the final peripheral, capping-kernel and full-S targets were rerun with
the complete **3,017-job Lean build**, all successfully. The existing Lean
project does not formalize these new geometric/group-extension arguments.

Affected local Markdown links passed. The separately verified publication
snapshot's 79-file manifest and ZIP SHA-256 remain unchanged:
`b97baf1cbdca6ff49f66310a4b7675e4af26f60cb3fbf4ba3eb557563286654c`.
No remote writes, correspondence or novelty assessment occurred.

## 8. The next precise geometric gate

Let A_2 be the full stabilizer in Gamma_2^2, not just its symmetric braid
image, and let kappa cap only delta_-. The proved braid surjectivity and
one-boundary stabilizer theorem give kappa(A_2)=A_1. Therefore

$$
A_2=(\operatorname{cap}_{\delta_+,\delta_-})^{-1}(M)
\quad\Longleftrightarrow\quad
\ker\kappa\subset A_2.
$$

This reduces the next issue to the full framed Birman kernel for the
second boundary. Source-lock its handle-push generators, retain their
action on both boundary basepoints, and test actual factor-group
normalization or a relative fundamental-groupoid obstruction before
attempting tuple transport. The single-cap normal closure proved above
is in B_6, not a claim that its pants relator generates this entire
full-group kernel. The auxiliary Q quotient is not automatically natural
under nonsymmetric mapping classes. More one-point push balls or more
central-charge computations cannot settle this next functoriality gate.
