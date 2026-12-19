# A common outer neck and coherent noncyclic-side cuts

Date: 2026-10-21. Status: ordinary source-dependent proof
(`exact_external`); geometric review outstanding. Exact source arithmetic
and finite pure-Hurwitz diagnostics are separate from the geometric proof.
This is a MODIFIED family, not a common-neck claim about every embedding
in the [previous noncyclic family](MATSUMOTO_NONCYCLIC_CUT_SIDE_GROUPS.md).

## 1. A small concrete theorem

In the SAME fixed simply connected sectioned genus-two fibration
$Y$ of type $(18,6)$, there are a fixed prime Matsumoto cap $R_*$,
one fixed outer neck $\mathcal O$, and moving inner necks
$\mathcal N(s)$ for every signed integer $s$, with the following properties.

* The disk piece $E$ bounded by $\mathcal O$ is fixed and has
  $\pi_1(E)=\mathbb Z/23$.
* A single section-preserving fibration automorphism $D:E\to E$
  satisfies $\mathcal N(s)=D^s\mathcal N(0)$. Its boundary action is
  $B_0\times\operatorname{id}_{S^1}$, not the identity.
* Before adding the cap, the two abstract complementary manifolds are
  unchanged for every $s$, with groups $\mathbb Z^2$ and $\mathbb Z^3$.
  Thus the necks lie in ONE orbit if boundary motion is allowed.
* After adding the SAME cap, the actual side groups of $\mathcal N(s)$ are

$$\boxed{\left\{\mathbb Z^2,\quad
\mathbb Z/d\oplus\mathbb Z/\bigl(7|35-6s|/d\bigr)\right\},
\qquad d=\gcd(7,s).}\tag{1}$$

Here $\mathbb Z/1$ is trivial. These individual necks, and the complete
prime systems $\mathcal O\cup\mathcal N(s)$, are arbitrary-ambient
equivalent if and only if $s$ agrees. The ambient diffeomorphism need
not preserve the fibration, sections, orientation, gluing coordinates,
neck labels or sides. All three prime summands remain Matsumoto's.
This classifies ONLY the displayed family, not all necks or cut systems.

Subsequent [signed peripheral-index analysis](MATSUMOTO_SIGNED_PERIPHERAL_INDEX.md)
extends the COMPLETE-system classification to every fixed odd $n\ge3$
and all signed $s$, even at actual side-group collisions. The
individual-inner-neck classification at those collisions remains open.

