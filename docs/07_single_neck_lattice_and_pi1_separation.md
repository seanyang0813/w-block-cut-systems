# All-tree single-neck lattice classification and complement-`π₁` separation

Status: ordinary topological proof (`exact_external` / `assumption` for the
cited Baykur--Korkmaz source fundamental groups and Baykur--Hayano
correspondence); the exact all-\(m\) lattice characterization, cardinality
\(\lfloor(5m^2-2)/2\rfloor\), and \(m\ge4\)/\(m\ge8\) separation arithmetic
are formally proved in Lean 4 with zero `sorry` and no extra axioms in
`Huang/SingleNeckClassification.lean`.

This note establishes **Theorem E**, answering two natural questions left open
by Theorem D (`docs/06_dual_tree_exponential_nonuniqueness.md`):

1. **All-tree single-neck `(e, σ)` count:** Theorem D counted only the
   \((m+1)^2-2\) individual necks arising from the sorted linear words
   \(D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r}\). Allowing arbitrary single cuts
   across all dual-tree splitting systems \(\mathcal Y_{T,\ell}\) of
   \((X_m,f_m,S_m)\) increases the exact number of unordered complement
   \((e,\sigma)\) pairs to \(\lfloor(5m^2-2)/2\rfloor\) for every \(m\ge2\)
   (a \(2.5\times\) asymptotic upgrade).
2. **Incompleteness of `(e, σ)` for single splitting hypersurfaces:** In
   Theorem D, two sorted path necks lie in the same \(\operatorname{Diff}(X_m)\)-orbit
   *if and only if* they share the same unordered complement \((e,\sigma)\) pair.
   For general single \(f_m\)-compatible splitting hypersurfaces
   \(Y\cong\Sigma_2\times S^1\subset X_m\), this fails at the exact threshold
   \(m=4\), and produces three pairwise \(\operatorname{Diff}(X_m)\)-inequivalent
   single necks at one fixed \((e,\sigma)\) pair for every \(m\ge8\), separated
   elementarily by the complement fundamental group / first homology
   \(\pi_1(P_L)\cong\pi_1(X_L)\).

---

## 1. Realizing arbitrary single cuts in `(X_m, f_m, S_m)`

Fix \(m\ge1\), \(0\le r\le m\), and put \(A_r=(m-r,r,r,m-r)\). Let
\(B=(b_1,b_2,b_3,b_4)\in\mathbb N^4\) be any nonempty proper sub-multiset
\(0<B<A_r\), with complement \(C=A_r-B\).

- By centrality of \(t_\delta=\Pi(W_i)\in\Gamma_2^1\), any permutation of a
  literal W-block word is pure-Hurwitz equivalent to the original word
  (`WBlockData.eval_perm` in `Huang/WBlockClassification.lean`).
- Hence \(W(B)\cdot W(C)\sim_H D_{m,r}\sim_H D_{m,0}\) in \(\Gamma_2^1\).
- By the marked monodromy correspondence (Baykur--Hayano), pushing forward the
  separating hypersurface between \(W(B)\) and \(W(C)\) produces an embedded
  \(f_m\)-compatible splitting hypersurface \(Y_B\cong\Sigma_2\times S^1\) in
  the fixed sectioned fibration \((X_m,f_m,S_m)\) whose two complementary
  components are diffeomorphic to the disk Lefschetz fibrations \(P_B\) and
  \(P_C\) over \(D^2\).

A count vector \(B\in\mathbb N^4\) satisfies \(B\le A_r\) for *some*
\(0\le r\le m\) if and only if

\[
\max(b_2,b_3)+\max(b_1,b_4)\le m. \tag{1.1}
\]

*(Proof: take \(r=\max(b_2,b_3)\); conversely, \(b_2,b_3\le r\) and
\(b_1,b_4\le m-r\) imply (1.1).)*

---

## 2. Exact `(e, σ)` lattice characterization and count

