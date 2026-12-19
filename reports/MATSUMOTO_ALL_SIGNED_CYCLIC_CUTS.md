# A partial-twist exponent recovered for every signed integer

Date: 2026-10-21. Status: ordinary source-dependent proof
(`exact_external`); specialist review outstanding. This is a concrete
application of the [rank-one arithmetic criterion](RANK_ONE_SMITH_DICHOTOMY.md),
using only the previously source-locked Matsumoto words. No new curve
encoding, exhaustive all-neck classifier, formal geometric theorem,
new-total-space identification or novelty claim is made.

## 1. One fixed fibration and the displayed family

There is one simply connected minimal symplectic genus-two Lefschetz
fibration $(Y_4,f,S_+,S_-)$, of type $(18,6)$ with two labelled sections
of square $-3$, and complete prime fiber-sum cut systems
$\mathcal C_k\subset Y_4$ for EVERY $k\in\mathbb Z$, such that

$$\boxed{\mathcal C_k\sim_{\operatorname{Diff}(Y_4)}\mathcal C_l
\quad\Longleftrightarrow\quad k=l.}\tag{1}$$

The diffeomorphism is arbitrary: no preservation of the fibration,
sections, orientation, gluing coordinates, neck labels or side labels
is required. Each complete system has the SAME three summand
isomorphism types, all Matsumoto's prime fibration. Its moving
individual necks are also pairwise ambiently inequivalent for all
signed parameters.

The point is that the NATURAL geometric partial-twist exponent itself
is recovered by the complement invariant. This refines the earlier
infinite family; it does not settle the $k$ versus $-k$ question for
the different published repeated triples or the original Matsumoto
separating-twist family. The subsequent
[middle-$B_4$ absorber proof](MATSUMOTO_MIDDLE_B4_ABSORBER.md) DOES
identify this custom $Y_4$ with the earlier custom $Y=Y_1$, preserving
both labelled sections. Neither argument identifies it with a published
fibration merely from matching geography.

## 2. Exact words and the actual section lift

