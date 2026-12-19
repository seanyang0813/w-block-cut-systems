# Structural no-go theorems for Matsumoto barbell repairs

Date: 2026-09-06 (Pacific). Verdict: **C. BARBELL_CLASS_OBSTRUCTED**.
These are ordinary proofs (exact_external with the named source inputs),
not formal geometric certificates. No novelty claim is made.

The classes excluded below are explicit: strict outside corrections;
corrections that already preserve the fiber; common-slice two-cuff barbell
words; and every single-barbell implantation with a homologically essential
cuff in the ruled Matsumoto manifold. This is not a theorem excluding all
ambient extensions, all overlapping barbells, or all null-homologous cuffs.

## 1. Support and stabilizer obstructions

**Proposition 1.** Let $B\subset Y$ be a codimension-zero submanifold,
$\beta$ a diffeomorphism supported in its interior, and $K\subset B$.
If $C$ is identity on $B$, then
$C\beta(K)=\beta(K)$. In particular, a correction supported strictly
outside $B$ cannot undo the motion of any proper disk inside $B$.

**Proof.** The map $\beta$ preserves $B$, and $C$ fixes every point of
$\beta(K)\subset B$. $\square$

**Proposition 2.** For any embedded surface $\Sigma\subset Y$, write
$\mathcal P=\operatorname{Diff}^+(Y,\Sigma)$, requiring preservation of
the surface orientation. For $A,C\in\mathcal P$,

$$C\beta A\in\mathcal P\quad\Longleftrightarrow\quad\beta\in\mathcal P.$$

**Proof.** $\mathcal P$ is a subgroup. Equivalently,
$C^{-1}(\Sigma)=A(\Sigma)=\Sigma$. $\square$

Thus a correction with $C|_\Sigma=\mathrm{id}$, or even any well-defined
orientation-preserving self-map of $\Sigma$, cannot restore a surface
that $\beta$ did not preserve. The phrase “$C|_\Sigma$ commutes with the
desired twist” already assumes this impossible kind of repair.
A successful correction must instead move $\Sigma$ itself, overlap the
moving disk region, and carry $\beta(\Sigma)$ back to $\Sigma$. Its
restriction to the *original* $\Sigma$ is not then a self-map of that
surface. Fixing just the active pair of pants is a different, still open
requirement.

## 2. Variation on a multi-cuff neighborhood

Let $V_r=\natural_{i=1}^r(S^2\times D^2)$, with cuff classes $p_i$
and dual proper cocore classes $t_i$. For boundary-fixed $f$, define
$A_f:H_2(V_r,\partial V_r)\to H_2(V_r)$ by $[Z]\mapsto[fZ-Z]$.
The well-definedness proof is in
[the standalone cocore lemma](MATSUMOTO_COCORE_OBSTRUCTION.md).

**Theorem 3 (additive skew variation).** In these dual bases,

$$A_{fg}=A_f+A_g,\qquad A_{f^{-1}}=-A_f,\qquad A_f^T=-A_f.$$

In particular, the variation is conjugacy invariant within
$\operatorname{Diff}(V_r\operatorname{ rel}\partial V_r)$.

**Proof.** Each cuff has a boundary push-off representing its class;
these classes generate $H_2(V_r)$. Thus every boundary-fixed map acts
identically on absolute second homology. The chain identity
$fgZ-Z=f(gZ-Z)+(fZ-Z)$ proves additivity, and hence inversion and
conjugacy invariance.

Double $V_r$ to $\#_r(S^2\times S^2)$. In the cuff/doubled-cocore
basis the form is $Q=\left(\begin{smallmatrix}0&I\\I&0\end{smallmatrix}\right)$.
Extend $f$ by identity on the other half. Its matrix is
$T(A_f)=\left(\begin{smallmatrix}I&A_f\\0&I\end{smallmatrix}\right)$.
Preservation of $Q$ gives $A_f+A_f^T=0$. This includes the zero-diagonal
condition over $\mathbb Z$. $\square$

The standard barbell between cuffs $i,j$ contributes the matrix $J_{ij}$
with $(J_{ij})_{ji}=1$, $(J_{ij})_{ij}=-1$, all other entries zero.
This follows by implanting the source two-cuff model in the corresponding
standard subhandlebody. A finite composition has
$A=\sum q_{ij}J_{ij}$. This is a structural composition law, not a search.

