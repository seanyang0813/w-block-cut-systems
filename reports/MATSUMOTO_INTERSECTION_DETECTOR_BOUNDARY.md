# Intersection forms do not resolve the smallest individual-neck collision

Date: 2026-10-21. Status: ordinary source-dependent proofs
(`exact_external`), primary-source arithmetic and exact thimble controls;
geometric specialist review outstanding. No formal geometric theorem,
individual-neck equivalence, new total-space identification or novelty claim.

The [actual adic paired follow-up](MATSUMOTO_ADIC_PAIRED_BLINDNESS.md)
now supplies the missing3-primary comparison with the full native boundary.
Together with Section4 below, the marked diagrams agree at every prime
and over every finite coefficient ring Z/N. No integer or ambient map follows.

## 1. The actual remaining pair

Retain the source words and coherent embeddings of the
[common-outer-neck construction](MATSUMOTO_COMMON_OUTER_NECK_NONCYCLIC.md).
For $n=3$ write

$$F=(B_0B_1B_2c)^2,\quad g=B_0,\quad
q=(12345)^2,\quad \alpha=1123,\quad
\theta=3\,4\,2^{-1}3^{-4}.$$

The outer complement of the individual inner neck is the ACTUAL
two-block disk fibration

$$Z_s=E\bigl(F^{g^s\theta q}F^{\alpha^{-1}}\bigr).$$

It has sixteen critical points, type $(12,4)$, boundary
$\Sigma_2\times S^1$, and a section disk. Its closed-fiber horizontal
boundary is meant here; section tubes have not been removed.
Each block has two-boundary product $t_{\delta_+}t_{\delta_-}$.
Closing the base disk by a regular fiber neighborhood produces a
closed fibration $M_s$ with two sections of square $-2$.

The [full group-diagram calculation](MATSUMOTO_INDIVIDUAL_NECK_PERIPHERAL_BLINDNESS.md)
identifies the boundary maps for $s$ and $-3-s$. In particular,
$Z_0,Z_{-3}$ have the SAME marked quotient group
$G=(\mathbb Z/3)^2$. Their individual necks have NOT been proved
ambiently equivalent. Their complete two-neck systems remain
inequivalent by the signed peripheral index.

The following results remove further proposed detectors; they do
not settle that geometric question.

## 2. Ordinary integral forms, including finite covers

**Theorem A.** For every two-Matsumoto disk piece $Z$ in this setup
with finite fundamental group, its unmarked integral intersection form is

$$\boxed{(H_2(Z;\mathbb Z),\cdot)\cong -I_8\oplus 0_5.}\tag{1}$$

For the present odd-order families, every connected degree-$\ell$
finite cover $Z'$ has unmarked integral form

$$\boxed{I_{2\ell-2,\,10\ell-2}\oplus0_{2\ell+3}\quad(\ell>1).}\tag{2}$$

Here $I_{p,q}=\langle1\rangle^p\oplus\langle-1\rangle^q$;
$0_j$ is the zero form on a free group of rank $j$.
In particular the covers of $Z_0,Z_{-3}$ of degrees $1,3,9$ have
identical ordinary integral forms, not just identical Betti numbers.
These isometries do NOT include the deck action or a boundary marking.

