# An explicit two-paired-twist witness for ambient symmetry recognition

Date: 2026-10-21. Claim level: `exact_external`, ordinary proof using
the source-locked covering and marked-centralizer inputs below.
Specialist review remains outstanding. Rational geometry and source-word
identification are checked separately; the covering, Alexander-method,
canonical-reduction and finite-group arguments are NOT formalized in Lean.
The focused GitHub publication snapshot is unchanged.

## 1. The explicit result

Use the actual source braids

$$a=(1234)5(1234)^{-1},\qquad
b=(2112)3(2112)^{-1},\qquad c=(21)^6,\qquad j=\Delta_6.$$

Let $\widehat G=\operatorname{Mod}^+(\Sigma_2,\{p_+,p_-\})$, where
the two marks are the ENTIRE fixed set of the elliptic involution $j$;
write $G_{\rm pure}$ for its pointwise subgroup and $q$ for forgetting
both marks. The actual hyperelliptic deck $D$ exchanges the marks and
commutes with the braid image. It is not the point-fixing raw palindrome
with the same closed image.

Define exact raw words

$$\begin{gathered}
p=15,\quad q_0=24,\quad s=3,\quad v=p^2s^{-1},\quad
v_a=p^{-1}q_0^{-1}vq_0p,\quad \zeta=(pq_0)^3,\\
h_3=\zeta v_a\zeta^{-1},\quad h_4=\zeta v\zeta^{-1},\quad
\bar h=h_3^{-1}h_4,\\
u=c(jcj^{-1})=(21)^6(45)^6,\qquad u_* =\bar h u\bar h^{-1}.
\end{gathered}\tag{1}$$