**Theorem 4 (componentwise test).** Suppose $S\subset V_r$ is a compact
oriented proper surface, every component has boundary, and $f$ preserves
it with orientation. If the columns of $D$ are the relative fundamental
classes of its components, then

$$AD=0.$$

If these columns span $\mathbb Q^r$, then $A=0$.

**Proof.** Boundary-fixedness forces preservation of each component, since
it has a boundary circle belonging to no other component. The difference
of its pushed-forward and original fundamental chains is an absolute
cycle supported in that component, whose second homology is zero.
Its variation therefore vanishes. The spanning statement
follows over $\mathbb Q$, then integrally. $\square$

The same necessary test applies to individually preserved proper disks.
For the four old disks, $D$ contains two signed copies of each of $t_1,t_2$;
it has rank two, irrespective of the signs. Cancelling their *sum* is
insufficient. For example, for three cuffs

$$A=J_{12}+J_{23}-J_{13}\ne0,\qquad A(1,1,1)^T=0,$$

but $A$ does not kill the individual cocores. This is an algebraic warning,
not a claimed embedded three-barbell repair. Neither $AD=0$ nor $A=0$
proves relative disk isotopy, preservation of $S$, or a surface restriction.

## 3. Common-slice cancellation also cancels the desired twist

Fix the original two-cuff neighborhood $B$, the active proper pair of
pants $P$, and the four proper disk components of $\Sigma\cap B$.
Let $\beta$ be the standard oriented Niu representative preserving $P$,
whose restriction is

$$\tau=t_{\delta}t_{b_+}^{-1}t_{b_-}^{-1}
\quad\text{in }\operatorname{Mod}(P,\partial P).$$

This is the source central-slice statement, not a statement that $\beta$
preserves the other components. Choose its sign so that $A_\beta=J_{12}$;
reversing the sign reverses both formulas.

Define the **common-slice class** to consist of finite words

$$f=\prod_{\ell=1}^N h_\ell\beta^{q_\ell}h_\ell^{-1},$$

where every $h_\ell$ fixes a collar of $\partial B$ and preserves $P$.
Allow replacement of a factor by an isotopy relative to $\partial B$
that preserves $P$ throughout. No hypothesis that these $h_\ell$ preserve
the four disk interiors is needed. This class includes arbitrary lengths,
powers, inverses, and such changes of the local bars/coordinates. It does
not include arbitrary ambient isotopies that abandon the active slice.

**Theorem 5.** If a member $f$ of this class preserves $\Sigma$, then
$\sum q_\ell=0$ and $[f|_\Sigma]=1$. Consequently, prefixing and
suffixing $f$ by known monodromy pair maps cannot induce $d^n$ for
any $n\ne0$.

**Proof.** Theorem 3 gives $A_f=qJ_{12}$ with $q=\sum q_\ell$.
Theorem 4 gives $q=0$. Each $h_\ell|_P$ fixes the boundary circles
pointwise, so it commutes with all three boundary twists. Hence
$[f|_P]=\tau^q=1$. If $f$ preserves $\Sigma$, it preserves each disk
component; an orientation-preserving disk map relative to its boundary
is isotopic to identity. Gluing these relative isotopies to the fixed
outside part gives $[f|_\Sigma]=1$.

Let $H=\langle B_0,B_1,B_2,c\rangle$. Known monodromy pair maps restrict
to $H$. If their prefix/suffix composition with $f$ preserves $\Sigma$,
Proposition 2 first implies that $f$ does. Its restriction is then trivial,
so the composite restricts to $H$. The independently audited Torelli
image $\mu(H\cap\mathcal I_2)=\mathbb Z[O_c]$, with $s_d\notin O_c$,
proves $d^n\notin H$ for $n\ne0$. $\square$

For the originally intended correction $t_{B_0}^2$, this says precisely
that cancelling cocore motion removes $t_\delta$ as well. Zero variation
is not promoted to a relative-isotopy theorem anywhere in this proof.

For maps in the full two-cuff boundary-fixed group, Budney--Gabai Theorem
5.7 identifies the quotient by ball-supported mapping classes with
$\mathbb Z$, detected by this variation. Its kernel is therefore
ball-supported up to an *ambient* relative isotopy. This is not an isotopy
relative to $P$ or to an arbitrary additional surface. It does not extend
Theorem 5 to the uncalibrated kernel or to all overlapping barbells.

