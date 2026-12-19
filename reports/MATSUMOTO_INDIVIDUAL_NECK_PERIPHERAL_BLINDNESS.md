# What is lost when the outer neck is forgotten

Date: 2026-10-21. Status: ordinary source-dependent proof
(`exact_external`) with exact source-lattice controls. This is a
verified limitation of the available detectors, NOT a proof of
equivalence of the individual necks, a smooth complement classification,
or a novelty claim.

## 1. Strongest result

Use the $n=3$ common-outer-neck family from
[the relative construction](MATSUMOTO_COMMON_OUTER_NECK_NONCYCLIC.md).
Let $Q_s$ be the inner single-Matsumoto disk piece bounded by
$\mathcal N_3(s)$, and let $Z_s$ be its actual other complementary
component in the fixed $Y$. The retained complete system also has
the cap boundary $\mathcal O_3$ inside $Z_s$.

For EVERY $s\in\mathbb Z$, put $s'=-3-s$. Then the diagrams

$$\boxed{\pi_1(Q_s)\ \longleftarrow\
\pi_1(\mathcal N_3(s))\ \longrightarrow\ \pi_1(Z_s)}\tag{1}$$

and their counterparts at $s'$ are isomorphic with the SAME native
boundary marking, not merely isomorphic abstract vertex groups.
The boundary identification can be the identity in those product
coordinates. Both sides have abelian fundamental group, and the
central section-circle generator is killed by both inclusion maps.

Thus every invariant functorially constructed SOLELY from this full
group-and-inclusion diagram agrees at $s,s'$. Replacing its groups
by nilpotent, solvable, finite or representation-theoretic quotients
cannot restore the missing sign.
The identity boundary identification also preserves its intrinsic
surface-quotient cup form. Adding that form to the SINGLE-neck diagram
alone does not restore the lost decomposition of $W_s$ into two planes.

Yet the COMPLETE systems at $s,s'$ are ambiently inequivalent by
[the signed peripheral index](MATSUMOTO_SIGNED_PERIPHERAL_INDEX.md):

