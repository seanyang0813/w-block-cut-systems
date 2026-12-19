# Explicit source representatives of the boundary two-stage maps

Date: 2026-10-21. Status: `exact_external`: exact integer source tracks,
separate replay, and an ordinary local-handle/asphericity argument.
The source-to-geometry argument still requires specialist review. Nothing
here is a Lean geometric theorem, a boundary-relative equivalence, or a
calculation of the comparison class in the finite translation quotient.

**Subsequent result:** the
[relative two-type theorem](MATSUMOTO_RELATIVE_TWO_TYPE_EQUIVALENCE.md)
now performs that comparison: exact relative cocycles and separate
coefficient-27 replay show the first average and all four principal
generators preserve the relative class. Ordinary polar/global patching
then supplies a global paired relative-class comparison. The actual
boundary maps agree AFTER Postnikov projection, not yet as maps into the
actual target piece; full boundary-relative and smooth claims remain open.

## 1. Result and scope

The missing source input in the
[boundary two-stage reduction](MATSUMOTO_BOUNDARY_TWO_STAGE_REDUCTION.md)
can now be written explicitly for BOTH actual pieces $Z_0,Z_{-3}$.
The construction uses the source Dehn twists and their ordered local
nullhomotopies; it does not choose an arbitrary solution of the native
sweep equations. It yields the actual boundary two-stage representatives
under the fixed source/handle conventions, by the ordinary proof below.

Let $d_1:\Lambda^4\to\Lambda$ and $d_R:\Lambda\to\Lambda^4$ be the
native surface Fox boundaries, with $\Lambda=\mathbb Z[C_3^2]$.
The source spine has $C_2=\Lambda^{17}$, the first sixteen cells being
the ordered thimbles and the last cell the closing surface face. Write

\[
D_s=(D_{v_0},\ldots,D_{v_{15}},d_R):\Lambda^{17}\to\Lambda^4.
\]

**Proposition.** The construction below gives explicit $\Lambda$-maps
$V_s:\Lambda^4\to\Lambda^{17}$ such that

\[
\boxed{D_sV_s=0,\qquad V_sd_R=0.}
\]

They reproduce ALL native cover torus sweeps, with the already fixed
sign $+1$ in both cases. In the actual integral cycle basis they are
$125\times36$ integer matrices, determined by four generator images.
Together with the actual fiber-face map they give a cellular chain map
representing the native boundary map into the two-type. Specifically, in
the product boundary CW structure $(1,5,5,1)$,

\[
I_0=1,\quad I_1=(1_{\Lambda^4},0),\quad
I_2=(e_{\mathrm{face}},V_s),\quad I_3=0.
\]

Here the circle one-cell maps to zero using the source section
contraction, and $e_{\mathrm{face}}$ sends the surface face to the last
spine cell. The domain boundaries are

\[
\partial_1=(d_1,0),\qquad
\partial_2=\begin{pmatrix}d_R&0\\0&d_1\end{pmatrix},\qquad
\partial_3=\binom0{d_R}.
\]

Thus the two displayed equations check all nontrivial mixed-face chain
squares. The native positive fiber remains MINUS the sum of the nine
cap faces, consistent with the previous orientation audit.

This supplies representatives for the INPUT maps. It does NOT compare
them under an integral paired $\pi_2$ identification, compute the actual
class $\overline\Delta\in(C_3)^5/\operatorname{im}\tau$, or match the
boundary maps into the actual spaces beyond the two-stage level.

## 2. Local tracks, specified before any global sweep comparison

For a source twist $t_i$ let $T_i$ be its exact native Fox action on
$\Lambda^4$. A local annulus track is a row
$S_i:\Lambda^4\to\Lambda$ satisfying

\[
T_i-1=D_{v_i}S_i,\qquad S_id_R=0.
\]

The row is not selected by solving those equations. It is transported
from the following fixed local word nullhomotopies.

