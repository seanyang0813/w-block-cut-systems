# A signed peripheral index beyond the actual side groups

Date: 2026-10-21. Status: ordinary source-dependent topological proof
(`exact_external`) and independent exact arithmetic; geometric specialist
review outstanding. No formal Lean geometry, all-neck classification,
real-structure realization or novelty claim is made.

## 1. What improves

For EVERY fixed odd $n\ge3$, the complete prime systems
$\mathcal C_n(s)=\mathcal O_n\cup\mathcal N_n(s)$ in the
[common-outer-neck construction](MATSUMOTO_COMMON_OUTER_NECK_NONCYCLIC.md)
satisfy

$$\boxed{\mathcal C_n(s)\sim_{\operatorname{Diff}(Y)}\mathcal C_n(s')
\quad\Longleftrightarrow\quad s=s',\qquad s,s'\in\mathbb Z.}\tag{1}$$

The ambient map is arbitrary; it need not preserve orientation,
the fibration, either section, neck labels, sides or gluing coordinates.
The family lies in the SAME fixed simply connected type-$(18,6)$
sectioned genus-two fibration $Y$, with the same three prime Matsumoto
summands. The outer neck is fixed for each $n$, not asserted common
across different $n$.

This improves the previous group-only proof, which classified all signed
parameters directly only for $n\equiv3\pmod4$, $n\ge7$.
The new invariant distinguishes complete systems even when their
ENTIRE actual single-cut side-group multisets coincide:

| $(n,s)$ | Fixed finite side | Moving finite side | Signed index |
|---|---|---|---:|
| $(3,0)$ | $\mathbb Z/11$ | $\mathbb Z/3\oplus\mathbb Z/3$ | $-9$ |
| $(3,-3)$ | $\mathbb Z/11$ | $\mathbb Z/3\oplus\mathbb Z/3$ | $+9$ |
| $(5,1)$ | $\mathbb Z/13$ | $\mathbb Z/125$ | $-125$ |
| $(5,-4)$ | $\mathbb Z/13$ | $\mathbb Z/125$ | $+125$ |

At either neck the other actual side group is $\mathbb Z^2$.
Thus not just the orders but the actual groups agree in each pair.
The distinction records how two killing subgroups sit at the common
boundary, not another abstract complement-group invariant.
The three pieces obtained by cutting BOTH necks are abstractly unchanged
under the coherent disk motion and fixed cap. Equality of groups in the
table is NOT a claim that the two-block complements obtained by cutting
only ONE neck are diffeomorphic.

IMPORTANT: (1) classifies the displayed COMPLETE systems for fixed $n$.
The remaining individual-inner-neck collisions are NOT settled when
the outer neck is forgotten. No all-$(n,s)$ unlabelled classification
across different $n$ or classification of all cuts in $Y$ is asserted.

## 2. The intrinsic boundary lattice

Let $T\cong\Sigma_2\times S^1$ be a neck, with no product marking
or orientation specified. Its fundamental-group center is infinite
cyclic. Let

$$Z_T=\operatorname{image}\bigl(Z(\pi_1T)\to H_1(T;\mathbb Z)\bigr),
\qquad V_T=H_1(T;\mathbb Z)/Z_T.$$

The central image is primitive; $V_T$ is a rank-four lattice.
The quotient group $\pi_1T/Z(\pi_1T)$ is a closed genus-two surface
group. Its fundamental class is determined up to sign, so its cup
product determines an integral unimodular symplectic form $\omega$
on $V_T$, up to sign.

Every boundary diffeomorphism preserves the characteristic central
subgroup and induces an automorphism of the surface quotient.
It acts on that quotient's $H^2\cong\mathbb Z$ by $\pm1$, hence
on $V_T$ symplectically or anti-symplectically. No fiber preservation
is assumed. A general boundary map CAN shear surface classes by the
central circle; the quotient by $Z_T$ removes precisely this ambiguity.
We do not assume a chosen fiber sublattice of $H_1(T)$ is characteristic.

## 3. Signed symplectic index of two kernel planes

Suppose $A,B\subset V_T$ are rank-two lattices spanning $V_T$ over
$\mathbb Q$, and $\omega$ is nondegenerate on each. Orient $A,B$
by their restricted symplectic forms and orient $V_T$ by $\omega^2$.
Choose positively oriented integral bases and define

$$\boxed{\delta(A,B)=\det[a_1\ a_2\ b_1\ b_2].}\tag{2}$$

The ambient determinant uses any positively oriented integral basis
of $V_T$. This is a SIGNED integer; its absolute value is
$[V_T:A+B]$. Positive basis changes have determinant one, so (2)
does not depend on the chosen bases.

Changing $\omega$ to $-\omega$ reverses BOTH plane orientations but
not the rank-four orientation, leaving (2) unchanged. A symplectic
or anti-symplectic automorphism preserves the rank-four orientation:
its action on $\omega^2$ is the identity. In the anti-symplectic case
both plane orientations reverse, with cancelling signs. Consequently

$$\delta(\phi A,\phi B)=\delta(A,B)$$

for EVERY boundary diffeomorphism. Interchanging $A,B$ also changes
no sign, since two blocks of dimension two are being exchanged.
Thus the invariant is independent of boundary orientation and of
the order of the two planes. It is not a choice of coorientation of
the four-manifold or a boundary Dehn-twist exponent.

For a computational alternative, let $a=\omega(a_1,a_2)>0$,
$b=\omega(b_1,b_2)>0$, and let $C_{ij}=\omega(a_i,b_j)$ in those
bases. Expansion of the four-dimensional alternating form gives

$$\delta(A,B)=ab-\det C.\tag{3}$$

In this application $a=b=2$. Equation (3) provides an independent
check of the sign; replacing the signed determinant by its absolute
value would lose the information needed below.

## 4. Actual peripheral planes, not a marked-arc assumption

Use the spatial pieces from the common-neck report. At the fixed
outer neck $\mathcal O_n=\partial E_n$, the adjacent cap is $R_*$,
and $P_n(s)$ is the annular component between the two necks. Define
in the intrinsic quotient $V_{\mathcal O_n}$

$$A=\operatorname{proj}\ker\bigl(H_1(\mathcal O_n)\to H_1(R_*)\bigr),$$
$$B_s=\operatorname{proj}\ker\bigl(H_1(\mathcal O_n)\to H_1(P_n(s))\bigr).$$

These are kernels of ACTUAL inclusion maps of complementary pieces.
They require no distinguished path between reference fibers, no
independent conjugations of factor blocks and no fibration marking.
They are carried to the corresponding kernels by any ambient map
of the complete system preserving this outer edge.

In the locked RAW source coordinates the planes are

$$A=L_*=\langle(0,1,2,0),(0,-1,-2,1)\rangle,\qquad
B_s=T_v^sU_n,\quad v=(0,1,0,1),$$

where $U_n=\rho(\theta_n)qL$ is the source lattice in the earlier
report. The cap kernel contains the central circle; the annular
kernel has no central-circle coefficient because it maps with degree
one to the annulus generator. Their projections are exactly the
displayed two planes, each with symplectic area two.

The common-neck calculation gives

$$P_*B_s=\begin{pmatrix}
-n&n\beta_n\\
n(1+\epsilon)-2s&n\bigl(\epsilon(n-4)-2\bigr)
\end{pmatrix},$$

with $P_*(x)=(x_1,x_3-2x_2)$,
$\epsilon=+1$ for $n\equiv3\pmod4$ and $-1$ otherwise, and
$\beta_n=2+2\epsilon-\epsilon n\ne0$. The two standard quotient
lifts $(1,0,0,0),(0,0,1,0)$ followed by the displayed $L_*$ basis
have determinant $-1$. Therefore the SIGNED index is

$$\boxed{\delta_n(s)=-n\bigl[n(n-2)+2\beta_n s\bigr].}\tag{4}$$

The bracket is odd, so neither plane pair loses full rank for any
signed integer. This is affine with NONZERO slope for every odd
$n\ge3$, and recovers

$$\boxed{s=\frac{-\delta_n(s)/n-n(n-2)}{2\beta_n}.}\tag{5}$$

The full-group abelian Matsumoto gate is not required for (2)--(5):
these are statements about integral homology and actual inclusions.
That separate gate supplies the actual group labels used to identify
the outer edge and compare the table in Section 1. Homology alone
would already give the same finite-order obstruction to edge exchange.

## 5. Why arbitrary ambient maps must respect the needed edge

For fixed $n$, the outer neck has actual side groups
$\{\mathbb Z^2,\mathbb Z/M_n\}$ with $M_n=3n+2\epsilon$.
The moving neck has groups $\{\mathbb Z^2,G_n(s)\}$, with finite
order $n|n(n-2)+2\beta_n s|$. Since $\gcd(n,M_n)=1$, these finite
orders are never equal. Thus an ambient map between two complete
systems with the SAME $n$ cannot exchange the outer and inner necks.

At the outer neck it cannot exchange the cap and disk sides either:
their groups are $\mathbb Z^2$ and $\mathbb Z/M_n$, respectively.
It therefore carries the cap and annular pieces to their counterparts,
and its boundary restriction acts on exactly the two planes in Section 4.
The invariance proof of Section 3 forces $\delta_n(s)=\delta_n(s')$;
(5) forces $s=s'$. Equality of parameters is realized by the identity
on the chosen displayed system. This proves (1).

This argument does NOT infer that an arbitrary matching boundary map
extends over a Lefschetz piece. Nor does it use nonextension of only
one chosen boundary map. It gives a necessary obstruction for EVERY
ambient matching map of the complete systems, using its actual action
on the characteristic surface quotient of the common neck.

## 6. Independent checks

The following stdlib block reuses the earlier independent source
reconstruction, not a producer. It checks signed determinants against
the full source action, the alternating-form identity (3), parameter
recovery, both group collisions and covariance under symplectic and
anti-symplectic transformations and arbitrary plane-basis changes.
The general proofs above, not this finite list, establish the theorem.

```python
from pathlib import Path
from itertools import product
p = Path('reports/MATSUMOTO_NONCYCLIC_CUT_SIDE_GROUPS.md').read_text()
K = {}
exec(compile(p.split('```python\n',1)[1].split('\n```',1)[0],
             'independent-source-reconstruction','exec'),K)
mm, ev, det, smith = K['mm'], K['evaluate'], K['determinant'], K['smith']
J, I, Lstar, v = K['J'], K['I'], K['Lstar'], (0,1,0,1)
transpose = lambda a:tuple(zip(*a))
def area(U): return mm(transpose(U),mm(J,U))[0][1]
def delta(U,V):
    a,b = area(U),area(V)
    assert a and b
    return (1 if a*b > 0 else -1)*det(tuple(U[i]+V[i] for i in range(4)))
def tv(s):
    return tuple(tuple(I[i][j]+s*v[i]*sum(v[k]*J[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))
def source(n,s):
    e = 1 if n % 4 == 3 else -1
    N = e*n
    h = ev(((3,n-2),(4,(N-1)//2),(2,-(N+1)//4),(3,-4)))
    return mm(tv(s),mm(h,K['U']))
count = 0
for n in range(3,54,2):
    e = 1 if n % 4 == 3 else -1
    beta, M = 2+2*e-e*n, 3*n+2*e
    for s in range(-30,31):
        U = source(n,s)
        D = delta(U,Lstar)
        assert area(U) == area(Lstar) == 2
        assert D == -n*(n*(n-2)+2*beta*s)
        C = mm(transpose(U),mm(J,Lstar))
        assert D == 4-det(C)
        assert D % n == 0 and (-D//n-n*(n-2))//(2*beta) == s
        assert abs(D) % n == 0 and M % n != 0
        count += 1
cases = [(3,0),(3,-3),(5,1),(5,-4)]
for n,s,t,group in ((3,0,-3,(3,3)),(5,1,-4,(1,125))):
    U,W = source(n,s),source(n,t)
    assert smith(mm(K['PR'],U)) == smith(mm(K['PR'],W)) == group
    assert delta(U,Lstar) == -delta(W,Lstar) != 0
bases = (((1,0),(0,1)),((0,1),(1,0)),((-1,0),(0,1)),((1,2),(0,1)))
for n,s in cases:
    U = source(n,s);D = delta(U,Lstar)
    for P,Q in product(bases,repeat=2):
        assert delta(mm(U,P),mm(Lstar,Q)) == D
reflection = ((1,0,0,0),(0,-1,0,0),(0,0,1,0),(0,0,0,-1))
words = [w for length in range(3) for w in product((1,-1,2,-2,3,-3,4,-4,5,-5),repeat=length)]
assert len(words) == 111
covariance = 0
for w in words:
    A = ev(tuple((abs(i),1 if i>0 else -1) for i in w))
    for X,sign in ((A,1),(mm(A,reflection),-1)):
        assert mm(transpose(X),mm(J,X)) == tuple(tuple(sign*x for x in row) for row in J)
        assert det(X) == 1
        for n,s in cases:
            U = source(n,s)
            assert delta(mm(X,U),mm(X,Lstar)) == delta(U,Lstar)
            covariance += 1
assert (count,covariance) == (1586,888)
print('PASS: 1586 signed source/Pfaffian controls; identical-group collisions; 64 basis and 888 symplectic/anti-symplectic controls')
```

No production Python, tests, Lean sources, saved certificates or frozen
publication files were changed. The previous 2,229-test/58-selected-
target/3,017-job Lean checkpoint is inherited for unchanged code,
not rerun or enlarged by the arithmetic controls in this note.

## 7. Reading, interpretation, and remaining boundary

The source geometry and two-labelled-section boundary normalization
are retained exactly from the common-neck report. No new curve
encoding or geometric extension theorem is an input to the signed-index
lemma. The proof uses the characteristic center of the neck group,
the cup pairing of its surface quotient, and actual peripheral kernels.

The initial reflection investigation was guided by
[Salepci, *Invariants of real Lefschetz fibrations*, Sections 2 and 6](https://arxiv.org/html/1101.1380):
real fibrations require actual compatible real structures and vanishing
cycle codes, not merely an anti-symplectic homology action. Some capped
Matsumoto reflection identities check exactly, while their literal raw
$B_6$ versions differ. They do not furnish a compatible three-piece
map. The new boundary obstruction explains why equality of the actual
side groups did not imply such a map of COMPLETE systems.

What remains open here is equivalence of the individual inner necks
at the group collisions after the outer neck is forgotten, as well
as arbitrary all-cut classification or classification across all
signed $(n,s)$ without fixing $n$. No real symmetry, total-space
diffeomorphism classification or literature novelty is concluded.

The [individual-neck detector audit](MATSUMOTO_INDIVIDUAL_NECK_PERIPHERAL_BLINDNESS.md)
proves a stronger limitation in the n=3 reflected pairs: the ENTIRE
actual boundary-group inclusion diagrams agree, as do the rational
equivariant universal-cover homology modules. This does not contradict
the complete-system invariant, which retains the separate cap and
annular planes rather than only their summed relation lattice.
