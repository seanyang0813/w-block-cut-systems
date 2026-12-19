# Drilling the canonical section: unchanged group, changed boundary

Date: 2026-10-21 (local). Status: `exact_external`: ordinary source/handle
arguments with separately replayed free-word and integer certificates.
The geometric identifications and upstream source assumptions still await
specialist review. This is not a disk-equivalence or Lean geometry theorem.

## 1. Conclusions for the actual pair

Keep the source disk Lefschetz fibrations $Z_s$, $s=0,-3$, and their
CANONICAL section disks $D_s$. Define the rounded exterior
$U_s=Z_s\setminus\operatorname{int}\nu D_s$, using the section collar
specified by the one-boundary monodromy lift. Then:

1. Inclusion induces an isomorphism
   $\pi_1(U_s)\longrightarrow\pi_1(Z_s)=C_3\times C_3$.
   The section meridian is already nullhomotopic in $U_s$.
2. With $\Lambda=\mathbb Z[C_3^2]$, there is a split exact sequence

   \[
   \boxed{0\longrightarrow\pi_2(U_s)\longrightarrow\pi_2(Z_s)
   \xrightarrow{\mu_s}\Lambda\longrightarrow0.}
   \]

   Here $\mu_s$ records intersections with the labeled lifts of the
   section disk. The underlying abelian ranks are respectively $116,125,9$.
   Splitting is not canonical and is not a boundary-preserving equivalence.
3. The boundary is the open book
   $\operatorname{OB}(\Sigma_2^1,t_\delta^2)$, NOT the old product
   $Y=\Sigma_2\times S^1$. Its connected nine-sheeted boundary cover
   induced from the universal cover of $U_s$ has

   \[
   \boxed{H_1(\widehat{\partial U_s};\mathbb Z)
   \cong\mathbb Z^{20}\oplus(\mathbb Z/2)^7\oplus\mathbb Z/18.}
   \]

The last cover is NOT the universal cover of the boundary three-manifold.
Both actual pieces give the same data in these assertions. Plain exterior
fundamental group and meridian image therefore do not separate their disks.
The torsion in the new boundary cover prevents a verbatim application of
the earlier torsion-free-boundary cohomological transport argument.

## 2. Geometry gate: which disk is drilled