## 4. Every essential ruling cuff is obstructed

The following conclusion does not depend on the four-disk configuration
or on the old common-whisker handlebody.

**Theorem 6 (multisection test).** Let $Y$ be a blow-up of an oriented
$S^2$-bundle over a closed oriented surface of positive genus. Let $F_r$ denote
the ruling-fiber homology class. Let $\Sigma\subset Y$ be a connected
oriented surface with $[\Sigma]\cdot F_r=p\ne0$. If a nonzero standard
barbell power, supported in an embedded two-cuff $B$, preserves $\Sigma$
with its orientation, then both cuffs are null-homologous in $Y$.

**Proof.** Make $\Sigma$ transverse to $\partial B$ in the fixed collar.
Preservation of $\Sigma$ gives $V_f[\Sigma\cap B]=0$. Since
$V_f=qJ_{12}$ is injective for $q\ne0$,
$[\Sigma\cap B]=0$ in $H_2(B,\partial B)$. By the perfect local
intersection pairing,

$$[\Sigma]\cdot[P_1]=[\Sigma]\cdot[P_2]=0.\tag{2}$$

Compose the blow-down with the projection to the base. A map from $S^2$
to that aspherical base is null-homotopic. Consequently any spherical
class has no section/base coefficient: it has the form
$aF_r+\sum b_i E_i$. Its square is $-\sum b_i^2$. A cuff has trivial
normal bundle and therefore square zero, forcing all $b_i=0$. Thus
$[P_j]=a_jF_r$. Equation (2) becomes $pa_j=0$, hence $a_j=0$.
$\square$

For Matsumoto, $Y=(S^2\times T^2)\#4\overline{\mathbb {CP}}^2$
and $p=2$. In the standard ruled basis
$[\Sigma]=2A+F_r-\sum E_i$; only its degree $2$ is needed above.
The calculation is checked in two descriptions: the zero-framed cuff
handlebody and its double give the variation, while the ruled projection
gives the spherical lattice and the bisection intersection. A change of
Kirby presentation cannot change either calculation.

In particular, a Lin--Wu self-referential barbell whose first cuff is a
ruling fiber cannot itself preserve Matsumoto's bisection. This is fully
compatible with their construction, which deliberately moves the chosen
surface. Null-homologous cuffs may still be knotted; null-homology is
necessary here, not sufficient for the desired pair embedding.

This theorem concerns a map supported in the specified barbell
neighborhood, including its boundary-relative representatives. It does
not exclude a representative of the same **ambient** isotopy class after
an isotopy crossing that boundary; such an isotopy is precisely additional
relative-surface data that have not been controlled.

## 5. Exact remaining boundary

None of these results asserts $E=0$. A prospective repair must leave the
closed classes above. Possible remaining data include:

- a correction overlapping $B$ which moves the original $\Sigma$ but
  returns $\beta(\Sigma)$, with controlled restriction on the active $P$;
- an embedding with two null-homologous framed cuffs for which every
  preserved surface component has zero local relative class;
- overlapping multi-barbells with all componentwise variations cancelled
  and a separate proof controlling the residual disk/relative-surface
  mapping class;
- a genuinely non-barbell extension.

No such repair is constructed here. In particular, an ambient isotopy
forgetting $P$, a ball-supported kernel representative, a zero homology
class, or a new handle diagram does not by itself provide it.

## Primary inputs

- [Budney--Gabai, Section 5](https://arxiv.org/html/1912.09029): cocore
  action, boundary-relative model, and the two-cuff quotient by ball maps.
- [Niu, Section 2.1, Proposition 2.6](https://theses.gla.ac.uk/84779/):
  the marked central-slice representative. Theorem 2.11's twin description
  is an ambient reformulation, not a new fixed-disk refinement.
- [Lin--Wu, Section 4](https://arxiv.org/abs/2507.14636v2): an essential
  ruling cuff and an unknotted cuff producing a moved surface, not an
  extension of the specified Matsumoto twist.
- The [classification audit](MATSUMOTO_GPT6_CLASSIFICATION_AUDIT.md)
  records the independent source chain proving $d^n\notin H$.
