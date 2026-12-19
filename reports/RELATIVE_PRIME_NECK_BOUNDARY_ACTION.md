# Relative prime-neck embeddings and the boundary action that moves them

Date: 2026-10-21. Status: ordinary source-dependent geometric proof
(`exact_external`); specialist review outstanding. This refines the
[published triple-sum application](BAYKUR_KORKMAZ_PUBLISHED_TRIPLE_CUTS.md).
No formal Lean geometry, new curve encoding or old Matsumoto extension
claim is being asserted.

## 1. Precise local statement

Keep the SOURCE notation $F_1=W_1$, $F_2=W_2$,
$R_i=F_i^\phi$, $\phi=t_{c_1}^{-1}t_{c_4}$,
$\beta_1=x_4$, $\beta_2=B_2$, and
$t_i=t_{\phi(\beta_i)}$. The twist $t_i$ is an actual factor of
$R_i$. Each block has product $t_\delta$ in $\Gamma_2^1$.

Let $E_i$ be the CLOSED-FIBER Lefschetz fibration over a disk with
factorization $F_iR_i$, including its section disk. Its total space
is simply connected, and its horizontal boundary is
$\partial E_i\cong\Sigma_2\times S^1$ with its section circle.
Fix a boundary trivialization compatible with the source marking.
The section disk has the relative framing supplied by the product
$t_\delta^2$; an absolute self-intersection for that disk is not used.

**Theorem.** For each $i=1,2$ there are a section-preserving fibration
automorphism $D_i:E_i\to E_i$ and a separating regular fibered neck
$N_i(0)\cong\Sigma_2\times S^1$ such that:

1. $D_i$ covers a base diffeomorphism fixed near the outer boundary
   and has boundary map $t_i\times\operatorname{id}_{S^1}$ in the
   chosen closed-fiber boundary trivialization.
2. Put $N_i(k)=D_i^kN_i(0)$ for $k\in\mathbb Z$. ALL these necks lie
   in ONE orbit if boundary motion is allowed, even under sectioned
   fibration automorphisms. Their two abstract complementary manifolds
   are mutually diffeomorphic for all $k$; their groups are
   $\mathbb Z^3$ on the outer annular side and $\mathbb Z^2$ on the
   inner disk side.
3. Under arbitrary ambient diffeomorphisms of $E_i$ fixing its outer
   boundary pointwise,
   $$\boxed{N_i(k)\sim_{\operatorname{Diff}(E_i\,\mathrm{rel}\,\partial E_i)}
   N_i(l)\quad\Longleftrightarrow\quad k=l.}\tag{1}$$
   No preservation of the fibration or section in the interior is
   required for this obstruction.
   The same conclusion holds for boundary-moving maps acting trivially
   on $H_1(\partial E_i;\mathbb Z)$.

This classifies ONLY the displayed cyclic family, not all necks in
$E_i$. The relative category in (1) is essential.

## 2. The extra boundary-normalization argument

The existing [Relative Sidewise Hurwitz Lemma](RELATIVE_SIDEWISE_HURWITZ_LEMMA.md)
preserves a chosen neck but expressly does not assert pointwise identity
on it. We need the following additional BASED boundary statement.

**Boundary-normalized disk lemma.** For genus at least two, a pure
Hurwitz equivalence of positive factorizations in $\Gamma_g^1$, each
with the same literal product $t_\delta^p$ and an unchanged reference-fiber marking,
can be realized by a sectioned disk-fibration isomorphism that is the
identity on a collar of the chosen CLOSED-FIBER outer boundary.

**Proof.** Realize the elementary path changes by base half-twists
supported away from the outer circle. The marked-monodromy construction
matches the based reference fiber without a global conjugation and
extends over the local critical models. It gives an isomorphism over
a base map fixed near the outer circle. Its boundary restriction is
a fiberwise gauge transformation in the identity mapping-class component,
fixing the section point $p$ in each fiber.

The common boundary product caps to the identity in the pointed group.
Choose the same pointed boundary trivialization on both models. The
boundary gauge is then a loop in
$G_0=\operatorname{Diff}_0(\Sigma_g,p)$. This group is path connected,
and Baykur--Hayano Lemma 3.6 gives $\pi_1(G_0)=0$. Thus that gauge
loop is isotopic, through pointed fiberwise gauges, to the identity.
Extend the inverse gauge isotopy across a regular outer collar with
a cutoff. This changes neither critical model nor section disk and
makes the isomorphism exactly the identity on a smaller outer collar.
The source powers of $t_\delta$ agree throughout; no framing-conjugation
move or alteration of the section's boundary exponent is inserted.

