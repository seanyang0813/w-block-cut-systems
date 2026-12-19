# Noncyclic cut-side groups in the same three-Matsumoto fibration

Date: 2026-10-21. Status: ordinary source-dependent mathematical proof
(`exact_external`) with independent exact integer controls; geometric
interpretation awaiting specialist review. No new formal Lean theorem,
total-space construction, exhaustive neck classification or novelty claim.

## 1. A structural answer beyond the cyclic examples

Use the SAME fixed sectioned fibration $Y$ of the
[middle-$B_4$ theorem](MATSUMOTO_MIDDLE_B4_ABSORBER.md). In its notation,

$$F=(B_0,B_1,B_2,c)^2,\quad q=(12345)^2,\quad
\alpha=1123,\quad R_*=F^{\alpha^{-1}},$$
$$R(h)=F^{hq},\qquad h\in\langle2,3,4\rangle\le B_6.$$

All words $F R(h)R_*$ are pure-Hurwitz equivalent in ACTUAL $B_6$.
Their two-boundary lifts describe the same simply connected minimal
symplectic genus-two fibration, type $(18,6)$, with two labelled
sections of square $-3$. Each native three-block cut is complete and
prime, with three isomorphic Matsumoto summands.

Let $G_L(h)$ be the actual group of the two-block disk piece $F R(h)$,
and $G_R(h)$ that of $R(h)R_*$. For EVERY such $h$:

1. $G_L(h)$ is cyclic, possibly infinite.
2. $G_R(h)$ has at most two generators. Its first Smith divisor is
   odd; in particular its finite two-primary subgroup is cyclic.
3. Every positive odd first Smith divisor is attained. Thus cyclicity
   of BOTH sides in the earlier two-parameter family was a restriction
   of that slice, not a property of all middle-$B_4$ gluings.

These are statements about actual fundamental groups, after the
separate abelian Matsumoto fiber-quotient gate below, not just their
abelianizations. The claim does NOT classify all possible $G_R(h)$.

## 2. Exact quotient presentations and the abelian gate

In the locked RAW basis $(a_1,b_1,a_2,b_2)$, put

$$L=\langle(1,0,1,0),(0,1,0,1)\rangle,\quad v=(0,1,0,1),$$
$$U=qL=\langle(-2,0,1,0),(0,-1,0,0)\rangle,$$
$$L_*=\alpha^{-1}L
=\langle(0,1,2,0),(0,-1,-2,1)\rangle.$$

These are the already independently checked source columns, not
Baykur--Korkmaz's different source-native coordinate labels. The
quotient maps with kernels $L,L_*$ are

$$P_F=\begin{pmatrix}1&0&-1&0\\0&1&0&-1\end{pmatrix},\qquad
P_*=\begin{pmatrix}1&0&0&0\\0&-2&1&0\end{pmatrix}.$$

View $U$ also as its displayed two-column matrix and write $H=\rho(h)$
for the integral symplectic action. Define

$$A(h)=P_FHU,\qquad B(h)=P_*HU.\tag{1}$$

The quotient of the fiber group by ONE Matsumoto block is abelian
$\mathbb Z^2$. Its conjugates have the same property. Therefore the
two-block group is obtained by imposing the second block's homology
relations on an already abelian group. Consequently

$$\boxed{G_L(h)=\operatorname{coker}A(h),\qquad
G_R(h)=\operatorname{coker}B(h).}\tag{2}$$

This uses the source's full abelian quotient, not the generally false
assertion that a vanishing lattice determines $\pi_1$. Without that
gate the same matrices still compute $H_1$, which alone suffices for
the ambient obstruction later. The groups are those of ACTUAL
single-cut sides; the other neck is left intact, not cut and capped.

## 3. Why one side must be cyclic and the other has an odd first divisor

All three middle chain twists fix the INTEGRAL vector $v$: it pairs
zero with $c_2,c_3,c_4$. Hence $Hv=v$ for every allowed $h$.
Both $L$ and $U$ are primitive rank-two sublattices, so retain rank
two modulo every prime. We have $v\in L$, whereas $v\notin U$
modulo ANY prime, since $U$ has zero $b_2$ coordinate and $v$ does not.

Suppose a prime divided every entry of $A(h)$. Then
$HU\subseteq L$ modulo that prime; both planes have dimension two,
so they are equal. Since $H$ fixes $v$, this would put $v\in U$,
a contradiction. Thus the entry gcd of $A(h)$ is one. Its Smith
form is $(1,d)$ if nonsingular and $(1,0)$ if singular. This proves
cyclicity, including the possible infinite cyclic case, for ALL $h$.

