# Exactly when a rank-one partial twist has unbounded abstract side homology

Date: 2026-10-21. Status: ordinary exact integer-arithmetic proof
(`exact_external`, using the standard Smith determinantal-divisor theorem).
The geometric corollary uses the usual sectioned monodromy correspondence
and remains an ordinary proof requiring specialist review. No new
factorization, curve encoding, geometric equivalence classifier or
formal Lean theorem is asserted.

This completes the ARITHMETIC criterion behind the
[rank-jump sufficient condition](HOMOLOGY_RANK_JUMP_PRIME_CUTS.md).
The bounded conclusion concerns abstract cut-side $H_1$ groups, NOT
peripheral inclusion maps, homology of covers, or ambient embeddings.

## 1. Complete arithmetic dichotomy

Let

$$M(k)=M_0+k\,u q^T\in\mathbb Z^{n\times m},\qquad
Q_k=\mathbb Z^n/\operatorname{im}M(k),\qquad k\in\mathbb Z.$$

Set

$$r=\max\{\operatorname{rank}_{\mathbb Q}M(0),
                \operatorname{rank}_{\mathbb Q}M(1)\}.$$

If $r=0$, all $M(k)$ vanish and $Q_k=\mathbb Z^n$. Otherwise enumerate
ALL $r\times r$ minors in a fixed order. Each has the form

$$\ell_j(k)=a_jk+b_j,\qquad
b_j=\ell_j(0),\quad a_j=\ell_j(1)-\ell_j(0).$$

Let

$$D=\gcd_{i,j}|a_i b_j-a_j b_i|,$$

with gcd zero when all these determinants vanish.

**Theorem.** Exactly one of the following alternatives holds.

1. **Bounded and periodic.** If $D>0$, then $M(k)$ has rank $r$ for
   EVERY integer $k$, and
   $$|\operatorname{Tor}Q_k|\mid D,\qquad Q_{k+D}\cong Q_k.$$
   The isomorphism is of abstract finitely generated abelian groups.

2. **Common affine factor.** If $D=0$, there are a primitive integer
   pair $(a,b)$ and integers $c_j$, not all zero, such that
   $$(a_j,b_j)=c_j(a,b).$$
   Normalize $a>0$, or $a=0,b=1$, and put $c=\gcd_j|c_j|>0$.

   If $a=0$, the rank is always $r$, the torsion order is $c$, and
   $$Q_{k+c}\cong Q_k.$$

   If $a>0$, then whenever $ak+b\ne0$,
   $$\boxed{\operatorname{rank}M(k)=r,\qquad
      |\operatorname{Tor}Q_k|=c|ak+b|.}\tag{1}$$
   At the one possible INTEGER root $k=-b/a$, the rank is exactly
   $r-1$. Recompute its torsion from the lower minors; formula (1)
   must NOT be interpreted as a torsion order of zero. Since $(a,b)$
   is primitive, an integer root occurs exactly when $a=1$.

Consequently the $Q_k$ take infinitely many isomorphism types EXACTLY
when the top-minor coefficient pairs span a line with nonzero slope
($D=0$, $a>0$). In that case the torsion orders are unbounded.
In every other case the ENTIRE abstract cokernel group is periodic
with an explicit positive period, not merely bounded in order.
These periods need not be minimal.

Equivalently, for $r>0$, the abstract cokernels have unbounded torsion
EXACTLY when $M(t)$ drops below its generic rank at some RATIONAL
parameter $t$. A rational parameter here is only a linear-algebra
device; it is not a fractional Dehn twist or a fibration monodromy.

## 2. Proof

Every square minor is affine in $k$: two changed columns in its
multilinear expansion are proportional to the same restricted $u$,
so every term of degree at least two vanishes. Every $(r+1)$-minor
vanishes at both $0$ and $1$, hence identically. At least one $r$-minor
does not vanish identically. Thus $r$ is the GENERIC rank, not a
rank extrapolated from a finite sample.

For a fixed integer matrix, let $\Delta_s$ be the nonnegative gcd
of all $s$-minors and set $\Delta_0=1$. At rank $r$, Smith normal
form gives

$$\Delta_s=\alpha_1\cdots\alpha_s\quad(1\le s\le r),\qquad
\alpha_s=\Delta_s/\Delta_{s-1},$$

