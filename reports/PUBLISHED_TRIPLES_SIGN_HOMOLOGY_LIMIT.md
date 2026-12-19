# The repeated triples: why first-homology data do not settle the sign

Date: 2026-10-21. Status: exact integral linear-algebra result
(`exact_external`); NO geometric realization or ambient sign-equivalence
theorem. This concerns the TWO repeated source triples, not the mixed
triples, the original separating-twist family, or all embedded necks.

## 1. The question and the precise negative result

The [relative proof](RELATIVE_PRIME_NECK_BOUNDARY_ACTION.md) distinguishes
every signed parameter when the outer boundary is fixed. The
[homology-only closed proof](HOMOLOGY_RANK_JUMP_PRIME_CUTS.md) distinguishes
all displayed nonnegative parameters after capping, but its scalar
invariants retain only $|k|$ away from zero.

For each repeated triple $R_iF_iF_i$, there is an INTEGRAL
anti-symplectic involution $A_i$ of the source $H_1(\Sigma_2;\mathbb Z)$
such that

$$A_iL(F_i)=L(F_i),\quad A_iL(R_i)=L(R_i),\quad A_iv=v,$$

and therefore

$$\boxed{A_i\bigl(T_v^kL(F_i)\bigr)=T_v^{-k}L(F_i)
\quad\text{for every }k\in\mathbb Z.}\tag{1}$$

Thus even the decorated FIRST-HOMOLOGY lattice data of the cap,
absorber and moving peripheral kernel admit a sign exchange, if
simultaneous reversal of fiber and base orientations is allowed.
This rules out separating signs using that linear object alone.
It does NOT show that the closed necks at $k$ and $-k$ are ambiently
equivalent. A surface homology action is not an extension over a
Lefschetz piece, a matching of its factorization, or a four-dimensional
diffeomorphism.

## 2. Explicit involutions and proof

Use precisely the source coordinates and columns from the
[published-triple report](BAYKUR_KORKMAZ_PUBLISHED_TRIPLE_CUTS.md):

$$\begin{aligned}
\lambda_1&=(1,0,2,4),&\lambda_2&=(1,0,1,0),\\
\beta&=(0,1,0,1),&v&=(0,1,1,1),\\
U_1&=(1,1,6,4),&U_2&=(1,1,1,0).
\end{aligned}$$

Each $(\lambda_i,\beta,U_i,v)$ is an integral basis (determinant
of absolute value one). Define the action on that basis by

| Basis vector | $A_1$ | $A_2$ |
|---|---|---|
| $\lambda_i$ | $\lambda_1-2\beta$ | $\lambda_2+4\beta$ |
| $\beta$ | $-\beta$ | $-\beta$ |
| $U_i$ | $-U_1+14v$ | $-U_2+4v$ |
| $v$ | $v$ | $v$ |

In the fixed source basis these are

$$A_1=\begin{pmatrix}
-7&-2&0&2\\26&7&2&-8\\8&2&1&-2\\2&0&2&-1
\end{pmatrix},\qquad
A_2=\begin{pmatrix}
1&-2&0&2\\2&-1&2&0\\0&2&1&-2\\2&0&2&-1
\end{pmatrix}.$$

Direct multiplication gives $A_i^2=I$ and $A_i^TJA_i=-J$, for
the standard source symplectic form $J$. The table gives the stated
lattice equalities and $A_iv=v$. For every $w$,

$$A_iT_v^kw=A_iw+k(v\cdot w)v
             =T_v^{-k}A_iw,$$

because $v\cdot A_iw=-v\cdot w$. This proves (1) for ALL signed
integers, without a finite-search extrapolation.

On boundary first homology $H_1(\Sigma_2\times S^1)$ one may pair
$A_i$ with $\eta\mapsto-\eta$ on the base-circle generator.
Reversing both fiber and base orientations is consistent with
preserving the product three-manifold orientation. This is not a
claim of an orientation-reversing self-diffeomorphism of the closed
four-manifold; its nonzero signature would obstruct such a map.
No extension of this boundary action over either piece is supplied.

## 3. What was checked, and what remains

The two integer matrices were obtained from their unimodular adapted
bases and independently rechecked in the fixed source basis.
The control checks involution, anti-symplecticity, every basis image
and the transvection sign-conjugacy for $k=-50,\ldots,50,\pm10^6$
on all four standard basis vectors (824 parameter/vector cases).
The displayed multiplication identity, not these cases, proves (1).
No production code, certificate, test or Lean file was changed.

These candidates do NOT preserve the other $L(F_j)$ for $j\ne i$.
Consequently no parallel sign-collision theorem for the mixed triples
is claimed. That failure is not a proof that no other mixed-case
linear transporter exists, and no exhaustive transporter search was run.

The next geometric input would have to decide realization compatible
with the actual block monodromies and their boundary maps, or supply
an invariant beyond this first-homology object. The signed closed-neck
problem remains OPEN. This calculation is a stopping rule for this
particular homology detector, not a reason to assert a geometric
reflection or revive any withdrawn Matsumoto extension argument.