For $B_0$, the source action is $y_1\mapsto y_1$ and
$y_j\mapsto y_1y_j$ for $j=2,3,4$. Its vanishing word is exactly $y_1$.
Delete the inserted attaching disk once on each of the latter three
edges. This gives $S_{B_0}=(0,1,1,1)$.

The exact source transports

\[
H_1=\alpha(54)(1234)^{-1},\qquad
H_2=\beta(43)(54)(1234)^{-1}
\]

send $y_1$ to the encoded $B_1,B_2$ vanishing words and conjugate $B_0$
to those source twists. These identities hold in the full free-group
action, not merely on homology. Apply each transported insertion/deletion
to the inverse-transport word for each edge, keeping its native group
prefix. The producer computes the row by Fox differentiation; the
separate checker instead counts the signed attaching-disk insertions
along those words.

For the separating twist use

\[
a=y_1y_2^{-1},\quad b=y_3y_2^{-1},\quad
p=y_1y_2^{-1}y_3,\quad d=y_4.
\]

This is an explicit Nielsen basis. The curve word is $[a,b]$;
$(21)^6$ conjugates $a,b$ by $[a,b]$ and fixes $p,d$.
In this basis the track row is

\[
(1-\rho(a),\ 1-\rho(b),\ 0,\ 0).
\]

There is one positive disk at the start and one negative disk at the
end of each conjugated letter; native prefixes determine the two deck
labels. The original boundary word becomes
$p\,d^{-1}p^{-1}[a,b]d$, so its local track vanishes exactly.
All rows are then transported by the actual outer conjugators of the
two source $F$ blocks, with no curve guessed from a figure.

## 3. Why the chosen local tracks represent the geometry

