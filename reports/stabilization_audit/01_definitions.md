# Standard formulation of fiber-sum splitting systems

Status: definitions fixed for the stabilization audit. The established terms
"fiber sum," "nontrivial," "relatively minimal," and "indecomposable" follow
Baykur's conventions. The phrase *splitting system* is defined below because
the literature does not appear to have one universally adopted name for the
simultaneous embedded interfaces of an iterated fiber sum.

## 1. Standing category

All manifolds and maps are smooth and oriented. A genus-\(g\) Lefschetz
fibration is a map

\[
f:X\longrightarrow S^2
\]

with the usual positive complex local model at its finitely many critical
points and with closed regular fiber \(F\cong\Sigma_g\). It is **nontrivial**
if it has at least one critical point. It is **relatively minimal** if no
fiber contains a sphere of square \(-1\). This is different from minimality of
the smooth or symplectic total space.

These are the conventions in [Baykur, Section 2](https://arxiv.org/abs/1407.5351v3).

## 2. Fiber sum and its splitting hypersurface

Let \((X_i,f_i)\), \(i=1,2\), be genus-\(g\) Lefschetz fibrations and choose
regular fibers \(F_i\). A fibered tubular neighborhood has a chosen
identification

\[
\nu F_i\cong F\times D^2,
\qquad
\partial\nu F_i\cong F\times S^1.
\]

For a fiber-preserving orientation-reversing boundary diffeomorphism
\(\Phi\), the **fiber sum** is

\[
(X_1,f_1)\mathbin{\#_{F,\Phi}}(X_2,f_2)
=
\bigl(X_1\setminus\operatorname{int}\nu F_1\bigr)
\cup_\Phi
\bigl(X_2\setminus\operatorname{int}\nu F_2\bigr).
\]

The image of the two identified boundaries is an embedded connected
separating hypersurface

\[
Y_\Phi\subset X_1\#_{F,\Phi}X_2,
\qquad Y_\Phi\cong F\times S^1.
\]

We call \(Y_\Phi\) the **fiber-sum splitting hypersurface** of this
presentation. It has a trivial normal bundle and two complementary sides.
The hypersurface is unparametrized: a product marking
\(Y_\Phi\cong F\times S^1\) and a coorientation are not retained. The
definition of fiber sum is standard; see
[Baykur, Section 2](https://arxiv.org/abs/1407.5351v3) or
[Endo, Definition 3.16](https://doi.org/10.1112/tlm3.12002).

## 3. Simultaneous splitting systems

An **\(f\)-compatible fiber-sum splitting system** is a finite unordered
collection

\[
\mathcal C=\{Y_1,\ldots,Y_q\}
\]

of pairwise disjoint embedded connected hypersurfaces in \(X\) for which
there is one iterated fiber-sum presentation of \((X,f)\) having precisely
the \(Y_i\) as its simultaneous interfaces. Equivalently, after choosing
that presentation:

1. every \(Y_i\cong F\times S^1\) is the inverse image of a separating
   circle in the decomposed base;
2. if \(P_v\) denotes the closure of a component of
   \(X\setminus\bigcup_iY_i\), every boundary component of \(P_v\) is one of
   the \(Y_i\); and
3. filling every boundary component of \(P_v\) by \(F\times D^2\) recovers
   a closed genus-\(g\) Lefschetz fibration \((X_v,f_v)\) over \(S^2\).

The dual graph has one vertex for each \(P_v\) and one edge for each \(Y_i\).
For an iterated fiber sum over \(S^2\), it is a finite tree. The restricted
fibrations and gluing coordinates witness that \(\mathcal C\) is compatible,
but they are not part of the embedded object compared under ambient
diffeomorphisms below.

This definition deliberately excludes an arbitrary embedded copy of
\(F\times S^1\) that has not been shown to arise as a fiber-sum interface.

## 4. Complete systems and indecomposable pieces

A nontrivial relatively minimal Lefschetz fibration is
**fiber-sum indecomposable** if it cannot be expressed as the fiber sum of
two nontrivial Lefschetz fibrations. This is Baykur's terminology. The word
"prime" may be used only as informal shorthand for this property.

An \(f\)-compatible splitting system \(\mathcal C\) is **complete** if every
capped fibration \((X_v,f_v)\) obtained from a complementary component is
nontrivial and fiber-sum indecomposable. Equivalently, the displayed
iterated decomposition has been continued until all of its terminal
fibrations are indecomposable. The empty system is complete when
\((X,f)\) itself is indecomposable.

The following notions must not be conflated:

| notion | meaning |
|---|---|
| fiber-sum indecomposable | no decomposition as a fiber sum of two nontrivial Lefschetz fibrations |
| relatively minimal fibration | no square-\(-1\) sphere contained in a fiber |
| minimal total space | no smooth/symplectic exceptional sphere in the total space |
| prime smooth \(4\)-manifold | a connected-sum notion, unrelated to fiber-sum indecomposability |

For example, a fibration with a square-\(-1\) section has a nonminimal total
space but is fiber-sum indecomposable by the theorem of Stipsicz and Smith;
see Sato's statement of that theorem in
[*The necessary condition on the fiber-sum decomposability of genus-2
Lefschetz fibrations*](https://ir.library.osaka-u.ac.jp/repo/ouka/all/7817/ojm47_04_949.pdf).

## 5. Ambient equivalence

Let \(\mathcal C,\mathcal C'\) be complete \(f\)-compatible splitting systems
in the same oriented total space \(X\). They are **ambiently equivalent** if
there is an orientation-preserving self-diffeomorphism

\[
\Psi:X\longrightarrow X
\]

such that

\[
\Psi\!\left(\bigcup_{Y\in\mathcal C}Y\right)
=
\bigcup_{Y'\in\mathcal C'}Y'.
\]

The systems are unordered, so \(\Psi\) may permute their connected
components and the complementary pieces. It need not preserve:

- the Lefschetz fibration or its base;
- a distinguished section or multisection;
- the product markings, gluing maps, or decomposition-tree labels; or
- orientations or coorientations of the individual hypersurfaces.

This is strictly coarser than equivalence by a fibration automorphism. It is
also different from Baykur's comparison "up to diffeomorphisms of the
summands," which compares the capped \(4\)-manifolds rather than embedded
systems in one \(X\).

## 6. Glossary for older project language

| older phrase | standard formulation used here |
|---|---|
| native neck | fiber-sum splitting hypersurface belonging to a specified iterated presentation |
| leaf summand | capped complementary Lefschetz fibration \((X_v,f_v)\) |
| complete prime cut system | complete fiber-sum splitting system into fiber-sum-indecomposable fibrations |
| cut and cap | cut \(X\) along the system and fill each \(F\times S^1\) boundary by \(F\times D^2\) |

The shorthand may still appear when discussing legacy artifacts, but every
theorem in this audit uses the definitions above.