$$\delta_3(s)=-3(3+2s),\qquad
\delta_3(s')=+3(3+2s)\ne\delta_3(s).$$

This pinpoints a real loss of information after forgetting the outer
edge. It does NOT show that $\mathcal N_3(s)$ and
$\mathcal N_3(s')$ themselves are ambiently equivalent.
In particular this is not an established example of ambiently equivalent
individual necks lying in inequivalent complete systems.

## 2. Exact integral proof, not a Smith-type coincidence

Retain the RAW source lattices

$$L=\langle(1,0,1,0),(0,1,0,1)\rangle,\qquad
L_*=\langle(0,1,2,0),(0,-1,-2,1)\rangle,$$
$$v=(0,1,0,1),\quad
U_0=\begin{pmatrix}-3&3\\-2&3\\2&-3\\-1&4\end{pmatrix},\quad
U_s=T_v^sU_0.$$

Here $Q_s$ has the single $F$ block and $Z_s$ has the two blocks
with vanishing lattice $W_s=U_s+L_*$. The quotient
$P_*(x)=(x_1,x_3-2x_2)$ has kernel $L_*$. Put $q=2s+3$, which
is always odd and nonzero. Its relation matrix factors as

$$B_s=P_*U_s=
\begin{pmatrix}-3&3\\6-2s&-9\end{pmatrix}
=\underbrace{\begin{pmatrix}-3&0\\9&q\end{pmatrix}}_{C_q}
\underbrace{\begin{pmatrix}1&-1\\-1&0\end{pmatrix}}_{P}.\tag{2}$$

The matrix $P$ is unimodular. Reflection sends $q$ to $-q$, and
$C_{-q}=C_q\operatorname{diag}(1,-1)$. Therefore

$$\operatorname{im}B_s=\operatorname{im}B_{-3-s},\qquad
\boxed{W_s=W_{-3-s}}\tag{3}$$

as ACTUAL integral sublattices in one fixed boundary marking.
This is stronger than equality of determinants or Smith factors.

An explicit lift of that equality is

$$U_{-3-s}=U_s\begin{pmatrix}-1&0\\-2&1\end{pmatrix}
+L_*\begin{pmatrix}2&0\\3&0\end{pmatrix}.$$

Consequently the full four-column matrices satisfy

$$[U_{-3-s},L_*]=[U_s,L_*]
\begin{pmatrix}
-1&0&0&0\\-2&1&0&0\\2&0&1&0\\3&0&0&1
\end{pmatrix}.\tag{4}$$

The change of integral lattice basis has determinant $-1$. It preserves
the full relation lattice while reversing the signed determinant
of its decomposition into the two symplectically oriented kernel
planes. This is exactly the information lost in (3).

## 3. The full boundary-group maps

Write

$$\Pi=\pi_1(\Sigma_2\times S^1)
=\langle a_1,b_1,a_2,b_2,\eta\mid
[a_1,b_1][a_2,b_2]=1,\ [\eta,a_i]=[\eta,b_i]=1\rangle.$$

The independent abelian Matsumoto quotient gate gives
$\pi_1(Q_s)=\mathbb Z^2$ and
$\pi_1(Z_s)=H_1(\Sigma_2)/W_s$. A section disk kills $\eta$ on
each side. Hence both inclusion homomorphisms factor through
the surface abelianization; no hidden nonabelian relation is omitted.

By (2) the outside group has the abelian presentation

$$G_q=\langle x,y\mid[x,y]=1,\ 3x=9y,\ qy=0\rangle,$$

with boundary generator table

| Generator of $\Pi$ | Inner $\mathbb Z^2=\langle A,B\rangle$ | Outer $G_q$ |
|---|---|---|
| $a_1$ | $A$ | $x$ |
| $b_1$ | $B$ | $-2y$ |
| $a_2$ | $-A$ | $y$ |
| $b_2$ | $-B$ | 0 |
| $\eta$ | 0 | 0 |

The defining subgroups for $q$ and $-q$ are literally equal, and the
generator table does not otherwise involve $q$. This proves (1).
Basepoint changes cause no issue because the targets are abelian.
The diagrams' group pushouts are trivial, agreeing with $\pi_1(Y)=1$.

For the smallest collision $s=0,-3$, $q=\pm3$ and
$G_q=(\mathbb Z/3)^2$. The outside generator table becomes
$a_1\mapsto(1,0)$, $b_1\mapsto(0,1)$,
$a_2\mapsto(0,1)$, $b_2,\eta\mapsto0$ on BOTH sides of the collision.
Thus even the entire boundary inclusion kernels, not just their
abelianized ranks, agree in this pair.

## 4. A second stopping rule: rational cover homology is also fixed

Each $Z_s$ is a closed-fiber genus-two Lefschetz fibration over a disk
with sixteen critical points. The standard Lefschetz handle construction
starts with $\Sigma_2\times D^2$ (one 0-handle, four 1-handles, one
surface 2-handle) and adds sixteen Lefschetz 2-handles. Thus it has
a finite two-dimensional CW homotopy model with cell counts $(1,4,17)$
and Euler characteristic $14$. This is an ordinary handle argument,
not a newly verified framing diagram or a proper-disk extension.

Let $G=G_q$, finite of order $3|q|$, and take the universal cover.
Its rational cellular chains are free $\mathbb Q[G]$ modules of ranks
$1,4,17$. Its $H_0$ is the trivial module and $H_1=0$. Averaging over
the finite group splits rational module exact sequences, so the Euler
identity gives the ACTUAL rational module isomorphism

$$\boxed{H_2(\widetilde Z_s;\mathbb Q)
\cong\mathbb Q[G]^{13}\oplus I_{\mathbb Q}(G),}\tag{5}$$

where $I_{\mathbb Q}(G)$ is the augmentation kernel. The reflected
pair has the same group under the explicit identification of Section 3,
so its rational equivariant $H_2$ module is also identical. By Hurewicz
the same limitation holds for the rational $\pi_2$ module.

For $G=(\mathbb Z/3)^2$, the universal-cover second Betti number is
$14\cdot9-1=125$. Ordinary rational $b_2(Z_s)=13$; every nontrivial
one-dimensional complex character has twisted $b_2=14$ and twisted
$b_0=b_1=0$. These dimensions follow from (5), not a numerical search.
Computing such Betti numbers would therefore add no information here.

This does NOT identify the integral $\pi_2$ modules, their equivariant
intersection pairings, chain-level torsion, relative fundamental classes
or smooth complement types. Those involve data beyond (1) and (5).
Fibration-sensitive data retaining individual vanishing cycles are
likewise not determined by the plain group diagram and are not ruled out.

## 5. What the decomposition literature actually supplies

[Park, *Unique fiber sum decomposability of genus 2 Lefschetz
fibrations*, Theorem 3](https://arxiv.org/html/1507.04041v2)
concerns his type-$(26,2)$ example and determines the capped summand
total-space types. The closer Proposition 34 says that, IF his
type-$(12,4)$ $Z(4)$ decomposes, the possible summand total spaces
are Matsumoto's ruled examples. Its proof excludes numerical splitting
types; it neither proves existence of that decomposition nor recognizes
one particular embedded cap relative to a remaining boundary.

[Baykur, *Minimality and fiber sum decompositions of Lefschetz
fibrations*, Theorem 3 and introduction](https://arxiv.org/html/1407.5351v3)
likewise discuss uniqueness of summand diffeomorphism types for a
specified number of summands, not a boundary-relative orbit of embedded
caps. The theorem's stated genus range excludes genus two.

These specific results therefore do not supply the missing ambient
cap-recognition hypothesis. This is a statement about their actual
hypotheses and conclusions, NOT a claim that no stronger relevant
theorem exists elsewhere. The broader category distinctions are in
the existing [equivalence map](EQUIVALENCE_RELATION_MAP.md).

## 6. The precise missing geometric input

Suppose an ambient map of $Y$ sent the lone neck $\mathcal N_3(s)$
to $\mathcal N_3(s')$. Finite versus infinite side groups force it
to send $Z_s$ to $Z_{s'}$. To reuse the signed complete-system
obstruction one would need an additional statement such as:

> The image of the chosen Matsumoto cap in $Z_{s'}$ can be carried
> to its canonical cap by a diffeomorphism of $Z_{s'}$ fixing the
> OUTER boundary $\mathcal N_3(s')$ pointwise.

Such a correction would extend by the identity over the inner $F$
piece and yield a forbidden ambient map of complete systems.
No such relative cap-orbit uniqueness is proved here or supplied by
the sources in Section 5. A correction with unrestricted boundary
motion would not automatically suffice: that motion would have to
extend over the inner piece as well.

The honest remaining alternatives are smooth/relative complement
distinctions, an integral or paired equivariant invariant, or genuine
boundary-relative cap recognition. No calculation of further group
quotients of (1), or rational Betti numbers from (5), can replace them.
This is a stopping rule for those detectors, not a proof that the
geometric problem is impossible or the individual necks equivalent.

## 7. Independent exact controls

The following stdlib block reconstructs the source from the previous
independent note and checks the integral basis identities, not just
equal Smith types. It imports no producer or search engine.

```python
from pathlib import Path
from math import gcd
p = Path('reports/MATSUMOTO_NONCYCLIC_CUT_SIDE_GROUPS.md').read_text()
K = {}
exec(compile(p.split('```python\n',1)[1].split('\n```',1)[0],
             'independent-source-reconstruction','exec'),K)
mm, ev, det, smith = K['mm'], K['evaluate'], K['determinant'], K['smith']
I,J,v = K['I'],K['J'],(0,1,0,1)
def tv(s):
    return tuple(tuple(I[i][j]+s*v[i]*sum(v[k]*J[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))
U0 = mm(ev(((3,1),(4,1),(2,-1),(3,-4))),K['U'])
assert U0 == ((-3,3),(-2,3),(2,-3),(-1,4))
V,X,P = ((-1,0),(-2,1)),((2,0),(3,0)),((1,-1),(-1,0))
T = ((-1,0,0,0),(-2,1,0,0),(2,0,1,0),(3,0,0,1))
assert det(V) == det(P) == det(T) == -1
for s in range(-250,251):
    q,t = 2*s+3,-3-s
    Us,Ut = mm(tv(s),U0),mm(tv(t),U0)
    A,B = mm(Us,V),mm(K['Lstar'],X)
    assert Ut == tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(4))
    Ws = tuple(Us[i]+K['Lstar'][i] for i in range(4))
    Wt = tuple(Ut[i]+K['Lstar'][i] for i in range(4))
    assert Wt == mm(Ws,T)
    assert mm(K['PR'],Us) == mm(((-3,0),(9,q)),P)
    d = gcd(3,s)
    assert smith(mm(K['PR'],Us)) == smith(mm(K['PR'],Ut)) == (d,3*abs(q)//d)
    assert det(Wt) == -det(Ws)
inner = ((1,0),(0,1),(-1,0),(0,-1),(0,0))
outer_mod3 = ((1,0),(0,1),(0,1),(0,0),(0,0))
assert inner[:4] == tuple(zip(*K['PF']))
assert outer_mod3[:4] == tuple(tuple(x % 3 for x in c) for c in zip(*K['PR']))
assert 1-4+17 == 14
assert 14*9-1 == 13+8*14 == 125
print('PASS: 501 exact reflected lattice identities; full boundary generator maps; Euler dimensions')
```

The all-$s$ group-diagram theorem is the explicit unimodular identity
and abelian quotient argument above. The rational-module assertion is
the ordinary handle/Euler/averaging proof, NOT a certificate inferred
from the last dimension check. No source/test/Lean code, saved
certificate, frozen publication bundle or remote repository was changed.
The earlier 2,229-test/58-selected-target/3,017-job Lean checkpoint is
inherited for unchanged code, not rerun or enlarged by these controls.

The [intersection-form follow-up](MATSUMOTO_INTERSECTION_DETECTOR_BOUNDARY.md)
now proves that ordinary integral forms of finite covers and real
equivariant forms are also blind. For the smallest $s=0,-3$ pair,
Landherr's theorem and the integral unimodular quotient further force
the same rational equivariant form and local paired lattices away
from three. Integral/3-primary data, rather than another rational
Hermitian determinant computation, are the remaining algebraic gate.
The individual-neck geometric question remains open.