Use the ordinary Lefschetz handle trace: a critical point adds a
vanishing disk to the reference fiber, and its Dehn-twist monodromy is
homotopic to the identity after that disk is attached. The handle/monodromy
description is [Kas, Sections 1--2 and Theorem 2.1](https://msp.org/pjm/1980/89-1/pjm-v89-n1-p10-s.pdf).

There is a useful independent reason that these local nullhomotopies
carry no unrecorded TWO-STAGE choice. Retract the punctured reference
fiber to its four-edge graph. For a nonseparating source curve, the
transported primitive relator is $y_1$: attaching its disk collapses a
one-/two-cell pair, leaving a graph. For the separating curve, the exact
Nielsen presentation is

\[
\langle a,b,p,d\mid[a,b]\rangle,
\]

whose two-complex is $T^2\vee S^1\vee S^1$. Both local spaces are
aspherical. For the latter, the universal cover is a tree of planes
and intervals and is contractible; no general one-relator asphericity
theorem is being assumed.

Asphericity here must not be confused with vanishing homology in a
FINITE cover. For example a finite torus cover still has a fundamental
two-cycle, but it is not represented by a sphere. Merely solving the
local Fox chain equation can add such a nonspherical cycle. The explicit
disk-insertion homotopy, not the chain equation alone, selects the actual
local track.

Based maps of a graph to an aspherical space have contractible mapping
components. Hence the actual local handle-trace homotopy and the
explicit attaching-disk word homotopy, which have the same endpoints,
are homotopic as based homotopies in the local model. Their images in
the full spine therefore give the same two-stage track. This uses the
local one-critical-point piece, not a claim that the full spine is
aspherical.

For the closing track, the actual punctured monodromy is
$\operatorname{Inn}(R^2)$, retaining the section boundary exponent TWO.
Capping gives the closed genus-two fiber, which is also aspherical.
The two explicit cap disks give the unique corresponding based
homotopy on the punctured-fiber graph. This controls its two-stage
contribution; higher boundary homotopies and smooth framing extensions
are not inferred from it.

Finally hold the actual fiber inclusion fixed, contract the section
circle, and traverse the ordered critical sectors. The four mixed faces
are exactly these composed local tracks minus the closing cap track.
The boundary three-cell enforces their surface cocycle relation. This
is a source/handle proof of the representative, not an inference from
agreement with the twenty sweep columns. That agreement is a separate
cross-check in the next section. Specialist review of this ordinary
geometric identification is still outstanding.

## 4. Ordered assembly and exact checks

Products and actions use the repository's rightmost-first convention.
Write

\[
H_s=\begin{pmatrix}
S_0T_1\cdots T_{15}\\
S_1T_2\cdots T_{15}\\
\vdots\\ S_{15}
\end{pmatrix},\qquad C=-2d_1.
\]

The full FREE action is independently checked to be
$\operatorname{Inn}(R^2)$. Its Fox action satisfies

\[
T_0\cdots T_{15}-1=d_RC.
\]

Consequently

\[
\boxed{V_s=\binom{H_s}{-C}=\binom{H_s}{2d_1}.}
\]

The local identities telescope to $D_sV_s=0$. The local fixed-face
identities and $d_1d_R=0$ give $V_sd_R=0$.

All checks are integral, using a rank-28 UNIT cellular minor for the
whole cycle lattice. The replay additionally constructs a spanning-tree
unit-minor basis of all 28 boundary graph cycles, then checks the full
native sweep map on that lattice. This verifies the twenty homology
classes and the eight surface boundaries, not a random sample.
All nine deck labels are fixed.

| Parameter | Local tracks | Native sweep sign | Maximum raw coefficient |
|---|---:|---:|---:|
| $0$ | 16 | $+1$ | 2 |
| $-3$ | 16 | $+1$ | 4 |

The canonical coordinate hashes of the $125\times36$ matrices are

```text
s=0:  9be558200953e1678061b3e89fbafe096d7848cdb6d0b9da36d5f429ed573fdd
s=-3: 1792742fa8b24e0c61e75950f06ef3269e59385b0c16091f832bb29359ad983b
```

## 5. Finite witness and independent replay

The [witness](diagnostics/matsumoto_boundary_annulus_witness.json) records
the sixteen exact attaching words and four generator columns of every
local row, plus the four mixed-face generator images for each piece.
Its versioned local registry fixes nonseparating insertions and
separating conjugations. These are integer chain witnesses, NOT Hurwitz
move certificates or a formal geometric proof.

The [separate checker](diagnostics/matsumoto_boundary_annulus_replay.py)
imports no producer. It derives local rows by word insertion counts and
local Fox actions from CLOSED deviation words, rather than the producer's
open-word Jacobian products. It checks the exact source transports,
ordered free monodromy, every local chain square and fixed surface face,
the closing cap, full integral source cycles, all native sweeps and all
deck labels. Seven malformed/altered witness controls are rejected.
No new Smith or affine solver is used in this layer; shared source and
covered-surface primitives retain their disclosed dependencies.

```bash
uv run python reports/diagnostics/matsumoto_boundary_annulus_tracks.py
uv run python reports/diagnostics/matsumoto_boundary_annulus_tracks.py --witness
uv run python reports/diagnostics/matsumoto_boundary_annulus_replay.py
```

The [replay log](diagnostics/matsumoto_boundary_annulus_replay_log.json)
records the finite check scope. The new ordinary geometric proof is not
covered by the existing Lean build.

## 6. A useful relative-class invisibility lemma for the next comparison

The projective polar correction can be handled more strongly than in
the absolute argument. Let $\kappa_{X,Y}$ be the relative first
$k$-invariant. Suppose a map $f:M\to F$ has $F$ a finite free
$\Lambda$-module and $f\,j=0$ on the actual boundary $H_2$ mark. Then

\[
\boxed{f_*\kappa_{X,Y}=0.}
\]

Indeed, with the regular coefficient module, coinduction identifies
$H^3(BG,Y;F)$ with the integral degree-two cohomology of the finite
boundary cover (one copy for each free generator). Since its $H_1$ is
free, evaluation identifies this group with
$\operatorname{Hom}_{\Lambda}(R,F)$. The cover evaluation of the
relative class is the boundary inclusion $j$, up to the single common
sign convention. Thus $f_*\kappa_{X,Y}$ evaluates to zero and is zero.
This is the ordinary relative obstruction class of
[Conway--Kasprowski, Construction 3.1 and Theorem 1.1](https://arxiv.org/pdf/2510.18796),
not merely its absolute image.

In particular, if $A-I$ factors $M\xrightarrow fF\to M$ with $fj=0$,
then $A$ fixes the RELATIVE class. The norm/free-module lift of the
quotient polar correction has exactly this property: its first map
factors through $M/jR$. So this correction is invisible to the relative
class as well as to every positive absolute group-cohomology class.

Do NOT extend this claim to every free-module factorization: if its
first map does not kill $jR$, the argument does not apply. In particular
the principal norm-line determinant corrections still require their
own actual relative-class check.

The same proof works over $\mathbb Z_p[G]$: boundary-cover cohomology
with $\mathbb Z_p$ coefficients is free here. This is the version used
for the $p$-adic quotient polar lift.

Next concrete computation: use these boundary chain maps to construct
relative-$k$ cocycles, compare the exact first average described below, and
test the four principal norm-line generators. A SAFE detection modulus
for actual relative torsion classes is 27: the relative exact sequence
has $H^2(G;M)=0$, $H^2(Y;M)=\mathbb Z^{289}\oplus(C_3)^5$ and quotient
contained in $H^3(G;M)=C_9$. Therefore 27 kills its torsion, and reduction
modulo 27 is injective on that torsion. The difference of actual
canonical-class-preserving comparisons with the same native $j$ is
torsion, so this bound applies. Modulus nine is NOT yet justified here:
an extension $0\to C_3\to C_{27}\to C_9\to0$ shows the general danger.

This does not require a new precision SEARCH automatically. One can
construct the actual first averaged map from an exact boundary-fixed
integer lift of the saved81 point, evaluate that rational 3-integral
map at any needed precision, and use the relatively invisible polar
correction. Explicitly, if $p_0j_0=1$ is the already certified INTEGER
boundary left inverse and $L_{81}$ is the saved residue matrix with its
chosen integer entries, set

\[
T_0=j_1p_0+L_{81}(1-j_0p_0),\qquad
T=\frac19\sum_{g\in G}\rho_1(g)^{-1}T_0\rho_0(g).
\]

Then $T_0j_0=j_1$ exactly and $T_0\equiv L_{81}\pmod{81}$. Each
summand in the average differs from $T_0$ by a multiple of 81. Hence $T$
is in fact an integer matrix, $T\equiv L_{81}\pmod9$, is equivariant and
native-boundary-fixed, and is invertible over $\mathbb Z_3$. It need
NOT be unimodular over $\mathbb Z$, nor paired before the polar correction.
This is an explicit construction, not a claim that the chosen 81-point
itself lifts as an isometry. The principal determinant corrections and global patch still
need their separate relative-class checks. Those comparisons have not
yet been performed, and no boundary-relative or ambient equivalence is
claimed.

The [explicit first-average diagnostic](diagnostics/matsumoto_boundary_first_average.py)
now constructs and checks that actual integer matrix. It has maximum
entry 5374 and canonical coordinate hash
`3826b17aa73329a3227518a841faab7094d344ce94185b191b688f22db489747`.
It replays the original finite paired witness, checks the certified
boundary left inverse, all nine exact deck equations, exact boundary
marking, retained modulus nine, invertibility at three, and pairing error
divisible by nine. Its [log](diagnostics/matsumoto_boundary_first_average_log.json)
is not a relative-class or global-unimodularity certificate.

```bash
uv run python reports/diagnostics/matsumoto_boundary_first_average.py
```