Equivalently, before a product trivialization is chosen, a boundary
gauge is a twisted loop with endpoint condition
$u(1)=m u(0)m^{-1}$. A path from $u(0)$ to the identity closes this
to a loop in $G_0$; its null-homotopy gives the same gauge isotopy.
This explains why a matching mapping-class component ALONE would
not suffice without the $\pi_1(G_0)$ input. $\square$

The local monodromy construction and the vanishing of $\pi_1(G_0)$
are the primary-source inputs. The collar normalization above is an
ordinary deduction, not a separately quoted theorem of Baykur--Hayano.
It concerns the actual closed-fiber horizontal boundary with its section
circle; no extra pointwise prescription along an entire removed section
tube or a collection of proper disks is asserted.

The [two-labelled-section noncyclic refinement](MATSUMOTO_COMMON_OUTER_NECK_NONCYCLIC.md)
uses the same deduction with BOTH marked points retained. Lemma 3.6
applies directly with $n=2$, so the two-point boundary gauge loop is
also null-homotopic. That refinement fixes a common outer neck in a
modified Matsumoto family; it does not require a pointwise section-tube
normalization or an arbitrary twist-extension criterion.

## 3. Constructing the moving-neck automorphism

Write $F=F_i$, $R=R_i$, $t=t_i$ and $E(k)$ for the disk fibration
of $F^{t^k}R$. The standard central-factor lemma proves

$$F^{t^k}R\sim_H F^{t^k}R^{t^k}=(FR)^{t^k}\sim_H FR.$$

All products are $t_\delta^2$. By Section 2 there is an isomorphism
$H_k:E(k)\to E(0)$ fixed near the outer boundary. This last
isomorphism may move the INNER neck: its Hurwitz moves need not be
sidewise relative to that neck.

Global fiber relabeling by $t$ maps the native pair
$(E(0),N_i(0))$ to the pair for $F^tR^t$ and has boundary map $t$.
Here choose the boundary-product representative and its pointed capping
isotopy supported near the capping disk, disjoint from the interior
twist $t$. In that fixed boundary trivialization the map is literally
$t\times\operatorname{id}$, not just a mapping-class label.
Since $t$ is a factor of $R$, the central-factor lemma gives
$R^t\sim_H R$. Realize this equivalence INSIDE the $R$ disk, with
boundary identity as in Section 2, and extend it by the identity over
the outer annular piece. This step DOES preserve the selected inner
neck and produces the native pair for $F^tR$.

Compose with $H_1$. The result is the fibration automorphism $D_i$ of
$E_i$ with the boundary map in Theorem 1. Its powers define the coherent
family $N_i(k)$. In particular, one automorphism suffices; we do not
need unrelated choices of identification for different $k$.

The [prescribed-base refinement](PUBLISHED_TRIPLES_LIFTABLE_BASE_TWISTS.md)
shows $H_1$ can be chosen so that this $D_i$ covers one inverse Dehn
twist about a specific base circle. This is a CHOICE of the transport,
not a claim about every possible $H_1$. The lift moves the total-space
boundary, and is not a boundary-fixed disk lift in Jackson's convention.

To compare with the native words for EVERY $k$, let $C_k$ be global
relabeling by $t^k$ followed by the $R^{t^k}\to R$ normalization
inside the $R$ disk. It maps the native pair for $FR$ to that for
$F^{t^k}R$, preserving its selected neck and with boundary $t^k$.
Then $D_i^kC_k^{-1}:E(k)\to E(0)$ is the identity on an outer collar
and takes the native neck to $N_i(k)$. Thus the coherent cyclic family
really is a boundary-normalized transport of the displayed native
factorizations, not an additional assumed identification.

The same global-relabeling/relative-Hurwitz construction on $R^t\sim_H R$
alone shows that $t$ extends over the $R$ disk with this product boundary
map. This is the extension of an ACTUAL monodromy factor. It is not an
extension criterion for an arbitrary twist whose curve happens to be
nullhomotopic in the total space.

## 4. What the abstract complement groups forget

For $N_i(0)$ choose the native inner disk containing the $R_i$ critical
values. Its group is the known abelian $\mathbb Z^2$ of $R_i$.
Denote this inner piece by $Q_i(0)$ and its outer annular companion
by $P_i(0)$; their $D_i^k$ images are $Q_i(k),P_i(k)$.
The other side is a fibration over an annulus with the $F_i$ critical
values. Around its inner circle the monodromy is the product of $R_i$,
namely $t_\delta$. After capping to a closed fiber with its section
point, that monodromy is trivial in the POINTED mapping class group,
not just in homology. The section splits the base-circle generator.
Van Kampen therefore gives