The notation $q_0$ avoids confusion with the forgetting map. These are
the [previously source-locked symmetric lifts](MATSUMOTO_ELLIPTIC_FACTOR_CENTRALIZER.md#4-the-exact-free-kernel-diagram),
not newly guessed lifts. In particular

$$[\bar h,j]=1,\qquad q(\bar h)=(ca)^{-1}(cb)=a^{-1}b=:h.$$

The raw source word $a^{-1}b$ does NOT commute with $j$ and does NOT
equal $\bar h$ before forgetting. The source checker verifies a nonempty
even kernel-loop difference, raw inequality, and the actual raw
commutation. In the specified free indexing basis, $u_*=u_{(-3,4)}$.

**Theorem.** For every pair of nonzero integers $M,N$,

$$\boxed{
C_{\widehat G}(u^M)\cap C_{\widehat G}(u_*^N)
=\langle j,D\rangle\cong C_2^2,\qquad
C_{G_{\rm pure}}(u^M)\cap C_{G_{\rm pure}}(u_*^N)=\langle j\rangle.
}\tag{2}$$

Here the left sides are in the FULL ambient marked groups, not merely
the factor group or its Hurwitz stabilizer. Thus
$B=\langle u,u_*\rangle$ is an explicit two-generator witness for the
[ambient commensurator theorem](MATSUMOTO_AMBIENT_COMMENSURATOR.md).
The proof below does not require computing the exact CLOSED centralizer
of these two twists. Its order bound suffices. Section 6 subsequently
identifies that closed centralizer as the dihedral group of order eight,
and explains exactly which four symmetries do not lift to this marked
centralizer.

## 2. Source identification and the independent sphere replay

Let $\gamma$ be the closed separating curve of $c$ and
$\eta=h(\gamma)$. In the hyperelliptic six-branch-point sphere,
write their images as $\alpha,\beta$. The native `SB_6` triangulation
in the pinned `flipper==0.15.6` chart has oriented triangles

```text
(-12,6,-8), (-11,5,-7), (-10,4,-6), (-9,-1,-5),
(-4,2,10), (-3,1,9), (-2,0,8), (3,11,7).
```

Here reversal is the bitwise complement of an edge label (`~e`), NOT
ordinary signed inversion. The complete vertex labeling is retained
in the JSON and checker. The two normal-coordinate vectors are

```text
alpha = (0,0,1,1,0,1,1,1,0,1,0,0)
beta  = (1,2,3,2,2,1,0,1,1,1,1,1).
```

The external source checker calibrates all five right half-twists,
checks that the right sphere twist about `alpha` SQUARED equals the
literal source word $(21)^6$, and applies the literal word $a^{-1}b$
to obtain `beta`. The base curve is also the PL cut around vertices
$\{0,1,2\}$. The twist equality, not that vertex partition alone,
identifies its actual isotopy class. This part shares flipper with
discovery and is labeled `exact_external`.

A separate standard-library-only checker constructs rational straight
normal arcs in each unit triangle, partitions its oriented faces,
and glues the original-edge intervals. It imports neither flipper
nor the project curve model. It checks the connected oriented sphere
and vertex links, the two connected simple curves, and four transverse
crossings, distributed over the eight triangles as
$(1,1,1,0,0,1,0,0)$. Its six complementary disks are:

| Branch-point label | Number of curve sides |
|---|---:|
|4|2|
|1|4|
|0|2|
|5|4|
|2|2|
|3|2|

There are no empty bigons: all four bigons contain a branch point.
The pair is therefore minimal on the six-punctured sphere. The
wrong-sign control $ab$ gives only two crossings and four disks with
branch-point multiplicities $1,1,2,2$; it is NOT filling. No
pseudo-Anosov classifier is used by either final checker.

## 3. Closed filling and the finite symmetry bound

Each sphere complementary disk contains exactly one branch point.
Its branched double cover is a disk. Because $\alpha$ and $\beta$
each cut off three branch points, their inverse images $\gamma,\eta$
are connected separating curves. Thus the closed genus-two pair has
eight crossings and six disk faces: four quadrilaterals and two
octagons. There are no bigons upstairs, so

$$i(\gamma,\eta)=8,\qquad \gamma\cup\eta\text{ fills }\Sigma_2.
\tag{3}$$

This uses the actual branched sphere, not a once-punctured genus-two
proxy followed by an unproved capping assertion.

The replay also records the colored ribbon graph of the sphere pair.
With crossing labels $0,1,2,3$, its two cyclic curve orders are
$(0,1,2,3)$ and $(0,3,2,1)$. Enumerating all $24$ vertex permutations
and four independent curve-orientation choices gives exactly four
surface-orientation-preserving, color-preserving graph actions:

```text
vertex permutation   curve-orientation signs
(0,1,2,3)            (+,+)
(0,3,2,1)            (-,-)
(2,1,0,3)            (-,-)
(2,3,0,1)            (+,+).
```

The cyclic rotations at all crossings are checked, not inferred from
these two cycle orders. Their group is a Klein four. The
Alexander method for the two minimal curves lets a sphere mapping
class fixing each curve be represented by a graph automorphism.
Two representatives with the same graph action differ by maps of
disks with one marked point and fixed boundary; these are isotopic
to identity. Consequently the sphere stabilizer has order at most
four. Only this upper bound is asserted; enumeration alone is not
a claim that every graph action is realized in a specified marked lift.

Twist-power uniqueness and the genus-two hyperelliptic exact sequence
now give

$$K_{\rm cl}:=C_{\Gamma_2}(t_\gamma^2,t_\eta^2),
\qquad |K_{\rm cl}|\le8.\tag{4}$$

Indeed its elements fix each of the two curves; their sphere images
lie in the preceding stabilizer, with kernel contained in the order-two
hyperelliptic deck. Explicitly, the two closed twist squares descend
to $t_\alpha^4,t_\beta^4$, so twist-power uniqueness downstairs
justifies preservation of the two sphere curve classes as well.
The known $J=q(j),D_{\rm cl}=q(D)$ centralize the
two twists and generate a Klein four, so $|K_{\rm cl}|$ is $4$ or $8$.
No choice between these two values is required below.

## 4. Retaining the marks: irreducibility and injectivity

The closed images of $u,u_*$ are $t_\gamma^2,t_\eta^2$.
The actual raw transporter in (1) ensures that BOTH $j$ and $D$
commute with $B$. The group $B$ is infinite and finitely generated.

Suppose it is reducible on the TWO-POINTED surface. Its nonempty
canonical reduction system is invariant under $j$, which centralizes
$B$. The positive multitwist on this system centralizes $B$.
By (4), no component can remain essential after forgetting: positive
twists cannot cancel if several curves become isotopic. Every component
therefore bounds a disk containing both marks, and disjoint such
essential curves are isotopic. Thus the system is a single curve
$\delta$ enclosing both marks. This is impossible directly. Realize
$j$ periodically with its two fixed points marked, choose a complete
$j$-invariant hyperbolic metric after deleting them, and represent
$\delta$ by its unique closed geodesic. Its preserved isotopy class
then has an ACTUALLY preserved representative. The disk side is also
preserved. Remove two small invariant disks around the fixed points
inside it. The resulting pair of pants has Euler characteristic $-1$
and a free involution, which is impossible: its Euler characteristic
would be twice that of its quotient. Hence $B$ is marked-irreducible.
This geodesic/free-cover argument justifies equivariant straightening;
it is not an assumed invariant disk drawn in a figure. Alternatively,
the already [proved ramification-marked injectivity](MATSUMOTO_ELLIPTIC_FACTOR_CENTRALIZER.md#3-mark-the-elliptic-fixed-points-not-extra-nonbranch-points)
excludes the invisible commuting twist $t_\delta$. The direct route
does not require that stronger global centralizer input.

Forgetting is injective on $K=C_{\widehat G}(B)$. A kernel element
cannot be pseudo-Anosov, since it commutes with the positive paired
multitwist $u$ and hence preserves its essential support. An infinite
reducible kernel element has a canonical reduction system invariant
under $B$, contradicting irreducibility. A nonidentity periodic
kernel element is impossible: a periodic representative isotopic to
identity on the closed genus-two surface would have Lefschetz number
$-2$, whereas an orientation-preserving nonidentity periodic map has
only positive-index isolated fixed points, or none. Nielsen--Thurston
classification exhausts the alternatives. This repeats the ordinary
[marked-centralizer argument](MATSUMOTO_MARKED_CENTRALIZER_RIGIDITY.md),
not a new computational injectivity test.

It follows from (4) that $K$ is finite, of order at most eight,
and contains the actual $\langle j,D\rangle\cong C_2^2$.

## 5. The last marked finite-group step

Put $K^+=K\cap G_{\rm pure}$. Finite-group Nielsen realization,
with the two marked points retained, makes $K^+$ a group of conformal
maps fixing both points. Extend over the punctures and average a
smooth metric. The derivative at $p_+$ embeds this finite isometry
group into $\mathrm{SO}(2)$, so $K^+$ is cyclic. It contains $j$;
its order divides $4$ or $8$. If its order were larger than two,
it would contain an order-four element $r$ with $r^2=j$.

Such an $r$ fixes both marked points. The involution $r^2=j$ has
exactly these two fixed points, so the action of $\langle r\rangle$
has two stabilizers of order four and NO other nontrivial stabilizers.
For the underlying quotient genus $g_0$, Riemann--Hurwitz would say

$$-2=4(2-2g_0)-2(4-1)=2-8g_0,$$

which is impossible for integral $g_0$. Therefore
$K^+=\langle j\rangle$. The point-permutation quotient has order
at most two, and the actual $D$ exchanges the marks. Hence

$$K=\langle j,D\rangle,\qquad K^+=\langle j\rangle.\tag{5}$$

The order bound is essential: a larger finite cyclic pure group is
not excluded merely by containing an elliptic involution. Likewise,
one cannot assume that the closed finite symmetry bound identifies
the marked centralizer without this step.

A concrete check on that hypothesis is the smooth genus-two curve
$y^2=x^6+1$. The order-six automorphism
$(x,y)\mapsto(\zeta_6x,y)$ fixes $(0,1),(0,-1)$ individually;
its cube is an elliptic involution with exactly those fixed points
(the two points at infinity are exchanged). Thus a finite pure
marked group containing such an involution need not have order two.
The two-power order bound supplied by (4) is doing actual work.

For (2), a mapping class commuting with a nonzero power of a
positive paired multitwist preserves its unordered support and equal
exponents, so it commutes with the original multitwist. Thus the
common centralizer of $u^M,u_*^N$ equals that of $u,u_*$. This holds
for either sign of $M,N$ and completes the proof.

## 6. The residual closed symmetry is exactly dihedral of order eight

For this separate conclusion, one must justify realization and
distinctness, not just enumerate graph actions. Any of the four
colored orientation-preserving ribbon actions extends to an oriented
homeomorphism of a regular neighborhood of the curve graph. Its
complementary disks each contain one branch point, so extend over
each disk while taking its branch point to the target branch point.
Every such sphere homeomorphism lifts to the genus-two branched
double cover: it preserves the mod-two character sending every branch
meridian to one. Its two lifts fix each closed curve and centralize
the two twist squares.

Here is a direct check that the four resulting sphere classes are
distinct. Label a dart by $(v,C,\epsilon)$, for crossing $v$, curve
color $C$, and direction $\epsilon$. The oriented face cycles derived
from the recorded crossing rotations are

```text
f0: (0,0,+) (1,1,+)
f1: (0,0,-) (3,1,-)
f2: (0,1,+) (3,0,-) (2,1,+) (1,0,-)
f3: (0,1,-) (1,0,+) (2,1,-) (3,0,+)
f4: (1,1,-) (2,0,-)
f5: (2,0,+) (3,1,+).
```

In the order of the four vertex permutations in Section 3, the induced
face permutations, written as image lists, are

```text
(0,1,2,3,4,5)
(1,0,3,2,5,4)
(4,5,3,2,0,1)
(5,4,2,3,1,0).
```

They are distinct permutations of the six branch points, since each
face contains exactly one. Distinct branch permutations cannot be
isotopic through maps preserving the marked set. Thus all four sphere
classes are realized and distinct, and $|K_{\rm cl}|=8$.

It remains to identify the group. More generally, the finite-group
argument of Section 5 shows that a finite two-power-order group
preserving two points and containing an elliptic involution fixing
exactly those points has order at most four: its pure subgroup is
cyclic, an order-four pure root is impossible, and point permutation
has order at most two. This does not assume the whole group already
commutes with that involution.

Realize $K_{\rm cl}$ as a finite group of closed surface isometries.
Its subgroup centralizing $J$ preserves the two fixed points of the
realized $J$ and satisfies this lemma. It contains the realized
$\langle J,D_{\rm cl}\rangle$, so

$$C_{K_{\rm cl}}(J)=\langle J,D_{\rm cl}\rangle\cong C_2^2.$$

In particular $K_{\rm cl}$ is nonabelian. Of the nonabelian groups of
order eight, the quaternion group cannot contain a Klein four. Hence

$$\boxed{K_{\rm cl}\cong\operatorname{Dih}_8,
\qquad q\bigl(C_{\widehat G}(B)\bigr)=\langle J,D_{\rm cl}\rangle
\text{ has index two in }K_{\rm cl}.}\tag{6}$$

Here $\operatorname{Dih}_8$ means the dihedral group of ORDER eight.
The other four closed elements conjugate $J$ to $D_{\rm cl}J$ and
admit NO marked lift centralizing this particular paired-twist group.
This is an actual loss of closed symmetry under the specified marking,
not merely a poor choice of a raw braid representative. Conversely,
the surviving four closed classes have their unique centralizing
marked lifts, by (5) and the injectivity in Section 4. This concerns
the explicit subgroup, not isomorphism or inequivalence of any new
Lefschetz fibrations.

## 7. Consequences and exact scope

Every finite-index subgroup of $C=C_{\widehat H}(j)$ contains nonzero
powers of these TWO specified elements. The rest of the
[ambient commensurator proof](MATSUMOTO_AMBIENT_COMMENSURATOR.md#4-finite-index-and-arbitrary-ambient-conjugation)
therefore applies with this explicit $B$, rather than an existential
finite family. It gives

$$\operatorname{Comm}_{\widehat G}(C)=N_{\widehat G}(C)
=C_{\widehat G}(j),$$

and the same formula for its index-two positive free subgroup $C_0$.
The boundary argument there gives common centralizer
$\langle j,T_-\rangle\cong\mathbb Z^2$ in the pointwise two-boundary
group, and $\langle j\rangle\cong\mathbb Z$ inside raw $B_6$.
Do not discard the independent boundary framing unit or import the
marked finite-index assertion for the raw free factor alone.

Compared with the earlier existence proof, this route avoids the
irreducible-subgroup pseudo-Anosov-existence theorem and the
pseudo-Anosov virtually-cyclic-centralizer theorem. It retains
ordinary Alexander, covering, canonical-reduction, Nielsen--Thurston,
finite realization, and fixed-point arguments. It does not classify
arbitrary monodromy joins or gluing words outside the already specified
families, give a new fibration, or resolve total-space diffeomorphism.
No novelty claim is made.

## 8. Reproduction, source lock and verification boundary

```bash
python -I -S scripts/verify_matsumoto_filling.py --check
uv run python scripts/verify_matsumoto_filling_source.py --check
uv run pytest -q tests/test_matsumoto_filling.py
# Or the first two commands together:
make matsumoto-filling
```

The geometry artifact has 13 ordered checked operations; the separate
source/lift artifact has four. They are fixed rational-geometry/source
replays, NOT elementary-Hurwitz logs. Every operation has a registry
name, exact position, input, output and checker result. The 85 tests
include malformed operations, reordered/missing/extra data, nonintegral
coordinates, wrong lifts, scope tampering and independent project
Artin sanity checks. A second rational endpoint placement also has the
same filling data. The two artifacts have SHA-256:

```text
search/matsumoto_filling.json
501cda5510358b6b902ca8bc0f371e8557b3d6b323efc98117341b4931efc28e
search/matsumoto_filling_source.json
4c32f58e412fe5cbe43a906d1b2dac940f7c782244eb6fbcc1cd7b0cdeecafd0
```

For finite realization the inspected original source is Steven P.
Kerckhoff, *The Nielsen realization problem*, Annals of Mathematics
117 (1983), 235--265, Section IV, printed pp. 255--256 (distinguished
points/cusps), and Section V, Theorem 5, printed p. 257.
The [primary-paper university mirror](https://people.math.harvard.edu/~ctm/home/text/others/kerckhoff/nielsen/nielsen.pdf)
is stored as `papers/kerckhoff_1983_nielsen_realization.pdf`, SHA-256
`04f9c968be8fbbd74fa298246797abd9c8ae44c4cc04d8157d002c29a4b76e6d`.
Those three pages were rendered and visually read: the marked case is
explicitly covered, not inferred from the closed statement alone.
The canonical-reduction and covering sources remain those locked in
the linked reports. Failed AMS access is not an inspected source.

The hardened targeted gate passes: 85 tests in 1.12 seconds. The full
post-change checkpoint is also terminal success: 2,059 Python tests
in 1,041.32 seconds; all selected non-search deterministic artifact and
certificate checks, including both new filling replays; and
`lake build Huang HuangTest`, 3,017 jobs. Local links/anchors, both
artifact hashes and the primary PDF lock pass. The unchanged focused
publication snapshot passes its 79-file manifest. Historical extension
artifact regeneration does NOT restore the withdrawn total-space claim.
Passing Lean supports only its existing encoded algebra, not the
geometric theorems (2) or (6).
