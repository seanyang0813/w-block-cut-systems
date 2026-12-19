# What the proper Matsumoto absorber remembers: colored linking

Date: 2026-10-21. Status: ordinary algebraic proofs and independently
executed exact finite arithmetic (`exact_external`), not a formal Lean
theorem or a geometric inequivalence theorem. The source is the literal
raw-$B_6$ model of the [middle-$B_4$ absorber](MATSUMOTO_MIDDLE_B4_ABSORBER.md).

## 1. Result and its limitation

Retain

$$F=(B_0,B_1,B_2,c)^2,\quad \alpha=1123,\quad
Q=F F^{\alpha^{-1}},\quad G=\langle\text{factors of }Q\rangle,$$
$$B_0=(1234)5(1234)^{-1},\quad B_1=(1123)4(1123)^{-1},\quad
B_2=(2112)3(2112)^{-1},\quad c=(21)^6.$$

Color strands $1,6$ red and $2,3,4,5$ blue. Let
$C\le B_6$ preserve the red pair setwise. There is a surjective
integer mixed-linking homomorphism $\ell:C\to\mathbb Z$ such that

$$\boxed{\ell(G)=4\mathbb Z,\qquad
G\subseteq\ker(\ell\bmod4),\qquad [B_6:G]\ge60.}\tag{1}$$

An infinite index is allowed. Equality with the displayed index-60
container is NOT proved. In particular

$$\boxed{\sigma_1^4\notin G,\qquad \rho_4(\sigma_1^4)=I.}\tag{2}$$

Here $\rho_4$ is the action on the CAPPED genus-two $H_1$ modulo four.
Thus even complete knowledge of this finite image does not recognize
the actual factor group. Nevertheless that finite image is exactly

$$\boxed{\rho_4(G)=\ker\chi\subseteq\mathcal S_4,\qquad
|\rho_4(G)|=24,576,}\tag{3}$$

where $\mathcal S_4=\{A\in\operatorname{Sp}_4(\mathbb Z/4):Av=v\pmod2\}$,
$v=b_1+b_2$, and

$$\chi(A)=\frac{\langle v,Av-v\rangle}{2}\pmod2.\tag{4}$$

On $C$ the two descriptions agree:

$$\boxed{\chi\circ\rho_4=\ell\pmod2.}\tag{5}$$

Parity has the geometric meaning of sheet-switch parity in an annular
double cover. The stronger reduction $\ell\bmod4$ is ordinary colored
linking data, invisible to this mod-four homology representation.
Neither obstruction asserts that an outside gluing is unabsorbable
by every Hurwitz or geometric argument. Factor-group membership is a
sufficient absorption criterion, not a complete Hurwitz stabilizer.

There is also an exact capping boundary. If $\pi:B_6\to\Gamma_2$
is the five-chain map followed by capping BOTH boundary components,
then

$$\boxed{\ell(C\cap\ker\pi)=2\mathbb Z.}\tag{8}$$

Thus of this integer character only parity descends to the closed
mapping-class group. The stronger mod-four condition genuinely retains
capping information; it must NOT be used as a closed-group obstruction.

## 2. The integer character: a direct geometric proof

For a colored configuration with red points $b_1,b_2$ and blue points
$u_1,\ldots,u_4$, consider the nonzero complex number

$$\mathcal R=\prod_{i=1}^4\prod_{j=1}^2(u_i-b_j).$$

It is symmetric separately in both colors, so a colored braid gives
a loop in $\mathbb C^*$ via $\mathcal R$. Define $\ell$ as its winding
number. Equivalently it is half the signed number of red-blue crossings.
This proves word independence and additivity, including braids that
permute strands within each color. Normalize positive crossings so
$\ell(\sigma_1^2)=1$.

A half-twist along an arc joining two points of the SAME color has
$\ell=0$: its supporting disk contains no opposite-color points.
The $B_i$ join respectively $(1,6),(2,5),(3,4)$. A full three-strand
twist enclosing one red and two blue points has mixed linking two.
Its square $c=(21)^6$ therefore has mixed linking four. Since
$\alpha\in C$, conjugation by it does not change $\ell$. Thus the
source values are

