# The absorbed pushes are a Weierstrass filling kernel

Date: 2026-10-21. Claim level `exact_external`: ordinary source-dependent
proof using the existing full stabilizer and marked covering maps, with
separate independent exact source controls. Specialist review of those
geometric inputs remains outstanding. This is not a Lean geometry theorem.

## 1. The subgroup that the untwisting decision detects

Retain the literal Matsumoto tuple F in Gamma_2^2, the full single-block
pure-Hurwitz stabilizer A_2, and kappa_-:Gamma_2^2 -> Gamma_2^1. Write

$$K=\ker\kappa_-=P\times\langle T_-\rangle,
\qquad P=\langle Q_1,Q_2,Q_3,Q_4\rangle=F_4,
\qquad L=A_2\cap P.$$

The exact source loop specifies the chosen free complement P; the second
factor is the primitive tangent-framing unit. By
[the full stabilizer theorem](MATSUMOTO_FULL_TWO_BOUNDARY_STABILIZER.md),
A_2=ell(A_tilde) x <T_->, where ell is the faithful B_6 cover map.
Let W be the six fixed points of the ACTUAL hyperelliptic deck swap on
the closed surface Sigma=Sigma_2, and put Pi=pi_1(Sigma).

**Theorem.** With the specified markings and basepoint paths,

$$\begin{aligned}
L&\cong C:=\ker\bigl(\pi_1(\Sigma\setminus W)\longrightarrow\Pi\bigr)
\cong F_{\aleph_0},\\
A_2\cap K&=L\times\langle T_-\rangle
\cong F_{\aleph_0}\times\mathbb Z. \tag{1}
\end{aligned}$$

Thus L is not finitely generated. Its embedding into P is nevertheless
NONNORMAL, as independently witnessed by P_B in L and
P_(h_1 B h_1^-1) outside L. C is normal in the DIFFERENT group
pi_1(Sigma minus W)=F_9. These assertions are compatible.

There is a useful integral module refinement:

$$C_{\rm ab}\cong\mathbb Z[\widetilde W]
\cong\mathbb Z[\Pi]^6, \tag{2}$$

where tilde(W) is the full preimage in the universal cover of Sigma.
The action is the deck/conjugation action from F_9/C=Pi. It transports
to L through the specified isomorphism; it is NOT a P/L group action.
Choosing lifts of the six points identifies the last displayed free
module. No canonical source-word basis without those choices is claimed.

In marked-surface language these are precisely the DECK-SYMMETRIC
Brunnian two-strand pushes: they commute with the actual deck involution
and become identity on deleting either marked point. Symmetry makes
one deletion condition imply the other. Arbitrary Brunnian pushes need
not be symmetric and need not be absorbed.

By the [complete untwisting criterion](MATSUMOTO_NO_FINITE_SECTION_CUTOFF.md),
L is exactly the set of unframed source words for which FF^(P_w) is
generalized-Hurwitz equivalent to FF. Infinite rank here describes
symmetries/absorptions, not infinitely many inequivalent fibrations.

More precisely, identify P with the marked point-pushing group, and let
T=ker(P->Pi), the Brunnian subgroup. The actual deck conjugation acts
as an involution on T (not on all P), and L=Fix_D(T). This is an exact
description of the embedding, not an assertion here that L is a free
factor of T.

Subsequent refinement: the
[arbitrary-rank involution argument](MATSUMOTO_BRUNNIAN_FREE_FACTOR.md)
now proves that L IS a free factor of T, with malnormality there and
root closure even in P. It does not make L a free factor or a malnormal
subgroup of P, or provide a computed infinite basis.

## 2. The capping diagram and its primitive central unit

Let q:B_6 -> Gamma_2 cap both boundaries and forget their centers,
N=ker(q), ell_1= kappa_- ell, and J=ker(ell_1). Write z=(12345)^6.
The previous source-locked kernel theorem gives

$$1\to\langle z\rangle\to N\xrightarrow{\gamma}F_9\to1,
\qquad F_9=F(x_1,\ldots,x_5)^{\rm even}.$$