**Proof.** Put $M=Z\cup(\Sigma_2\times D^2)$. Its Euler characteristic
is $12$, and the genus-two signature formula gives
$\sigma(M)=-(3\cdot12+4)/5=-8$.
See [Endo, Theorems 4.4 and 4.8](https://www.maths.ed.ac.uk/~v1ranick/papers/endo2.pdf).
The cap does not change the finite fundamental group, so
$\overline H_2(M)=H_2(M;\mathbb Z)/\mathrm{tors}$ is a unimodular
lattice of rank ten. A fiber $F_0$ and a section $S$ satisfy
$F_0^2=0$, $F_0S=1$, $S^2=-2$. Their span is a unimodular
hyperbolic plane and splits off integrally. Write its orthogonal
complement as $K$; it is negative definite, unimodular and rank eight.

A component $C$ of a separating singular fiber has $C^2=-1$ and
$CF_0=0$. The vector $C-(CS)F_0$ lies in $K$ and still has square
$-1$, so $K$ is odd. The rank-eight classification gives $K=-I_8$;
see [Griess, Theorem 3.4](https://sites.lsa.umich.edu/rlg/wp-content/uploads/sites/1335/2024/09/uniqe8.pdf).

Here the passage from the closed form to the disk form is essential.
Excision and the Thom sequence for the removed regular fiber show that
$H_2(Z)\to H_2(M)$ has image $F_0^\perp$: its next map is
intersection with $F_0$, onto $\mathbb Z$. Thus, after killing torsion,
the disk form modulo its radical is $F_0^\perp/\mathbb ZF_0=K$.
The disk has a two-dimensional CW model with cells $(1,4,17)$,
so $H_2(Z)$ is free of rank thirteen. Its radical therefore has rank
five and is primitive, since its quotient is the free unimodular $K$.
The free quotient splits as an abelian group, proving (1). No assertion
that the integral image of boundary homology is always primitive in
the finite-$\pi_1$ base piece is needed.

For a degree-$\ell$ cover, the boundary circle is killed by the section,
so the cover extends over the regular cap as
$\Sigma_{\ell+1}\times D^2$. The closed cover has finite fundamental
group, Euler characteristic $12\ell$, signature $-8\ell$, and a
lifted section meeting its fiber once. The same argument gives a
unimodular nondegenerate quotient of rank $12\ell-4$, positive index
$2\ell-2$ and negative index $10\ell-2$. Each component above $C$
has square $-e$, where $e$ is its covering degree. The total group
has odd order, so $e$ is odd; the quotient lattice is odd. For
$\ell>1$ it is indefinite, hence has the form $I_{2\ell-2,10\ell-2}$
by the classical odd-unimodular classification, for example
[Dolgachev, Proposition 1.3.1](https://sites.lsa.umich.edu/idolga-new/wp-content/uploads/sites/1467/2024/08/bourbaki83.pdf).
The cover has $b_2=14\ell-1$, leaving radical rank $2\ell+3$.
This proves (2). This uses multiplicativity for the CLOSED cover,
not an unsupported multiplicativity claim for a manifold with boundary.

## 3. The entire real equivariant form is forced

Let $G=\pi_1(Z)$ be finite, $R=\mathbb R[G]$, and $I$ its augmentation
subrepresentation. The form on $H_2(\widetilde Z;\mathbb R)$, with
its actual deck action, has positive, negative and radical modules

$$\boxed{H_+=2I,\qquad H_-=8R\oplus2I,\qquad
\operatorname{Rad}=2R\oplus\mathbb R^3.}\tag{3}$$

Consequently the whole real $G$-equivariant degenerate form is determined
by $G$ here, not merely its signature. For $G=(\mathbb Z/3)^2$ it has
indices $(16,88,21)$ and total dimension $125$. For each complex
one-dimensional character the indices are

| Character | Positive | Negative | Radical |
|---|---:|---:|---:|
| trivial | 0 | 8 | 5 |
| each nontrivial character | 2 | 10 | 2 |

**Proof.** The finite two-complex and averaging give
$[H_2(\widetilde Z;\mathbb R)]=14R-\mathbb R$.
The boundary is the connected product cover
$\Sigma_{|G|+1}\times S^1$. The surface-cover cellular Euler identity
gives $H_1(\Sigma_{|G|+1};\mathbb R)=2R\oplus\mathbb R^2$.
Since $\widetilde Z$ is simply connected, the relative sequence
injects $H_2(\partial\widetilde Z)$ onto the radical. This is
$2R\oplus\mathbb R^3$. The nondegenerate quotient has class
$12R-4\mathbb R$.

Apply the [Atiyah--Singer $G$-signature theorem, 6.12](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf)
to the CLOSED free $G$-manifold $\widetilde M$. Every nonidentity
element has empty fixed set, so its signature character is zero;
at the identity it is $-8|G|$. Thus its signature representation
is $-8R$. Passing from the closed form to the disk's nondegenerate
quotient removes a hyperbolic plane with TRIVIAL $G$ action:
use the fixed fiber and an averaged section. Its signature is zero.
Combining the quotient's representation class and signature gives
$H_+=2R-2\mathbb R=2I$ and
$H_-=10R-2\mathbb R=8R\oplus2I$.

Invariant positive definite forms on the same real $G$-module are
equivariantly isometric: compare them by a positive self-adjoint
operator and take its positive square root, which commutes with $G$.
Splitting off the radical and the positive/negative spaces proves
the asserted real equivariant isometry classification. It does not
by itself prove a rational or integral paired-module classification.

## 4. The rational detector also collapses for the smallest pair

**Theorem B.** Under the marked group identification
$\pi_1(Z_0)=\pi_1(Z_{-3})=G=(\mathbb Z/3)^2$, their universal-cover
intersection forms are isometric as degenerate rational $G$-forms.
Their full paired homology lattices are also locally isometric over
$\mathbb Z_p[G]$ for EVERY prime $p\ne3$.
No integral or $3$-adic equivariant isometry is asserted.

**Proof.** Let $K_{\mathbb Z}$ be the nondegenerate quotient of
$H_2(\widetilde Z;\mathbb Z)$. The cap/primitive-fiber argument in
Section 2 proves that it is an actual unimodular $G$-lattice.
The rational group algebra splits as

$$\mathbb Q[G]=\mathbb Q\oplus E^4,\qquad E=\mathbb Q(\zeta_3).$$

The four factors correspond to the four pairs of conjugate nontrivial
characters, equivalently the four order-three kernels. Transfer
identifies the invariant part of $K_{\mathbb Q}$ with the base
$-I_8$ scaled by $9$, rationally isometric to $-I_8$.
Each $E$-part has dimension twelve and an $E/\mathbb Q$ Hermitian
form of signature $(2,10)$; the underlying symmetric form is its trace.

Fix an inert prime $p\ne3$, INCLUDING $p=2$. The rational central
idempotents have denominators dividing $9$ and are self-adjoint.
They therefore split $K_{\mathbb Z_p}$ orthogonally into unimodular
lattices. On an $E$-part the ring of integers is the unramified
quadratic extension of $\mathbb Z_p$. Its trace pairing is perfect,
so the corresponding Hermitian lattice is self-dual. In particular
its determinant is a local norm. At split primes there is only one
Hermitian space of the specified dimension. At infinity the signature
$(2,10)$ also gives norm determinant.
There is no hidden division by two in this step: if $h(x,y)=a+b\zeta_3$,
then $B(x,y)=2a-b$ and $B(\zeta_3x,y)=-a-b$. Recovering $a,b$ uses
only division by $3$, so the trace-dual argument really includes $p=2$.

There is now only ONE place left, $p=3$. The product condition for
an EXISTING global Hermitian space forces its determinant to be a
norm there as well. The local spaces consequently all match
$\langle1,1,-1,\ldots,-1\rangle$ (ten negative entries).
Landherr's local-global uniqueness proves that all four $E$-parts
have this same rational isometry type. This applies separately to
each labelled character pair, without permuting $G$.
The precise local classification, product condition and uniqueness
are stated in [Gross, Section 3 and Theorem 3.1](https://people.math.harvard.edu/~gross/preprints/incoherent.pdf).
The radical's rational module was already determined in Section 3;
semisimplicity splits it off. This proves the rational assertion.

For the local integral assertion, self-dual Hermitian lattices over
an unramified quadratic local extension form one isometry orbit
([Gross, Theorem 7.1](https://people.math.harvard.edu/~gross/preprints/incoherent.pdf));
that theorem has no restriction excluding residue characteristic two.
At split primes the two character lattices are in perfect duality,
which likewise gives one orbit. The invariant lattice is the base
$-I_8$ scaled by $9$, with the integral isometry obtained by dividing
transfer by $3$, a unit for $p\ne3$.

The radical is equivariantly isomorphic to the homology of the boundary
cover. Those covers are identified by the ALREADY PROVED equality of
the native boundary quotient maps for this pair. Finally a
$\mathbb Z_p$-linear splitting of the free quotient can be averaged
over $G$, since $9$ is a unit. It splits the radical as a
$\mathbb Z_p[G]$-module, completing the local paired-lattice proof.
Nothing in this argument averages integrally at $p=3$.

This does not extend the rational assertion to every reflected pair:
their finite groups can have other exponents and number-field factors.
The one-exceptional-place argument was proved only for this $G$.

## 5. Exact controls and their limited scope

The following diagnostic imports no project producer or search engine.
Run its code block with the existing `.venv/bin/python` (SymPy 1.14.0).
It checks every Smith change by exact matrix identities and unimodularity,
so the integer kernel is saturated; a denominator-cleared rational
nullspace would not suffice. The ordered thimble rule is the standard
recipe in [Auroux, Section 5, p. 11](https://people.math.harvard.edu/~auroux/papers/stabslf.pdf),
with the existing project's upper-triangular convention. Its displayed
piecewise formula repeats an inequality typographically: here upper entries
are the cycle intersections and lower entries zero, checked independently
by $Q-Q^t=D^tJD$. The fiber contributes one further radical generator.

```python
from pathlib import Path
from math import gcd
import sympy as S
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
assert S.__version__ == '1.14.0'
ns = {}
p = Path('reports/MATSUMOTO_NONCYCLIC_CUT_SIDE_GROUPS.md').read_text()
exec(compile(p.split('```python\n',1)[1].split('\n```',1)[0],
             'independent-source','exec'),ns)
J = S.Matrix(ns['J'])
ev = lambda w:S.Matrix(ns['evaluate'](w))
chain = [S.Matrix(v) for v in ns['chain']]
b = [ev(tuple((i,1) for i in w))*chain[j] for w,j in
     (((1,2,3,4),4),((1,1,2,3),3),((2,1,1,2),2))]
assert tuple(tuple(x) for x in b) == ((0,1,0,1),(1,1,1,1),(1,0,1,0))
F = (*b,S.zeros(4,1))*2
alpha,q,v = S.Matrix(ns['alpha_inverse']),S.Matrix(ns['q']),b[0]
def inertia(B):
    M,out = B,[0,0,0]
    while M.rows:
        inds = [i for i in range(M.rows) if M[i,i]]
        if not inds:
            assert M == S.zeros(M.rows)
            out[2] += M.rows
            break
        i = inds[0]
        a = M[i,i]
        out[0 if a>0 else 1] += 1
        rest = [j for j in range(M.rows) if j!=i]
        col = M.extract(rest,[i])
        M = M.extract(rest,rest)-col*col.T/a
    return tuple(out)
count = 0
for n in (3,5,7,9,11):
    eps = 1 if n%4==3 else -1
    beta = 2+2*eps-eps*n
    theta = ev(((3,n-2),(4,(eps*n-1)//2),(2,-(eps*n+1)//4),(3,-4)))
    for s in range(-12,13):
        H = (S.eye(4)+s*v*(v.T*J))*theta*q
        cols = tuple(H*w for w in F)+tuple(alpha*w for w in F)
        D = S.Matrix.hstack(*cols)
        sd,ld,rd = smith_normal_decomp(DomainMatrix.from_Matrix(D).convert_to(ZZ))
        Sd,Ld,Rd = sd.to_Matrix(),ld.to_Matrix(),rd.to_Matrix()
        assert Ld*D*Rd == Sd and abs(Ld.det()) == abs(Rd.det()) == 1
        if n == 3 and s == 0:
            bad = Rd.copy()
            bad[:,4] *= 2
            assert Ld*D*bad == Sd and abs(bad.det()) == 2
            # The matrix identity alone accepts this index-two subkernel;
            # the required unimodularity gate rejects it.
        d = gcd(n,s)
        expected = (1,1,d,n*abs(n*(n-2)+2*beta*s)//d)
        assert tuple(abs(Sd[i,i]) for i in range(4)) == expected
        basis = Rd[:,4:]
        assert D*basis == S.zeros(4,12)
        Q = -S.eye(16)
        for i in range(16):
            for j in range(i+1,16):
                Q[i,j] = (cols[i].T*J*cols[j])[0]
        assert Q-Q.T == D.T*J*D
        B = basis.T*Q*basis
        assert B == B.T and inertia(B) == (0,8,4)
        Z = smith_normal_form(B,domain=ZZ)
        assert tuple(abs(Z[i,i]) for i in range(12)) == (1,)*8+(0,)*4
        assert any(int(B[i,i])%2 for i in range(12))
        count += 1
assert count == 125
print('PASS: 125 source-integral kernel, exact inertia, Smith and parity controls')
```

These cases support (1), but do not replace its all-word topological
proof or formally establish Theorem B. The latter is the cap/transfer,
local self-duality and Landherr argument, not an uncomputed claimed
certificate of a rational matrix. No explicit integral $G$-isometry
or geometric map has been produced. The unchanged production checkpoint
of 2,229 Python tests, 58 selected targets and the Lean build is inherited;
these report checks are not a new full-suite run.

For completeness the rational character-algebra controls below are stdlib
only. They check the labelled $E$-factors, self-adjoint integral-away-from-3
projectors, trace inversion denominators and the Euler/signature character
identities. They do NOT compute a geometric cover's attaching maps or
independently formalize Landherr's theorem.

```python
from fractions import Fraction as F
from itertools import product
G = tuple(product(range(3),repeat=2))
z = G.index((0,0))
def vec(values): return tuple(F(x) for x in values)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,b):
    out = [F(0)]*9
    for i,g in enumerate(G):
        for j,h in enumerate(G):
            k = G.index(((g[0]+h[0])%3,(g[1]+h[1])%3))
            out[k] += a[i]*b[j]
    return tuple(out)
one,zero = vec(int(g==(0,0)) for g in G),vec([0]*9)
e0 = vec([F(1,9)]*9)
es = [e0]
for a,b in ((1,0),(0,1),(1,1),(1,2)):
    h = vec(F(int((a*g[0]+b*g[1])%3==0),3) for g in G)
    e = sub(h,e0)
    es.append(e)
    t = next(g for g in G if (a*g[0]+b*g[1])%3)
    tau = vec(int(g==t) for g in G)
    assert mul(e,add(add(mul(tau,tau),tau),one)) == zero
assert tuple(9*e[z] for e in es) == (1,2,2,2,2)
for i,e in enumerate(es):
    assert mul(e,e) == e
    assert all(x.denominator in (1,3,9) for x in e)
    assert e == tuple(e[G.index(((-g[0])%3,(-g[1])%3))] for g in G)
    for j,f in enumerate(es):
        if i != j: assert mul(e,f) == zero
assert tuple(sum(e[i] for e in es) for i in range(9)) == one
for a,b in product(range(-4,5),repeat=2):
    tr,trz = 2*a-b,-a-b
    assert F(tr-trz,3) == a and F(-tr-2*trz,3) == b
for g in G:
    reg = 9 if g==(0,0) else 0
    pos,neg,rad = 2*(reg-1),10*reg-2,2*reg+3
    assert pos-neg == -8*reg and pos+neg+rad == 14*reg-1
print('PASS: 5 self-adjoint idempotents; four Eisenstein factors; '
      '81 trace inversions; 9 Euler/signature characters')
```

## 6. What is still worth doing

For $Z_0,Z_{-3}$, neither ordinary integral forms of finite covers,
nor the full real or rational equivariant universal-cover form,
nor the locally paired homology lattices away from three can distinguish
the necks. This is a detector boundary, not a smooth-equivalence theorem.

The focused next algebraic gate is the **paired or boundary-decorated
integral/3-primary** structure, not the unpaired module alone.
The [subsequent actual cellular/local-resolution audit](MATSUMOTO_THREE_ADIC_UNPAIRED_MODULE.md)
now reconstructs the source-word Fox models and proves that the
unpaired $\mathbb Z_3[G]$ module is forced, also modulo EVERY $3^a$.
The [subsequent covered-fiber audit](MATSUMOTO_COVERED_FIBER_PAIRING_AUDIT.md)
discharges the paired model's geometric identification by an ordinary
handle proof and an independent full integer surface-intersection
comparison. It reduces the difference to three lifted twists, not
an isometry of the two actual cycle kernels. A generic computation of more
character signatures, Hermitian determinant classes, or ordinary
cover-intersection lattices would be redundant for this pair.
This does not assert that every residual integral obstruction is local
at three: even matching there would not automatically patch the local
isometries to a GLOBAL integral $G$-isometry. Global lattice classes
and compatibility with boundary/chain data remain separate questions.
The [native-boundary follow-up](MATSUMOTO_NATIVE_BOUNDARY_MOD3_ISOMETRY.md)
now also gives an explicit isometry of the ENTIRE mod-three paired
homology diagram, retaining the native boundary inclusion. This is
not a 3-adic/integral lift or a compatible chain equivalence.
The [coefficient-nine analysis](MATSUMOTO_MOD9_EXTENSION_COMPATIBILITY.md)
now supplies the full paired boundary isometry modulo nine too,
after changing the selected mod-three map by a radical shear.
Relative cap embeddings, higher homotopy data and smooth geometry also
remain legitimate possibilities. Nothing here supplies cap recognition,
an extension across prescribed proper disks, or an ambient equivalence
of individual necks. The complete-system theorem remains unchanged.