Modulo two, $L_*=\langle b_1,b_2\rangle$ contains $v$ as well.
The same argument shows that $B(h)$ is not the zero matrix modulo
two. Thus its entry gcd is odd and its rank is at least one.
For rank two, its Smith form is $(d_1,d_2)$ with $d_1$ odd and
$d_1\mid d_2$; for rank one the group is
$\mathbb Z\oplus\mathbb Z/d_1$, again with $d_1$ odd.
This proves the necessity assertions without an enumeration of $h$.

There is a useful wider boundary: EVERY element of the full actual
absorber group $G(FR_*)$ fixes $v$ modulo two, by its preserved-pair
permutation image. Hence the same prime-two argument forces the
first Smith divisor of BOTH matrices in (1) to be odd for every
$h\in G(FR_*)$. The general central-factor lemma still identifies
those triples with $Y$. Only the stronger, all-prime cyclicity of
$G_L$ above uses the INTEGRAL fixed vector of the middle $B_4$.
No full presentation or recognition algorithm for $G(FR_*)$ is needed.

## 4. An explicit all-odd-divisor family

Let $n\ge3$ be odd and $t\ge1$. Define

$$\epsilon=\begin{cases}+1,&n\equiv3\pmod4,\\
-1,&n\equiv1\pmod4,\end{cases}\qquad N=\epsilon n,$$
$$\boxed{h_{n,t}=3^{nt-2}\,4^{(N-1)/2}\,
2^{-(N+1)/4}\,3^{-4}.}\tag{3}$$

The exponents are integers, since $N\equiv3\pmod4$. Negative
letters occur ONLY in the conjugator; every monodromy factor remains
a conjugate of a positive source twist. No extra critical points or
negative vanishing cycles are inserted.

Put $\tau=\epsilon t$. Direct transvection multiplication gives

$$B(h_{n,t})=N\begin{pmatrix}
-\tau&2-\tau(N-2)\\
\tau+1&\tau(N-2)-4
\end{pmatrix}.\tag{4}$$

The entry gcd of the inner matrix is one because it contains
$\tau,\tau+1$. Its determinant is $N\tau-2=nt-2>0$.
Meanwhile $A(h_{n,t})$ has lower-left entry $-1$ and determinant
$3N+2$. Thus

$$\boxed{G_L(h_{n,t})=\mathbb Z/(3n+2\epsilon),\qquad
G_R(h_{n,t})=\mathbb Z/n\ \oplus\ \mathbb Z/\bigl(n(nt-2)\bigr).}\tag{5}$$

This realizes every odd first Smith divisor greater than one.
Divisor one occurs already in the earlier cyclic examples.
One may check (4) without a large word expansion: write
$l=(N+1)/4$, $k=2l-1$, $a=nt-2$ and multiply the four powers
$3^a4^k2^{-l}3^{-4}$ on the two source columns. Before the final
$3^a$, their pairings with $c_3$ are $1$ and $N-2$, respectively.
Applying $P_*$ gives (4); applying $P_F$ gives

$$A(h_{n,t})=\begin{pmatrix}
1-2nt&2N\bigl(2-\tau(N-2)\bigr)\\
-1&2-N
\end{pmatrix}.$$

Its determinant is $3N+2$ as claimed. These formulas prove (5) for
all parameters; finite arithmetic checks are separate evidence.

For clarity, the triple is independently simply connected: in the
quotient by $L+L_*$ the only possible remaining class has order two.
The first new column has image $1-2nt$ modulo two, hence kills it.
This agrees with, and is not needed to replace, the pure-Hurwitz
identification with the fixed simply connected $Y$.

| $(n,t)$ | $G_L$ | $G_R$ |
|---|---|---|
| $(3,1)$ | $\mathbb Z/11$ | $\mathbb Z/3\oplus\mathbb Z/3$ |
| $(3,2)$ | $\mathbb Z/11$ | $\mathbb Z/3\oplus\mathbb Z/12$ |
| $(5,1)$ | $\mathbb Z/13$ | $\mathbb Z/5\oplus\mathbb Z/15$ |
| $(7,1)$ | $\mathbb Z/23$ | $\mathbb Z/7\oplus\mathbb Z/35$ |

## 5. Actual embedded consequence in the fixed $Y$