$$\ell(B_0,B_1,B_2,c,B_0^{\alpha^{-1}},B_1^{\alpha^{-1}},
B_2^{\alpha^{-1}},c^{\alpha^{-1}})=(0,0,0,4,0,0,0,4).$$

These factors generate $G$, and $c\in G$, proving $\ell(G)=4\mathbb Z$.
As $[B_6:C]=\binom62=15$ and $\ell$ is onto,
$[B_6:\ker(\ell\bmod4)]=15\cdot4=60$, proving (1).
The pure braid $\sigma_1^4$ has $\ell=2$ and its transvection matrix
has fourth power $I$ modulo four. This proves (2) without a search.

## 3. Annular sheet-switch interpretation

Take the double cover of the disk branched at the TWO red points
only. It is an annulus; the blue points have eight lifts. A colored
braid lifts and permutes these eight points. Changing the lift by the
deck map exchanges four pairs, an even permutation, so its sign is
unambiguous.

In the model $y^2=(z-b_1)(z-b_2)$, follow four chosen square roots
over the blue points. Their product squares to $\mathcal R$, so its
sign changes by $(-1)^{\ell}$. Permuting the four two-point blocks
is even. The sign of the eight-point permutation is therefore exactly
$(-1)^{\ell}$. The stronger condition $\ell=0\pmod4$ says that the
configuration loop closes in the fourth-root cover $w^4=\mathcal R$
of colored configuration space. This is not a boundary-twist exponent
or a newly proved section invariant of the four-manifold.

## 4. The intrinsic symplectic character and equation (5)

Use the repository's basis $(a_1,b_1,a_2,b_2)$ and intersection form
$J=\operatorname{diag}(\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right),
\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right))$.
For an integral symplectic $A$ fixing $\bar v\ne0$ modulo two, (4)
is integral and depends only on $A\bmod4$. Replacing $v$ by $v+2w$
changes it modulo two by
$\langle w,Av\rangle+\langle v,Aw\rangle=0$, proving independence
of the integral lift of $\bar v$.

Write $Bv=v+2u$. Then

$$\chi(AB)=\chi(A)+\langle A^{-1}v,u\rangle
          =\chi(A)+\langle v,u\rangle
          =\chi(A)+\chi(B)\pmod2.$$

This proves the homomorphism law on the WHOLE stabilizer. For a
matrix defined only modulo four, use the same calculation modulo four
before dividing by two; an integral symplectic lift is not needed.
For a transvection $T_w(z)=z+\langle w,z\rangle w$ with
$\langle v,w\rangle$ even,
$\chi(T_w)=-\langle v,w\rangle^2/2=0\pmod2$.
The six nonseparating source vectors, up to signs, are

$$v,\ (1,1,1,1),\ (1,0,1,0),\ (0,-1,-2,1),\
(0,0,0,1),\ (0,1,2,0).$$

All pair evenly with $v$; separating twists act trivially here.
In contrast $\chi(T_{c_1}^2)=\chi(T_{c_5}^2)=1$.

To prove (5) without a presentation of the colored subgroup, use
$c_1=(1,0,0,0),c_2=(0,1,0,0),c_3=(-1,0,1,0),
c_4=(0,0,0,1),c_5=(0,0,-1,0)$. For each pair $S=\{i,j\}$ put

$$v_S=\sum_{t=i}^{j-1}c_t,\quad d(S)=i+j-3,\quad
f(S)=j-i-1\pmod2.$$

The fifteen $\bar v_S$ are the nonzero mod-two vectors, and adjacent
transpositions act equivariantly. For a positive generator
$g=\sigma_t$ sending $S$ to $T$, let $m(g,S)$ be one for a mixed
crossing and zero otherwise. Direct substitution gives

$$\frac{\langle v_T,\rho(g)v_S\rangle}{2}
=\frac{m(g,S)+d(S)-d(T)}2+f(S)+f(T)\pmod2.\tag{6}$$