[Baykur--Korkmaz, Sections 2.2 and 3.3](https://arxiv.org/html/1510.00089v2#S3.SS3)
specify the one-boundary relation
$(t_{B_0}t_{B_1}t_{B_2}t_c)^2=t_\delta$ and its $(-1)$-section.
Each source conjugator is represented in the boundary-fixed group, so the
two-block disk word has product $t_\delta^2$ and its capped section has
square $-2$. This is the particular section used here, not an arbitrary
proper disk with the same boundary.

By the [Lefschetz handle construction of Kas](https://msp.org/pjm/1980/89-1/pjm-v89-n1-p10-s.pdf),
start with $\Sigma_2\times D^2$ and attach the sixteen ordered vanishing
handles. Choose a cap disk $\Delta$ disjoint from their supports and let
$p\in\operatorname{int}\Delta$. The section is $\{p\}\times D^2$.
Removing its product neighborhood replaces the starting fiber by
$\Sigma_2^1$, with the SAME sixteen handles. Equivalently,
$\Delta\times D^2$ is the fiber-cap two-handle: its core is the fiber
disk and its cocore is the section disk. Refilling that handle restores
$Z_s$. No closed-base completion or additional section handle is removed.

The exact free-group check is independent of merely capping the relation:
the eight-twist source word acts as $\operatorname{Inn}(R)$, and all five
positive and negative chain automorphisms fix $R$ EXACTLY. Thus the actual
two-block action is $\operatorname{Inn}(R^2)$, retaining exponent two.
This agrees with the source lift; it does not certify figure-only curves.

## 3. Why the surface relation is redundant before capping

In the native punctured-fiber free group on $x_1,x_2,x_3,x_4$, put

\[
\begin{aligned}
R&=x_1x_2^{-1}x_3x_4^{-1}x_1^{-1}x_2x_3^{-1}x_4,\\
v_0&=x_1,\\
v_1&=x_1x_2^{-1}x_1x_4^{-1}x_3x_2^{-1}x_1,\\
v_2&=x_1x_2^{-1}x_3x_2^{-1}x_1x_4^{-1},\\
v_c&=x_1x_2^{-1}x_3x_1^{-1}x_2x_3^{-1}.
\end{aligned}
\]

Kill $v_0$, so $x_1=1$. The relation $v_1=1$ then eliminates
$x_3=x_4x_2^2$. Writing $p=x_2$, $q=x_4$, BOTH remaining vanishing
relations become $C=p^{-1}qpq^{-1}=1$. These are reversible Tietze
eliminations; hence the punctured-fiber quotient is exactly $\mathbb Z^2$.
Crucially the surface word becomes

\[
R\longmapsto p^{-1}qp^2q^{-1}p^{-1}=C\,(pCp^{-1}).
\]

Thus $R\in\langle\!\langle v_0,v_1,v_2,v_c\rangle\!\rangle$ in the
FREE group, not just in the closed surface group. Every boundary-fixed
conjugate of a Matsumoto block has the same property. Consequently any
nonempty product containing such a complete conjugated block has unchanged
fundamental group when the canonical section disk is drilled and refilled.
This statement is about that section and the chosen one-boundary lifts.

For our actual pair, in the fixed source frame the relators are
$h_s(v_0,v_1,v_2,v_c)$ repeated twice followed by the unmodified tuple
repeated twice, where

\[
h_s=\alpha g^s\theta q_0,\quad
\alpha=1123,\quad g=12345\bar4\bar3\bar2\bar1,\quad
\theta=34\bar2\bar3^4,\quad q_0=(12345)^2.
\]

Letters here are CHAIN TWISTS, not the free generators above. In the
abelian quotient with basis $(p,q)$ the additional four relations have
column matrices

\[
A_0=\begin{pmatrix}-3&-3&0&0\\3&0&-3&0\end{pmatrix},\qquad
A_{-3}=\begin{pmatrix}-3&3&6&0\\3&0&-3&0\end{pmatrix}.
\]

Every entry is divisible by three and each matrix has a two-column minor
of determinant $\pm9$. Thus the relation lattice is exactly $3\mathbb Z^2$,
proving the group assertion, rather than only constructing a quotient.

## 4. The new section-sensitive module marking

Refilling adds a two-cell along the nullhomotopic $R$. Therefore, as based
spaces over the common group, $Z_s\simeq U_s\vee S^2$. This is a homotopy
splitting, not a splitting of manifolds or of their marked boundaries.
Equivalently, the universal-cover pair $(\widetilde Z_s,\widetilde U_s)$
has only the nine relative two-cells. Its homology sequence gives the split
exact sequence above. Geometrically its last map is intersection with the
cocores, after fixing the normal orientation.

In the actual cellular ordering, the last nine rows are the fiber-cap
faces. Thus $\mu_s$ is the projection to those rows on two-cycles. The
existing integral cycle basis puts it in the form $(0\ I_9)$, with kernel
rank $116$. A separately checked lift of the identity face in BOTH pieces
is the particularly small cellular cycle

\[
-e_0-e_6+e_{10}+e_{15}-e_{18}-e_{19}+e_{144}.
\]

The $e_i$ are zero-based RAW lifted two-cells, not individual embedded
spheres. All nine deck translates are checked as cycles with the specified
unit face coefficients. This is an exact algebraic right inverse of $\mu_s$;
it is NOT a construction of a disk-preserving homeomorphism.

Any comparison carrying the chosen disks with their native labels must
intertwine $\mu_0$ and $\mu_{-3}$ (with the appropriate induced group action
if labels are relaxed). The previous boundary-fixed comparison did not
impose this equation. Whether a suitable paired comparison does satisfy it
remains open; failure of one chosen map would not prove nonexistence.

## 5. Boundary computation: why the old realization proof does not transfer

The nine-sheeted cover of the punctured fiber has nine boundary components
and genus ten: its Euler characteristic is $9(-3)=-27$. Denote its boundary
loops by $c_g$, one for each $g\in C_3^2$. Their homology classes have the
single relation $\sum_g c_g=0$; the other twenty generators are handle
classes.

For the mapping torus, write $tut^{-1}=R^2uR^{-2}$ and set $h=R^{-2}t$.
The element $h$ is central. The nine open-book fillings kill the conjugates
of the base circle, giving $c_g^2h=1$. Abelianizing therefore gives

\[
2c_g+h=0\ (g\in C_3^2),\qquad \sum_g c_g=0.
\]

On the nine boundary generators and $h$ this is the integer matrix

\[
\begin{pmatrix}2I_9&\mathbf1\\\mathbf1^T&0\end{pmatrix}.
\]

Its invariant factors are $1,1,2,2,2,2,2,2,2,18$. Explicit two-sided
unimodular row/column witnesses are independently replayed. The twenty
handle classes remain free, proving the displayed boundary homology.
For comparison the original boundary cover is $\Sigma_{10}\times S^1$,
with torsion-free first homology of rank $21$.

In particular the torsion-free-$H_1(\widehat Y;\mathbb Z)$ hypothesis of
the [previous even-transport lemma](MATSUMOTO_RELATIVE_HOMOTOPY_EQUIVALENCE.md)
FAILS for this drilled boundary. This is a failure of that sufficient
argument, not an obstruction to disk equivalence or to a different relative
realization argument. Neither the coincident torsion groups nor the
coincident exterior groups distinguish the two examples.

## 6. Reproduction, dependencies and stopping point

```bash
uv run python reports/diagnostics/matsumoto_section_exterior_gate.py
uv run python -I -S reports/diagnostics/matsumoto_section_exterior_replay.py
```

The first prints the deterministic
[witness](diagnostics/matsumoto_section_exterior_witness.json). The
[independent checker](diagnostics/matsumoto_section_exterior_replay.py)
imports only the standard library and reconstructs the word actions and
Fox boundaries without importing the producer or earlier cellular pipeline.
Its [log](diagnostics/matsumoto_section_exterior_replay_log.json) records
sixteen malformed/false-witness rejections and acceptance of genuinely
different valid elimination and cycle witnesses. It checks an actual
rank-28 integer UNIT minor using only thimble columns, not a floating-point
or modular-rank proxy. The geometric meanings of these algebraic objects
remain ordinary proofs under the existing source conventions.

Source PDFs inspected: Baykur--Korkmaz arXiv:1510.00089v2, complete printed
pages 5 and 14 (page 10 also inspected), SHA-256
`63297b4a2d54a3ae8605e4486d2d6719b7faca48b020541f7367f5641a3beb3b`;
Kas, *Pacific J. Math.* 89 (1980), complete printed page 89, SHA-256
`7e3224a87d0eac67432e17e7e4ba22738fd2e4e52b660e6e57eaf7f17fe7091b`.
No figure-only equality, new curve guess or novelty assertion is used.

An OPTIONAL dense Smith calculation on the full $116\times116$ exterior
intersection matrix was deliberately terminated after coefficient growth
used about 2 GB. It produced NO result and is not evidence here. The
boundary calculation instead has the small, explicit $10\times10$ integral
witness above; no numerical or failed dense computation supports the claim.

**Next worthwhile target:** test the additional marked equation
$\mu_{-3}L=\mu_0$ in the existing integral paired comparison problem,
or derive an exact obstruction to it. Do not return to plain exterior-group
searches or assume the old torsion-free-boundary realization theorem applies.
Even a compatible $\pi_2$ map alone would still not prove ambient disk
equivalence. No unstabilized smooth constancy or all-parameter theorem is
claimed.

**Structural follow-up:** the
[section-adjoint reduction](MATSUMOTO_SECTION_AUGMENTATION_LATTICE.md)
now identifies this extra datum as a primitive labeled $-2A_8$ embedding
in the unimodular quotient. Matching those embeddings is equivalent, for
an existing paired isometry, to correcting its remaining section-map defect
by a fiber-valued radical shear. Existence of an embedding-matching isometry
is still open. Its small Gram discriminant independently recovers the
boundary torsion above; no dense exterior Smith computation is needed.