where $\alpha_s\mid\alpha_{s+1}$. The cokernel has free rank $n-r$
and torsion order $\Delta_r$. This standard input is
[Stanley, Theorem 2.4](https://arxiv.org/html/1602.00166#S2.SS3).

Suppose $D>0$. For $g(k)=\gcd_j|\ell_j(k)|$, each identity

$$a_i\ell_j(k)-a_j\ell_i(k)=a_i b_j-a_j b_i$$

shows $g(k)\mid D$. All $r$-minors cannot vanish at any $k$, since
that would force all their coefficient pairs onto a common line.
Thus the rank is always $r$ and $\Delta_r(k)=g(k)\mid D$.
Moreover EVERY lower Smith divisor divides $\Delta_r(k)$, so

$$\Delta_s(k)=\gcd\bigl(D,\{\text{all }s\text{-minors of }M(k)\}\bigr).
\tag{2}$$

The minors are integer-affine polynomials and therefore unchanged
modulo $D$ under $k\mapsto k+D$. Equation (2) makes all $\Delta_s$
periodic, hence every Smith invariant and the entire cokernel periodic.
This last step is needed: equal torsion orders alone do NOT imply
isomorphic finite abelian groups.

If $D=0$, the nonzero coefficient pairs span one rational line.
Its primitive integer vector $(a,b)$ generates the integral lattice
on that line, so all multipliers $c_j$ are integers. Their value-gcd is
exactly $c|ak+b|$. If $a=0,b=1$, this is constant; repeat (2) using
$c$ in place of $D$ to obtain period $c$ for all Smith invariants.
If $a>0$, nonroot parameters have generic rank and give (1).
At an integer root, rank is at most $r-1$, and at least $r-1$
because the matrix differs from a generic-rank matrix by a rank-one
matrix. This proves the root assertion and the full dichotomy.
$\square$

## 3. Exactly two rational-span mechanisms for a partial twist

Now specialize to $M(k)=[L(A)\mid T_v^kL(B)]$. Write

$$U=L(A)\otimes\mathbb Q,\quad V=L(B)\otimes\mathbb Q,
\quad S=U+V,\quad I=U\cap V.$$

The abstract cokernel torsion is unbounded EXACTLY in either of the
following two disjoint cases:

1. $v\notin S$ and $v\cdot I\ne0$. The generic span has dimension
   $\dim S+1$ and drops at $k=0$. This is the earlier rank-jump test.
2. $v\in S$, $v\cdot I=0$, and $\ell(v)\ne0$, where the functional
   $$\ell:S\to\mathbb Q,\qquad \ell(a+b)=v\cdot b
     \quad(a\in U,b\in V)$$
   is well-defined by the zero-pairing condition. The generic span
   has dimension $\dim S$ and drops at $k=-1/\ell(v)$.

In EVERY other case the entire abstract cokernel is periodic with
the integral period from Section 1.

**Proof.** If $v\cdot I\ne0$, subtract the unchanged representative
of an intersection class from its twisted representative. For $t\ne0$
the span contains $v$. Thus it is $S+\mathbb Qv$ if $v\notin S$,
giving case 1, and is simply $S$ if $v\in S$, giving no rank drop.
At $t=0$ it is $S$.

If $v\cdot I=0$, the partial twist on the sum is the well-defined map
$f_t(x)=x+t\ell(x)v$. When $v\notin S$, this is injective for all
rational $t$, since a nonzero vector of $S$ cannot equal a multiple
of $v$. When $v\in S$, it is a rank-one endomorphism of $S$ with
determinant $1+t\ell(v)$. It is invertible unless that number vanishes;
if $\ell(v)=0$ it is invertible for every $t$. This proves both cases
and exhausts all possibilities. Apply Section 1's rational-rank-drop
criterion. $\square$

If $\ell(v)=s/t$ in lowest terms, the primitive affine factor in
case 2 is $sk+t$, up to sign. Rational spans decide whether growth
exists; the integral columns still determine its content and all
bounded congruence behavior.

## 4. Consequence for one fixed sectioned fibration

Use the setup of the [three-block transport theorem](HOMOLOGY_RANK_JUMP_PRIME_CUTS.md):
positive prime blocks $A,B,C$ with central boundary products, and an
ACTUAL factor $t=t_\gamma$ of $C$. All words

$$AB^{t^k}C\sim_H ABC$$

describe one fixed sectioned fibration. The varying actual single-cut
side has

$$H_1(E(AB^{t^k});\mathbb Z)=\operatorname{coker}
[L(A)\mid T_{[\gamma]}^k L(B)].$$

The other three single-cut side homologies are fixed. This matrix is
an integer rank-one pencil, so the theorem gives an EXACT decision:

- In the common nonconstant-affine-factor case, the actual-side
  torsion-product invariant is a fixed positive multiple of
  $c|ak+b|$. Choose an integer half-line on which $ak+b>0$; it
  produces infinitely many pairwise arbitrary-ambient-inequivalent
  complete prime systems, and variable individual necks, with the
  SAME three summand types in the SAME sectioned fibration.
- In the periodic case, the entire collection of ABSTRACT actual-side
  first-homology isomorphism types repeats with the stated period.
  It cannot by itself establish infinitely many ambient orbits.
  The embedded systems themselves are NOT claimed periodic or equivalent.

The original rank-jump criterion is the special case $a=1,b=0$.
An integer rank drop at zero is therefore sufficient but not necessary
for unbounded homological detection. At most one exceptional integer
parameter needs its own rank/torsion calculation.

There is a useful all-signed refinement. If the primitive slope $a$
in (1) is at least $3$, then $|ak+b|$ is injective on ALL integer
parameters. Indeed equality at two distinct integers would force
$k+l=-2b/a$, but primitivity implies $a\mid2$ if this is an integer.
Thus $a\ge3$ yields pairwise ambiently inequivalent displayed necks
and complete systems for every signed integer $k$, without a sign
ambiguity. This is a conditional construction criterion, not a claim
that any previously displayed example has such a slope.

The [concrete $3^4q$ application](MATSUMOTO_ALL_SIGNED_CYCLIC_CUTS.md)
now realizes this with actual source-locked words: its affine law
$|4k-3|$ recovers every signed partial-twist exponent in one fixed
simply connected three-Matsumoto sum. The earlier slope-one families'
sign questions are not thereby solved.

The subsequent [middle-$B_4$ complement theorem](MATSUMOTO_MIDDLE_B4_ABSORBER.md)
identifies all of these custom $Y_p$ with the SAME earlier $Y$ and
places a two-parameter family of distinct complete systems inside it.
That identification uses actual braid-generation identities, not the
arithmetic criterion alone.

## 5. Controls that prevent overclaiming

These small matrices illustrate the arithmetic; they are NOT claimed
to be monodromies of new Lefschetz fibrations.

| Matrix $M(k)$ | Behavior | Point of the example |
|---|---|---|
| $[\,2k+1\,]$ | Torsion order $|2k+1|$ | Unbounded with NO integer rank drop |
| $[\,k\ \ 2\,]$ | $Q_k=\mathbb Z/\gcd(k,2)$ | Bounded nonconstant, period 2 |
| $\begin{pmatrix}2&0\\k&2\end{pmatrix}$ | $Q_k=\mathbb Z/4$ for odd $k$; $(\mathbb Z/2)^2$ for even $k$ | Constant order does not mean constant group |
| $\operatorname{diag}(2,2k)$ | Torsion order $4|k|$ for $k\ne0$; $Q_0=\mathbb Z\oplus\mathbb Z/2$ | Noncyclic torsion and a nonzero exceptional torsion order |

Source-native consequences are consistent with the previous reports:

- The four published pairs have $a=1,b=0$, with $c=1$ for repeated
  blocks and $c=4$ for mixed blocks. They are all case 1 of Section 3.
- The custom cyclic-tail lattice has its rank drop at $k=3$, giving
  the previously computed $|k-3|$ torsion away from that point.
  In its OWN raw-model coordinates, $U$ is generated by
  $(1,0,1,0),(0,1,0,1)$, $V$ by $(-2,0,1,0),(-1,-1,1,0)$,
  and $v=(0,0,0,1)$. It is case 2 with $\ell(v)=-1/3$.
  This is not the published source's coordinate model and does not
  identify the custom fibration with a published one.
- The ORIGINAL Matsumoto separating twist acts trivially on $H_1$.
  Its $FF^{d^k}$ matrix is constant, so this abstract homology method
  has period 1 and cannot detect that family's known inequivalence.
  The deeper Torelli/generated-subgroup invariant remains necessary
  for the existing proof; no total-space constancy follows.

## 6. Relation to standard algebra and verification scope

[Chen--Li--Sam, Theorem 4.6](https://arxiv.org/html/1002.3658v2#S4)
proves a much broader eventual-quasipolynomial Smith normal form
statement for parametrized integer matrices. The result above is an
elementary rank-one calculation with an explicit ALL-INTEGER period
in the bounded case, tailored to this geometric detector. It is not
being promoted as new Smith normal form theory. One must distinguish
Smith form over a rational polynomial ring from Smith forms of the
INTEGER matrices at each parameter. Rational spans decide whether
growth occurs here, but do not recover its integral content or the
periodic group structures used in the bounded case.

Fresh isolated standard-library controls used 126 integer pencils,
including zero, rank-drop, rectangular, nonprimitive, constant-order
and noncyclic cases. There were 33 linear-growth and 93 periodic
cases, tested at 2,915 signed parameter occurrences. Every square
minor was checked against its affine formula; every predicted
period was checked on ALL Smith invariants, not merely torsion order.
All integer exceptional roots were explicitly included. These are
finite terminal diagnostics, not a formal proof or saved certificate.

An independent rational calculation checked the exhaustive span cases
on 180 examples: 44 of case 1, 43 of case 2, 93 periodic. It matched
the top-minor coefficient test in every case and included each predicted
rational rank drop. Separate controls checked the four published pairs
and the custom $\ell(v)=-1/3$ calculation, keeping their bases distinct.

No production code, test, Lean theorem or frozen publication file
changed. The proof, not the samples, supplies the all-integer result.
The periodic conclusion excludes only this ABSTRACT side-homology
detector: it does not exclude stronger peripheral, nonabelian,
covering-space or smooth invariants.