Both numerators are even. For a nonmixed crossing both sides vanish.
For a mixed crossing the endpoint-index sum changes by one, $f$
changes by one, and the left side is one for an endpoint moving right
and zero for one moving left. These cases prove (6).
The left side is a groupoid cocycle: substitute $hv_S=v_T+2u$ and
use $\rho(g)^{-1}v_U=v_T\pmod2$ in its composition formula.
Sum (6) along a word, with the rightmost letter acting first. On a
colored loop the $d$ and $f$ terms telescope, leaving half the mixed
crossing count. Inverse letters follow by inversion. This proves (5).

## 5. Exact finite image, not an infinite-group presentation

The mod-two source image is the order-48 pair stabilizer: the proved
middle $B_4$ supplies all blue permutations and $B_0$ supplies the
red transposition. The pair-vector model identifies
$\operatorname{Sp}_4(\mathbb F_2)$ with the six-point permutation
group. Its order, independently counted by ordered symplectic bases,
is $15\cdot8\cdot3\cdot2=720$; its vector stabilizer has order 48.

The mod-four-to-mod-two symplectic kernel consists of

$$I+2X,\qquad X^T J+JX=0\pmod2.$$

It is an elementary abelian group of dimension ten, since $JX$ is
symmetric. Each mod-two stabilizer element has a lift, already supplied
by $G$. Hence $|\mathcal S_4|=48\cdot2^{10}$. The character $\chi$
is nontrivial even on the kernel, as $T_{c_1}^2$ shows. Thus
$|\ker\chi|=48\cdot2^9=24,576$ is an upper bound for $\rho_4(G)$.

For the lower bound label the six nonseparating factors
$g_1,\ldots,g_6$ in the order used in Section 4. These actual source
words have mod-two identity and nine independent
$(\rho_4(w)-I)/2$ classes. A hexadecimal mask assigns entry $(i,j)$
to bit $4i+j$, with zero-based indices.

| Source word | Mask |
|---|---|
| $g_1^{-1}g_4$ | `c590` |
| $g_1^{-2}$ | `5050` |
| $g_2^{-2}$ | `ffff` |
| $g_3^{-2}$ | `0a0a` |
| $g_5^{-2}$ | `4000` |
| $g_6^{-2}$ | `0010` |
| $g_2^{-1}g_5^{-2}g_2$ | `0bbb` |
| $g_2^{-1}g_6^{-1}g_3^{-1}g_2g_5g_3$ | `cda3` |
| $g_2^{-1}g_3^{-1}g_6^{-1}g_3g_2g_5$ | `2004` |

They supply $2^9$ kernel elements. Combined with the 48-element
mod-two image, they prove (3). This is a positive finite linear-algebra
witness, not a 24,576-state search. In contrast (2) proves STRICT
failure of saturation:

$$G\subseteq\ker(\ell\bmod4)\subsetneq
\ker(\ell\bmod2)=\rho_4^{-1}(\rho_4(G)).\tag{7}$$

Only the second inclusion is proved strict. No equality in the first
inclusion, full integral image, or maximal absorber is asserted.

## 6. Independent reproducibility block

This stdlib-only arithmetic check imports no producer or search code.
It reconstructs the source words, checks integer linking, all 75 edges
of (6), the mod-two closure, and the nine positive kernel witnesses.
It is not a Hurwitz certificate or a formal geometric proof.

