# Matsumoto power twists: smooth total-space constancy

> **Superseding correction, 2026-09-06:** the barbell extension's required
> fixed proper transverse disks contradict Budney--Gabai's cocore variation.
> The extension and unstabilized total-space conclusion below are historical,
> not current proved results. The closed monodromy classification is separate.
> See [the independent correctness audit](MATSUMOTO_GPT6_CORRECTNESS_AUDIT.md).

**Status.**  The fibration classification

\[
F F^{d^m}\sim_{H,\mathrm{conj}}F F^{d^n}
\quad\Longleftrightarrow\quad |m|=|n|
\]

is complete.  After forgetting the Lefschetz fibrations, however, all total
spaces are now proved orientation-preservingly diffeomorphic.  The new input
is the pair-extension theorem

\[
E=\{k:t_\delta^k\text{ extends over the Matsumoto pair}\}=\mathbb Z,
\]

proved by a section-completed Niu barbell.  Thus the displayed fibrations can
remain inequivalent even though their underlying smooth four-manifolds agree.
The earlier homeomorphism, one-stable diffeomorphism, equivariant-form, and
Seiberg--Witten calculations remain independent consistency checks.

The canonical attempt to cancel the stabilization by comparing the two
middle-level sphere-surgery cores is now closed: the spheres agree in ordinary
homology but are not homotopic.  A lifted rim-torus class, detected by the
exact equivariant intersection (\eta(B_1,d)=1-u^{-2}), separates them.  This
obstructs only that light-bulb argument; the new diffeomorphism uses a
different, ruling-changing mechanism.

There is now also an exact geometric identification of the base member:
(X_0) is the standard elliptic surface (E(1,1)) over (T^2), with two
(I_0^*) fibers.  Since all (X_n) are diffeomorphic to (X_0), they all admit
an elliptic fibration after transporting this structure.  The source elliptic
deck involutions nevertheless fail to patch across the literal
(d^n)-gluing for every (n\ne0); this distinguishes the displayed construction,
not the underlying smooth manifold.

## 1. Setup and theorem

Let

\[
F=(B_0B_1B_2c)^2,
\qquad
d=(t_4t_3)^6=t_{\partial N(c_3\cup c_4)},
\qquad
W_n=F F^{d^n},
\]

and let (X_n) be the smooth total space of the genus-two Lefschetz
fibration prescribed by (W_n).  The equality defining (d) is the
two-chain relation: (d) is one separating Dehn twist, even though its word
in the five-chain generators has length twelve.

### Theorem (unstabilized smooth total-space constancy)

For all (m,n\in\mathbb Z), there is an orientation-preserving diffeomorphism

\[
\boxed{X_m\cong X_n\cong E(1,1).}
\]

The diffeomorphism is unmarked: it is not claimed to preserve the displayed
Lefschetz fibration, its sections, or its fiber-sum neck.  In particular this
does not contradict the classification of the (W_n) as fibrations.

**Proof.**  The section-completed barbell theorem in
[`MATSUMOTO_EXTENSION_SUBGROUP.md`](MATSUMOTO_EXTENSION_SUBGROUP.md) constructs
an orientation-preserving diffeomorphism of one Matsumoto pair ((Y,\Sigma))
whose restriction is (d=t_\delta).  Its powers extend every (d^k).  In the
fiber-sum description of (X_n), absorb (d^{n-m}) into that summand before
gluing; this changes the gluing from (d^n) to (d^m).  Hence
(X_n\cong X_m).  The source branched-cover model identifies (X_0) with
(E(1,1)).  (square)

As independent weaker consequences, there is also an orientation-preserving
homeomorphism and a one-stable diffeomorphism