Transport each native complete prime system $F\mid R(h_{n,t})\mid R_*$
to the fixed sectioned $Y$, choosing one transport for each pair.
Its unordered multiset of actual single-neck side-group pairs is

$$\left\{\!\left\{
\{\mathbb Z^2,G_R(h_{n,t})\},\quad
\{G_L(h_{n,t}),\mathbb Z^2\}
\right\}\!\right\}.\tag{6}$$

There is a unique neck with a finite NONCYCLIC side group.
That group has invariant factors $d_1=n$, $d_2=n(nt-2)$, recovering

$$\boxed{n=d_1,\qquad t=\frac{d_2/d_1+2}{d_1}.}\tag{7}$$

Any arbitrary ambient diffeomorphism carrying one complete system
to another preserves the multiset (6), even if it reverses orientation,
exchanges sides or permutes necks. Thus the displayed complete systems
are ambiently equivalent if and only if $(n,t)$ agrees. The same
argument classifies the displayed INDIVIDUAL noncyclic-side necks:
their actual side groups already recover both parameters.
This is not a converse or classification for any other necks.

No such neck is ambiently equivalent to an individual neck in the
earlier [all-integer cyclic family](MATSUMOTO_ALL_SIGNED_CYCLIC_CUTS.md),
whose nonsingle-block side group is cyclic, finite or infinite.
These are new displayed embeddings in the investigation, not new
claimed diffeomorphism types of $Y$ or new prime summand types.

The order alone is genuinely weaker than the group here:

| $(n,t)$ | Noncyclic actual side group | Order |
|---|---|---:|
| $(3,59)$ | $\mathbb Z/3\oplus\mathbb Z/525$ | 1575 |
| $(5,13)$ | $\mathbb Z/5\oplus\mathbb Z/315$ | 1575 |

Their noncyclic-side necks are inequivalent although both actual
finite side orders coincide. The complete systems are also separated
by their other cyclic side orders, 11 and 13; the order collision is
specifically a limitation of the INDIVIDUAL-neck order detector.

For fixed $n$ the other cyclic side group is constant as $t$ varies,
but this does not assert that the other neck is one common embedded
hypersurface in $Y$. The chosen identifications may move BOTH necks.
A common-neck refinement would require an additional relative gluing
argument; constant abstract side groups do not supply one.
The [subsequent common-neck construction](MATSUMOTO_COMMON_OUTER_NECK_NONCYCLIC.md)
supplies that relative conclusion for a MODIFIED family using the
actual factor $B_0$. It also calculates the original family's varying
based boundary kernel, so it is not claiming that a constant cyclic
side group automatically normalizes the present family.

## 6. Independent exact arithmetic

This stdlib-only block reconstructs the chain, $q$, $\alpha^{-1}$,
and quotient maps, then checks source actions and full integral
determinantal divisors. It imports no search code. The finite controls
do not replace the all-$h$ and all-parameter proofs above.