The parity map sends every sphere meridian to one modulo two. The
unbranched two-sheeted cover of the six-punctured sphere is Sigma minus
W, so this even group is its fundamental group. The full symmetric
Birman kernel allowing the two labels to swap is F_5; fixing both
labels selects its even subgroup F_9. The marked covering inputs are
[Brendle--Margalit, Theorems 2.3 and 3.2](https://arxiv.org/pdf/1110.1397v1).

After forgetting only p_-, an even loop pushes p_+ along its closed
lift. Filling W is therefore the map phi:F_9 -> Pi. This is nonabelian
point pushing, not merely its homology. The finite check below verifies
its coordinate formula on ALL nine free generators.

Let E=ker(Gamma_2^1 -> Gamma_2), the framed one-point pushing group.
It is the usual unit-tangent-bundle group, not the two-boundary K above.
The diagram is

```text
1 ──→ J ──→ N ──ell_1──→ E ──→ 1
      │     │ gamma       │ forget framing
      │ ≅   │             │
1 ──→ C ──→ F_9 ──phi───→ Pi ──→ 1
```

Both middle/right vertical kernels are infinite cyclic, and z maps
to the POSITIVE PRIMITIVE remaining-boundary twist. The source check
is in Aut(F_4), not only Out(F_4): ell_1(z)=Inn_B. The
[single-cap kernel proof](MATSUMOTO_ELLIPTIC_QUOTIENT_AND_POINTED_STABILIZER.md)
also gives J=normal_closure_(B6)(R^2 z^-1), R=1234554321.

Here is an explicit proof of the left vertical isomorphism. J meets
<z> trivially, because ell_1(z) has infinite order. Hence gamma is
injective on J. If alpha belongs to C, lift it to n in N. Then
ell_1(n) is a pure boundary power T_+^j. Multiply n by z^-j to obtain
an element of J with the same gamma image. This proves gamma(J)=C.
No rational rank argument or unspecified central correction is used.

Finally, kappa_- on A_2=ell(A_tilde) x <T_-> is ell_1 on the first
factor. J is contained in N, hence in A_tilde by the positive braid
capping-kernel theorem. Therefore

$$A_2\cap K=\ell(J)\times\langle T_-\rangle.$$

On the other hand K=P x <T_-> and the central unit lies in A_2, so
A_2 intersect K=L x <T_->. Taking the SOURCE LOOP of ell(j) is an
isomorphism J -> L: a zero loop would put ell(j) in <T_->, whose
intersection with the braid image is trivial. Surjectivity follows
from the two decompositions. This proves the first identification in (1).

## 3. Why the rank is infinite, and the module has six generators

A downstairs square x_i^2 lifts to ONE primitive meridian about the
branch point upstairs (the local cover is u->u^2), not a doubled
meridian there. This matters for the integral lattice in (2).

Pull the punctured surface back to the universal cover H^2 -> Sigma.
The result is H^2 minus tilde(W), connected and with fundamental group
C. The removed set is countable, locally finite and infinite. An
exhaustion by disks and compatible paths to punctures gives a free
basis of positive meridians around its points, so C is free of countably
infinite rank. This is a covering-space proof, not an inference from
six observed words.

The oriented meridian classes form the basis of H_1(H^2 minus tilde(W)).
Equivalently, the relative homology sequence of the plane and its
punctured complement identifies H_1 with the direct sum of the local
oriented H_2 disk-pair groups. Deck transformations permute these
classes. There are exactly six free Pi-orbits, giving (2). This proves
the integral module, not only a vector-space rank.

The extension 1->C->F_9->Pi->1 does NOT split: a section would embed
the closed surface group Pi into a free group, contrary to the subgroup
theorem for free groups (Pi has H_2=Z). This does not conflict with the
separate split tangent-framing product for K.

## 4. A finite presentation verifies the actual filling map

With x_6=(x_1...x_5)^-1, use the nine Schreier generators

$$s_0=x_1^2,\qquad A_i=x_i x_1^{-1},\quad B_i=x_1x_i
\quad(2\le i\le5).$$

The six peripheral relators are x_i^2 for 1<=i<=6, written in this
basis. The first five eliminate s_0 and set B_i=A_i^-1. The sixth
becomes, in the four-letter order (A_2,A_3,A_4,A_5),

$$r=(4,-3,2,-1,-4,3,-2,1).$$

Their actual closed surface loops have representatives

$$v_1=h_2h_1^{-1},\quad v_2=h_3h_1^{-1},\quad
v_3=h_4h_1^{-1},\quad v_4=h_1^{-1}h_2h_3^{-1}h_4h_1^{-1}.$$

These four words form an EXACT free basis before imposing the surface
relator; both substitution inverses are checked. Substitution takes r
to exactly B^-1, where
B=h_1 h_2^-1 h_3 h_4^-1 h_1^-1 h_2 h_3^-1 h_4. Thus killing all six
peripherals gives precisely Pi, not only its abelianization.

Consequently the six peripherals normally generate C in F_9. Their
framing-corrected lifts normally generate J in N. They do NOT form a
finite group basis of C, J or L, and arbitrary P-conjugation is not
an allowed way to propagate membership in L.

### The framed filling recovers the Euler number, not a lost central power

Choose the nine actual braid lifts of the displayed Schreier basis,
as in the artifact. They split N as F_9 x <z>. Let r_i be the six
Schreier peripheral words, and H_i=m_i(R^2 z^-1)m_i^-1. In these lifts,

$$H_i=r_i z^{-1}\ (1\le i\le5),\qquad H_6=r_6 z^3.$$

For i<=5 these are direct word cancellations. For i=6 the based sphere
actions agree, hence the difference is a central z-power; its exponent
sum is 90 and exp(z)=30. All six equalities were also independently
replayed in the full based-and-arc action as a read-only source control.
This derivation is ordinary mathematics, not an additional Hurwitz log.

In N/J the first five relations set s_0=z and B_i=A_i^-1 z. The sixth
Schreier word is (-9,-4,-7,-2,-1,-5,-8,-3,-6), so it becomes r z^-5.
The remaining H_6 relation is consequently r=z^2. After the exact basis
change r=B^-1, this gives the framed presentation

$$E\cong\langle h_1,h_2,h_3,h_4,z\mid
z\text{ central},\ B=z^{-2}\rangle.$$

This is the standard unit-tangent-bundle Euler number -2 in the source
conventions. In particular E_ab=Z^4 plus Z/2, while the boundary unit z
itself still has INFINITE order in E. Abelianization torsion is not the
order of the boundary twist.

## 5. Six explicit absorbed source words, with their framing retained

Put h=R^2 z^-1 and m_i=sigma_(i-1)^-1...sigma_1^-1, with m_1=1.
For the unchanged connecting arc and the specified source Q_i,

$$\ell(m_i h m_i^{-1})
=P_{\,k_i B^{-1} k_i^{-1}}\,T_-^{-2},\qquad 1\le i\le6. \tag{3}$$

The source-word table is

| i | k_i in the handle/source alphabet |
|---|---|
| 1 | (-4,3,-2) |
| 2 | (-4,3,-2,1,-2) |
| 3 | (-4,3,-2,1,-3) |
| 4 | (-4,3,-2,1,-4) |
| 5 | (-4,3,-2,1,-4,3,-2,1) |
| 6 | (-4,3,-2,1) |

Every identity in (3) is checked in the FULL based/inverse-based/arc
action; its first capping is literally identity. The downstairs based
sphere action is independently Inn_(x_i^2), so the geometric peripheral
has not been identified merely from an upstairs closed equality.

There is also a direct disk-twist interpretation. The already verified
four-chain relation gives h=T_+ T_- t_gamma^-1, where gamma cuts off
the pair of pants containing both original boundaries. After capping
but retaining the centers, h is the NEGATIVE Dehn twist around the
boundary of a disk containing both marks. This curve is deck-symmetric;
the raw braid transports m_i preserve that symmetry. Thus the peripheral
generators are symmetric two-point disk twists, with their central
framing correction restored before capping. No curve equality has been
inferred from a drawing or from homology.

The source-loop projections of N-conjugates of these six lifts generate
L. Conjugation by N is different from arbitrary inner conjugation in
P. The latter would contradict the known nonnormality control.

The coefficient -2 also has a direct source interpretation. Capping
the FIRST boundary, with basepoint transported to the second, sends
P_B to T_-^-2. In full groupoid coordinates that based action is
Inn_(a) A, a=c^-1; setting p=1 gives exactly Inn_(B^-2) on all four
generators. The positive T_- unit similarly gives Inn_B. Thus (3)
retains the tangent-framing correction, not a new section-square datum.
Changing the split framed lifts Q_i by central powers does not alter
P_B, because B has zero exponent sum in every source generator.

## 6. Why this is not the whole relative-homology kernel

The alternating-meridian map epsilon from the cited paper has
epsilon(s_0)=0, epsilon(A_i)=e_i-e_1 and epsilon(B_i)=e_1-e_i.
Since the v_i are a free basis before closing, epsilon is the
abelianization of phi followed by an injective coordinate change.
It follows that

$$C\subsetneq\ker\epsilon=\phi^{-1}([\Pi,\Pi]),\qquad
(\ker\epsilon)/C\cong[\Pi,\Pi]. \tag{4}$$

For strictness, [A_2,A_3] has epsilon zero but maps to the nontrivial
closed loop [v_1,v_2]. The two corresponding generators form a free
pair in the displayed one-relator surface presentation. This negative
control is independently replayed. Thus the larger published homological
kernel cannot simply be substituted for the absorbed-source subgroup.

This description is also different from the older elliptic quotient
F_4=pi_1(torus minus three points). Here F_9 is the punctured GENUS-TWO
cover before filling the six fixed points, and L is a SOURCE intersection,
not that quotient.

## 7. Verification boundary and consequence

```bash
make matsumoto-absorbed-push
uv run pytest tests/test_matsumoto_absorbed_push.py
```

The 18 registered controls check all nine forgetting generators against
both the based sphere action and the actual marked action, six exact
framed source identities, nonabelian filling elimination, the primitive
central unit, and a homology-only negative. The stdlib independent replay
uses tuple groupoid and Schreier-edge arithmetic, not the producer's
project models. Malformed states and strengthened scope claims are hard
errors. No elementary Hurwitz path is emitted by this artifact.

All 52 new targeted tests passed (2.77s). The registered artifact is
119,731 bytes, SHA-256
`d1e7dfc7a200582b2ca2703442e7dc1b3940c27d01468fa24c4b08ed722ac145`.

Final broad verification passed: 1,516 Python tests (976.96s), every
explicit non-search deterministic artifact target, and the full
Huang/HuangTest Lean build (3,017 jobs). The independent checker also
passed under `uv run python -I -S scripts/verify_matsumoto_absorbed_push.py`,
with site packages disabled. No production code or fixed JSON changed
after the broad jobs started. This does not formalize the covering,
module or geometric arguments, and historical extension-artifact checks
do not restore the withdrawn smooth total-space claim.

The curated publication manifest still passes at 79 files; its ZIP hash
and the older nested Git worktree are unchanged. No commit, push, remote
creation or online publication was performed.

The covering identification, centralizer/stabilizer theorems,
infinite-rank/module proof and section correspondence remain ordinary
mathematics. This gives an exact geometric description of the reference
orbit's absorbed parameters; it does not classify arbitrary nonzero
push pairs, all second sections, or underlying smooth four-manifolds.
The curated GitHub publication snapshot is unchanged.

Algorithmically, the exact full-word membership decision still applies,
but L cannot be represented by a finite Stallings core in P: a finite
core graph has finitely generated fundamental group. Finite positive
examples therefore cannot be promoted to a finite generator model for
this absorbed subgroup. This does not preclude other finite descriptions
or the already complete membership algorithm.