```python
from collections import deque
from itertools import combinations
J = ((0,1,0,0),(-1,0,0,0),(0,0,0,1),(0,0,-1,0))
I = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
chain = ((1,0,0,0),(0,1,0,0),(-1,0,1,0),(0,0,0,1),(0,0,-1,0))
v = (0,1,0,1)
def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))
def mv(a,b):
    return tuple(sum(a[i][k]*b[k] for k in range(4)) for i in range(4))
def pairing(a,b):
    return sum(a[i]*J[i][j]*b[j] for i in range(4) for j in range(4))
def red(a,m):
    return tuple(tuple(x % m for x in row) for row in a)
def twist(c,s=1):
    return tuple(tuple(I[i][j]+s*c[i]*sum(c[k]*J[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))
def evaluate(w,gens=None):
    a = I
    for x in w:
        g = twist(chain[abs(x)-1],1 if x > 0 else -1) if gens is None else gens[x]
        a = mm(a,g)
    return a
def inv(w): return tuple(-x for x in w[::-1])
def conj(w,g): return w+g+inv(w)
def chi(a):
    av = mv(a,v)
    assert all((x-y) % 2 == 0 for x,y in zip(av,v))
    return (pairing(v,av)//2) % 2
def linking(w):
    s, m = {1,6}, 0
    for x in w[::-1]:  # rightmost mapping class acts first
        i = abs(x)
        if (i in s) != (i+1 in s): m += 1 if x > 0 else -1
        s = {i+1 if t == i else i if t == i+1 else t for t in s}
    assert s == {1,6} and m % 2 == 0
    return m//2
alpha = (1,1,2,3)
base = (conj((1,2,3,4),(5,)),conj(alpha,(4,)),conj((2,1,1,2),(3,)))
words = base+tuple(conj(inv(alpha),w) for w in base)
source = tuple(evaluate(w) for w in words)
assert [linking(w) for w in base+((2,1)*6,)+tuple(
    conj(inv(alpha),w) for w in base+((2,1)*6,))] == [0,0,0,4,0,0,0,4]
assert all(chi(g) == 0 for g in source)
assert evaluate((2,1)*6) == I
assert chi(evaluate((1,1))) == 1
assert linking((1,)*4) == 2 and red(evaluate((1,)*4),4) == I
D = (1,2,3,4,5,5,4,3,2,1)
kappa = (1,)+D+(-1,)+inv(D)
assert linking(D) == 4 and linking(kappa) == -2
assert evaluate(kappa) == I  # not, by itself, a closed equality test
gens = {i+1:g for i,g in enumerate(source)}
for i,w in enumerate(words): gens[-i-1] = evaluate(inv(w))
seen, todo = {red(I,2)}, deque([red(I,2)])
while todo:
    a = todo.popleft()
    for g in gens.values():
        b = red(mm(g,a),2)
        if b not in seen: seen.add(b); todo.append(b)
assert len(seen) == 48
witnesses = [((-1,4),'c590'),((-1,-1),'5050'),((-2,-2),'ffff'),
    ((-3,-3),'0a0a'),((-5,-5),'4000'),((-6,-6),'0010'),
    ((-2,-5,-5,2),'0bbb'),((-2,-6,-3,2,5,3),'cda3'),
    ((-2,-3,-6,3,2,5),'2004')]
pivots = {}
for w,expected in witnesses:
    a = red(evaluate(w,gens),4)
    assert red(a,2) == I and chi(a) == 0
    mask = sum((((a[i][j]-I[i][j])//2) % 2) << (4*i+j)
               for i in range(4) for j in range(4))
    assert mask == int(expected,16)
    while mask:
        p = mask.bit_length()-1
        if p in pivots: mask ^= pivots[p]
        else: pivots[p] = mask; break
    else: raise AssertionError('dependent witness')
assert len(pivots) == 9
pairs = list(combinations(range(1,7),2))
V = {s:tuple(sum(chain[i][k] for i in range(s[0]-1,s[1]-1))
             for k in range(4)) for s in pairs}
assert len({tuple(x % 2 for x in u) for u in V.values()}) == 15
for s in pairs:
    for j in range(1,6):
        swap = lambda x:j+1 if x == j else j if x == j+1 else x
        t = tuple(sorted(swap(x) for x in s))
        av = mv(twist(chain[j-1]),V[s])
        assert all((x-y) % 2 == 0 for x,y in zip(av,V[t]))
        q = pairing(V[t],av)
        m = int((j in s) != (j+1 in s))
        e = m+sum(s)-sum(t)
        assert q % 2 == e % 2 == 0
        assert (q//2-e//2-(s[1]-s[0]-1)-(t[1]-t[0]-1)) % 2 == 0
print('PASS: source linking; pure negative control; mod2=48; kernel rank=9; 75 cocycle edges')
```

## 7. Exactly what capping forgets

The map is the specified five-chain lift followed by capping:

$$B_6\lhook\joinrel\longrightarrow\Gamma_2^2
\longrightarrow\Gamma_2,\qquad \sigma_i\longmapsto t_{c_i}.$$