Indeed (1)'s finite order is $7|35-6s|$. Equality for two distinct
parameters would force $6(s+s')=70$, impossible over the integers.
For an explicit inverse put $a=|G|/7$; then

$$s=\begin{cases}(35-a)/6,&a\equiv5\pmod6,\\
(35+a)/6,&a\equiv1\pmod6.\end{cases}\tag{2}$$

| $s$ | Actual finite side group |
|---:|---|
| 0 | $\mathbb Z/7\oplus\mathbb Z/35$ |
| 1 | $\mathbb Z/203$ |
| 6 | $\mathbb Z/7$ |
| 7 | $\mathbb Z/7\oplus\mathbb Z/7$ |
| $-7$ | $\mathbb Z/7\oplus\mathbb Z/77$ |

The spatial nesting is

$$\boxed{R_*}\ \big|_{\mathcal O\ {\rm fixed}}\
\underbrace{\boxed{P(s)}\ \big|_{\mathcal N(s)}\ \boxed{Q(s)\cong F}}_
{E\ {\rm fixed}}.$$

This is a picture of the complementary pieces, NOT a reversed
ordered-factorization convention. The inner disk piece is the
UNCHANGED absorber $F$, not the conjugated block in the annulus.

## 2. Source words and the general odd-divisor construction

Retain the source-locked positive tuple

$$F=(B_0,B_1,B_2,c)^2,\quad B_0=(1234)5(1234)^{-1},$$
$$B_1=(1123)4(1123)^{-1},\quad
B_2=(2112)3(2112)^{-1},\quad c=(21)^6.$$

Let $q=(12345)^2$, $\alpha=1123$, $R_*=F^{\alpha^{-1}}$ and
$g=B_0$. Conjugation means $F^h=hFh^{-1}$ factorwise. Put

$$\epsilon=\begin{cases}+1,&n\equiv3\pmod4,\\-1,&n\equiv1\pmod4,
\end{cases}\quad N=\epsilon n,\quad
\theta_n=3^{n-2}4^{(N-1)/2}2^{-(N+1)/4}3^{-4},$$
$$R_n=F^{\theta_n q},\quad
\widehat R_{n,s}=R_n^{g^s},\qquad n\ge3\text{ odd},\ s\in\mathbb Z.$$

The raw products of all blocks are $z=(12345)^6$. The existing
middle-$B_4$ theorem identifies $FR_nR_*$ with the SAME $Y$ for every
$n$. Since $g$ is an ACTUAL factor of $F$, central-factor transport gives

$$\boxed{F\widehat R_{n,s}\sim_H FR_n}\tag{3}$$

inside the two-block disk, for every signed $s$. No global conjugation
is a primitive move in (3). The five-chain map to $\Gamma_2^2$ sends
$z$ to $t_{\delta_+}t_{\delta_-}$. Thus the disk products and both
section framings agree literally. After capping by $R_*$ both labelled
sections have square $-3$, just as in the earlier fixed $Y$.

Concretely, $F R^g\sim_H F^gR^g=(FR)^g\sim_H FR$:
conjugate the first central block by its first factor using fourteen
elementary moves, then conjugate the whole central sixteen-factor
tuple by that same factor's inverse using thirty. Both operations
expand into elementary moves, with $g$ itself unchanged. Reverse the
sequence for negative exponents and repeat to strip any signed power.
This is the conceptual argument; the diagnostics below are not its proof.

For $n=7$, take
$\theta_7=3^5 4^3 2^{-2}3^{-4}$; this is the example in Section 1.

## 3. Why the equivalence can fix the outer boundary

The relative distinction is essential. We use the ordinary
[boundary-normalization argument](RELATIVE_PRIME_NECK_BOUNDARY_ACTION.md#2-the-extra-boundary-normalization-argument),
now with TWO labelled section points. Pure Hurwitz moves keep the
based reference-fiber marking and can be supported away from the
outer base circle. The resulting boundary gauge lies in the identity
component of diffeomorphisms fixing both section points.

[Baykur--Hayano, Lemma 3.6](https://arxiv.org/html/1504.03051v2#S3.SS1)
gives trivial fundamental group for that identity component: here
$2-2g-2<0$. Consequently the boundary gauge loop contracts through
gauges fixing both points. Apply its inverse isotopy across a regular
outer collar. The based disk isomorphism then becomes pointwise the
identity on a smaller CLOSED-FIBER horizontal boundary collar, preserving
both section circles. Matching the two literal boundary exponents
retains the section framings. The collar deduction is proved here,
not quoted as a separately stated theorem of Baykur--Hayano.

This fixes no entire removed section tube or collection of proper disks.
It is not the invalid relative extension used in the old withdrawn
unstabilized Matsumoto argument.

Here is a coherent choice of moving necks. Let $E_n(s)$ be the disk
fibration $F\widehat R_{n,s}$, with the native inner disk enclosing
the $F$ block, and let $E_n=E_n(0)$. Global fiber relabeling by $g$
sends $FR_n$ to $F^gR_n^g$ and has boundary $g$. Normalize $F^g$ back
to $F$ INSIDE that inner disk using the central-factor equivalence,
with its boundary normalized as above. This gives a neck-preserving
map $C_1:E_n\to E_n(1)$ with outer boundary $g$.

Realize (3) by $H_1:E_n(1)\to E_n$ fixed on the outer collar.
Then $D_n=H_1C_1$ is one automorphism of the fixed $E_n$ with
boundary $g\times\operatorname{id}$. Put
$\mathcal N_n(s)=D_n^s\mathcal N_n(0)$.
For every $s$, define $C_s$ by global relabeling $g^s$ and the
inner $F^{g^s}\to F$ normalization. The map

$$D_n^s C_s^{-1}:E_n(s)\longrightarrow E_n$$

is boundary-identity and carries the native inner neck to
$\mathcal N_n(s)$. Extending it by the identity over the fixed cap
$R_*$ proves that the algebraic groups below belong to these coherent
embedded necks. No unrelated choices of transports are assumed to
be compatible, and no action of the entire $B_4$ by diffeomorphisms
is being asserted.

The abstract inner piece is the single $F$ disk, group $\mathbb Z^2$.
Its annular complement has the $R_n$ critical values. The monodromy
about its inner circle is the capped product of $F$, trivial even
with both section points retained. The section splits the annulus
generator, giving $\pi_1(P_n(0))=\mathbb Z^2\times\mathbb Z$.
The powers of $D_n$ carry these entire pieces diffeomorphically to
the pieces for every $s$, proving the pre-cap assertion in Section 1.

## 4. Exact groups, all signed parameters

Use the same RAW basis, lattices and quotient maps as the
[noncyclic-side report](MATSUMOTO_NONCYCLIC_CUT_SIDE_GROUPS.md#2-exact-quotient-presentations-and-the-abelian-gate):

$$L=\langle(1,0,1,0),v\rangle,\quad v=(0,1,0,1),\quad
U=qL,\quad L_*=\alpha^{-1}L,$$
$$P_F(x)=(x_1-x_3,x_2-x_4),\qquad
P_*(x)=(x_1,x_3-2x_2).$$

The ACTUAL source $B_0$ acts by $T_v$. Put $U_n=\rho(\theta_n)U$,
$l=(N+1)/4$ and

$$\beta_n=2+2\epsilon-\epsilon n
=\begin{cases}4-n,&n\equiv3\pmod4,\\n,&n\equiv1\pmod4.\end{cases}$$

The columns $u_n,w_n$ of $U_n$ satisfy

$$\langle v,u_n\rangle=1,\quad\langle v,w_n\rangle=0,\quad
(u_n)_{a_1}=-n,\quad (u_n)_{b_1}=-2l,\quad
(w_n)_{a_1}=n\beta_n.$$

Thus $T_v^sU_n$ changes only $u_n$ to $u_n+sv$.
Since $P_F(v)=0$, the two-block disk group remains

$$\pi_1(E_n)=\mathbb Z/M_n,\qquad M_n=3n+2\epsilon.$$

The cap quotient has $P_*(v)=(0,-2)$. Its relation matrix is

$$B_n(s)=\begin{pmatrix}
-n&n\beta_n\\
n(1+\epsilon)-2s&n\bigl(\epsilon(n-4)-2\bigr)
\end{pmatrix}.$$

Its entry gcd is $d=\gcd(n,2s)=\gcd(n,s)$ and its determinant is
$n[n(n-2)+2\beta_n s]$. The bracket is odd, hence NEVER zero.
The actual side group outside the inner $F$ piece is therefore

$$\boxed{G_n(s)=\mathbb Z/d\oplus
\mathbb Z/\left(\frac{n|n(n-2)+2\beta_n s|}{d}\right),
\qquad d=\gcd(n,s).}\tag{4}$$

The full group calculation uses the separate known abelian Matsumoto
fiber quotient, not homology alone. The same matrices would still
compute enough first homology for the obstruction without that gate.
For $n=7$, $\beta_7=-3$, giving (1).

For EVERY odd $n\ge3$ one can retain noncyclicity along a ray:
put $s=\operatorname{sgn}(\beta_n)nj$, $j\ge0$. Then

$$\boxed{G_n(s)=\mathbb Z/n\oplus
\mathbb Z/\bigl(n(n-2+2|\beta_n|j)\bigr).}\tag{5}$$

These displayed individual necks and complete systems recover
$n=d_1$ and $j=(d_2/d_1-n+2)/(2|\beta_n|)$. Across $n$ all lie
in the same $Y$; for each fixed $n$ their outer neck is fixed.
The outer neck and embedded cap are not asserted to be the same
subsets of $Y$ for different $n$.
For $n\equiv3\pmod4$, $n\ge7$, the stronger ALL-SIGNED classification
holds: a collision of the absolute affine factors in (4) would require
$(n-4)\mid n(n-2)$, hence the odd integer $n-4\ge3$ would divide eight,
impossible. The GROUP detector alone gives no analogous all-signed
closed converse for the remaining values of $n$. The subsequent
signed peripheral invariant resolves COMPLETE systems there, not the
individual inner necks after forgetting the outer one.

For complete systems, the other neck has the FIXED side-group pair
$\{\mathbb Z^2,\mathbb Z/M_n\}$. Equality of the two-element multisets
cancels that fixed pair, so the moving groups still give the obstruction
even without assuming an ambient map preserves the common outer neck.

## 5. Relative boundary kernels and the fixed cap obstruction

The annular side $P_n(s)$ contains the outer boundary of $E_n$.
Its integral outer-boundary inclusion kernel is

$$K_n(s)=\ker\bigl(H_1(\partial E_n)\to H_1(P_n(s))\bigr)
=T_v^sU_n$$

in the fiber summand. The base-circle generator maps with degree one
to the annulus generator, so it does not contribute to the kernel.
Since $\theta_n$ fixes $v$ and $v\notin U$ modulo any prime, $v$
has infinite order modulo $U_n$. Equality $K_n(s)=K_n(s')$ would force
$(s-s')v\in U_n$, hence $s=s'$.

There is an explicit signed recovery rule. The unique $x\in K_n(s)$
with $x_{a_1}=-n$ and $\langle v,x\rangle=1$ is $u_n+sv$:
the pairing fixes its $u_n$ coefficient and the $a_1$ condition fixes
its $w_n$ coefficient since $n\beta_n\ne0$. Then

$$\boxed{s=x_{b_1}+2l.}$$

Thus for EVERY odd $n\ge3$ all signed necks are inequivalent under
arbitrary diffeomorphisms of $E_n$ acting trivially on its outer-boundary
first homology, in particular pointwise boundary-fixed maps. If boundary
motion is allowed they lie in one orbit under the powers of $D_n$.

No nonzero power of the specified boundary map extends over the cap.
Indeed $r_1=(0,1,2,0)\in L_*$ but

$$P_*T_v^s r_1=(0,4s)\ne0\qquad(s\ne0).$$

An extension would preserve the kernel of the cap's boundary homology
map, contradicting this equation. This rules out even arbitrary smooth
extensions of that prescribed boundary action, not just fiber-preserving
extensions. Nonextendibility of ONE map alone would not prove closed
neck inequivalence; the independent groups in (4) provide the obstruction
in exactly the closed families stated above.

## 6. Why this is not an automatic upgrade of the original family

For the ORIGINAL words $F R(h_{n,t})$ the group is also
$\mathbb Z/M_n$, but the marked boundary-fiber map is

$$q_{n,t}(x)=(x_1-x_3)+(1-2nt)(x_2-x_4)\pmod {M_n}.$$

The base-circle coordinate is killed by a section disk. The first
coefficient is normalized to one, so two fiber kernels agree exactly
when $t\equiv t'\pmod {M_n}$; here $\gcd(2n,M_n)=1$.
Thus for other residues a based, boundary-identity disk isomorphism
is impossible, despite the constant abstract cyclic group.
The known four-move $F^3\sim_H F$ symmetry does not supply a missing
based two-block equivalence. This does NOT prove that every conceivable
common-neck realization of the old family is impossible.

The present construction deliberately uses the actual factor $B_0$
instead. It preserves $L$ and the full disk inclusion kernel, and (3)
supplies the needed pure-Hurwitz/boundary-identity normalization.
It makes no claim that the new formula (5) equals the old one with
the same numerical parameters.

## 7. Verification and source boundary

All lattice, twist and quotient conventions are those of the existing
source-locked reports. The arithmetic check reconstructs source columns
from the standard chain, verifies $B_0$'s actual homology action, the
rank-one pencil, Smith factors, signed extraction and cap obstruction.
The finite controls cover 1,066 pairs $3\le n\le53$ odd,
$-20\le s\le20$, plus 286 ray controls and 501 signed $n=7$ controls.
The all-parameter claims are proved above, not inferred from those samples.

The separate stdlib Artin diagnostic imports the existing independent
checker, not the producer. For BOTH $n=3$ and the main $n=7$ source,
and BOTH $g,g^{-1}$, it replays 44 elementary moves per diagnostic,
checking EVERY local pair product, whole ordered product and endpoint
in actual raw $B_6$. These are finite diagnostics, not saved state-by-state
certificates or a formal proof of boundary normalization. No new
production Python, tests, Lean source or saved certificate is introduced.
The earlier 2,229-test/58-selected-target/3,017-job Lean checkpoint is
inherited for unchanged code, not rerun for this report-only addition.

Run the following from the repository root. It reuses the previous
report's independent stdlib source reconstruction, not any producer.
It also checks the EXPLICIT matrix displayed in Section 4, so that
both signs of $\epsilon$ are covered.

```python
from pathlib import Path
from math import gcd
p = Path('reports/MATSUMOTO_NONCYCLIC_CUT_SIDE_GROUPS.md').read_text()
K = {}
exec(compile(p.split('```python\n',1)[1].split('\n```',1)[0],
             'independent-source-reconstruction','exec'),K)
mm, evaluate, smith = K['mm'], K['evaluate'], K['smith']
v, I, J = (0,1,0,1), K['I'], K['J']
def tv(s):
    return tuple(tuple(I[i][j]+s*v[i]*sum(v[k]*J[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))
count, rays, periods = 0, 0, 0
for n in range(3,54,2):
    e = 1 if n % 4 == 3 else -1
    N, l, beta, M = e*n, (e*n+1)//4, 2+2*e-e*n, 3*n+2*e
    R0 = mm(evaluate(((3,n-2),(4,(N-1)//2),(2,-l),(3,-4))),K['U'])
    assert sum(v[i]*J[i][j]*R0[j][0] for i in range(4) for j in range(4)) == 1
    assert sum(v[i]*J[i][j]*R0[j][1] for i in range(4) for j in range(4)) == 0
    for s in range(-20,21):
        R = mm(tv(s),R0)
        B = mm(K['PR'],R)
        assert B == ((-n,n*beta),(n*(1+e)-2*s,n*(e*(n-4)-2)))
        d = gcd(n,s); order = n*abs(n*(n-2)+2*beta*s)
        assert order and smith(B) == (d,order//d)
        assert mm(K['PF'],R) == mm(K['PF'],R0)
        assert smith(mm(K['PF'],R)) == (1,M)
        assert smith(tuple(K['L'][i]+R[i]+K['Lstar'][i] for i in range(4))) == (1,1,1,1)
        x = tuple(R[i][0] for i in range(4))
        assert x[0] == -n and x[1]+2*l == s
        count += 1
    for j in range(11):
        s = (1 if beta > 0 else -1)*n*j
        assert smith(mm(K['PR'],mm(tv(s),R0))) == (n,n*(n-2+2*abs(beta)*j))
        rays += 1
    for t in range(1,26):
        H_old = evaluate(((3,n*t-2),(4,(N-1)//2),(2,-l),(3,-4)))
        R_old = mm(H_old,K['U'])
        row = (1,1-2*n*t,-1,-1+2*n*t)
        assert all(sum(row[i]*R_old[i][j] for i in range(4)) % M == 0 for j in range(2))
        assert smith(mm(K['PF'],R_old)) == (1,M)
        for u in (1,2,3,1+M,2+M):
            assert ((1-2*n*t) % M == (1-2*n*u) % M) == ((t-u) % M == 0)
            periods += 1
orders = {7*abs(35-6*s):s for s in range(-250,251)}
assert len(orders) == 501
for order,s in orders.items():
    a = order//7
    recovered = (35-a)//6 if a % 6 == 5 else (35+a)//6
    assert recovered == s
for s in range(-50,51):
    assert mm(K['PR'],mm(tv(s),((0,),(1,),(2,),(0,)))) == ((0,),(4*s,))
assert (count,rays,periods) == (1066,286,3250)
print('PASS: 1066 pencils, 286 rays, 3250 original boundary-period controls; signed extraction and cap obstruction')
```

For a faithful raw replay, use this SECOND independent block. It is
not a saved certificate; each operation and all products are checked
during execution. No geometric collar claim is inferred from it.

```python
import runpy
K = runpy.run_path('scripts/verify_matsumoto_middle_absorber.py')
red, inv, conj, artin = K['red'], K['inv'], K['conj'], K['artin']
F, _ = K['sources']()
g, q = F[0], (1,2,3,4,5)*2
for n,h in ((3,(3,4,-2,-3,-3,-3,-3)),
            (7,(3,)*5+(4,)*3+(-2,)*2+(-3,)*4)):
    R = tuple(conj(h+q,x) for x in F)
    full = artin(red(sum(F+R,())))
    assert full == artin((1,2,3,4,5)*12)
    for sign in (1,-1):
        state = list(F+tuple(conj(g if sign > 0 else inv(g),x) for x in R))
        plan = [(sign,i) for i in tuple(range(7))+tuple(range(6,-1,-1))]
        plan += [(-sign,i) for i in tuple(range(15))+tuple(range(14,-1,-1))]
        assert len(plan) == 44
        for direction,i in plan:
            a,b = state[i:i+2]
            out = (conj(a,b),a) if direction > 0 else (b,conj(inv(b),a))
            assert artin(red(a+b)) == artin(red(out[0]+out[1]))
            state[i:i+2] = out
            assert artin(red(sum(state,()))) == full
        assert tuple(map(artin,state)) == tuple(map(artin,F+R))
        print('PASS actual B6:',n,sign,'44 elementary moves, all products and endpoint')
```

The two-section marked-monodromy and gauge inputs are Baykur--Hayano
Theorem 3.1, Section 3.2 and Lemma 3.6. Source Matsumoto abelianity and
prime summands remain the independently locked Baykur--Korkmaz inputs.
The coherent disk construction is an ordinary relative deduction here.
No new figure interpretation, novelty assertion, original total-space
repair or all-necks theorem is being claimed.