Because \(\operatorname{Diff}(X_m)=\operatorname{Diff}^+(X_m)\)
(\(\sigma(X_m)=-14m\ne0\)), any \(\Psi\in\operatorname{Diff}(X_m)\) carrying
\(Y\) to \(Y'\) preserves the unordered pair
\(\{(e(P_L),\sigma(P_L)),(e(P_R),\sigma(P_R))\}\), hence (via
\(e(X_S)=e(P_S)-2\) and Novikov additivity \(\sigma(X_S)=\sigma(P_S)\))
the unordered pair \(\{(n_L,s_L),(n_R,s_R)\}\).

Introduce the unimodularly equivalent nonnegative integer coordinates

\[
u(B)=5b_1+3b_2+2b_3=\frac{18s-n}{10},\qquad
v(B)=b_2+4b_3+5b_4=\frac{3n-4s}{10}. \tag{2.1}
\]

The four blocks map to
\(W_1\mapsto(5,0)\), \(W_2\mapsto(3,1)\), \(W_3\mapsto(2,4)\), \(W_4\mapsto(0,5)\),
all lying in the parallelogram \([0,5m]^2\) and satisfying \(v\equiv 2u\pmod 5\).
Complementarity \(B\mapsto A_r-B\) is the central reflection
\((u,v)\mapsto(5m-u,5m-v)\).

**Theorem E.1 (Exact all-tree single-neck `(e, σ)` count).** *For every
\(m\ge2\), a pair \((u,v)\in\mathbb N^2\) is realized by some feasible
\(0\le B\le A_r\) (\(0\le r\le m\)) if and only if*

\[
0\le u\le 5m,\quad 0\le v\le 5m,\quad v\equiv 2u\pmod 5,
\]
\[
u\notin\{1,\,5m-1\},\quad (u,v)\notin\{(4,3),\,(5m-4,5m-3)\}. \tag{2.2}
\]

*Consequently, for every \(m\ge2\), there are exactly \(5m^2-3\) nontrivial
ordered \((u,v)\) types and exactly*

\[
N_{\mathrm{neck}}^{(e,\sigma)}(m)
=
\left\lfloor\frac{5m^2-2}{2}\right\rfloor
=
\begin{cases}
(5m^2-2)/2 & (m\ \text{even}),\\
(5m^2-3)/2 & (m\ \text{odd}),
\end{cases}
\tag{2.3}
\]

*distinct unordered complement \((e,\sigma)\) pairs realized by literal W-block
single cuts in \((X_m,f_m,S_m)\) (and \(2\) for \(m=1\)). Consequently,
\(\lfloor(5m^2-2)/2\rfloor\) is an exact lower bound on the number of
\(\operatorname{Diff}(X_m)\)-orbits of single \(f_m\)-compatible splitting
hypersurfaces in \((X_m,f_m,S_m)\) for every \(m\ge2\); no classification of
hypothetical non-W summands is claimed.*

**Proof.**

1. *Necessity.* Every feasible \(B\) satisfies \(0\le u,v\le 5m\) and
   \(v\equiv 2u\pmod 5\). Since \(u=5b_1+3b_2+2b_3\) is a nonnegative
   combination of \(\{5,3,2\}\), \(u\ne1\). If \(u=4\), then
   \((b_1,b_2,b_3)=(0,0,2)\), forcing \(v=8+5b_4\ge8\ne3\). Applying the same
   two obstructions to the complement \(A_r-B\) excludes \(u=5m-1\) and
   \((u,v)=(5m-4,5m-3)\).

2. *Sufficiency.* Write \(u=5q+r_0\) (\(0\le r_0\le4\)) and \(v=5p+(v\bmod 5)\).
   Every point of (2.2) is realized explicitly with \(\max(b_2,b_3)+\max(b_1,b_4)\le m\):
   - \(r_0=0\): \(B=(q,0,0,p)\);
   - \(r_0=2\): \(B=(q,0,1,p)\);
   - \(r_0=3\): \(B=(q,1,0,p)\);
   - \(r_0=1\) (\(q\ge1\), \((q,p)\ne(m-1,m-1)\)): \(B=(q-1,2,0,p)\) when
     \(p\le m-2\), and \(B=(q-1,0,3,p-2)\) when \(p=m-1\) (which forces
     \(q\le m-2\) and \(m\ge3\));
   - \(r_0=4\) (\(q\le m-2\), \((q,p)\ne(0,0)\)): \(B=(q,0,2,p-1)\) when
     \(p\ge1\), and \(B=(q-1,3,0,0)\) when \(p=0\) (which forces \(q\ge1\)).

3. *Counting.* The parallelogram \(\{(u,v)\in[0,5m]^2 : v\equiv 2u\pmod 5\}\)
   contains \((m+1)^2+4m^2=5m^2+2m+1\) lattice points. For \(m\ge2\), the
   excluded set consists of \(m\) points with \(u=1\), \(m\) points with
   \(u=5m-1\), and the two distinct points \((4,3)\) and \((5m-4,5m-3)\) —
   disjointly \(2m+2\) points — leaving \(5m^2-1\) achievable points and
   \(5m^2-3\) nontrivial cuts (removing \((0,0)\) and \((5m,5m)\)). The
   involution \((u,v)\mapsto(5m-u,5m-v)\) has a fixed point \((5m/2,5m/2)\) in
   the nontrivial set if and only if \(m\) is even, yielding
   \(((5m^2-3)+\mathbf 1_{2\mid m})/2=\lfloor(5m^2-2)/2\rfloor\). \(\square\)

All three steps are formalized in `Huang/SingleNeckClassification.lean`.

---

## 3. Complement fundamental groups and incompleteness of `(e, σ)`

Because \(P_B\to D^2\) is built from \(D^2\times\Sigma_2\) by attaching
\(2\)-handles along the vanishing cycles of \(W(B)\), its fundamental group
is identically

\[
\pi_1(P_B)
\cong
\pi_1(\Sigma_2)/\langle\!\langle\operatorname{vc}(W(B))\rangle\!\rangle
\cong
\pi_1(X_{W(B)}). \tag{3.1}
\]

Since literal W-block concatenation uses the same curve chart on \(\Sigma_2\),
\(\pi_1(P_B)\) depends only on the support \(\operatorname{supp}(B)\subseteq\{1,2,3,4\}\).
From the source presentations (`docs/02_W_blocks.md`):

- \(\pi_1(P_{W_1^a})=\pi_1(X_{W_1})\cong\mathbb Z^2\) and
  \(\pi_1(P_{W_2^a})=\pi_1(X_{W_2})\cong\mathbb Z^2\) for all \(a\ge1\);
- \(\operatorname{vc}(W_1)\subseteq\langle\!\langle\operatorname{vc}(W_3)\rangle\!\rangle\)
  because \(W_1\) and \(W_3\) share \(P,Q\) and the separating curve
  \(c=\partial\nu(c_1\cup c_2)=[c_1,c_2]\in\langle\!\langle c_1,c_2\rangle\!\rangle\);
  hence \(\pi_1(P_{W_1^aW_3^b})=\pi_1(X_{W_3})\cong\mathbb Z/2\) for all
  \(a\ge0,b\ge1\);
- \(\operatorname{vc}(W_4)=\{B_0,B_1,B_2,c,c_1,c_2\}\subseteq\operatorname{vc}(W_2)\cup\operatorname{vc}(W_3)\)
  and \(\pi_1(X_{W_4})=1\), so \(\pi_1(P_B)=1\) whenever \(b_4>0\) or
  \((b_2>0\text{ and }b_3>0)\).

Any self-diffeomorphism \(\Psi\in\operatorname{Diff}(X_m)\) carrying \(Y\) to
\(Y'\) restricts to diffeomorphisms of the complementary components and
therefore preserves the unordered pair of isomorphism types
\(\{\pi_1(P_L),\pi_1(P_R)\}\) (and in particular \(\{H_1(P_L),H_1(P_R)\}\) and
\(\{b_1(P_L),b_1(P_R)\}\)).

The kernel of \((b_1,b_2,b_3,b_4)\mapsto(n,s)\) has rank two, generated by
\((1,-1,-1,1)\) (which preserves \(k\)) and \((2,-4,1,0)\) (which realizes
\(W_1^2W_3\leftrightarrow W_2^4\) at fixed \((n,s)=(24,8)\) while shifting
\(k\) by \(-1\)). Exploiting this second kernel direction yields:

**Theorem E.2 (Incompleteness of `(e, σ)` for single splitting hypersurfaces).**
1. **Exact threshold \(m\ge4\) (double split by \(b_1\)):** For every \(m\ge4\),
   the two single \(f_m\)-compatible splitting hypersurfaces in \((X_m,f_m,S_m)\)
   \[
   Y_1:\; W_2^4 \;\big|\; W_1^{m-4}W_3^4W_4^{m-4} \quad(\text{in }D_{m,4}),
   \qquad
   Y_2:\; W_1^2W_3 \;\big|\; W_1^{m-3}W_2W_4^{m-1} \quad(\text{in }D_{m,1})
   \]
   have **identical** unordered complement \((e,\sigma)\) pairs
   \(\{(30,-16),\,(26m-34,-14m+16)\}\) (capped \(\{(28,-16),(26m-36,-14m+16)\}\)),
   yet have distinct complement first Betti numbers
   \(\{b_1(P_L),b_1(P_R)\}=\{2,0\}\) versus \(\{0,0\}\). Hence \(Y_1\) and
   \(Y_2\) lie in distinct \(\operatorname{Diff}(X_m)\)-orbits.
2. **Triple split for every \(m\ge8\):** For every \(m\ge8\), the three single
   \(f_m\)-compatible splitting hypersurfaces in \((X_m,f_m,S_m)\)
   \[
   \begin{aligned}
   Y_0:\;& W_2^8 \;\big|\; W_1^{m-8}W_3^8W_4^{m-8} &&(\text{in }D_{m,8}),\\
   Y_1:\;& W_1^4W_3^2 \;\big|\; W_1^{m-6}W_2^2W_4^{m-2} &&(\text{in }D_{m,2}),\\
   Y_2:\;& W_1^2W_2^4W_3 \;\big|\; W_1^{m-7}W_2W_3^4W_4^{m-5} &&(\text{in }D_{m,5})
   \end{aligned}
   \]
   all share the **identical** unordered complement \((e,\sigma)\) pair
   \(\{(62,-32),\,(26m-66,-14m+32)\}\), yet have three pairwise non-isomorphic
   unordered complement \(\pi_1\) (and \(H_1\)) pairs:
   - \(Y_0\): \(\{\mathbb Z^2,\mathbb Z/2\}\) (\(m=8\)) or \(\{\mathbb Z^2,1\}\) (\(m\ge9\));
   - \(Y_1\): \(\{\mathbb Z/2,1\}\);
   - \(Y_2\): \(\{1,1\}\).
   Hence \(Y_0,Y_1,Y_2\) lie in three pairwise distinct
   \(\operatorname{Diff}(X_m)\)-orbits. \(\square\)

---

## 4. Exact small-\(m\) single-neck table

Verified against exhaustive enumeration in `src/huang_hurwitz/dual_tree.py`:

| \(m\) | \(D_{m,r}\) path necks \((m+1)^2-2\) | all-tree `(e, σ)` necks \(\lfloor(5m^2-2)/2\rfloor\) | extra provable orbits from \(\pi_1\) | total provable single-neck orbits |
|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 0 | 2 |
| 2 | 7 | 9 | 0 | 9 |
| 3 | 14 | 21 | 0 | 21 |
| 4 | 23 | 39 | 1 | 40 |
| 5 | 34 | 61 | 10 | 71 |
| 6 | 47 | 89 | 16 | 105 |
| 7 | 62 | 121 | 23 | 144 |
| 8 | 79 | 159 | 25 | 184 |

Note: the extra \(\pi_1\) count conservatively omits the undetermined
\(\operatorname{supp}=\{1,2\}\) pairs, so the rightmost column is an exact
rigorous lower bound on single-neck \(\operatorname{Diff}(X_m)\)-orbits.
