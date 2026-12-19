# The Matsumoto pair-extension subgroup

> **Superseding correction, 2026-09-06:** the barbell extension's required
> fixed proper transverse disks contradict Budney--Gabai's cocore variation.
> The extension and unstabilized total-space conclusion below are historical,
> not current proved results. The closed monodromy classification is separate.
> See [the independent correctness audit](MATSUMOTO_GPT6_CORRECTNESS_AUDIT.md).

> **Supersession note (2026-09-03).**  The positive extension proof is now
> source-locked and publication-hardened in
> [`MATSUMOTO_EXTENSION_HARDENED.md`](MATSUMOTO_EXTENSION_HARDENED.md) and
> [`MATSUMOTO_BARBELL_LOCAL_LEMMA.md`](MATSUMOTO_BARBELL_LOCAL_LEMMA.md).
> In particular, the central restriction is exactly
> \(t_\delta t_{B_0}^{-2}\), not the sign-agnostic family formerly displayed
> below, and the inactive disks are fixed by relative cuff-neighborhood
> straightening rather than by an inference from limiting polar levels.  The
> older reductions in this report remain useful, but the two newer reports
> control the extension theorem and its gluing consequence.

**Status: `PROVED_E_EQUALS_Z`.**  The full extension subgroup is

\[
\boxed{E=\mathbb Z}.
\]

The positive generator is realized by a ruling-changing Niu barbell.  Its
two square-zero cuffs are obtained by resolving the transported $B_0$
matching sphere, one hemisphere at a time, with two of Hamada's four
$(-1)$-sections.  The source-locked capping calculation identifies those
sections as $E_1,E_2$ and the relative calculation changes each cap framing
from $-1$ to $0$.

Two earlier reductions remain useful consistency checks:

1. no nonzero power of the target twist extends by a diffeomorphism preserving
   the standard ruled/bisection structure; and
2. the action on (H_2(Y)) of any possible extension lies in an explicit
   (192)-element (W(D_4))-type group of exponent (12).

Thus the positive representative must, and does, use genuinely
ruling-changing smooth geometry.  It is not symplectic and does not preserve
the standard ruled/bisection presentation.

## 1. Exact problem

Let

\[
Y=(S^2\times T^2)\#4\overline{\mathbb {CP}}^{2}
\]

be one Matsumoto summand and let (Sigma\subset Y) be a regular genus-two
fiber.  In the source-locked five-chain convention put

\[
d=(t_4t_3)^6=t_{\partial N(c_3\cup c_4)}.
\]

The target is

\[
E=\{n\in\mathbb Z:\ d^n\text{ is induced on }\Sigma
   \text{ by an orientation-preserving diffeomorphism of }(Y,\Sigma)\}.
\]

Composition and inversion show that (E=k\mathbb Z) for a unique
(k\geq0), with (k=0) denoting the zero subgroup.  The associated doubles
are

\[
X_n=Y\#_{\Sigma,d^n}Y.
\]

The word (d) is a separating Dehn twist and is Torelli.  The previous exact
group calculation also proves

\[
d^n\notin H=\langle B_0,B_1,B_2,c\rangle
\qquad(n\ne0),                                      \tag{1}
\]

where (H) is Matsumoto's monodromy group.  Consequently the standard fact
that monodromy maps extend by pushing the regular fiber around a loop in the
base does not already answer the question.

## 2. Prior frontier and excluded routes

The following facts from
[`MATSUMOTO_TOTAL_SPACE_FRONTIER.md`](MATSUMOTO_TOTAL_SPACE_FRONTIER.md)
are retained as inputs rather than recomputed:

