# Hostile audit of the embedded W-family decomposition theorem

Status: the complete-cut-system theorem survives unchanged. The displayed
individual-neck orbit formula also survives, after replacing an implicit
geometric step by the relative lemma below and making the boundary-exponent
check explicit. Novelty is not assessed in this report.

The resulting standalone proofs are
[RELATIVE_SIDEWISE_HURWITZ_LEMMA.md](RELATIVE_SIDEWISE_HURWITZ_LEMMA.md),
[INDIVIDUAL_NECK_ORBIT_PROOF.md](INDIVIDUAL_NECK_ORBIT_PROOF.md),
[W_BLOCK_PRIMENESS.md](W_BLOCK_PRIMENESS.md), and
[CUT_AND_CAP_INVARIANT.md](CUT_AND_CAP_INVARIANT.md).

The evidence labels formal, exact_external, bounded_search, assumption, and
conjecture have the meanings fixed in
[MATHEMATICAL_SPEC.md](../docs/MATHEMATICAL_SPEC.md).

## 1. Scope

For fixed \(m\geq1\), let

\[
D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r},
\qquad 0\leq r\leq m.
\]

Pure-Hurwitz equivalences among these words in \(\Gamma_2^1\) transport their
native block boundaries into one fixed sectioned fibration
\((X_m,f_m,S_m)\). Denote the complete systems by
\(\mathcal Y_{m,r}\) and the individual neck after the first \(j\) blocks by
\(Y_{m,r,j}\), where \(1\leq j<2m\).

This audit concerns only:

1. ambient orbits of the displayed complete systems \(\mathcal Y_{m,r}\);
2. ambient orbits of the displayed occurrences \(Y_{m,r,j}\).

It does **not** classify arbitrary embedded copies of
\(\Sigma_2\times S^1\), arbitrary fiber-sum necks, or all prime
decompositions of \(X_m\).

## 2. Complete cut systems

### 2.1 Sign and capping check

Let \(P_v\) be the closure of one component of
\(X\setminus\mathcal Y\), and put \(d_v=b_0(\partial P_v)\). Each boundary
component is capped by \(\Sigma_2\times D^2\). Since

\[
e(\Sigma_2)=-2,\qquad
e(\Sigma_2\times D^2)=-2,\qquad
e(\Sigma_2\times S^1)=0,
\]

inclusion--exclusion gives

\[
\begin{aligned}
e(X_v)
&=e(P_v)+d_v e(\Sigma_2\times D^2)
       -d_v e(\Sigma_2\times S^1)\\
&=e(P_v)-2d_v.
\end{aligned}
\]

The minus sign in the current theorem report is correct.

### 2.2 Ambient invariance

If