$$\pi_1(P_i(0))=(\pi_1(\Sigma_2)/N(F_i))\times\mathbb Z
=\mathbb Z^3.$$

Since $N_i(k)$ is an ambient image by $D_i^k$, both complementary
manifolds themselves, not merely their groups, have the same abstract
diffeomorphism types for all $k$. This does not give relative-boundary
equivalence.

## 5. The exact peripheral kernel and signed parameter

Let $P_i(k)$ be the complementary component containing the outer boundary.
In its fixed source boundary coordinates define the INTEGRAL kernel

$$K_i(k)=\ker\bigl(H_1(\partial E_i;\mathbb Z)
\longrightarrow H_1(P_i(k);\mathbb Z)\bigr).$$

For $k=0$ the base-circle coordinate maps with degree one to the
annulus generator, so no nonzero base-circle coefficient lies in this
kernel. The fiber map has kernel $L_i=L(F_i)$. Hence $K_i(0)=L_i$
in the fiber summand of $H_1(\Sigma_2\times S^1)$.
The boundary map of $D_i$ is $t_i\times\operatorname{id}$, so

$$\boxed{K_i(k)=T_v^kL_i,\qquad
T_v^k(w)=w+k(v\cdot w)v.}\tag{2}$$

Using the source coordinates from the published-triple report, put

$$\beta=(0,1,0,1),\quad v=(0,1,1,1),\quad
\lambda_1=(1,0,2,4),\quad\lambda_2=(1,0,1,0).$$

Then $L_i=\langle\lambda_i,\beta\rangle$,
$v\cdot\beta=1$, $v\cdot\lambda_1=1$ and
$v\cdot\lambda_2=-2$. The entire kernel has the explicit basis

$$K_i(k)=\langle\lambda_i+k c_i v,\ \beta+kv\rangle,
\qquad c_1=1,\ c_2=-2.\tag{3}$$

The common vector $v$ gives the same homological transvection for
$t_1,t_2$; it does not assert equality of those two source twists.

These kernels are different for EVERY two distinct signed integers.
Indeed if $T_v^kL_i=T_v^lL_i$, then
$\beta+(k-l)v\in L_i$. But $v$ projects to the primitive $a_2$ in
$H_1(\Sigma_2)/L_i$, forcing $k=l$.

There is even a direct signed extraction rule: the unique element
$w\in K_i(k)$ satisfying

$$w_{a_1}=0,\qquad w_{b_1}-w_{a_2}=1$$

is $w=\beta+kv$, and its $a_2$ coordinate is exactly $k$.
This uses an integral basis, not just a rational plane or a Smith order.

An arbitrary diffeomorphism fixing $\partial E_i$ pointwise must carry
the outer component to the outer component and act identically on
the domain of the map defining $K_i(k)$. It preserves that kernel.
Equations (2)--(3) thus prove necessity in (1); sufficiency for $k=l$
is the identity. The same obstruction applies if a boundary-moving
map acts trivially on $H_1(\partial E_i)$.

## 6. Why a fixed cap makes the necks absolutely different

For either $j=1,2$, attach the fixed $F_j$ disk piece to $E_i$ using
the native marked gluing. This is $F_jF_iR_i$, hence the corresponding
published word $R_iF_iF_j$ after one FIXED block exchange. The outer
neck $N_{ij}^{\mathrm{out}}=\partial E_i$ is now the SAME embedded
hypersurface for all $k$; only $N_i(k)$ inside $E_i$ changes.

Schematically the complete systems are

$$\boxed{F_j}\ \big|_{\ N_{ij}^{\mathrm{out}}\ \mathrm{fixed}}\
\underbrace{\boxed{P_i(k)}\ \big|_{N_i(k)}\ \boxed{Q_i(k)}}_{E_i\ \mathrm{fixed}}.$$

The canonical boundary motion cannot extend over the cap. If a map
with boundary $t_i^m\times\operatorname{id}$ extended over $F_j$,
it would preserve the kernel of the boundary homology map of $F_j$.
But $\beta\in L(F_j)$ while
$T_v^m\beta=\beta+mv$ projects to $m a_2\ne0$ in that cap quotient
for $m\ne0$. Thus NO nonzero power of this specified boundary map
extends over either cap, even by an arbitrary interior diffeomorphism.

There is no conflict with the fact that $R_i$ is abstractly isomorphic
to $F_i$: their boundary marking changes by $\phi$. The conjugate
$\phi^{-1}t_i\phi=t_{\beta_i}$ is an actual factor of $F_i$ and
does extend there. Extendibility is being compared in a FIXED boundary
marking, not after silently conjugating that marking.