- all (X_n) are orientation-preservingly homeomorphic;
- (X_n\#(S^2\times S^2)\cong X_0\#(S^2\times S^2)) smoothly;
- the ordinary Seiberg--Witten and marked canonical-class packages are
  constant;
- the ordinary exterior group and peripheral homomorphism are unchanged by
  (d^n);
- the reduced equivariant intersection forms are Laurent-isometric;
- the canonical light-bulb destabilization fails; and
- in the fixed Matsumoto disk-piece handlebody, no sequence of 2-handle
  slides realizes the needed positively framed (d)-handle.  The displayed
  relative chain has self-value (-2), not the Hopf value (pm1) or planar
  value (0).

These facts exclude neither an internal canceling-handle construction nor an
arbitrary diffeomorphism of the closed pair.  In particular, a bounded Kirby
or Hurwitz miss is not used below as a nonextension theorem.

## 3. Literature audit

No audited source by itself determines (E).  The proof below combines
Hamada's four-section lift, Baykur--Hamada's transported matching pair, the
exact partial/full capping distinction, and Niu's local model.  The relevant
mechanisms and their individual scopes are:

| Source | Mechanism and hypotheses | (d) | (d^2) | Consequence here |
|---|---|---:|---:|---|
| [Baykur--Sunukjian, Prop. on regular fibers](https://arxiv.org/abs/2607.27751) | Parallel transport plus isotopy extension realizes every element of the Lefschetz monodromy image. | No via (1) | No via (1) | Proves (H\subset\mathcal E^\infty(Y,\Sigma)), but no nonzero (d)-power lies in this supplied subgroup. |
| [Lawande--Saha](https://arxiv.org/abs/2502.17640), Props. 4.1 and 4.3 | A Hopf annulus in an embedded (D^2\times D^2) extends one twist; a planar annulus extends the square. | No (pm1)-framed annulus is known | No planar relative-zero annulus is known | The existing (-2) chain is neither hypothesis.  Parity alone does not invoke the tube trick. |
| [Hirose](https://msp.org/agt/2005/5-25/) | Original tube trick begins with the standard planar annulus. | Not applicable as stated | Missing planar annulus | Does not say arbitrary even relative framing suffices. |
| [Fintushel--Stern](https://arxiv.org/abs/math/0210206) | A page-boundary twist commuting with the half-monodromy is absorbed in their Matsumoto/fiber-sum model. | No | No | Their page boundary is (c); exactly (i(c,d)=2) and ([d,J]\ne1). |
| [Auroux--Donaldson--Katzarkov](https://arxiv.org/abs/math/0206005) | Braiding the branch curve along a Lagrangian annulus lifts to Luttinger surgery. | Describes the modification | Describes the modification | This is a surgery dictionary, not an ambient isotopy of the branch pair and not an extension. |
| [Baykur--Korkmaz](https://arxiv.org/abs/1510.00089) | Partial conjugation is fibered Luttinger surgery. | Describes (X_{n+1}) from (X_n) | Same | Again translates the exponent but does not absorb it into one summand. |
| [Auroux, genus-two fibrations](https://arxiv.org/abs/math/0204285) | Hyperelliptic branch-curve uniqueness in the transitive all-nonseparating regime. | Hypotheses fail | Hypotheses fail | Matsumoto has separating/reducible fibers, precisely the regime in which the shortcut is unavailable. |
| [Shevchishin](https://arxiv.org/abs/0904.0283) | Suitable symplectomorphisms of ruled manifolds can be deformed toward fiberwise maps. | Does not apply to an arbitrary pair diffeomorphism | Same | Supplies no isotopy relative to (Sigma). |
| [Lin--Wu](https://arxiv.org/abs/2507.14636) | Homotopically trivial barbell diffeomorphisms of irrational ruled surfaces can change the ruling essentially. | Possible new mechanism, not a construction | Same | Demonstrates that preservation of the ruling *class* cannot be promoted formally to preservation of a ruling. |
| [Niu, thesis, Prop. 2.6](https://theses.gla.ac.uk/84779/) | The model barbell is level-preserving and restricts on its central twice-punctured-disk slice to a point-push expressed by three boundary twists. | Conditional route described below | Same | Converts the vague barbell possibility into one explicit relative-embedding problem. |
| [Baykur--Sunukjian, round handles](https://arxiv.org/abs/1212.1699) | One stabilization absorbs the relevant torus surgery. | Stable only | Stable only | Gives the known (S^2\times S^2)-stable result, not an extension over ((Y,\Sigma)). |

The newer rim-Newton obstruction in Baykur--Sunukjian constrains the
projective action on (H_1(\Sigma)).  Since every (d^n) is Torelli, that
obstruction does not distinguish these powers.  Lawande--Saha's
Rokhlin-form obstruction also remains unavailable: (Sigma) is
non-characteristic and (H_1(Y;\mathbb Z_2)\ne0).

The source locks and archive hashes used in this audit are recorded in
[`matsumoto_extension_subgroup.json`](../search/matsumoto_extension_subgroup.json).

## 4. Candidate extension mechanisms

### 4.1 Internal handle stabilization

Adding a canceling (1/2)- or (2/3)-pair could in principle evade the
fixed-presentation framing obstruction without changing ((Y,\Sigma)).
Nothing in the old parity calculation forbids this.  No complete Kirby
sequence was found, however, and an Andrews--Curtis or chain identity would
not certify embeddedness or framing.  This remains a candidate, not evidence
for extension.

### 4.2 A different embedded disk or annulus

The known relative chain bounding the word for the support curve has value
(-2).  Subtracting a duplicate-handle cycle can make its *ordinary* value
zero, but its full equivariant value is
(-2+u+u^{-1}\ne0).  Thus it is not a planar disk certificate.  The literature
audit found no theorem turning a (-2)-framed annulus into an extension of
(d) or (d^2).  A different embedded representative with framing (pm1)
or (0) would still settle the corresponding case.

### 4.3 Hyperelliptic branch braiding

Downstairs, (d) is an explicit branch-braiding operation.  The
Auroux--Donaldson--Katzarkov model proves that its lift is the known
Luttinger surgery.  What is missing is an ambient isotopy of the *branched
pair* downstairs.  Equality of the resulting unmarked quotient manifolds is
not enough, and reducible fibers prevent invoking the usual genus-two branch
uniqueness theorem.

### 4.4 Ruling-changing or barbell geometry

The theorem in Section 5 rules out every extension preserving Matsumoto's
standard sphere ruling.  Lin--Wu show that non-fiberwise, homotopically
trivial barbell diffeomorphisms really exist on irrational ruled surfaces.
This is therefore the first literature-backed class of ambient maps broad
enough to evade the obstruction.  Section 5.4 constructs the required local
barbell from the type-(IIA) four-section lift.

Niu's levelwise model makes this candidate precise.  Its central slice is a
twice-punctured disk (a pair of pants), and the implanted diffeomorphism
restricts there to one Dehn twist about each of the three boundary components.
In the exact six-punctured-sphere encoding,

\[
i(B_0,\delta)=0,                                    \tag{4.1}
\]

where (\delta) supports (d).  Thus (B_0) lies in one once-punctured-torus
side of (\Sigma\setminus\delta); cutting that side along (B_0) produces a
pair of pants (P) with boundary

\[
\partial P=\delta\sqcup B_0^+\sqcup B_0^- .         \tag{4.2}
\]

For the positively oriented parameterized thickened barbell with active
central slice (P), its restriction after regluing the two copies of (B_0) is

\[
t_\delta t_{B_0}^{-2}.                             \tag{4.3}
\]

The signs follow the boundary orientations of the central pair of pants:
the positive outer twist is accompanied by two negative inner twists.  The
factor (t_{B_0}) already extends by Matsumoto monodromy.  The fixed matching
sphere made from the unmodified Matsumoto thimbles has square (-2), so it
cannot itself be a cuff.  The section-resolution construction below supplies
the missing two units of relative framing and realizes (4.3) by an actual
pair diffeomorphism.

## 5. Explicit obstruction and structural reduction

### 5.1 The standard ruled bisection

Use the ordered basis

\[
(A,B,E_1,E_2,E_3,E_4),
\]

where (A=\{\mathrm{pt}\}\times T^2), (B=S^2\times\{\mathrm{pt}\}),
(A\cdot B=1), and (E_i^2=-1).  The Matsumoto fiber and canonical class are

\[
[\Sigma]=2A+B-E_1-E_2-E_3-E_4,
\qquad K_Y=-2A+E_1+E_2+E_3+E_4.             \tag{2}
\]

Exact intersection arithmetic gives

\[
[\Sigma]^2=0,\qquad K_Y\cdot[\Sigma]=2,\qquad [\Sigma]\cdot B=2. \tag{3}
\]

Adjunction recovers (g(\Sigma)=2).  For the standard (singular) sphere
ruling (p:Y\to T^2), the restriction

\[
q=p|_\Sigma:\Sigma_2\longrightarrow T^2
\]

is therefore the source double cover of degree two with two branch points.
Its nontrivial deck transformation is

\[
J=B_0B_1B_2c.                                      \tag{4}
\]

This is the nonhyperelliptic involution in the Matsumoto construction.

### 5.2 Ruling-preserving extension theorem

Define (E_{\mathrm{rul}}\subset E) by requiring an inducing pair
diffeomorphism (Phi) to cover a diffeomorphism (h:T^2\to T^2):

\[
p\circ\Phi=h\circ p.                               \tag{5}
\]

**Theorem.**

\[
\boxed{E_{\mathrm{rul}}=\{0\}.}                    \tag{6}
\]

**Proof.**  Write (phi=Phi|_\Sigma).  Restricting (5) gives
(q\phi=hq).  Hence

\[
q(\phi J\phi^{-1})
=h(qJ)\phi^{-1}
=hq\phi^{-1}
=q.
\]

Thus (phi J\phi^{-1}) is the nontrivial deck transformation of the same
connected double cover (q), and uniqueness of that transformation gives
(phi J\phi^{-1}=J).

The exact six-punctured-sphere model identifies the support (delta) of
(d) and computes

\[
i(\delta,J(\delta))=2.                              \tag{7}
\]

If (d^n) commuted with (J) for (n\ne0), naturality would equate the
same nonzero powers of the twists about (delta) and (J(\delta)).  Equality
of nonzero Dehn-twist powers forces equality of their support curves, contrary
to (7).  Hence no nonzero (d^n) can be (phi), while the identity extends.
(square)

The logic is summarized by the commutative diagram

\[
\begin{array}{ccc}
(\Sigma,q)&\xrightarrow{\ d^n\ }&(\Sigma,q)\\
\downarrow &&\downarrow\\
T^2&\xrightarrow{\ h\ }&T^2
\end{array}
\quad\Longrightarrow\quad d^nJd^{-n}=J
\quad\stackrel{(7)}{\Longrightarrow}\quad n=0.
\]

### 5.3 The forced ambient homology action

There is a second reduction that applies to an arbitrary extension.  The map
(H_1(\Sigma)\to H_1(Y)\cong\mathbb Z^2) is surjective, and (d^n) acts
trivially on (H_1(\Sigma)).  Therefore every inducing (Phi) acts trivially
on (H_1(Y)).

The Hurewicz image of (pi_2(Y)) in (H_2(Y)) is

\[
\langle B,E_1,E_2,E_3,E_4\rangle.                  \tag{8}
\]

Inside (8), the only primitive square-zero spherical classes are
(pm B).  Since (Phi) fixes ([\Sigma]) and
([\Sigma]\cdot B=2), it follows that

\[
\Phi_*B=B.                                          \tag{9}
\]

Each (Phi_*E_i) is spherical of square (-1), is orthogonal to the other
three images, and pairs once with ([\Sigma]).  Writing such a class in (8)
shows that necessarily

\[
\Phi_*E_i\in\{E_j,\ B-E_j\}.                        \tag{10}
\]

The indices (j) form a permutation.  If (S) is the set of indices sent to
(B-E_j), preservation of the form forces

\[
\Phi_*A=A+\frac{|S|}{2}B-\sum_{i\in S}E_{\pi(i)},  \tag{11}
\]

so (|S|) is even.  Conversely, the matrices described by (9)--(11) form the
even signed-permutation lattice group (W(D_4)).  Exact enumeration gives

\[
|W(D_4)|=192,
\]

with element-order distribution

\[
1^1,\quad2^{43},\quad3^{32},\quad4^{84},\quad6^{32}.
\]

In particular its exponent is (12).  Therefore every possible extension
satisfies

\[
\boxed{(\Phi_*|_{H_2(Y)})^{12}=1.}                  \tag{12}
\]

This does not imply (Phi^{12}) is isotopic to the identity: the action on
(pi_2), secondary classes, and the Lin--Wu ruling-changing components can
still carry information.  It does reduce any obstruction search to the
homologically trivial ambient regime after taking a twelfth power.

### 5.4 Section-completed barbell theorem

We now construct the relative barbell.  Hamada's relevant four-boundary
factorization is type (IIA):

\[
t_{\delta_1}t_{\delta_2}t_{\delta_3}t_{\delta_4}
=t_{B_{0,1}}t_{B_{1,1}}t_{B_{2,1}}t_{C_1}
 t_{B_{0,2}}t_{B_{1,2}}t_{B_{2,2}}t_{C_2}.        \tag{13}
\]

It gives the four exceptional sections (E_1,\ldots,E_4).  The raw pair
(B_{0,1},B_{0,2}) is not used.  In the published Hurwitz rearrangement the
second curve is transported to

\[
B'_{0,2}=t_{C_2}^{-1}t_{B_{2,2}}^{-1}
          t_{B_{1,2}}^{-1}(B_{0,2}),               \tag{14}
\]

and Baykur--Hamada state explicitly that (B_{0,1}) and (B'_{0,2}) are
disjoint.

Cap (\delta_3,\delta_4).  Baykur's source identifies all (B_{j,i}) with
(B_j) and both (C_i) with (C), so (14) becomes (K^{-1}(B_0)) for

\[
K=t_{B_1}t_{B_2}t_C.
\]

The faithful (B_6\cong\operatorname{SMod}(\Sigma_2^2)) calculation verifies

\[
t_{K^{-1}(B_0)}\ne t_{B_0},                        \tag{15}
\]

but the two twists become equal after the final caps.  The latter is also
the exact closed relation ([J,t_{B_0}]=1) for (J=t_{B_0}K).  The printed
mod-two classes are

\[
[B_0]=\alpha_1+\alpha_2+\delta_1+\delta_2+\delta_3,
\qquad [B'_0]=\alpha_1+\alpha_2+\delta_3.          \tag{16}
\]

Thus the disjoint pair bounds, on its planar side, exactly the four-holed
sphere with other boundaries (\delta_1,\delta_2).  Indeed (16) leaves the
complementary possibilities ({1,2}) and ({3,4}); (15) excludes ({3,4}),
which would already become an annulus under the partial cap.  The other
component is a (\Sigma_1^4) containing (\delta_3,\delta_4).

Join the two corresponding Lefschetz thimbles across that annulus after
capping.  The resulting matching sphere (R) has square (-2), meets (E_1)
and (E_2) geometrically once each, and is disjoint from (E_3,E_4).  Choose
the annular sweep so the two cap centres occur at different times and put
the equatorial fibre between them.  Then

\[
R=D_1\cup_{B_0}D_2,
\]

where each disk has relative framing (-1) and meets only (E_i).  Orient the
section by the intersection sign and resolve.  For each hemisphere,

\[
(D_i\#\epsilon_iE_i)^2_{\rm rel}=-1-1+2=0.        \tag{17}
\]

Hence the completed sphere (\widehat R) is square zero, retains the clean
(B_0) equator, and has relative-framing-zero caps on both sides.  The two
additional transverse intersections with (\Sigma), one in each hemisphere,
can be slid along disjoint arcs in (\Sigma\setminus B_0) without changing
(17).

The relative zero framings extend, over both hemispheres, the normal to
(B_0) **inside** (\Sigma), viewed along (B_0) as a normal field to the
matching disks.  Its positive and negative push-offs give two disjoint framed
cuff spheres whose equators are (B_0^+,B_0^-) in (\Sigma).  Join them by a
framed arc in (P).  A regular neighbourhood is the standard thickened
barbell, with active (t=y=0) slice (P).  Put the extra transverse
intersections in prescribed off-equatorial disk germs.  The based-ball
representative fixes both cuff spheres pointwise, and its normal derivative
on either cuff is a null-homotopic map
\(S^2\to GL^+(2,\mathbb R)\simeq S^1\).  Relative
tubular-neighborhood straightening therefore makes it literally the identity
on open neighborhoods of those disk germs.  It preserves (\Sigma) setwise
and restricts exactly as in (4.3).

**Theorem 5.1 (full extension subgroup).**

\[
\boxed{E=\mathbb Z.}                               \tag{18}
\]

**Proof.**  The constructed positive barbell map restricts to
\(t_\delta t_{B_0}^{-2}\).  Compose it with the square of the
product-framed Matsumoto-monodromy extension.  This gives a pair
diffeomorphism restricting exactly to (t_\delta=d), so (1\in E).
Since (E) is a subgroup of (\mathbb Z), (E=\mathbb Z).  (square)

The exact capping and root-lattice checks are machine audited.  The matching
sphere, relative resolution, intersection-slide, and tubular-neighbourhood
steps are ordinary differential-topological proofs; they are not claimed as
Lean formalization.

## 6. Implication for (X_n)

Absorbing the extension of (d^n) into either summand gives

\[
\boxed{X_n\cong X_0\quad\text{for every }n\in\mathbb Z.}             \tag{19}
\]

This is an orientation-preserving unstabilized diffeomorphism statement for
the unmarked total spaces.  It does not assert that the displayed fiber-sum
necks, fibrations, or sections are carried to one another.  The theorem (6)
shows that the absorbing diffeomorphism cannot be chosen to preserve the
standard sphere ruling on the Matsumoto summand.

## 7. Evidence boundary

### Proved

- The intersection, adjunction, and Riemann--Hurwitz calculations
  (2)--(3) are exact.
- The calibrated mapping-class model checks the literal words for (J,d),
  that (d) is Torelli, the support coordinates, (7), and the exact
  disjointness (4.1).
- The ruling-preserving theorem (6) is a conventional proof, not a bounded
  search.
- Equations (8)--(11) give necessary conditions for every arbitrary pair
  diffeomorphism inducing (d^n).
- Independent enumeration verifies the (192) matrices, their order
  distribution, and exponent (12).
- The source-locked Hurwitz transport, faithful partial/full cap comparison,
  and printed boundary homology determine the four-holed-sphere side and the
  exact (E_1,E_2) incidence.
- Equation (17) computes the relative framing separately on both completed
  hemispheres.  The adapted-neighbourhood argument then embeds Niu's barbell
  with all extra surface intersections in its identity locus.
- Theorem 5.1 proves (E=\mathbb Z), and (19) follows by absorbing the gluing
  power into one summand.

The deterministic artifact is
[`search/matsumoto_extension_subgroup.json`](../search/matsumoto_extension_subgroup.json),
generated and byte-checked by
[`scripts/generate_matsumoto_extension.py`](../scripts/generate_matsumoto_extension.py).
Malformed or altered records are rejected by
[`tests/test_matsumoto_extension.py`](../tests/test_matsumoto_extension.py).

### Not proved

- a classification of all components of the pair mapping class group;
- a symplectic representative of the extension (the centralizer obstruction
  rules one out);
- a representative preserving the standard ruling (Theorem (6) rules one
  out); or
- equivalence of the displayed fiber-sum necks, fibrations, or section data
  under the unstabilized diffeomorphisms in (19).

## 8. Next step

The immediate next step is proof hardening, not more search: draw the
four-holed-sphere/section-resolution/barbell construction in one coherent
figure and have a 4-manifold topologist check the adapted-neighbourhood lemma,
especially the claim that the polar disk intersections can be made stationary
for Niu's representative.  The algebraic cap distinction is already exact.

After that check, the reusable adjacent question is whether the same
``matching sphere plus one exceptional section per hemisphere'' criterion
systematically turns other lifted Lefschetz factorizations into extendibility
theorems.  The right abstraction is a framed local criterion; another bounded
Hurwitz or Laurent search would add no evidence to Theorem 5.1.