Retain the locked tuple and conventions of the
[three-Matsumoto construction](MATSUMOTO_INFINITE_AMBIENT_PRIME_CUTS.md#2-source-words-and-one-tailored-stabilizer):

$$F=(B_0,B_1,B_2,c)^2,\quad
B_0=(1234)5(1234)^{-1},\quad
B_1=(1123)4(1123)^{-1},$$
$$B_2=(2112)3(2112)^{-1},\qquad c=(21)^6.$$

Define

$$q=(12345)^2,\quad\alpha=1123,\quad
R_*=F^{\alpha^{-1}},\quad
R_{p,k}=F^{4^k3^p q},\qquad p\ge1,\ k\in\mathbb Z.$$

Every block has raw $B_6$ product $z=(12345)^6$. The actual factor
$\alpha^{-1}B_1\alpha=4$ belongs to $R_*$. With
$B_p=F^{3^p q}$, central-factor Hurwitz transport gives

$$R_{p,k}R_*=(B_p)^{4^k}R_*\sim_H B_pR_*,\qquad
\boxed{FR_{p,k}R_*\sim_H FR_{p,0}R_*=:Y_{p,\mathrm{word}}.}\tag{2}$$

The two appearances of simultaneous conjugation in the usual proof
of absorption EXPAND into elementary Hurwitz moves; global conjugation
is not inserted as an allowed operation. The conceptual argument is
the same as the earlier report and holds for every integer $k$.

These are equalities in actual $B_6$, mapped by the specified five-chain
homomorphism to $\Gamma_2^2$. The chain relation sends $z$ to
$t_{\delta_+}t_{\delta_-}$, so each triple factors
$(t_{\delta_+}t_{\delta_-})^3$. Hence (2) identifies one fibration
with TWO labelled sections of square $-3$ for each fixed $p$.
This uses the explicit boundary lift, not merely equality after capping.
Take $p=4$ for the theorem.

## 3. The exact actual-side groups

Use the raw-model basis from the earlier report, NOT the different
source basis used for the published Baykur--Korkmaz triples. The
Matsumoto vanishing lattice has columns

$$L_1=(1,0,1,0),\qquad L_2=(0,1,0,1).$$

The standard chain classes are
$(1,0,0,0),(0,1,0,0),(-1,0,1,0),(0,0,0,1),(0,0,-1,0)$.
The source $q$ sends $L_1,L_2$ to $(-2,0,1,0),(0,-1,0,0)$.
The all-integer transvection formulas for $3^p$ and $4^k$ give

$$L(R_{p,k})=\langle(-2,0,1,-k),\;(-p,-1,p,-pk)\rangle,$$
$$L(R_*)=\langle(0,1,2,0),\;(0,-1,-2,1)\rangle.\tag{3}$$

Each relevant disk piece contains a full conjugate of Matsumoto's
factorization, whose fiber quotient is already ABELIAN $\mathbb Z^2$.
Only after this separate gate do the integral lattices compute its
FULL fundamental group. Without that gate, (3) would still compute
$H_1$, enough for the ambient obstruction, but not automatically $\pi_1$.

In the $F$ quotient put $a=a_1,b=b_1$, so $a_2=-a,b_2=-b$.
The two extra relations from $R_{p,k}$ are

$$-3a+kb=0,\qquad -2pa+(pk-1)b=0.$$

Subtract $p$ times the first from the second: $pa-b=0$.
Substitute $b=pa$ to obtain $(pk-3)a=0$. These are unit operations,
so cyclicity, not just the determinant, is proved:

$$\boxed{\pi_1(E(FR_{p,k}))=\mathbb Z/(3-pk).}\tag{4}$$

For $R_{p,k}R_*$, the two $R_*$ relations give $b_2=0$,
$b_1=-2a_2$. The first $R_{p,k}$ relation gives $a_2=2a_1$;
the remaining one gives $(p+4)a_1=0$. Thus

$$\boxed{\pi_1(E(R_{p,k}R_*))=\mathbb Z/(p+4).}\tag{5}$$

Adding the two $F$ relations gives $3a_1=0$ AND $4a_1=0$, so
$\pi_1(Y_p)=1$ for EVERY $p\ge1$, not just values coprime to $3$.
Every single-block disk piece has group $\mathbb Z^2$.

## 4. Prime systems and an all-signed ambient invariant

Transport $F\mid R_{p,k}\mid R_*$ into the fixed $Y_p$ using (2).
The three capped summands are isomorphic Matsumoto fibrations,
indecomposable by [Baykur--Korkmaz, Proposition 9](https://arxiv.org/html/1510.00089v2).
Minimality of $Y_p$
is the standard fiber-sum conclusion in their Proposition 6.
Both primary statements were checked in the locked local source,
respectively lines 584--586 and 311--318. The three blocks give type
$(18,6)$; no new smooth identification is inferred from that type.

For each neck cut ONLY it, leaving the other neck in place. The
unlabelled multiset of unordered ACTUAL complementary-group pairs is

$$\left\{\!\left\{
\{\mathbb Z^2,\mathbb Z/(p+4)\},\quad
\{\mathbb Z/(3-pk),\mathbb Z^2\}
\right\}\!\right\}.\tag{6}$$

For $p=4$ its two finite orders are $8$ and
$n_k=|4k-3|$, an odd positive integer. The scalar torsion-product
invariant of the complete system is therefore

$$\boxed{\Theta(\mathcal C_k)=8|4k-3|.}\tag{7}$$

It is preserved under every ambient diffeomorphism carrying one
unlabelled neck union to another, including all neck/side interchanges.
The moving individual neck has actual-side torsion product $n_k$.

If $|4k-3|=|4l-3|$, either $k=l$ or $4(k+l)=6$, the latter impossible
for integers. More explicitly, the odd side order recovers

$$k=\begin{cases}
(n_k+3)/4,&n_k\equiv1\pmod4,\\
(3-n_k)/4,&n_k\equiv3\pmod4.
\end{cases}$$

Thus (7) proves necessity in (1), and the identity proves sufficiency
when $k=l$. It also proves the individual-neck conclusion. The displayed
moving-neck complements realize every odd cyclic order exactly once;
this is a statement about this explicit family, not all necks in $Y_4$.
For example $k=0,1,-1,2$ give orders $3,1,7,5$, with order one
meaning the trivial group, not an infinite cyclic group.

## 5. Verification and limits

Fresh independent standard-library controls evaluate the source $q$
and $\alpha^{-1}$ actions from the chain classes, derive (3), and
check integral determinantal divisors for (4), (5) and the trivial total
group in 699 signed $(p,k)$ cases, including negative/control $p$,
$p=0$, the exceptional constant-pair case $p=-4$, and $k=\pm10^6$.
The all-integer assertions use the displayed transvections and unit
eliminations, not those samples. Residue recovery was independently
checked for 2,001 signed $k$ values; its proof is the divisibility
argument above. No new move certificate or formal geometry is claimed.

The fixed $p$ other than four give a useful arithmetic check: for
positive $p$, $|pk-3|$ is injective on all integer $k$ exactly when
$p\notin\{1,2,3,6\}$. Failure of injectivity is only failure of this
detector, not an ambient equivalence theorem. Comparing the underlying
fibrations is now settled separately by the
[actual braid-generation argument](MATSUMOTO_MIDDLE_B4_ABSORBER.md):
all $Y_p$ are the SAME sectioned fibration, even though their displayed
cut systems can have independently different complementary groups.

Production code/tests/Lean and the frozen `matsumoto-proof/` snapshot
are unchanged. The geometric inputs remain the source-locked Matsumoto
lift, standard monodromy correspondence, and published prime/minimality
theorems. The original unstabilized total-space question remains open.