\[
\Phi:(X,\mathcal Y)\longrightarrow(X,\mathcal Y')
\]

is an arbitrary diffeomorphism carrying the full union of necks to the other
union, it bijects the connected complement pieces. For corresponding pieces
it preserves both Euler characteristic and the number of boundary
components. It therefore preserves

\[
\mathcal E(\mathcal Y)
=\left\{e(P_v)-2b_0(\partial P_v)\right\}_v.
\]

No extension of \(\Phi|_{P_v}\) over chosen caps is assumed. The expression
is intrinsic to the embedded pair; capping only explains it.

For \(D_{m,r}\),

\[
e(W_1)=3,\quad e(W_2)=4,\quad e(W_3)=14,\quad e(W_4)=15,
\]

so

\[
\mathcal E(\mathcal Y_{m,r})
=\{3^{m-r},4^r,14^r,15^{m-r}\}.
\]

The multiplicity of \(4\) is \(r\). Thus
\(\Phi(\mathcal Y_{m,r})=\mathcal Y_{m,s}\) forces \(r=s\). This proof is
exact_external; it does not depend on the bounded small-\(m\) enumeration.

### 2.3 Honest strength of the conclusion

The conclusion is stronger than saying that the native presentations have
different capped summand lists: no ambient diffeomorphism, even one forgetting
the fibration and section, maps one full embedded cut system to another.

The *invariant* is not finer than the earlier profile calculation in this
family. Its entries are exactly the Euler characteristics of the capped
summands, and \(3,4,14,15\) already distinguish the four \(W_i\)-types.
This is an intrinsic ambient reformulation and upgrade of the
different-profile argument, not a new gluing-map or complement invariant.

The result is

\[
d_{\mathrm{emb}}(X_m,f_m,S_m)\geq m+1,
\]

not equality.

## 3. Individual-neck necessity

Cut \(X_m\) along one displayed neck \(Y_{m,r,j}\), formally cap its two
sides, and record

\[
\mathcal C_{m,r,j}
=\bigl\{(e_L,\sigma_L),(e_R,\sigma_R)\bigr\}.
\]

Euler characteristic is handled above. Novikov additivity gives

\[
\sigma(\widehat P)
=\sigma(P)+\sigma(\Sigma_2\times D^2)
=\sigma(P),
\]

since the cap has signature zero. Moreover,
\(\sigma(X_m)=-14m\neq0\), so \(X_m\) has no orientation-reversing
self-diffeomorphism: one would identify its intersection form with its
negative and force zero signature. A self-diffeomorphism may exchange the two
sides, but it preserves the unordered pair \(\mathcal C_{m,r,j}\).

For a genus-two fibration of type \((n,s)\),

\[
e=n+s-4,\qquad -5\sigma=3n+s.
\]

These invert as

\[
n=\frac{-5\sigma-(e+4)}2,\qquad s=e+4-n.
\]

Thus \(\mathcal C\) recovers the unordered aggregate capped-side
\((n,s)\)-types. Equality of these data is necessary for two displayed necks
to lie in the same ambient orbit.

## 4. Matching \((n,s)\) does not generally determine \(k\)

The arbitrary-\(W\) classification uses \((k,n,s)\), where \(k\) is the
number of \(W\)-blocks and the exponent of \(t_\delta\). The pair
\((n,s)\) alone does not determine \(k\). For example,

\[
W_3^3:\quad (k,n,s)=(3,48,6),
\]

whereas

\[
W_2^2W_4^2:\quad (k,n,s)=(4,48,6).
\]

Their boundary products are \(t_\delta^3\) and \(t_\delta^4\). Therefore
“matching side \((n,s)\) implies sidewise Hurwitz equivalence” is false
without an additional \(k\)-check. The neck theorem survives because the
actual collision calculation supplies that check.

## 5. Complete collision calculation

Put \(a=m-r\), and temporarily orient the edge by calling its first \(j\)
blocks the prefix. It is useful to partition all prefix types into four
families. Let \(T=(22m,4m)\).

| family | parameters | prefix description | prefix type \(u=(n,s)\) |
|---|---|---|---|
| A | \(1\leq j\leq a\) | \(W_1^j\) | \((4j,3j)\) |
| B | \(1\leq p\leq r\) | \(W_1^aW_2^p\) | \((4a+6p,3a+2p)\) |
| C | \(1\leq q\leq r-1\) | \(W_1^aW_2^rW_3^q\) | \((4m+2r+16q,3m-r+2q)\) |
| S | \(1\leq j\leq a\) | complement is \(W_4^j\) | \(T-(18j,j)\) |

The central edge of \(D_{m,0}=W_1^mW_4^m\) can be assigned to A or S. It is
a singleton and produces no duplicate orbit.

Let \(h(n,s)=n+2s\). On A and B, \(h\) is ten times the number of prefix
blocks and is at most \(10m\). On C and S,

\[
h_C=10m+20q,\qquad h_S=30m-20j.
\]

The other coordinate gives these inversions:

- in B, the type uniquely recovers \(a,p\), hence \(r=m-a\);
- in C, \(h\) recovers \(q\), then \(s=3m-r+2q\) recovers \(r\);
- in A, the type recovers \(j\) but leaves exactly
  \(0\leq r\leq m-j\);
- in S, the type recovers the suffix length \(j\) but leaves exactly
  \(0\leq r\leq m-j\).

There are no other cross-family equalities. An A--B equality would force
\(p=0\). A C--S equality would force the C parameter to equal \(r\), which
is the excluded endpoint already assigned to S. Comparing an oriented prefix
with the complement of another prefix adds the equation
\(h(u)+h(v)=30m\); the possible low/high cases either reduce to a positive
equation such as \(5a+3p=0\), or violate \(p\leq j\) and \(r\leq m\).

Therefore equality of the *unordered* two-side type pairs occurs only for the
same occurrence or in

\[
\{(r,j):0\leq r\leq m-j\},
\qquad 1\leq j<m,
\]

and

\[
\{(r,2m-j):0\leq r\leq m-j\},
\qquad 1\leq j<m.
\]

The first family shares the literal side \(W_1^j\); the second shares the
literal side \(W_4^j\). In either case the other side has a fixed block count
and fixed \((n,s)\), hence a fixed full \((k,n,s)\) triple.

The enumeration through \(m=6\) in
[individual_neck_orbit_audit.json](../search/individual_neck_orbit_audit.json)
is bounded_search falsification evidence. The calculation above is the
general proof.

## 6. Relative Sidewise Hurwitz Lemma

> **Relative Sidewise Hurwitz Lemma.** Let \(A,B,A',B'\) be positive
> factorizations in \(\Gamma_g^1\) such that
> \[
> \operatorname{prod}(A)=\operatorname{prod}(A')=t_\delta^p,\qquad
> \operatorname{prod}(B)=\operatorname{prod}(B')=t_\delta^q.
> \]
> Suppose \(A\sim_HA'\) and \(B\sim_HB'\) by elementary pure Hurwitz
> moves. Then \(AB\sim_HA'B'\) by a sequence in which no move crosses
> the \(A|B\) cut. For the associated sectioned Lefschetz fibrations, the
> induced section-preserving fibration isomorphism can be chosen to carry
> the native separating neck for \(A|B\) to that for \(A'|B'\).

### Proof

Algebraically, replay the sequence for \(A\) at its original positions, then
replay the sequence for \(B\) after adding \(|A|\) to every position. Every
move remains inside one factor interval and preserves the two side products
literally.

Geometrically, arrange the critical values belonging to \(A\) and \(B\) in
two disks \(D_A,D_B\subset S^2\), separated by a circle \(C\), and choose
the native distinguished paths compatibly with the concatenation. An
elementary move in \(A\) is realized by a half-twist of critical values
supported in \(\operatorname{int}(D_A)\); a move in \(B\) is supported in
\(\operatorname{int}(D_B)\). These base moves are the identity on a collar
of \(C\). Their standard lifted fibration isomorphisms preserve the
fibration and section over that collar. Their composition therefore carries

\[
f^{-1}(C)\cong\Sigma_g\times S^1
\]

to the corresponding neck. The equal powers \(p,q\) ensure that the
one-boundary section framings on the respective sides agree. No global
conjugation, boundary permutation, framing conjugation, or move across the
cut occurs. \(\square\)

[Baykur--Hayano](https://arxiv.org/abs/1504.03051v2) prove the global
marked-factorization correspondence by matching local monodromies and
extending over the critical-value disks. They do not separately state a
theorem fixing a prescribed splitting circle. The relative conclusion above
is proved by retaining the support of the elementary path moves in that
standard construction; it is not attributed as a stronger published theorem.

## 7. Sufficiency and exact count

For a common-prefix collision, one side is \(W_1^j\) and the other sides
share

\[
(k,n,s)=(2m-j,\,22m-4j,\,4m-3j).
\]

For a common-suffix collision, one side is \(W_4^j\) and the other sides
share

\[
(k,n,s)=(2m-j,\,22m-18j,\,4m-j).
\]

The arbitrary-\(W\) theorem gives pure-Hurwitz equivalences on the
nonliteral sides. The Relative Sidewise Hurwitz Lemma then gives a
section-preserving fibration isomorphism carrying one selected native neck to
the other. After transporting both native fibrations into
\((X_m,f_m,S_m)\), conjugating this isomorphism gives a self-diffeomorphism
of \(X_m\) carrying the displayed necks. Every invariant collision is
therefore an actual ambient-orbit collision.

There are \((m+1)(2m-1)\) occurrences. For each \(1\leq j<m\), replacing
one common-prefix family by one orbit removes \(m-j\) duplicates, and the
same holds for the suffix family. Hence

\[
\begin{aligned}
\#\{\text{displayed-neck ambient orbits}\}
&=(m+1)(2m-1)-2\sum_{j=1}^{m-1}(m-j)\\
&=(m+1)^2-2.
\end{aligned}
\]

No collision family contains two occurrences at a fixed \(r\), so the
\(2m-1\) displayed necks within each one system are pairwise ambiently
inequivalent.

## 8. Verdict and evidence boundary

1. **Complete systems:** survives. The proof is exact_external, subject only
   to the source-locked \(W\)-theorem and the standard geometric
   factorization/fiber-sum correspondence recorded as assumption.
2. **Individual-neck necessity:** survives. The Euler/signature invariant and
   collision calculation are exact_external.
3. **Individual-neck sufficiency:** survives after the \(k\)-check and the
   Relative Sidewise Hurwitz Lemma. The algebra is exact_external; the
   standard geometric realization of elementary Hurwitz moves remains
   assumption under the repository vocabulary.
4. **Exact displayed-neck count:** survives as \((m+1)^2-2\).
5. **Exhaustiveness:** remains unproved. Neither theorem exhausts all prime
   decompositions or all fiber-sum necks in \(X_m\).