Let $D=1234554321$ and $\kappa=1D1^{-1}D^{-1}$. The closed image
of $D$ is the central hyperelliptic involution, so $\pi(\kappa)=1$.
These are the same source words already calibrated in
`matsumoto_gluing.py`, not a new curve inference. Direct linking gives

$$\ell(D)=4,\qquad \ell(1D1^{-1})=2,\qquad \ell(\kappa)=-2.$$

Conversely every element of $C\cap\ker\pi$ has trivial closed
homology, so (5) makes its mixed linking even. The single element
$\kappa$ and its powers supply every even integer. This proves (8).
In particular a reduction $\ell\bmod d$ descends through the closed
image precisely when $d$ divides two. This is a statement about this
character, not a description of the whole capping kernel.

The braid $\kappa$ is nontrivial and noncentral in raw $B_6$; its
noncommutation with $\sigma_1$ is independently checked below.
Since the two-boundary lift is injective and boundary twists commute
with every interior twist, it is NOT merely a product of boundary
Dehn twists. It is a noncentral capping-kernel ambiguity. This does
not by itself compare two particular sectioned fibrations or identify
their geometric section classes. In particular the raw index bound
60 is not being claimed for the capped monodromy group.

The following separate check uses the repository's faithful closed
genus-two and raw Artin models. Unlike the previous homology block,
it verifies actual closed equality and actual raw noncentrality.

```bash
uv run python - <<'PY'
from huang_hurwitz.braid import BraidWord, ArtinBraidModel
from huang_hurwitz.genus2 import GenusTwoHyperellipticModel
D = BraidWord.from_letters((1,2,3,4,5,5,4,3,2,1))
s = BraidWord.from_letters((1,))
k = s.multiply(D).multiply(s.inverse()).multiply(D.inverse())
raw, closed = ArtinBraidModel(6), GenusTwoHyperellipticModel()
assert closed.is_identity(D.power(2))
assert all(closed.equal(D.multiply(closed.word(i)),
                        closed.word(i).multiply(D)) for i in range(1,6))
assert closed.is_identity(k)
assert not raw.equal(k, raw.identity())
assert not raw.equal(k.multiply(s), s.multiply(k))
print('PASS: actual closed-kernel braid; nontrivial and noncentral before capping')
PY
```

## 8. Literature context and verification boundary

[Brendle--Margalit, *The level four braid group*, corrected v3,
Sections 2--3](https://arxiv.org/html/1410.7416v3) supplies the standard
branched-cover/Burau framework and symplectic congruence Lie-algebra
quotient. Their even-strand representation retains relative boundary
homology; our $\rho_4$ is the four-dimensional CAPPED quotient. Their
full-representation kernel theorem must not be silently substituted
for a statement about this quotient. The character and source-image
calculations here are proved directly above; no novelty claim is made.

The unchanged production checkpoint remains 2,229 Python tests, all
58 selected non-search artifact/build targets, and the 3,017-job Lean
build, recorded in the investment ledger. These were completed in the
preceding beam, not rerun for this report-only addition. The new embedded
arithmetic block and faithful capping check are independently executed,
and are not added to those test
counts. No production Python, tests, Lean source, saved certificate,
or frozen publication snapshot was changed for this report.

This explains the earlier finite-image observation and establishes a
strict limit to its use. The full $G$, its index or integral image,
larger Hurwitz stabilizers, and geometric absorption outside the proved
middle-$B_4$ family remain open. This does not alter the two-parameter
cut-system theorem or repair the withdrawn unstabilized total-space
argument.

There is a useful stopping boundary: this integer character alone
cannot distinguish products of $C$-conjugated Matsumoto blocks.
Conjugation inside $C$ preserves every factor's linking, so each
nonempty such product again has factor-group linking image exactly
$4\mathbb Z$. It explains why the sufficient absorber group can be
proper, but does not classify the colored gluing family. A geometric
classification still needs other, actually varying data.
The [subsequent actual-side calculation](MATSUMOTO_NONCYCLIC_CUT_SIDE_GROUPS.md)
provides such data: noncyclic cut-side groups with arbitrary odd first
Smith divisor, rather than a further refinement of this constant character.