```python
from itertools import combinations, permutations, product
from math import gcd
I = tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
J = ((0,1,0,0),(-1,0,0,0),(0,0,0,1),(0,0,-1,0))
chain = ((1,0,0,0),(0,1,0,0),(-1,0,1,0),(0,0,0,1),(0,0,-1,0))
def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))
def twist(i,e):
    c = chain[i-1]
    return tuple(tuple(I[r][s]+e*c[r]*sum(c[k]*J[k][s] for k in range(4))
                       for s in range(4)) for r in range(4))
def evaluate(powers):
    a = I
    for i,e in powers: a = mm(a,twist(i,e))
    return a
def determinant(a):
    n, total = len(a), 0
    for p in permutations(range(n)):
        z = (-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        for i in range(n): z *= a[i][p[i]]
        total += z
    return total
def smith(a):
    old, out = 1, []
    for k in range(1,min(len(a),len(a[0]))+1):
        d = gcd(*(determinant(tuple(tuple(a[i][j] for j in cols) for i in rows))
                  for rows in combinations(range(len(a)),k)
                  for cols in combinations(range(len(a[0])),k)))
        if not d: break
        out.append(d//old); old = d
    return tuple(out)
L = ((1,0),(0,1),(1,0),(0,1))
q = evaluate(tuple((i,1) for i in (1,2,3,4,5)*2))
alpha_inverse = evaluate(((3,-1),(2,-1),(1,-2)))
U, Lstar = mm(q,L), mm(alpha_inverse,L)
assert U == ((-2,0),(0,-1),(1,0),(0,0))
assert Lstar == ((0,0),(1,-1),(2,-2),(0,1))
PF, PR = ((1,0,-1,0),(0,1,0,-1)), ((1,0,0,0),(0,-2,1,0))
assert mm(PF,L) == ((0,0),(0,0))
assert mm(PR,Lstar) == ((0,0),(0,0))
v = ((0,),(1,),(0,),(1,))
for i in (2,3,4): assert mm(twist(i,1),v) == v
word_count = 0
for length in range(5):
    for w in product((2,-2,3,-3,4,-4),repeat=length):
        H = evaluate(tuple((abs(i),1 if i>0 else -1) for i in w))
        A, B = mm(PF,mm(H,U)), mm(PR,mm(H,U))
        assert gcd(*(x for row in A for x in row)) == 1
        assert gcd(*(x for row in B for x in row)) % 2 == 1
        word_count += 1
assert word_count == 1555
count = 0
for n,t in [(n,t) for n in range(3,54,2) for t in range(1,11)]+[(3,59),(5,13)]:
    epsilon = 1 if n % 4 == 3 else -1
    N, tau = epsilon*n, epsilon*t
    h = evaluate(((3,n*t-2),(4,(N-1)//2),(2,-(N+1)//4),(3,-4)))
    R = mm(h,U)
    A, B = mm(PF,R), mm(PR,R)
    expected = tuple(tuple(N*x for x in row) for row in
                     ((-tau,2-tau*(N-2)),(tau+1,tau*(N-2)-4)))
    assert B == expected
    assert smith(A) == (1,3*n+2*epsilon)
    assert smith(B) == (n,n*(n*t-2))
    assert smith(tuple(L[i]+R[i] for i in range(4))) == (1,1,1,3*n+2*epsilon)
    assert smith(tuple(R[i]+Lstar[i] for i in range(4))) == (1,1,n,n*(n*t-2))
    assert smith(tuple(L[i]+R[i]+Lstar[i] for i in range(4))) == (1,1,1,1)
    count += 1
assert 3*525 == 5*315 == 1575
prototype = mm(evaluate(((3,1),(4,1),(2,-1),(3,-1))),U)
assert smith(mm(PF,prototype)) == (1,5)
assert smith(mm(PR,prototype)) == (3,)  # rank one: Z plus Z/3
print('PASS:',count,'source/Smith/trivial-total controls;',word_count,
      'short-word arithmetic controls; order collision; rank-one prototype')
```

## 7. Sources, discovery, and scope

The actual middle-$B_4$ generation and sectioned pure-Hurwitz
identification are from the existing absorber report. The independent
abelian Matsumoto quotient and prime-summand input are source-locked
in [Baykur--Korkmaz, Sections 3.3--3.4, Proposition 9](https://arxiv.org/html/1510.00089v2).
Their Remark 18 already constructs rank-at-most-two abelian groups
by varying fiber-sum gluings. Noncyclic groups in genus-two fibrations
are therefore NOT being claimed as new. The conclusion here is about
ACTUAL cut pieces embedded in the SAME sectioned three-block fibration.
No new literature-priority claim or published-model identification is made.

Local source hash remains
`7d26d57adb707529ef965ac203ed1e5a6a8aa67df81b6886c0e075e02d1616e7`.
The source's coordinate labels are not substituted for the raw ones.
No new figure encoding was needed.

Discovery used a six-generator mod-three matrix probe in signed
$2,3,4$, exact flattened matrices as states, no pruning or state cap,
stopped at a positive target after 299 states had been seen. It was
NOT an exhausted group search or a geometric equivalence test. The
candidate $h=34\,2^{-1}3^{-1}$ had groups $\mathbb Z/5$ and
$\mathbb Z\oplus\mathbb Z/3$. The general formulas and source
checks above, not that finite projection, prove the displayed theorem.

The existing 2,229-test, 58-selected-non-search-target and 3,017-job
Lean checkpoint applies to UNCHANGED production sources. The report's
new arithmetic is checked separately and not counted as new tests.
The short-word control evaluates all 1,555 signed words through length
four, with no identifications, pruning or state cap. This exhausts
that finite word list ONLY, not all braids or cut systems.
No source/test/Lean code, saved certificate, frozen publication bundle
or remote repository is changed. Full fundamental groups use the
ordinary imported abelian gate; geometry is not Lean-formalized.