A regular cap $\Sigma_2\times D^2$ would admit every constant fiber
map $t_i^m\times\operatorname{id}$. The $D_i^m$ would then extend
across that cap, and these closed necks would all remain equivalent.
It is the NONTRIVIAL fixed third summand that obstructs this boundary
motion. This is not a general minimality theorem for three summands.

Nonextendibility of this one map alone would not rule out all other
ambient matching maps. The independent closed-side obstruction does:
after the fixed gluing the variable side group is

$$\pi_1(F_j\cup P_i(k))=
\mathbb Z^4/(L(F_j)+K_i(k))=
\begin{cases}
\mathbb Z\oplus\mathbb Z/k,&i=j,\\
\mathbb Z/(4k),&i\ne j.
\end{cases}$$

The other neck has fixed side groups $\{\mathbb Z^2,1\}$.
For $k\ge2$ the actual-side group multiset from the published-triple
report distinguishes every complete system under arbitrary ambient
diffeomorphisms, INCLUDING those not preserving the common outer neck.
Thus all four earlier infinite ambient families can be realized with
ONE common outer neck in each fixed fibration.

## 7. The general boundary-action criterion

The relative mechanism is not genus-two-specific. Let $F,R$ be
sectioned genus-$g$ blocks in $\Gamma_g^1$, $g\ge2$, whose products are powers of
the boundary twist. Let $t=t_\gamma$ be a nonseparating factor of
$R$, and let $L(F)$ be the integral vanishing lattice of $F$.
Suppose $v=[\gamma]$ has infinite order modulo $L(F)$ and
$v\cdot\ell\ne0$ for some $\ell\in L(F)$.

Then in the disk fibration $E(FR)$ the native $F\mid R$ neck has
an ambient orbit $D^kN$, $k\in\mathbb Z$, lying in one sectioned
fibration-automorphism orbit if the boundary may move, but in distinct
boundary-fixed ambient orbits. The boundary map of $D$ is $t$, and
the corresponding peripheral kernels are $T_v^kL(F)$.

The construction of $D$ is Section 3. If two kernels were equal,
then $m(v\cdot\ell)v\in L(F)$ for $m=k-l$, which forces $m=0$
by the infinite-order hypothesis. This proves the claimed relative
orbit statement without assuming the fiber quotient is abelian.
The latter assumption is needed for our EXPLICIT nonabelian
fundamental-group calculations after adding a cap, not for this
homological relative-kernel obstruction. If the two blocks are prime,
their transported relative cuts remain prime as well.

This criterion does not assert absolute inequivalence after an
arbitrary cap: Section 6 explicitly explains the additional closed
invariant needed in the four published examples.

## 8. Scope and primary inputs

- [Baykur--Hayano, Lemma 3.6, Theorem 3.1 and Section 3.2](https://arxiv.org/html/1504.03051v2#S3.SS1):
  the marked monodromy construction and the fundamental-group input
  for the boundary-gauge normalization. The relative disk/collar
  statements above are proved here, not quoted verbatim from that paper.
- [Baykur--Korkmaz, Sections 3 and 5](https://arxiv.org/html/1510.00089v2):
  the source blocks, their abelian fiber quotients and the homology
  columns used in (3), as locked in the published-triple report.
- The free boundary action, relative signed classification, and fixed-cap
  obstruction are different statements. Abstract complement diffeomorphism
  does not imply boundary-fixed equivalence, and relative inequivalence
  alone does not imply inequivalence after forgetting the boundary.
- No classification of all necks in $E_i$ or the closed fibrations is
  asserted. The closed $k$ versus $-k$ question is NOT settled by the
  relative signed invariant; the closed side groups only retain $|k|$.
  For the repeated triples the [linear sign audit](PUBLISHED_TRIPLES_SIGN_HOMOLOGY_LIMIT.md)
  constructs compatible anti-symplectic sign exchanges of the cap,
  absorber and moving-kernel lattices. These are not geometric extensions.
- Nothing here extends the original separating twist $d$ over the
  original Matsumoto piece, fixes prescribed proper disks, or restores
  the withdrawn unstabilized total-space argument.
- This is ordinary geometry supported by exact source relations, not a
  new production-code, certificate or Lean result.

Fresh independent integer controls verify (3), signed parameter
extraction, and all 101 rational kernel planes $k=-50,\ldots,50$
for EACH source block, with no collisions. They also verify the
$R_i$ lattice is invariant under $T_v^k$ and that both cap quotients
send $T_v^k\beta$ to $(k,0)$. These 202 cases are finite controls;
the all-integer statements are proved in Sections 5--7, and the
boundary-gauge argument is not computationally formalized.