\[
\boxed{
X_m\mathbin{\#}(S^2\times S^2)
\cong
X_n\mathbin{\#}(S^2\times S^2).}
\tag{1}
\]

The homeomorphism statement also follows independently from an explicit
all-(n) isometry of the reduced equivariant intersection forms and the
Hambleton--Kreck--Teichner classification.  The stable statement has an
independent round-handle proof.  The deterministic artifacts check the
encoded mapping-class words, cap distinction, lattices, and Laurent algebra;
they do not formalize the barbell-neighbourhood or four-manifold arguments.

## 2. Exact surgery model

For every (n), passing from (W_n) to (W_{n+1}) partially conjugates the
second Matsumoto block by the single Dehn twist (d):

\[
(F^{d^n})^d=F^{d^{n+1}}.
\]

Baykur--Korkmaz's fibered-Luttinger interpretation of partial conjugation
therefore says that (X_{n+1}) is obtained from (X_n) by one integral
(\pm1) Luttinger surgery.  The Lagrangian torus is

\[
T_n=d\times\gamma,
\]

where (gamma) is a regular loop in the base enclosing the critical values
of the conjugated block, and the surgery curve is the (d)-direction.  The
sign depends on the local gluing convention and is immaterial below.  This is
a stepwise integral statement, but the local model gives more.  Fix the
fibered torus (T=d\times\gamma) in the untwisted sum and choose its
coorientation so that one positive boundary shear produces conjugation by
(d).  Auroux--Donaldson--Katzarkov's local gluing maps satisfy

\[
\phi_m\phi_n=\phi_{m+n},
\qquad
(\phi_n)_*(\mu_T)=\mu_T+n d.
\tag{2a}
\]

Their fibered example identifies the coefficient-(n) surgery with inserting
the monodromy twist (d^n).  The entire family therefore lies over one fixed
complement:

\[
\boxed{X_n=X_0(T,d,n)=(X_0)_{T,d}(1/n).}
\tag{2b}
\]

Here (n=0), or (1/0), means the original meridional filling.  Reversing the
initial coorientation replaces every (n) by (-n) and changes no conclusion.
The earlier adjacent-surgery description is the difference between
coefficients (n) and (n+1), not a different family of complements.  The
all-integer local model is [Auroux--Donaldson--Katzarkov, Section
2.1](https://arxiv.org/abs/math/0206005), especially their definition of
(X(T,\gamma,k)) and mapping-torus example.

The source is [Baykur--Korkmaz, Section 2](https://arxiv.org/abs/1510.00089),
locally locked at
`tmp/stabilization_sources/baykur_korkmaz_2017/SmallLFandExotic2.tex`, lines
315--322.

### 2.1 A tempting Fintushel--Stern shortcut does not apply

The standard Fintushel--Stern twisted-double model writes

\[
M(1,1)\mathbin{\#}_{\Phi}M(1,1)
\]

using the decomposition of the genus-two fiber into two once-punctured
tori.  The gluing map is supported on one punctured-torus summand.  Its
separating page boundary is preserved by the periodic half-monodromy, so the
Dehn twist about that boundary commutes with the half-monodromy.  This is the
model behind the familiar capped-mapping-torus and fibered-knot description;
see [Fintushel--Stern, Section
7](https://arxiv.org/abs/math/0210206), locally locked at
`tmp/matsumoto_total_space_sources/fintushel_stern_2004/Examples.tex`, lines
1198--1268.

That necessary pattern fails for the present conjugator.  In the exact
closed genus-two model, the Matsumoto half-monodromy is

\[
J=B_0B_1B_2c.
\]

Every source factor commutes with (J), whereas

\[
[d,J]\ne1.
\]

The independent six-branch-point calculation gives the same warning in a
different form: the source separating curve (c) lies in the transversal
orbit of the matching normalizer, while the support of (d) lies in the
nontransversal orbit.  Therefore (d) is not the boundary twist of the
standard Fintushel--Stern punctured-torus page under the source-locked
Matsumoto fibration identification.

This is a negative control, not a total-space obstruction.  It rules out the
direct knot-surgery/capped-page shortcut only.  An ordinary diffeomorphism of
the Matsumoto disk piece need not preserve either the Lefschetz fibration or
the horizontal Fintushel--Stern model, and no assertion about such a
diffeomorphism follows from this commutator calculation.

### 2.1.1 The Monden--Yabuguchi Kirby diagrams do not repair the mismatch

Monden--Yabuguchi give an explicit Kirby cancellation for the closely related
factorization

\[
{}_{\Phi}(W)^2W^2,
\]

where (\Phi=t_{a_2}^{-1}t_{a_1}^{-1}) is the trefoil monodromy on the
standard punctured-torus summand.  The two-chain relation makes the alignment
especially transparent:

\[
\Phi^{-6}=(t_{a_1}t_{a_2})^6=t_{\partial}.
\]

In the source-locked genus-two specialization this page boundary is the
Matsumoto separating cycle

\[
c=(t_2t_1)^6,
\]

not the target curve

\[
d=(t_4t_3)^6.
\]

The exact six-branch-point model gives (i(c,d)=2), and the independent
half-monodromy check gives ([c,J]=1) but ([d,J]\ne1).  Thus changing from the
Fintushel--Stern description to the Monden--Yabuguchi surface Kirby diagram
does not change the geometric mismatch: their cancellation is still built on
the aligned (c)-page.

There is also a separate scope obstruction.  Monden--Yabuguchi explicitly
omit the framings and every 2-handle not used to cancel a 1-handle.  This is
enough for their theorem that the knot-surgered elliptic surface has a handle
decomposition without 1- and 3-handles, but it does not provide a framed
relative diffeomorphism of a Matsumoto disk piece or identify its boundary
action.  Therefore the published moves cannot be replayed as an extension of
(t_d^{2n}), even in the aligned case, without reconstructing substantially
more Kirby data.  This closes the direct adaptation only; it is not an
obstruction to some unrelated changed-handlebody construction.

The source is [Monden--Yabuguchi, Theorem 4.1 and Sections 3.2 and
5](https://doi.org/10.1007/s10711-026-01079-w), locally locked at
`tmp/matsumoto_total_space_sources/monden_yabuguchi_2026/`
`monden_yabuguchi_2026.pdf` (SHA-256
`dd52c9a39a41c52386bb07644555de9f464cb0d8491c00f69f8bbd91a2647b2a`).

### 2.2 The identity member is (E(1,1)), but the native deck action does not patch for (n\ne0)

Fintushel--Stern's source model gives a useful description that is separate
from their capped-page knot-surgery construction.  Their surface (M(n,g)) is
the resolution of the double cover

\[
q:M(n,g)\longrightarrow \Sigma_g\times S^2
\]

branched over two horizontal copies of (\Sigma_g) and (2n) vertical
2-spheres.  It has both a genus-(2g+n-1) fibration over (S^2) and a resolved
sphere fibration over (\Sigma_g).  At ((n,g)=(1,1)) this is precisely the
Matsumoto total space

\[
M(1,1)\cong(S^2\times T^2)\#4\overline{\mathbb {CP}}^{2},
\]

and a regular genus-two fiber is the double cover of (T^2) branched at two
points.  See [Fintushel--Stern, Section
7](https://arxiv.org/abs/math/0210206), locally source-locked at
`tmp/matsumoto_total_space_sources/fintushel_stern_2004/Examples.tex`, lines
1062--1088, 1132--1140, and 1198--1268.

In the identity sum, the two deck involutions agree on the gluing boundary.
Taking their quotient glues two copies of
(T^2\times(S^2\setminus D^2)) fiberwise.  The two horizontal branch pairs
concatenate to four horizontal tori, while corresponding halves of the two
vertical branch spheres concatenate in pairs.  Thus (X_0) is the resolution
of the double cover of (T^2\times S^2) branched over

\[
\bigcup_{i=1}^{4}T^2\times\{a_i\}
\quad\cup\quad
\bigcup_{j=1}^{2}\{b_j\}\times S^2.                    \tag{2c}
\]

Projection to (T^2) has generic fiber the double cover of (S^2) branched at
four points, hence a torus.  Each vertical branch sphere produces an
(I_0^*) fiber.  Consequently

\[
\boxed{X_0\cong E(1,1),}                               \tag{2d}
\]

where (E(1,1)) denotes the standard relatively minimal elliptic surface over
(T^2) with holomorphic Euler characteristic one and no multiple fibers
(equivalently (E(1)\#_{T^2}(T^2\times T^2))).  The branch model independently
gives eight normal-crossing points; the singular double cover has Euler
characteristic four and resolving those eight (A_1) points gives (e=12).
The two (I_0^*) fibers give the same count, and the already computed signature
(-8) yields (\chi_h=1).

The source deck involution on a genus-two fiber is

\[
J=B_0B_1B_2c.
\]

The full centralizer of the Matsumoto monodromy subgroup is
(\{1,J,D,JD\}), where (D) is the central hyperelliptic involution.  The two
elements (J) and (JD) have homological trace zero and quotient genus one;
they are exactly the elliptic deck candidates in this centralizer.  The
literal (d^k)-gluing could patch source elliptic deck involutions only if
conjugation by (d^k) matched one of these two candidates on the other side.

This fails for every (k\ne0), not just for (k=1).  In the exact calibrated
six-branch-point model the support (\delta) of (d) and its (J)-image have
normal coordinates

\[
\begin{aligned}
\delta&=(0,1,1,1,1,1,1,0,1,0,0,1),\\
J(\delta)&=(1,1,1,0,1,1,0,0,0,0,1,0),
\end{aligned}
\]

and

\[
i(\delta,J(\delta))=2.                                 \tag{2e}
\]

If (d^k) commuted with (J) for nonzero (k), naturality would identify
nonzero equal powers of the Dehn twists about these two distinct support
curves, which is impossible.  Multiplying by the central (D) gives the same
obstruction for (JD), while a cross-match between (J) and (JD) is excluded
on homology because (d) is Torelli and the two involutions have different
homology actions.  Therefore

\[
\boxed{
\text{the standard piecewise elliptic deck structure patches across }d^k
\iff k=0.}                                               \tag{2f}
\]

Equation (2f) is a theorem about the displayed decomposition.  It does not
exclude a different genus-one fibration, a non-piecewise involution, or an
ordinary diffeomorphism (X_k\cong E(1,1)).  Those are precisely the remaining
unstabilized questions.

## 3. The two geometric inputs

### 3.1 The surgery slope is nullhomotopic in the complement

The exact Matsumoto disk-piece presentation is

\[
\pi_1(Y_F)
=
\pi_1(\Sigma_2)/\!\langle\!\langle B_0,B_1,B_2,c\rangle\!\rangle
\cong\mathbb Z^2.
\]

In the repository's cover basis, the quotient sends

\[
x_1\mapsto(0,0),\quad
x_2\mapsto(1,0),\quad
x_3\mapsto(0,1),\quad
x_4\mapsto(-2,1).
\tag{2}
\]

A based representative of the separating curve supporting (d) is

\[
x_3x_4^{-1}x_1^{-1}x_2x_3^{-1}x_4x_2^{-1}x_1,
\tag{3}
\]

whose image under (2) is ((0,0)).  Thus a parallel copy of the surgery
slope bounds a nullhomotopy in a Matsumoto disk-piece.  It can be pushed to
one side of (gamma), so the nullhomotopy misses (T_n).  In particular,

\[
[d]=1\quad\text{in}\quad
\pi_1(C_n),
\qquad C_n:=X_n\setminus\operatorname{int}\nu T_n.
\tag{4}
\]

This also follows conceptually because (d) is separating and the disk-piece
quotient is abelian, but (2)--(3) independently check the particular encoded
curve.

### 3.2 The common complement is nonspin

Choose a separating singular fiber from either Matsumoto block.  Each of its
two genus-one components has square (-1): if the components are (A,B),
then (A+B) is a regular fiber, (A\cdot B=1), and
((A+B)\cdot A=0), hence (A^2=-1).  The fiber lies over a critical value
away from the regular loop (gamma), so (Asubset C_n).  Therefore (C_n)
is nonspin.  This explicit odd surface will also remain disjoint from the two
loop-surgery attaching circles used below.

## 4. Null-slope stabilization lemma

We use the following specialization of the standard round-handle argument.

### Lemma

Let (T\subset X) be an embedded torus with trivial normal bundle, let
(lambda) be a primitive curve on (T), and let (X') be obtained by
integral (\pm1) torus surgery along (lambda).  Put
(C=X\setminus\operatorname{int}\nu T).  If

1. a push-off of (lambda) is nullhomotopic in (C), and
2. (C) is nonspin,

then

\[
X\#(S^2\times S^2)\cong X'\#(S^2\times S^2).
\tag{5}
\]

### Proof

The trace of an integral torus surgery is a five-dimensional round
2-handle.  Split it into an ordinary five-dimensional 2-handle followed by a
3-handle.  At the middle level, the lower boundary (X) has undergone loop
surgery on (lambda).  Since (lambda) is nullhomotopic, this middle level
is (X\#(S^2\times S^2)), up to the usual twisted-versus-untwisted framing
choice.  The odd surface in (C) removes that ambiguity.

Turn the trace upside down.  The attaching circle for the dual loop surgery
is the old meridian (mu_T), viewed as a curve on the core torus.  With the
torus-surgery convention

\[
\pi_1(X')
=
\pi_1(C)/\!\langle\!\langle
\mu_T^{\,\pm1}\lambda
\rangle\!\rangle,
\tag{6}
\]

equation (4) implies (mu_T=1) in (pi_1(X')).  Hence the upper attaching
circle is also nullhomotopic.  The same odd surface lies in the common
complement, so the upper middle-level description is
(X'\#(S^2\times S^2)).  The two descriptions of the same middle level give
(5).  (square)

The round-handle and inverse-surgery inputs are recorded in
[Bais--Torres--Zuddas](https://arxiv.org/abs/2410.06642), especially their
torus-surgery equations, inverse-surgery lemma, and stabilization section;
they in turn use [Baykur--Sunukjian](https://arxiv.org/abs/1009.0514).

Applying the lemma to every adjacent pair (X_n,X_{n+1}), then composing,
proves (1).

### 4.1 The adjacent round trace is not an (s)-cobordism

The preceding middle-level argument must not be reinterpreted as cancellation
of a stabilized (s)-cobordism.  Let (V_n) be the canonical trace of the
integral torus surgery from (X_n) to (X_{n+1}).  Since an integral logarithmic
transform is attachment of one five-dimensional round (2)-handle, (V_n) has
one ordinary (2)-handle and one ordinary (3)-handle.  For a round handle, the
attaching sphere of the (3)-handle meets the belt sphere of the (2)-handle
geometrically twice with opposite signs.  Consequently its ordinary relative
Morse complex is

\[
0\longrightarrow C_3(V_n,X_n)\cong\mathbb Z
\xrightarrow{\;0\;}
C_2(V_n,X_n)\cong\mathbb Z
\longrightarrow0.
\tag{6a}
\]

In particular,

\[
H_3(V_n,X_n;\mathbb Z)\cong H_2(V_n,X_n;\mathbb Z)\cong\mathbb Z,
\tag{6b}
\]

so the inclusion (X_n\hookrightarrow V_n) is not even an integral homology
equivalence.  Thus (V_n) is neither an (h)-cobordism nor an (s)-cobordism.
This conclusion is independent of the nullhomotopy of the two loop-surgery
circles and of the coefficient sign.  Equivalently, any equivariant boundary
coefficient has augmentation zero and therefore cannot be a unit in
(\mathbb Z[\mathbb Z^2]).

This is exactly the obstruction recorded by
[Baykur--Sunukjian, the proposition opening their main-results
subsection](https://arxiv.org/abs/1009.0514): an
(h)-cobordism between closed four-manifolds cannot admit a round
(2)-handle decomposition.  Their source is locally locked at
`tmp/matsumoto_total_space_sources/baykur_sunukjian_2013/`
`RoundHandles3.tex`, lines 91 and 232--242; the downloaded e-print has
SHA-256
`dcfcdb5ace35fd91f1fbba05dbb14da5aa1d08f09700c4d688d4ee929a1479c4`.

Therefore the (s)-cobordism-based Gabai--Huang cancellation package does not
apply to this trace.  Huang's setup starts with algebraically cancelling
ascending and descending spheres, whereas the round-handle pair here has
algebraic intersection zero.  This closes only the proposed identification of
the **canonical surgery trace** with a one-pair (s)-cobordism.  It does not
rule out either a different smooth (h)- or (s)-cobordism between the same end
manifolds or a direct application of Gabai's theorem to the two sphere-surgery
descriptions of the common middle level.  The latter possibility is audited
separately in Section 4.3.

### 4.2 Stable rigidity does not supply smooth cancellation

The family is almost spin (type III) and has abelian fundamental group, so it
is natural to ask whether modern stable-rigidity results cancel the single
(S^2\times S^2) in (1).  They do not.  Kasprowski--Nicholson--Vesela prove
that homotopy-equivalent closed oriented smooth four-manifolds with finitely
generated abelian fundamental group are **stably** diffeomorphic.  Their
paper explicitly separates this from the unstable cancellation problem:
smooth surgery breaks down in dimension four, and the cancellation results
developed in their final section are topological.  Applied here, their theorem
is weaker than (1), which already specifies one stabilization.

Khan's quantitative cancellation theorem is also topological.  For a
virtually free-abelian group of rank (r), it reduces an unspecified stable
homeomorphism to ((r+2))-stable homeomorphism.  At
(\pi_1=\mathbb Z^2), this gives four stabilizing summands, again weaker than
both the actual homeomorphism (41) and the one-stable diffeomorphism (1).

Thus none of these theorems permits the implication

\[
X_m\#(S^2\times S^2)\cong X_n\#(S^2\times S^2)
\quad\Longrightarrow\quad X_m\cong X_n.
\tag{6c}
\]

The source boundary is exact:

- [Kasprowski--Nicholson--Vesela, Theorem B and Section
  1.2](https://arxiv.org/abs/2405.06637) concern stable diffeomorphism and
  topological cancellation, respectively;
- [Khan, Theorem 1.1](https://arxiv.org/abs/1606.05968) concerns stable
  homeomorphism of topological four-manifolds.

The corresponding local e-prints have SHA-256 values
`de8fe01e74b6c1e7405b053fc1592f125078919c67679663bf5da6d0284b9c4a`
and
`07e6e6784878b28e5108748a4d3a2463460484732e72aa67fb47c04d26c8bc80`.
This targeted audit rules out an abstract upgrade from the cited stable or
topological theorems; it is not a claim that no future smooth cancellation
theorem can apply.

### 4.3 The canonical direct light-bulb route is obstructed

Let (M_n) be the middle level of the adjacent round trace.  Write

\[
B_n\subset M_n
\]

for the belt sphere of the lower loop surgery
(X_n\rightsquigarrow M_n), and write

\[
A_n\subset M_n
\]

for the belt sphere of the reverse upper loop surgery
(X_{n+1}\rightsquigarrow M_n).  Equivalently, (A_n) is the attaching sphere
of the original five-dimensional (3)-handle.  Sphere surgery on (B_n)
recovers (X_n), while sphere surgery on (A_n) recovers (X_{n+1}).

These two spheres pass the ordinary-homology and individual-dual tests:

\[
\boxed{[A_n]=\pm[B_n]\ \text{in }H_2(M_n;\mathbb Z),}
\tag{6d}
\]

and each has an embedded transverse sphere.  To see (6d), let (W_-)
denote the lower five-dimensional (2)-handle cobordism.  The standard
loop-surgery sequence identifies

\[
\ker\bigl(H_2(M_n)\longrightarrow H_2(W_-)\bigr)
=\mathbb Z[B_n].
\]

In the local round-handle model, (A_n) is the surgery torus (T_n)
compressed along the lower attaching circle.  After the compression caps
are pushed through the (2)-handle, its image in (H_2(W_-)) is the image of
([T_n]).  Since ([T_n]=0), (A_n) lies in the displayed kernel.  The upper
attaching circle is nullhomotopic in (X_{n+1}), so the reverse loop-surgery
description supplies a transverse sphere to (A_n); in particular ([A_n]) is
primitive.  The same argument applies to (B_n), and therefore the integer
multiple is (\pm1).  Orienting one sphere compatibly removes the sign.

The two transverse spheres just constructed are *individual* duals; the
argument does not make them the same embedded sphere.  Likewise, equality in
ordinary homology is not equality in (\pi_2(M_n)) when the fundamental group
is nontrivial.  The complement groups give no extra shortcut: because each
sphere has a transverse sphere, their inclusions induce

\[
\pi_1(M_n\setminus A_n)\cong\pi_1(M_n)
\cong\pi_1(M_n\setminus B_n)\cong\mathbb Z^2.
\tag{6e}
\]

The marked universal-cover calculation now proves that the first light-bulb
hypothesis actually fails.  Both generators of (\pi_1(T_n)) die in
(\pi_1(X_n)).  The (d)-direction bounds in one Matsumoto disk piece.  For the
other direction, the one-boundary relation (F=t_\delta) caps to the identity
*relative to the section point*.  Thus the product trivialization around
(\gamma) carries its fiber loop to the section loop, and that loop bounds in
the global section.  Consequently (T_n) has a compact lift

\[
\widetilde T_n\subset\widetilde X_n.
\]

For any Matsumoto vanishing cycle (a), let (Z_{a,n}) be the block-2 transport
cycle in the certified Laurent cycle basis: it consists of the conjugated
(a)-thimble corrected by the finite Laurent combination of source thimbles
specified by the boundary transition matrix.  The Fox boundary identity
makes it a compact (2)-cycle.  At (n=0) it is the literal two-thimble matching
sphere; no single embedded-sphere claim is made for general (n).  Its thimble
interiors miss the neck torus, and its intersection in the neck is exactly the
based intersection of (a) with (d).  Therefore, with the common-whisker and
lift conventions used for the equivariant form,

\[
Z_{a,n}\mathbin\cdot\widetilde T_n=\eta(a,d)
\in\Lambda:=\mathbb Z[u^{\pm1},v^{\pm1}].
\]

The exact Fox calculation gives

\[
\begin{aligned}
\eta(B_0,d)&=0,\\
\eta(B_1,d)&=1-u^{-2},\\
\eta(B_2,d)&=1-u^{-1}+u^{-2}v-u^{-3}v,\\
\eta(c,d)&=1-u^{-1}-u^{-1}v+u^{-2}v.
\end{aligned}
\tag{6f}
\]

In particular,

\[
\boxed{[\widetilde T_n]\ne0\in H_2(\widetilde X_n;\mathbb Z)}
\qquad\text{for every }n\in\mathbb Z.
\tag{6g}
\]

This is an all-exponent calculation, not an inference from the five sampled
members.  The automorphism (d) fixes its support curve and is the identity on
the (\mathbb Z^2)-quotient.  The exact square-zero left and right Fox-Jacobian
identities in Section 7.3 prove that (d^n) preserves (\eta) for every integer
(n), so (\eta(d^nB_1,d)=\eta(B_1,d)).  Changing a lift or orientation only
changes (6f) by the usual Laurent unit, sign, or involution and cannot destroy
nonvanishing.  Notice also that every polynomial in (6f) has augmentation
zero.  This is why the ordinary calculation ([T_n]=0) and (6g) are perfectly
compatible.

The reduced form gives an independent algebraic cross-check.  Use the
right-pairing coordinate (\tau_n), meaning that (P_n\tau_n) is the column of
pairings of the selected basis cycles with (\widetilde T_n).  Let (z) be the
column in the exact all-(n) congruence of Section 7.3.  For the fixed lift and
orientation convention,

\[
\tau_n=(1-u^{-1})z
\qquad(n\in\mathbb Z).
\tag{6h}
\]

In the left-cycle coefficient convention the actual reduced class coordinate
is (\overline{\tau_n}).

The exact identities
(L(1-u^{-1})z=Q(1-u^{-1})z=0) make (P_n(1-u^{-1})z) independent
of (n).  The column (P_n\tau_n) is zero except in the selected
(B_1,B_2,c)-block-2 transport coordinates, where the entries are exactly the
last three polynomials in (6f).  Since every (P_n) is unimodular, this also
certifies nonvanishing of the reduced class.  Equation (6h) makes no assertion
about a possible component in the discarded radical; none is needed.

The same calculation also prevents overinterpreting the marked class.  Since
(r\tau_n=0), the congruence matrix satisfies (U_n\tau_n=\tau_n); in the
project's cycle convention, (V_n=\overline{U_n}) fixes the actual coefficient
(\overline{\tau_n}).  Hence the explicit reduced-form isometries identify the
marked pairs as well.  The rim class distinguishes the two sphere cores in
the common middle level, but the marked reduced equivariant form still does
not distinguish the manifolds (X_n).

Now return to the lower cobordism (W_-).  Attaching its five-dimensional
(2)-handle does not change (\pi_1), and the relative universal-cover handle
complex has one free (\Lambda)-generator in degree two and none in degree
three.  Hence

\[
H_3(\widetilde W_-,\widetilde X_n)=0,
\qquad
H_2(\widetilde X_n)\longrightarrow H_2(\widetilde W_-)
\text{ is injective}.
\tag{6i}
\]

The belt sphere (B_n) bounds the three-dimensional cocore in (W_-).  Pushing
the compression caps of (A_n) through the (2)-handle identifies its image
with the image of (\widetilde T_n).  Thus, for every choice of whiskers,

\[
i_*[B_n]=0,
\qquad
i_*[A_n]=[\widetilde T_n]\ne0.
\tag{6j}
\]

It follows that

\[
\boxed{A_n\text{ and }B_n\text{ are not homotopic in }M_n.}
\tag{6k}
\]

The conclusion also follows after allowing the (\pi_1)-action on based
(\pi_2): a deck translate of a nonzero class is still nonzero, whereas the
(B_n)-class maps to zero.  Therefore Gabai's theorem cannot isotope these two
canonical spheres, regardless of whether they possess a common dual.  This
closes the direct canonical light-bulb route.  It does **not** prove that
(X_n) and (X_{n+1}) are nondiffeomorphic: an unrelated diffeomorphism need not
arise from an isotopy of the two sphere-surgery cores in this middle level.

The exact light-bulb hypothesis is [Gabai, Theorem
1.2](https://arxiv.org/abs/1705.09989).  Its source is locally locked at
`tmp/matsumoto_total_space_sources/gabai_2020/LB.3.05.tex`, lines 235--238;
the downloaded e-print has SHA-256
`edaa62dec27c91adcdddfcee0a12e92c7eacc8ea1787fa41fccb7e1baa09a2a8`.

## 5. Why the published stabilization proposition does not apply verbatim

The torus (T_n) is nullhomologous.  Indeed, (d) bounds a once-punctured
torus (S\subset\Sigma_2), and the monodromy around (gamma) is the identity
mapping class because a complete Matsumoto block has product (1).  After
trivializing along (gamma),

\[
\partial(S\times\gamma)=d\times\gamma=T_n.
\]

For (C_n=X_n\setminus\operatorname{int}\nu T_n), excision and the Thom
isomorphism give the exact segment

\[
H_2(X_n)\longrightarrow H_2(X_n,C_n)\cong\mathbb Z
\longrightarrow H_1(C_n)\longrightarrow H_1(X_n)\longrightarrow0.
\]

The first arrow is intersection with ([T_n]=0), hence is zero.  Since
(H_1(X_n)\cong\mathbb Z^2),

\[
0\longrightarrow\mathbb Z\langle\mu_T\rangle
\longrightarrow H_1(C_n)
\longrightarrow\mathbb Z^2\longrightarrow0,
\qquad
H_1(C_n)\cong\mathbb Z^3.
\tag{7}
\]

Consequently (C_n\to X_n) is not an isomorphism even on (H_1), so
Bais--Torres--Zuddas Proposition S cannot simply be cited.  The lemma above
uses a different special input: the surgery slope itself is nullhomotopic,
and the (\pm1) filling relation then kills the dual meridian.  Keeping these
two arguments separate avoids applying a theorem outside its hypotheses.

## 6. The exact unframed handle-slide candidate

The nullhomotopy can be sharpened algebraically, but not yet geometrically.
Let

\[
\Lambda=\mathbb Z[u^{\pm1},v^{\pm1}]
\]

be the group ring of the quotient in (2), and evaluate the Fox derivatives of
the four vanishing-curve relators and of \(d\) in \(\Lambda\).  Direct exact
calculation gives

\[
\begin{aligned}
\operatorname{Fox}(c)
 &=\frac vu\operatorname{Fox}(B_0)
   -\frac vu\operatorname{Fox}(B_1)
   +\operatorname{Fox}(B_2),\\
\operatorname{Fox}(d)
 &=(v+1)\operatorname{Fox}(B_0)
   -(u^2+v)\operatorname{Fox}(B_1)
   +(u^2+u)\operatorname{Fox}(B_2).
\end{aligned}
\tag{8}
\]

There is also a small nonabelian Tietze calculation.  Use \(B_0\) to set
\(x_1=1\), write \(b=x_2\) and \(z=x_4\), and use \(B_1\) to eliminate
\(x_3=zb^2\).  Then

\[
B_2\longmapsto q,\qquad
c\longmapsto q,\qquad
d\longmapsto zb^2z^{-1}b^{-2},\qquad
q=b^{-1}zbz^{-1}.
\tag{9}
\]

Moreover,

\[
zb^2z^{-1}b^{-2}
=(bqb^{-1})(b^2qb^{-2}).
\tag{10}
\]

Thus the \(B_2\)- and \(c\)-handles give two copies of the same reduced
relator, and at the level of **unframed** Andrews--Curtis moves one copy can
be conjugated and slid over the other to produce the attaching word \(d\).
This is stronger than merely observing that \(d\) dies in the quotient, and it
pinpoints the possible smooth-extension mechanism.

The simplest framing test actually rules out this displayed candidate.  Apply
the augmentation \(\Lambda\to\mathbb Z\) to the coefficients in (8).  The
\(c\)- and \(d\)-coefficient vectors over \((B_0,B_1,B_2)\) are respectively

\[
(1,-1,1)
\qquad\text{and}\qquad
(2,-2,2).
\]

Thus the relative core represented by changing the existing \(c\)-handle into
the displayed \(d\)-candidate has coefficients

\[
(2,-2,2)-(1,-1,1)\quad\text{together with the old }c\text{-core}
=(1,-1,1,1).
\tag{11}
\]

over \((B_0,B_1,B_2,c)\).  All four source handles are positive Lefschetz
handles and hence have odd (\(-1\) relative-surface) framing.  Modulo two,
cross terms occur twice, so (11) has self-framing parity
\(1-1+1+1=0\).  A positive Lefschetz-framed \(d\)-handle has parity one.
Consequently the explicit relation-module/Andrews--Curtis candidate cannot
itself be the desired framed \(d\)-handle.

This is a certified negative result about **that core class only**.  It neither
classifies all embedded framed disks for \(d\) nor proves that \(t_d\) cannot
extend by some different, non-fiber-preserving diffeomorphism.  It therefore
does not cancel the stabilization in (1).

### 6.1 The full fixed-handlebody slide obstruction

The second copy of the Matsumoto relators and the product handle of
\(\Sigma_2\times D^2\) do not repair the parity mismatch.  In the same basis,
the surface handle has attaching word

\[
R=x_1x_2^{-1}x_3x_4^{-1}x_1^{-1}x_2x_3^{-1}x_4
\tag{12}
\]

and product framing zero.  Use the column order
\((B_0,B_1,B_2,c,R)\).  Exact Fox differentiation gives two syzygies

\[
\begin{aligned}
s_c&=(-v/u,\ v/u,\ -1,\ 1,\ 0),\\
s_R&=(-(1+v/u),\ u+v/u,\ -(u+1),\ 0,\ 1).
\end{aligned}
\tag{13}
\]

The \((0,1,3)\)-row minor of the first three columns is
\(1-v^{-1}\ne0\).  Hence \(B_0,B_1,B_2\) are independent over the
fraction field of \(\Lambda\).  Since the \(c\)-coordinate of \(s_c\) and the
\(R\)-coordinate of \(s_R\) are units, (13) is the **entire** kernel over
\(\Lambda\).  Meanwhile

\[
\operatorname{Fox}(d)
=(1-u)\operatorname{Fox}(B_0)+u\operatorname{Fox}(R),
\tag{14}
\]

so every solution for a lifted \(d\)-core is

\[
a_d+f s_c+g s_R,
\qquad
a_d=(1-u,0,0,0,u),quad f,g\in\Lambda.
\tag{15}
\]

Let \(\epsilon:\Lambda\to\mathbb Z\) be augmentation.  The first four
handles in (15) are odd Lefschetz handles and \(R\) is even, so framing parity
is

\[
P(a)=\sum_{i=0}^{3}\epsilon(a_i)\pmod2.
\]

Equations (13)--(15) give
\(P(a_d)=P(s_c)=P(s_R)=0\).  The actual disk piece has two copies of each
Lefschetz handle.  Their based Fox columns can differ by Laurent units, but
unit rescaling has augmentation one; aggregating each pair therefore leaves
the parity calculation unchanged.

For later equivariant-form work it is useful not to aggregate the duplicate
columns.  Put the nine handles in common-whisker order

\[
(B_0^{(1)},B_1^{(1)},B_2^{(1)},c^{(1)},
  B_0^{(2)},B_1^{(2)},B_2^{(2)},c^{(2)},R).
\]

The universal-cover two-handle boundary then has a free
\(\Lambda\)-kernel of rank six.  An explicit basis consists of the four
duplicate differences followed by the first-copy lifts of \(s_c\) and
\(s_R\).  This is a basis over the Laurent ring itself, not merely over its
fraction field: adjoining the first three coordinate vectors gives a
unimodular basis of \(\Lambda^9\).  The four second-copy coordinates, the
\(R\)-coordinate, and the sum of the two \(c\)-coordinates recover the six
kernel coefficients; the first three coordinates then recover the
complement.

This rank-six statement is only a chain-module calculation for the fixed
disk-piece 2-skeleton.  It does not compute the equivariant intersection
pairing: handle order, framings, equivariant linking, and closing-handle data
are additional inputs.

Consequently, with the one-handlebody fixed, **no sequence of 2-handle slides
among all eight Lefschetz handles and the surface handle can produce a
positive Lefschetz-framed handle along \(d\)**.  This is stronger than the
single-core check above.  Its scope is still precise: it does not cover Kirby
moves that introduce canceling handle pairs, change the one-handlebody, or
realize an extension of \(t_d\) by some mechanism other than such 2-handle
slides.

### 6.2 Why the even candidate does not yet give a tube trick

The parity obstruction should not be reversed into an extension theorem.
There is a sharper exact diagnostic for the displayed coefficient vector

\[
v=(1,-1,1,1)
\]

over ((B_0,B_1,B_2,c)).  In the ordered Lefschetz-thimble convention, the
augmented first-block form is

\[
H=
\begin{pmatrix}
-1&-2&-2&0\\
0&-1&-2&0\\
0&0&-1&0\\
0&0&0&-1
\end{pmatrix},
\qquad
v^{T}Hv=-2.
\tag{15a}
\]

This is an exact algebraic self-value for the displayed ordered-thimble
candidate, not a proof that it is represented by an embedded disk.  More
importantly, the standard extension criteria do not cover this value.
The Hopf-annulus trick requires relative annulus framing (\pm1) and extends
one Dehn twist.  The tube trick requires a *planar* annulus, hence relative
framing zero, and extends the square.  A value of (-2) is neither hypothesis.
See Lawande--Saha, *Surfaces in 4-manifolds and extendible mapping classes*,
Propositions 4.1 and 4.3 in their conventions (locally source-locked at
`tmp/matsumoto_total_space_sources/lawande_saha_2025/LS1arxiv1.tex`, lines
580--636).

Thus the displayed core does not presently prove that (t_d^2) extends.  Nor
does it disprove such an extension: one would still need different embedded
framed geometry, or a theorem that genuinely covers nonzero even relative
framing.  The mere congruence (-2\equiv0\pmod2) is insufficient.

Two further exact checks sharpen this failure.  First, in the free group of
the product handlebody, put

\[
g=x_1x_2^{-1},\qquad B_0=x_1,
\]

with (R) as in (12).  Direct free reduction gives

\[
d=(g^{-1}Rg)(x_2x_1^{-1}x_2^{-1})x_1.
\tag{15b}
\]

Thus (d) is a product of a conjugated surface relator, a conjugated
negative (B_0)-relator, and a positive (B_0)-relator.  Equation (15b) is
an exact chain-level lead for a handle construction, but it is not an
embedded band, a framed disk, or a Kirby-move sequence.

Second, keep the two actual (B_0)-handles separate in the common-whisker
Laurent model.  The particular relative chain

\[
p=B_0^{(1)}-uB_0^{(2)}+uR
\]

has boundary (d) and equivariant self-value (-2).  Subtracting the
duplicate-difference cycle gives another chain with the same boundary,

\[
q=p-(B_0^{(1)}-B_0^{(2)})=(1-u)B_0^{(2)}+uR,
\tag{15c}
\]

whose ordinary self-value is zero but whose full value is

\[
\langle q,q\rangle=-(1-u)(1-u^{-1})=-2+u+u^{-1}\ne0.
\tag{15d}
\]

The ordinary zero is therefore cancellation between deck translates, not a
planar-disk certificate.  Three deterministic finite screens found no
zero-pairing adjustment: all six kernel coefficients constant in
([-2,2]) (15,625 cases); one signed Laurent monomial on one of the six
kernel generators with both exponents in ([-6,6]) (2,028 cases); and one
signed monomial on each of the three (B_i)-duplicate cycles with exponents
in ([-2,2]), restricted to the 46,950 choices having ordinary square zero.
These are bounded falsification checks only, not a nonexistence theorem.

The calibrated (S_{0,6}) model supplies one useful geometric fact but no
missing framing.  The word ((w_4w_3)^3) is the twist about a lamination
(delta), so the separating twist (d=(w_4w_3)^6) descends to
(t_\delta^2).  Exact geometric intersections with (delta) are

\[
i(B_0,\delta)=0,\quad i(B_1,\delta)=2,\quad i(B_2,\delta)=4,
\quad i(c,\delta)=2.
\]

Here the (B_i) denote the downstairs arcs and (c) its downstairs
separating support.  In particular, (B_0) is disjoint from the support of
(d), but its Lefschetz thimble still carries relative framing (-1); arc
disjointness is not a framed compression disk.  Upstairs, (d) is
separating, so no closed curve meets it once and the standard
once-intersection propagation criteria do not directly apply.

Finally, the source audit is genuinely framing-sensitive.  Lawande--Saha's
tube trick assumes a planar relative-zero annulus, and Hirose's original
local deformation likewise begins with the standard planar annulus
(`tmp/matsumoto_total_space_sources/hirose_2005/agt-5-25.tex`, lines
119--133).  Neither source states that arbitrary even relative framing is
sufficient.  Hence there is still no proof that (t_d^2) extends.

### 6.3 Comparison with Lee--Serván

Lee--Serván prove constancy of total spaces for a different family obtained
by Torelli partial conjugations of the even Matsumoto--Cadavid--Korkmaz
factorization.  Their construction has fiber genus \(2g\ge4\), and their
smooth classification uses Liu's theorem after computing \(c_1^2<0\), which
forces the minimal model to be irrational ruled.  Here the fiber genus is two
and \(c_1^2=0\), so that argument does not apply.  Their introduction also
lists genus two as an open case.  Thus their result is an important adjacent
comparison, not an unstabilized solution for the present family.  See
[Lee--Serván, *Infinitely many Lefschetz pencils on ruled
surfaces*](https://math.uchicago.edu/~cservan/lefschetz_ruled.pdf), especially
Remark 1.4, Questions 1.13--1.14, and Proposition 5.2.

### 6.4 The full-pair Rokhlin-form route is inapplicable

Passing from the disk piece to the closed ruled pair does not make the
standard Rokhlin-quadratic-form obstruction available.  In

\[
Y=(S^2\times T^2)\#4\overline{\mathbb {CP}}^{2},
\]

use the ordered basis \((A,B,E_1,\ldots,E_4)\), where
\(A=\{\mathrm{pt}\}\times T^2\), \(B=S^2\times\{\mathrm{pt}\}\),
\(A\cdot B=1\), and \(E_i^2=-1\).  The Matsumoto fiber and the mod-two
Poincaré dual of \(w_2(Y)\) are

\[
[\Sigma]=2A+B-E_1-E_2-E_3-E_4,
\qquad
\operatorname{PD}(w_2(Y))=E_1+E_2+E_3+E_4\pmod2.
\tag{15e}
\]

They differ by \(B\) modulo two.  Equivalently,
\([\Sigma]\cdot A=1\) whereas \(A^2=0\pmod2\), so the fiber embedding is
not characteristic.  Also

\[
H_1(Y;\mathbb Z_2)\cong(\mathbb Z_2)^2.
\tag{15f}
\]

Lawande--Saha's Rokhlin form in the cited setup assumes both a
characteristic embedding and \(H_1(Y;\mathbb Z_2)=0\); neither hypothesis
holds here.  There is a second, independent limitation: \(d\) is separating,
so every \(d^n\) acts trivially on \(H_1(\Sigma_2;\mathbb Z_2)\).  Thus even
a homological quadratic refinement preserved under extension could not
distinguish these powers.

The ordinary exterior-group peripheral system collapses as well.  Put
\(Y^\circ=Y\setminus\operatorname{int}\nu\Sigma\).  The Lefschetz
presentation gives \(\pi_1(Y^\circ)\cong\mathbb Z^2\), with the four fiber
generators mapping to

\[
(0,0),\ (1,0),\ (0,1),\ (-2,1).
\]

The normal meridian of \(\Sigma\) bounds the punctured \((-1)\)-section in
\(Y^\circ\), hence maps to zero.  The exact pointed action of \(d\) preserves
the displayed quotient map.  Consequently precomposing
\(\pi_1(\partial Y^\circ)\to\pi_1(Y^\circ)\) by any \(d^n\) leaves the entire
peripheral homomorphism unchanged.  Thus neither the exterior group nor its
ordinary peripheral inclusion can obstruct extension.

The encoded relative Laurent data do not restore an obstruction.  Over
\(\Lambda=\mathbb Z[u^{\pm1},v^{\pm1}]\), the exact Fox Jacobians satisfy

\[
J_L(d^n)=I+nN_L,quad J_R(d^n)=I+nN_R,quad N_L^2=N_R^2=0,
\]

and, for the homotopy-intersection matrix \(H\),

\[
J_L(d^n)H J_R(d^n)^T=H.
\]

If \(A\) is the three-row Matsumoto relator matrix, then

\[
A J_L(d^n)=(I+nM)A,\qquad M^2=0.
\]

Thus \(d^n\) preserves the encoded equivariant surface pairing and carries
the relator module to itself by a Laurent-unimodular transition.  This is
only a chain-level equivalence.  The framing-parity theorem of Sections
6--6.2 shows exactly why the displayed chain map is not a certificate of
framed 2-handle slides in the fixed handlebody.

This is a scope theorem, not a nonextension theorem.  It closes the obvious
Rokhlin-form, exterior-group, and relative-chain obstruction routes but
neither proves nor disproves extension of \(d^n\) over the full pair
\((Y,\Sigma)\).  The exact hypotheses are
source-locked at
`tmp/matsumoto_total_space_sources/lawande_saha_2025/LS1arxiv1.tex`, lines
284--338; the local Hopf- and tube-trick criteria are at lines 580--636.

### 6.5 The Ozbagci--Stipsicz twisted double is a different family

The classical noncomplex Matsumoto self-sums do not settle the present
question.  Ozbagci--Stipsicz use

\[
F F^{h^n},\qquad h=D(a_2),
\]

where \(a_2\) is nonseparating.  Their exact presentation reduces to

\[
\pi_1(B_n)=
\langle a_2,b_2\mid[a_2,b_2],a_2^n\rangle
\cong\mathbb Z\oplus\mathbb Z_n.
\tag{15g}
\]

Our conjugator \(d\) is separating and Torelli, and
\(\pi_1(X_n)\cong\mathbb Z^2\) for every \(n\).  Thus their complex-surface
obstruction applies to a genuinely different twisted-sum direction.  The
comparison is source-locked at
`tmp/matsumoto_total_space_sources/ozbagci_stipsicz_1998/bur.tex`, lines
99--164.

## 7. The exact (w_2)-type and the ordinary reduced lattice

There is one further unstabilized invariant that can now be computed exactly.
It does not decide homeomorphism, but it removes the normal-(1)-type ambiguity
from the equivariant-form route.

Write

\[
Y=(S^2\times T^2)\#4\overline{\mathbb {CP}}^{\,2}.
\]

In the resolved-surface model of a Matsumoto fiber, let
(A=\{\mathrm{pt}\}\times T^2), (B=S^2\times\{\mathrm{pt}\}), and let
(E_1,\ldots,E_4) be the exceptional classes.  Then

\[
[\Sigma]=2A+B-E_1-E_2-E_3-E_4.
\tag{16}
\]

The identity-glued self-sum (X_0=Y\#_\Sigma Y) is the manifold denoted
(X') in [Akhmedov--Baykur--Park, Section
3.1](https://arxiv.org/abs/math/0703480).  Their construction gives
(\pi_1(X_0)=\mathbb Z^2), with classifying map induced on either copy of
(Y) by projection to (T^2).  Using parallel copies where necessary, form

\[
G=A\# A',\qquad
R_i=E_i\# A',\qquad
S_j=A\# E'_j
\quad (1\leq i,j\leq4).
\]

Together with a fiber (\Sigma) and the two rim/dual hyperbolic pairs
((R_a,\Sigma_b)), ((R_b,\Sigma_a)), these give the ordered basis

\[
(\Sigma,G,R_1,\ldots,R_4,S_1,\ldots,S_4,
  R_a,\Sigma_b,R_b,\Sigma_a)
\tag{17}
\]

of (H_2(X_0;\mathbb Z)).  The first ten classes have intersection matrix

\[
Q_{10}=
\begin{pmatrix}
0&1&1&1&1&1&1&1&1&1\\
1&0&0&0&0&0&0&0&0&0\\
1&0&-1&0&0&0&0&0&0&0\\
1&0&0&-1&0&0&0&0&0&0\\
1&0&0&0&-1&0&0&0&0&0\\
1&0&0&0&0&-1&0&0&0&0\\
1&0&0&0&0&0&-1&0&0&0\\
1&0&0&0&0&0&0&-1&0&0\\
1&0&0&0&0&0&0&0&-1&0\\
1&0&0&0&0&0&0&0&0&-1
\end{pmatrix},
\tag{18}
\]

and the last four contribute (H\oplus H).  The total determinant is
(-1), so the displayed full-rank collection is indeed an integral basis.
The degrees under the classifying map (c:X_0\to T^2) are

\[
\delta=(2,2,1,1,1,1,1,1,1,1,0,0,0,0).
\tag{19}
\]

Here (A\to T^2) has degree one, (B) and the exceptional classes have
degree zero, and each rim/dual torus has cyclic image on fundamental group.
The diagonal of the full intersection matrix agrees with (\delta) modulo
two.  Consequently, if (\omega) generates
(H^2(T^2;\mathbb Z/2)), then

\[
\boxed{w_2(X_0)=c^*\omega.}
\tag{20}
\]

This class is nonzero, since it evaluates nontrivially on every (R_i) and
(S_j), but it pulls back to zero on the universal cover.  Thus (X_0) is
of **type III**: it is nonspin and its universal cover is spin.  Since
(S^2\times S^2) is spin, the one-stable diffeomorphisms in (1) preserve
this type.  Therefore every (X_n) is type III.

There is also a useful exact integral shadow of the still-unknown equivariant
form.  The Poincare dual of (c^*\omega), using the integral generator before
reduction modulo two, is represented in (17) by

\[
K=(2,-6,1,1,1,1,1,1,1,1,0,0,0,0),
\qquad QK=\delta,
\qquad K^2=0.
\tag{21}
\]

An explicit unimodular change of basis sends (Q_{10}) to
(\langle1\rangle\oplus9\langle-1\rangle) and sends (K) to
(3h-e_1-\cdots-e_9).  The eight standard roots

\[
e_i-e_{i+1}\ (1\leq i\leq7),
\qquad h-e_1-e_2-e_3
\]

have negative-(E_8) Gram matrix of determinant one and, together with (K),
form the degree kernel.  Hence

\[
\boxed{
\ker(c_*:H_2(X_0)\to H_2(T^2))/\langle K\rangle
\cong -E_8\oplus2H.}
\tag{22}
\]

Equation (22) is the ordinary, augmentation-level target for the reduced
equivariant form.  It is **not** a proof that the form over
(\mathbb Z[\mathbb Z^2]) is extended from the integers.  The missing step is
still to construct a full liftable surface basis, or otherwise compute the
intersections with nontrivial deck translates.  This distinction matters:
the examples lie outside a range where algebraic cancellation may simply be
assumed; compare [Bais--Torres--Zuddas, Sections
3--4](https://arxiv.org/abs/2410.06642).

### 7.1 A formal equivariant thimble calculation and the exact saturation gap

The common-whisker Fox kernel in Section 6.1 can be equipped with the
standard ordered-thimble pairing.  This gives a sharper stopping point, but
not the full equivariant intersection form.  Put

\[
\Lambda=\mathbb Z[u^{\pm1},v^{\pm1}].
\]

For the chosen polygon basis, the quotient of the homotopy-intersection
pairing has generator matrix

\[
B=
\begin{pmatrix}
0&u&v&v/u^2\\
-1&u-1&u+v-1&u-1+v/u^2\\
-1&-1&v-1&v-1+v/u^2\\
-1&-1&-1&-1+v/u^2
\end{pmatrix}.
\tag{23}
\]

This is evaluated from the Fox-pairing formula

\[
\eta(a,b)=\sum_{r,s}\partial_r(a)B_{rs}\partial^s(b).
\tag{24}
\]

The distinction between left derivatives (\partial_r) and right derivatives
(\partial^s) is essential.  At (u=v=1), (23) specializes to the ordinary
intersection matrix of the cover basis.  The formula and its weak
skew-symmetry come from the homotopy-intersection pairing of
[Massuyeau--Turaev](https://arxiv.org/abs/1109.5248); the ordered
upper-triangular thimble convention is the one used by
[Auroux](https://arxiv.org/abs/math/0412120).

Use the sixteen ordered vanishing handles

\[
(B_0,B_1,B_2,c)^4
\]

and the product-framed surface handle (R).  Let (Q) have diagonal (-1) on
the first sixteen handles, entries
(q_{ij}=\eta(\delta_i,\delta_j)) for (i<j), and zero entries involving (R).
Let (K) be the (17\times14) matrix whose columns are the twelve block
differences and the two lifted syzygies (s_c,s_R).  Direct Fox replay gives
(\partial K=0).  The formal equivariant thimble form is

\[
H=K^TQ\overline K.
\tag{25}
\]

Every entry of (25) has been reconstructed by an independent checker.  The
result is Hermitian.  Two explicit independent Laurent vectors lie in its
radical, while the principal submatrix on cycle indices (2,\ldots,13) has

\[
\det H_{2,\ldots,13}
=u+2+u^{-1}
=(u+1)(u^{-1}+1).
\tag{26}
\]

Thus (H) has rank exactly twelve over (\mathbb Q(u,v)).  The artifact records
the two radical vectors, the complete (14\times14) matrix, and the exact
Bareiss replay of (26).  No claim is made that the displayed Laurent vectors
form a saturated basis of the integral radical.

After augmentation, (H) has rank twelve and a two-dimensional radical.  The
same minor has determinant (4), whereas the ordinary reduced lattice in
(22) is unimodular.  In particular, the displayed ordinary rank-twelve
thimble span is an index-two shadow of the completed reduced lattice.  Over
(\Lambda), (26) exhibits the corresponding norm-(u+1) defect.

This calculation identifies rather than closes the *equivariant* gap.  The
formal thimble lattice belongs to the relative two-skeleton.  To obtain the
reduced equivariant intersection form of (X_0), one still needs compatible
(Lambda)-lifts of the closing cap, section handle, and three-handle image,
and must prove the resulting integral saturation.  Quotienting the
fraction-field radical or adjoining (1/(u+1)) without that geometric datum
would be unjustified.  Accordingly, this subsection is classified as
**formal** evidence, not as an unstabilized homeomorphism or diffeomorphism
theorem.

### 7.2 Exact ordinary cap and section completion

At augmentation there is one additional integral relation among the first
three vanishing-handle boundaries:

\[
\partial B_0=(1,0,0,0),\qquad
\partial B_1=(3,-2,1,-1),\qquad
\partial B_2=(2,-2,1,-1),
\]

so

\[
q=-B_0+B_1-B_2
\tag{27}
\]

is a cycle.  It is genuinely augmentation-only: no Laurent lift of (q) is
being asserted.  The two syzygies already present in (25) specialize to
(q+c) and (2q+R), which explains exactly why the rank-twelve thimble span
missed the primitive class (q).

The identity self-sum has a distinguished section (S) of square (-2), since
its boundary lift is (F^2=t_\delta^2).  In the standard sectioned Lefschetz
handle decomposition, the fiber handle (R) and the section handle satisfy

\[
R^2=0,\qquad R\mathbin{\cdot}S=1,\qquad S^2=-2,
\tag{28}
\]

and (S) is disjoint from the vanishing thimbles.  This is the fiber/section
part of the handle decomposition described in Appendix A of
[Hamada--Hayano](https://doi.org/10.2140/agt.2018.18.1515); the relation
between boundary-twist exponent and section square is the one recorded by
[Baykur--Hayano](https://arxiv.org/abs/1504.03051).

Adjoin (q) and (S) to the fourteen augmented columns of (K).  The resulting
sixteen cycles, together with the first (B_0)- and (B_1)-handle coordinate
vectors, form a basis of the full eighteen-dimensional two-handle lattice;
the displayed completion has determinant (-1).  Hence these sixteen cycles
are an integral basis of (\ker\partial_2).  Extending the augmented thimble
matrix by (28) gives a symmetric (16\times16) cycle form (G).  Its radical is
generated by the two recorded primitive vectors; the fourteen coordinate
vectors with indices (2,\ldots,15), followed by those radical vectors, have
determinant (1).  On the fourteen-coordinate complement,

\[
\det G_{2,\ldots,15}=-1,
\qquad
\operatorname{inertia}(G_{2,\ldots,15})=(3,11).
\tag{29}
\]

The exact inertia calculation uses rational congruence elimination, not
floating-point eigenvalues.  There are four closing three-handles.  Since
(b_3=b_1=2), their image has rank two and lies in the radical of (G).
Moreover, (H_2(X_0;\mathbb Z)) is torsion-free, so that image is primitive.
The computed radical is also primitive of rank two; consequently the two
subgroups agree.  Thus (G/\operatorname{rad}G) is exactly the ordinary
intersection lattice of (X_0): it is unimodular of rank fourteen and
signature (-8), in agreement with Section 7.

This closes the ordinary augmentation defect in (26).  It does **not** lift
(q), (S), or the closing three-handle image over (\Lambda), and therefore
does not compute the reduced equivariant form.

### 7.3 Section completion and the exact all-(n) congruence

Retaining the section handle closes the Laurent-level saturation defect.  The
geometric identification is the standard Lefschetz handle construction, not
an extra figure assumption.  Hamada--Hayano's Appendix A decomposes the total
space into the fiber handle, the ordered Lefschetz handles, the section
handle, the closing three-handles, and the four-handle.  Auroux's ordered
thimble formula gives the upper-triangular handle pairing.  Replacing ordinary
curve intersection by the Massuyeau--Turaev homotopy-intersection pairing is
exactly its lift to the universal cover.

The section core can be based in the cap through the common basepoint.  It has
zero cellular boundary, is disjoint from every vanishing thimble, pairs once
with the fiber handle at the identity deck element, and has square (-2).
The last value is also read directly from the boundary relation
(F^2=t_\delta^2).  Choosing another lift only multiplies the section basis
vector by a Laurent unit.  Thus the following common-whisker matrix is the
actual equivariant handle pairing.

Let (J_L) and (J_R) be the left and right Fox Jacobians of (d).  The exact
calculation gives

\[
J_L=I+N_L,\qquad J_R=I+N_R,\qquad N_L^2=N_R^2=0.
\tag{30}
\]

The action of (d) on the quotient (\mathbb Z^2) is trivial.  Hence the Fox
chain rule gives (J_L(d^n)=I+nN_L) and
(J_R(d^n)=I+nN_R) for every integer (n).  If (B) denotes the
Massuyeau--Turaev generator matrix from Section 7.1, then

\[
N_LB+B N_R^T=0,
\qquad
N_LB N_R^T=0.
\tag{31}
\]

On the three independent Matsumoto boundary rows
(A=(\operatorname{Fox}(B_0),\operatorname{Fox}(B_1),
\operatorname{Fox}(B_2))^T), one obtains an explicit matrix (M) with

\[
M^2=0,
\qquad
A J_L=(I+M)A.
\tag{32}
\]

Thus the boundary transition is exactly (T_n=I+nM), not a finite-exponent
interpolation.

Use the eighteen two-handles

\[
(B_0,B_1,B_2,c)^2,
(B_0^{d^n},B_1^{d^n},B_2^{d^n},c^{d^n})^2,
R,S.
\]

The twelve transported block differences, the (c)-syzygy, the surface
syzygy, and (S) give fifteen Laurent cycles.  Together with the first three
(B)-handle coordinate vectors, they form a basis of the full rank-eighteen
two-handle module.  This is checked by an exact unit determinant, including
independent reconstructions at (n=-1,0,1,2,3).

Let (H_n) be the resulting (15\times15) Hermitian cycle matrix.  Denote its
principal submatrix on cycle indices

\[
(0,1,2,3,4,5,6,7,8,12,13,14)
\]

by (P_n).  It has the exact quadratic form

\[
P_n=P_0+n\Delta_1+\binom n2\Delta_2.
\tag{33}
\]

Indeed, the thimble and cycle matrices are linear in (n) by (30)--(32), so
(H_n) has degree at most three; its exact third forward difference vanishes.
Every entry of (P_n) therefore has degree at most two.  The checker evaluates
(\det(P_n)-1) at the twenty-five integers (-12,-11,\ldots,12).  Since its
degree is at most (12\cdot2=24), this proves the polynomial identity

\[
\boxed{\det P_n=1\quad\text{for every }n\in\mathbb Z.}
\tag{34}
\]

This is exact Laurent arithmetic, not numerical sampling: the degree bound
and twenty-five roots constitute the certificate.  At augmentation, (P_n) is
independent of (n), even, unimodular, and has inertia ((2,10)); its ordinary
isometry type is (-E_8\oplus2H).

The determinant calculation is not the end of the algebra.  Write

\[
P_n=P_0+nL+n^2Q,
\qquad
Q=\frac{\Delta_2}{2},
\qquad
L=\Delta_1-Q.
\tag{35}
\]

The artifact records explicit Laurent vectors (r,x,z), with (r) a row and
(x,z) columns, and (\alpha=1-u^2).  Put

\[
A=xr,
\qquad
B=\alpha zr.
\]

They satisfy, by exact Laurent replay,

\[
r x=r z=0,
\qquad
A^2=AB=BA=B^2=0,
\tag{36}
\]

and

\[
\begin{aligned}
L&=A^*P_0+P_0A,\\
Q&=A^*P_0A+B^*P_0+P_0B,\\
0&=A^*P_0B+B^*P_0A=B^*P_0B.
\end{aligned}
\tag{37}
\]

Consequently

\[
U_n=I+nA+n^2B,
\qquad
U_n^{-1}=I-nA-n^2B,
\tag{38}
\]

is Laurent-unimodular for every integer (n), and direct expansion using
(36)--(37) gives the polynomial identity

\[
\boxed{U_n^*P_0U_n=P_n\quad(n\in\mathbb Z).}
\tag{39}
\]

Thus (U_m^{-1}U_n) gives a pairwise congruence from (P_m) to (P_n).  No
(\mathrm{GL}(2,\mathbb Z))-change of quotient variables is needed.

It remains to identify which part of the cellular form survives the closing
three-handles.  Let (C_n=\ker\partial_2).  The exact basis completion above
gives (C_n\cong\Lambda^{15}).  Since (P_n) has unit determinant,

\[
C_n=P_n\oplus P_n^\perp.
\]

After localization to (\mathbb Q(u,v)), Poincare duality and Euler
characteristic give (\dim H_2=12).  Hence (P_n^\perp) is the rank-three
radical of the cycle pairing.  The image of (\partial_3) lies in this
radical.  Quotienting first by (\operatorname{im}\partial_3) and then by the
radical therefore leaves the nonsingular summand unchanged:

\[
\boxed{(\pi_2(X_n)^\dag,s_{X_n}^\dag)\cong(\Lambda^{12},P_n).}
\tag{40}
\]

This observation is why no explicit three-handle matrix is needed.

Finally, every (X_n) has (\pi_1=\mathbb Z^2=B(1)), type III, and
Kirby--Siebenmann invariant zero.  Equations (39)--(40) give an isometry of
their reduced equivariant intersection forms using the identity automorphism
of (\mathbb Z^2).  Hambleton--Kreck--Teichner's Theorem A, together with their
equivalence between full and reduced-form isometry, therefore yields

\[
\boxed{X_m\cong_{\mathrm{homeo}}X_n\quad\text{for all }m,n\in\mathbb Z.}
\tag{41}
\]

This is a topological theorem obtained independently of the extension
construction.  Neither the Laurent congruence nor the HKT realization theorem
supplies an unstabilized diffeomorphism by itself; the separate
section-completed pair-extension theorem in Section 1 does.

## 8. Ordinary Seiberg--Witten theory is constant

The following smooth calculation is now an independent consistency check on
the diffeomorphism theorem, and records exactly what ordinary gauge theory
sees in the displayed surgery family.

### Theorem (complete ordinary basic-class set)

Let (K_n) be the symplectic canonical class of (X_n), using the symplectic
form supplied by the fiber sum, equivalently by the fibered Luttinger-surgery
construction.  Then

\[
\boxed{\mathcal B(X_n)=\{K_n,-K_n\}\quad\text{for every }n\in\mathbb Z.}
\tag{42}
\]

With the symplectic homology orientation,

\[
SW_{X_n}(K_n)=1,
\qquad
SW_{X_n}(-K_n)=-1.
\tag{43}
\]

Thus the ordinary Seiberg--Witten basic-class package does not distinguish
the members of the family.  This statement does not identify the manifolds
smoothly and does not compute the common zero-surgery term in the
Morgan--Mrowka--Szabó formula.

### Proof

The proof uses only surfaces that survive the twisted gluing.  In each
Matsumoto piece put

\[
Y=(S^2\times T^2)\#4\overline{\mathbb {CP}}^{\,2},
\qquad
[\Sigma]=2A+B-E_1-E_2-E_3-E_4.
\]

Represent (d^n) by a symplectomorphism supported in an annulus around (d).
The finitely many points used in the internal sums can be chosen outside that
annulus.  Consequently every (X_n=Y\#_{\Sigma,d^n}Y) contains the ten
symplectic surfaces

\[
\Sigma,\quad G=A\#A',\quad
R_i=E_i\#A',\quad S_j=A\#E'_j
\qquad(1\leq i,j\leq4).
\tag{44}
\]

Here (\Sigma) and (G) have genus two and square zero, while every (R_i) and
(S_j) is a torus of square (-1).  Their intersections are the matrix
(Q_{10}) in (18).  Since (d) is Torelli, the integral Mayer--Vietoris map is
the same for every exponent.  The remaining rank-four part consists of a
primitive rank-two rim subgroup (\mathcal R_n), represented by Lagrangian
square-zero tori, and an algebraic dual rank-two subgroup.  No assertion that
the two *geometric* dual tori displayed for the identity gluing remain tori
after twisting is needed.

Let (\beta) be a basic class.  Adjunction on the two rim tori gives
(\beta\cdot\mathcal R_n=0), so the coefficients of the algebraic duals
vanish.  Since (H_1(X_n;\mathbb Z)) is torsion-free, there is no hidden
torsion term, and we may write

\[
\beta=
a\Sigma+bG+\sum_{i=1}^4r_iR_i+\sum_{j=1}^4s_jS_j+\rho,
\qquad \rho\in\mathcal R_n.
\tag{45}
\]

Characteristic parity gives (a,b) even and every (r_i,s_j) odd.  The
generalized adjunction inequality applied to (44) gives

\[
|a|\leq2,
\quad
\left|b+\sum r_i+\sum s_j\right|\leq2,
\quad
|a-r_i|\leq1,
\quad
|a-s_j|\leq1.
\tag{46}
\]

Every (X_n) is symplectic with (b_2^+=3), hence is of Seiberg--Witten simple
type.  Since (2e+3\sigma=0),

\[
0=\beta^2=
2a\left(b+\sum r_i+\sum s_j\right)
-\sum r_i^2-\sum s_j^2.
\tag{47}
\]

Equations (46)--(47) have exactly two solutions modulo (\mathcal R_n).  If
(a=0), the last two sums in (47) are at least eight, a contradiction.  If
(a=2), parity and (46) make every leaf coefficient (1) or (3).  Put
(B=b+\sum r_i+\sum s_j).  Then (B) is even, (|B|\leq2), and
(4B=\sum r_i^2+\sum s_j^2\geq8).  Hence (B=2), every leaf coefficient is
(1), and (b=-6).  The case (a=-2) is the negative solution.  Therefore

\[
\beta\in K_*+\mathcal R_n
\quad\text{or}\quad
\beta\in-K_*+\mathcal R_n,
\qquad
K_*=2\Sigma-6G+\sum R_i+\sum S_j.
\tag{48}
\]

The actual canonical class (K_n) lies in the positive coset in (48), by
symplectic adjunction.  Every rim class has zero symplectic area because its
representing torus is Lagrangian.  Thus any other basic class in
(K_*+\mathcal R_n) would have the same pairing with the symplectic form as
(K_n).  Taubes's strict inequality excludes such a class unless it equals
(K_n).  Applying the same argument to the negative of a basic class leaves
only (-K_n) in the other coset.  Finally Taubes gives the first value in
(43), and conjugation gives the second because
((e+\sigma)/4=(12-8)/4=1).

This is the eight-leaf adjunction calculation used by
[Akhmedov--Baykur--Park](https://arxiv.org/abs/math/0703480), now applied to
the persistent surface system rather than to the identity-gluing dual tori.
The rim-torus and strict-area step is also the mechanism recorded by
[Muñoz](https://arxiv.org/abs/dg-ga/9511012), especially his discussion after
Theorem 25.  The exact finite coefficient calculation is independently
replayed in the repository artifact; the geometric inputs above remain an
ordinary mathematical proof.

### Why the identity dual-torus shortcut was not used

For the identity gluing, ABP exhibit two rim/dual hyperbolic pairs as
embedded tori.  It would be unsafe simply to transport the dual tori through
the present twist.  The exact separating-splitting calculation gives
(\vartheta(s_d)=\{1,1\}), and the integral Matsumoto vanishing lattice meets
each side of (d) trivially.  The proof above avoids that gap: only the rim
tori must remain embedded and Lagrangian; their duals are used algebraically.

### The marked ordinary Seiberg--Witten lattice is also constant

Merely knowing that every member has two unit basic classes would leave one
possible ordinary Seiberg--Witten obstruction: the lattice orbit of the
canonical class might depend on (n).  It does not.  For all (m,n), there is
an integral isometry

\[
\boxed{
(H_2(X_m;\mathbb Z),Q_m,\{\pm K_m\})
\cong
(H_2(X_n;\mathbb Z),Q_n,\{\pm K_n\}).}
\tag{49}
\]

Indeed, (H_1(X_n;\mathbb Z)=\mathbb Z^2) and Poincare duality imply that
(H_2(X_n;\mathbb Z)) is torsion-free.  Its intersection form is odd,
unimodular, and has signature ((3,11)), because the persistent (R_i) have
square (-1).  Hence it is (I_{3,11}).  The canonical class is
characteristic, has square

\[
K_n^2=2e(X_n)+3\sigma(X_n)=0,
\]

and is primitive: symplectic adjunction on any (R_i) gives
(K_n\mathbin{\cdot}R_i=1).

For completeness, the relevant orbit argument is elementary in this case.
In an odd unimodular lattice (L), let (k) be primitive, characteristic, and
square zero.  Choose (y) with (k\cdot y=1), and replace it by

\[
y+\frac{1-y^2}{2}k
\]

so that (y^2=1).  Then (y) and (k-y) span (I_{1,1}), with (k=y+(k-y)).
Their orthogonal complement is even, unimodular, and has signature
((2,10)), hence is (-E_8\oplus2H).  Thus every such pair ((L,k)) is
isometric to the same standard pair.  Equivalently, this is the applicable
case of Wall's transitivity theorem for primitive vectors of fixed square,
divisibility, and type; here
(\operatorname{rank}L-|\sigma(L)|=14-8=6\geq4).  If required, the isometry
can be adjusted in the even complement to preserve a chosen orientation of
a maximal positive subspace.

Consequently the support, coefficients, and marked integral-lattice orbit of
the ordinary Seiberg--Witten invariant all agree.  No computation of the
unknown rim component of (K_n) is needed.  This closes the ordinary
Seiberg--Witten route in its full lattice-marked form; it still does not prove
that the manifolds are diffeomorphic.

The lattice-orbit input is [Wall, *On the orthogonal groups of unimodular
quadratic forms*](https://doi.org/10.1007/BF01440955), Math. Ann. 147
(1962), 328--338.

### The canonical class is the classifying-space class

There is a seemingly stronger marked invariant available because every
orientation-preserving diffeomorphism of a member of the family induces an
automorphism of

\[
\pi_1(X_n)\cong\mathbb Z^2.
\]

Let \(c_n:X_n\to B\mathbb Z^2=T^2\) be a classifying map and choose a
generator \(\eta\in H^2(T^2;\mathbb Z)\).  Up to changing \(\eta\) to
\(-\eta\), put \(u_n=c_n^*\eta\).  The candidate marked datum is the pair
\((K_n,u_n)\), rather than the unmarked lattice orbit of \(K_n\).  In fact it
also collapses:

\[
\boxed{K_n=c_n^*\eta\quad\text{for every }n\in\mathbb Z,}
\tag{50}
\]

after choosing the generators compatibly.  Intrinsically, without choosing
an orientation of \(\mathbb Z^2\), this says

\[
\{\pm K_n\}=\{\pm c_n^*\eta\}.
\tag{51}
\]

For the identity sum, adjunction on the fourteen surfaces in (17) gives the
canonical-class pairing vector

\[
(2,2,1,1,1,1,1,1,1,1,0,0,0,0)=\delta.
\]

The first two entries come from the square-zero genus-two surfaces
\(\Sigma,G\), the next eight from the square-minus-one symplectic tori
\(R_i,S_j\), and generalized adjunction gives zero on the two rim tori and
their square-zero dual tori.  Equation (19) is exactly the evaluation vector
of \(c_0^*\eta\).  Since the intersection form (18), augmented by the two
hyperbolic pairs, is unimodular, the equality of evaluations proves
\(K_0=c_0^*\eta\).  In the homology coordinates of (17), both Poincare duals
are the vector in (21).

It remains to transport the equality through one adjacent surgery.  Let

\[
C_n=X_n\setminus\operatorname{int}\nu T_n
   =X_{n+1}\setminus\operatorname{int}\nu T_n'
\]

be the common complement of the surgery torus and its core.  Both \(T_n\)
and \(T_n'\) are nullhomologous: in the fibered-Luttinger model each is the
boundary of \(S\times\gamma\).  For either filling, the pair sequence and
the Thom isomorphism identify the kernel of

\[
H^2(X;\mathbb Z)\longrightarrow H^2(C_n;\mathbb Z)
\]

with the image of the Thom class, namely \(\mathbb Z\,PD[T]\).  Nullhomology
makes that image zero, so both restriction maps are injective.

The two filling kernels in \(\pi_1(C_n)\) are normally generated by
\(\mu_T\) and \(\mu_T^{\,\pm1}d\), respectively.  Equation (4) therefore
makes them identical.  The classifying maps on the two fillings can be
chosen to restrict to the same map \(C_n\to B\mathbb Z^2\).  On the other
hand, the Luttinger-surgery symplectic structures and canonical-bundle
trivializations agree on the common complement.  Thus both \(K_n,K_{n+1}\)
and \(c_n^*\eta,c_{n+1}^*\eta\) restrict in matching pairs.  Injectivity on
the upper filling transports (50) from \(n\) to \(n+1\); inverse surgery
gives all integers.

The relative canonical-class input is precisely the construction in
[Auroux--Donaldson--Katzarkov, Section
2.2](https://arxiv.org/abs/math/0206005): the two canonical classes are
images of one relative canonical class, with the canonical-bundle
trivializations agreeing on the punctured neighborhood.  Here the possible
ambiguity is a multiple of \(PD[T_n']\), which vanishes because the core is
nullhomologous.

Combining (42) and (50) gives the intrinsic reformulation

\[
\mathcal B(X_n)=\{\pm c_n^*\eta\}
\]

with unit Seiberg--Witten coefficients.  Consequently the canonical class
marked by the canonical \(B\pi_1\)-class is not a stronger smooth invariant
for this family.  This is a rigorous negative result about that candidate;
it is not, by itself, a proof of the diffeomorphism theorem in Section 1.

### The common zero-surgery orbit sums vanish

The fixed-complement description (2b) permits a complete audit of what the
ordinary Morgan--Mrowka--Szabó surgery formula can still see.  To avoid
confusing the exponent-zero member with a zero surgery, write

\[
Z=(X_0)_{T,d}(0)
\]

for the filling whose meridian is attached along (d).  Since (d) is already
nullhomologous in the complement, this filling does not kill the extra
meridional generator in (7).  Torus surgery preserves Euler characteristic
and signature, so

\[
b_1(Z)=3,\qquad
(b_2^+(Z),b_2^-(Z))=(4,12).
\tag{52}
\]

Let (T_Z) denote the homologically essential core torus in (Z).  For any
relative characteristic class to which the filling formula applies, choose
corresponding classes (k) on (X_0), (k_n) on (X_n), and (k_Z) on (Z).  With
homology orientations induced from the common complement, the formula is

\[
SW_{X_n}(k_n)
=SW_{X_0}(k)
+n\sum_{i\in\mathbb Z}
  SW_Z\bigl(k_Z+2i\,PD[T_Z]\bigr).
\tag{53}
\]

The complete basic-class theorem determines the coefficient of (n) in every
case.  On the positive and negative canonical correspondences, the absolute
value of both filling invariants is one.  Even if their signs relative to the
common-complement homology orientation have not been fixed in advance,
applying (53) at both (n=1) and (n=-1) forces the affine coefficient to be
zero.  For every other correspondence both filling invariants vanish, so the
same conclusion is immediate.  Hence

\[
\boxed{
\sum_{i\in\mathbb Z}
SW_Z\bigl(k_Z+2i\,PD[T_Z]\bigr)=0
\quad\text{for every relative correspondence class}.}
\tag{54}
\]

This is the strongest conclusion justified by ordinary surgery theory here.
It says that the entire common zero-surgery contribution vanishes **after
summation along each core-torus orbit**.  It does not say that every
individual (SW_Z(k_Z+2iPD[T_Z])) vanishes: nonzero terms could cancel inside
an orbit.  Thus neither the Seiberg--Witten formal series of (Z) nor a
Floer-theoretic invariant of the marked complement has been computed.

Equation (53) is the nullhomologous-torus specialization of
[Morgan--Mrowka--Szabó, Theorem
1.1](https://doi.org/10.4310/MRL.1997.v4.n6.a11); the same specialization is
recorded explicitly in Akhmedov--Baykur--Park, equation (2).  Equation (54)
explains why the ordinary MMS orbit-sum route cannot distinguish the
(X_n).  Individual relative terms remain uncomputed and may still encode the
displayed marked torus complement.

### Characteristic finite covers are forced to agree, although their surgery formulas remain uncomputed

For each integer (q\geq2), let (\widetilde X_n^{(q)}) be the connected cover
corresponding to the characteristic subgroup

\[
q\mathbb Z^2<\pi_1(X_n)\cong\mathbb Z^2.
\]

Every automorphism of (\mathbb Z^2) preserves this subgroup.  Consequently,
the diffeomorphisms from Section 1 lift to diffeomorphisms
(\widetilde X_m^{(q)}\to\widetilde X_n^{(q)}).  Thus characteristic covers
cannot distinguish the unmarked total spaces.  Their elementary topology is
fixed:
the degree is (q^2), their fundamental group is again (\mathbb Z^2), and

\[
e=12q^2,\qquad \sigma=-8q^2,\qquad
(b_1,b_2^+,b_2^-)=(2,\,2q^2+1,\,10q^2+1).
\tag{55}
\]

The fixed-complement surgery model also lifts exactly, but it becomes a
multi-torus problem.  Both generators of (\pi_1(T)) die in (\pi_1(X_0)):
the (d)-direction dies by (3)--(4), and the (\gamma)-direction bounds in a
section over a disk in the base.  Thus (T) has (q^2) disjoint lifts, and
(\widetilde X_n^{(q)}) is obtained from (\widetilde X_0^{(q)}) by applying the
same coefficient-(n) surgery simultaneously to this deck orbit of (q^2)
tori.  For (n=0), the elliptic description of (X_0) pulls back along the
degree-(q^2) cover of its (T^2)-base; in particular the starting cover is
explicit and has (2q^2) fibers of type (I_0^*).

What is not determined **directly from the simultaneous-surgery formula** is
the Seiberg--Witten invariant of these covers.  Morgan--Mrowka--Szabó's
one-torus formula sums over all extensions of one relative spin-c structure.
Iterating it over the (q^2) lifts requires relative invariants for intermediate
partial zero surgeries.  Equation (54) gives only the downstairs orbit sum;
it supplies neither the individual summands nor their multi-torus lifts.
Muñoz's genus-at-least-two gluing formulas likewise determine specified sums
and extremal sectors, leaving higher-sector relative data as additional
input.  The lifted diffeomorphisms prove equality of all closed cover
invariants nevertheless.

A return to this calculation would therefore address the **marked** torus
complement or provide an independent formula, not distinguish the unmarked
closed manifolds.  The source boundaries are
[Morgan--Mrowka--Szabó, Theorem
1.1](https://doi.org/10.4310/MRL.1997.v4.n6.a11) and
[Muñoz, especially Theorem 25 and the subsequent
remarks](https://arxiv.org/abs/dg-ga/9511012).

### Smooth enhancements of the rim class: the remaining marked question

The lifted rim class does not distinguish the unmarked total spaces: the
pair-extension theorem already makes those spaces diffeomorphic, and equation
(6h) with (r\tau_n=0) shows that the explicit all-(n) reduced-form congruence
also fixes the marked Laurent class.  The old feasibility screen is now best
read as a list of possible invariants of the **displayed surgery tori or
complements**, not as a route to different closed smooth types:

| candidate | current status | possible remaining use |
|---|---|---|
| smooth invariants of ((X_n,T_n)) | the complement and peripheral algebra are explicit | distinguish marked embedded tori, if the pair invariants can be computed |
| ordinary Seiberg--Witten theory | complete and constant, including the canonical/classifying-space package and MMS orbit sums | consistency check only |
| characteristic-cover Seiberg--Witten theory | closed values forced equal; direct multi-torus calculation absent | study marked lifts of the surgery tori |
| relative Bauer--Furuta theory | a suitable (T^3)-gluing framework exists, but the relative complement class is uncomputed | potentially distinguish marked boundary states |
| relative Donaldson, monopole-Floer, or instanton-Floer refinements | the required boundary state is uncomputed | potentially distinguish marked complements |

The Bauer--Furuta row deserves a precise qualification.  Manolescu's original
relative gluing theorem assumes (b_1) zero on the boundary components in its
cobordism formulation.  Khandhawit--Lin--Sasahira construct unfolded relative
invariants for general three-manifolds and a gluing theorem that includes
positive-(b_1) boundaries.  Their introduction singles out log transforms and
other operations along (T^3), but describes using this machinery to *compute*
Bauer--Furuta invariants beyond ordinary Seiberg--Witten theory as a long-term
goal.  Thus their theorem identifies exactly the missing datum here: the
unfolded relative invariant of the fixed complement.  It does not calculate
that datum from (P_n), the ordinary basic classes, or (54).

The primary source is
[Khandhawit--Lin--Sasahira](https://arxiv.org/abs/1809.09151), especially the
gluing discussion and the paragraph on (T^3)-operations.  The locally locked
source is
`tmp/matsumoto_total_space_sources/kls_2018/source.tar`, SHA-256
`800bf565c69e10193db78f3d13e1421f20b1f0d54bf159d402e27159e19bcc34`;
after decompression, the relevant statements are lines 228--282.

The unmarked classification is settled geometrically.  Reopening this
gauge-theory route is justified only for the marked pair or complement and
would require a new relative (T^3)-boundary calculation, not another
repackaging of the already constant closed invariants.

## 9. Common invariants and exact evidence boundary

Every (X_n) has vanishing-cycle type ((12,4)), and therefore

\[
e=12,
\quad \sigma=-8,
\quad \pi_1\cong\mathbb Z^2,
\quad (b_1,b_2^+,b_2^-)=(2,3,11),
\quad c_1^2=0.
\]

The total spaces are minimal symplectic and have symplectic Kodaira dimension
one.  These coarse invariants alone imply none of the comparison theorems.
Homeomorphism follows independently from (39)--(41), one-stable
diffeomorphism from the null-slope round-handle argument, and unstabilized
diffeomorphism from the pair extension in Section 1.

What is now proved:

- every adjacent exponent change is one integral fibered Luttinger surgery;
- the surgery torus is nullhomologous and its complement has
  (H_1\cong\mathbb Z^3);
- both loop-surgery circles in the adjacent round-handle trace are
  nullhomotopic;
- the canonical adjacent round-handle trace is not an (h)- or
  (s)-cobordism: its one relative (3)-handle has algebraic incidence zero
  with its one relative (2)-handle, so its relative integral homology has one
  copy of (\mathbb Z) in degrees two and three;
- stable rigidity for abelian fundamental groups and quantitative
  cancellation for virtually abelian groups do not by themselves remove the
  smooth stabilization: the former is only stable-smooth, while the latter
  is topological and gives a weaker bound at rank two;
- all (X_n) become diffeomorphic after one (S^2\times S^2) stabilization;
- the identity member is (E(1,1)), and the standard elliptic deck
  involutions on the two Matsumoto pieces patch across the literal
  (d^n)-gluing exactly for (n=0);
- the closed Matsumoto fiber in the ruled summand is non-characteristic and
  the ambient first mod-two homology is nonzero, so the standard
  Rokhlin-quadratic-form extension obstruction does not apply; independently,
  it could not see the Torelli powers (d^n) through their homology action;
- the ruled-pair exterior has \(\pi_1\cong\mathbb Z^2\), its fiber meridian is
  trivial, and precomposition by every \(d^n\) fixes the complete ordinary
  peripheral homomorphism, so this peripheral group system supplies no
  extension obstruction;
- the exact relative Fox Jacobians preserve both the encoded equivariant
  surface pairing and the Matsumoto relator module by Laurent-unimodular
  transitions; this is a chain equivalence only, not a framed handle-slide or
  ambient-extension theorem;
- every (X_n) is of (w_2)-type III;
- for the identity sum, the ordinary degree-reduced lattice is
  (-E_8\oplus2H);
- the augmented thimble lattice has an exact cap/section completion: its
  primitive rank-two radical is the closing three-handle image, and the
  quotient is the unimodular rank-fourteen ordinary intersection lattice;
- the unaggregated disk-piece two-handle chain kernel is a free rank-six
  (\mathbb Z[\mathbb Z^2])-module in the common-whisker model;
- the exact free identity (15b), downstairs support/intersection data, and
  Laurent relative-chain calculations (15c)--(15d) hold; in particular the
  apparent ordinary square-zero adjustment has nonzero equivariant
  self-pairing, and the three recorded bounded screens find no simple
  zero-pairing adjustment;
- the formal identity-sum thimble form has Laurent fraction-field rank twelve
  and a nondegenerate minor of determinant
  ((u+1)(u^{-1}+1)); at augmentation the same minor has determinant four;
- after section completion, (P_n) is the actual reduced equivariant form;
- the explicit Laurent-unimodular matrices (U_n) make all (P_n) isometric;
- all (X_n) are orientation-preservingly homeomorphic by HKT;
- the section-completed transported-(B_0) barbell gives a pair extension of
  (d), hence the full extension subgroup is (E=\mathbb Z);
- absorbing (d^{n-m}) into one Matsumoto summand gives an
  orientation-preserving diffeomorphism (X_n\cong X_m) for every (m,n), and
  therefore every (X_n) is diffeomorphic to (E(1,1));
- every (X_n) has ordinary Seiberg--Witten basic classes exactly
  (\{K_n,-K_n\}), with unit coefficients, and the marked basic-class
  lattice packages are all integrally isomorphic.
- after compatible choices of the orientation generator of
  (H^2(B\mathbb Z^2)), the canonical class satisfies
  (K_n=c_n^*\eta) for every (n), so the canonical/classifying-space pair
  supplies no further distinction.
- all (X_n) are (1/n)-fillings of one fixed torus complement, and every
  Morgan--Mrowka--Szabó orbit sum contributed by the common zero surgery
  vanishes.
- the nullhomologous surgery torus has a nonzero compactly lifted class in
  (H_2(\widetilde X_n)), detected for every (n) by
  (\eta(B_1,d)=1-u^{-2}); consequently the two canonical middle-level
  sphere-surgery cores are not homotopic, so the direct Gabai light-bulb
  destabilization route fails.
- every characteristic (q\mathbb Z^2)-cover has the explicit arithmetic (55)
  and the diffeomorphisms of the base manifolds lift, so the covers are
  pairwise diffeomorphic; a direct multi-torus Seiberg--Witten calculation is
  still absent.

What remains open in this package:

- whether any of the unmarked diffeomorphisms can preserve a displayed
  Lefschetz fibration, section system, fiber-sum neck, or surgery torus;
- classification of the implanted barbell in the relative pair mapping class
  group, beyond the boundary restriction needed here;
- whether the displayed tori ((X_n,T_n)) or their complements are pairwise
  equivalent as marked embedded pairs;
- an independent Kirby-animation proof of the pair extension, which would be
  useful for comparison with other constructions but is not needed for the
  existence theorem; and
- a reusable criterion determining when a matching sphere with one exceptional
  section on each hemisphere admits the same framing correction.

The individual common zero-surgery terms have not been computed.  What is
now proved is their vanishing after summation along every core-torus orbit,
which is exactly the combination entering the ordinary
Morgan--Mrowka--Szabó filling formula.  Nonzero individual terms could still
cancel, and a genuinely relative Floer invariant of the marked complement
could retain information invisible to ordinary closed-manifold
Seiberg--Witten invariants.

The standard Fintushel--Stern page-boundary identification is excluded for the
actual (d): it requires a boundary twist commuting with the half-monodromy,
while ([d,J]\ne1).  Thus that particular shortcut does not explain the
diffeomorphism theorem; the section-completed barbell is a different,
non-fibration-preserving pair map.

The 2026 Monden--Yabuguchi surface-Kirby construction does not supply this
pair map.  Its trefoil page has boundary (c), which intersects (d) twice, and
its cancellation proof intentionally suppresses the framings and unused
handles needed to certify a relative boundary action.  The new extension is
instead built from the transported type-(IIA) matching pair and two sections.

The parity calculation above rules out every 2-handle-slide candidate in the
fixed Matsumoto disk-piece handlebody.  The successful proof does exactly what
that negative result demanded: it changes the framed geometry by resolving the
transported matching disks with two exceptional sections.

The full-pair calculation in Section 6.4 also rules out the most immediate
quadratic-refinement obstruction.  The section-completed barbell now solves
the extension problem geometrically.  Finer invariants may still be relevant
to the marked complement, but not to the unmarked smooth type.

The relevant topological classification theorem does not cancel a smooth
stabilization.  For (\pi_1=\mathbb Z^2=B(1)), Theorem A of
[Hambleton--Kreck--Teichner](https://arxiv.org/abs/0802.0995) realizes an
*actual isometry* of equivariant intersection forms by a homeomorphism (with
the fixed type and Kirby--Siebenmann data).  Equations (35)--(40) supply that
actual isometry here and therefore solve the unstabilized topological
problem.  HKT is a topological realization theorem and says nothing about
whether its resulting homeomorphism can be smoothed; the separate pair
extension supplies an unrelated smooth diffeomorphism.

The deterministic record is
`search/matsumoto_total_space.json` (schema `v18`, SHA-256
`0c20b7b411b29548ab0347340346d486a6d85594a08c16c76238c9042ca80073`);
regenerate it with

```console
uv run python scripts/generate_matsumoto_total_space.py
```

and check it with

```console
uv run python scripts/generate_matsumoto_total_space.py --check
```
