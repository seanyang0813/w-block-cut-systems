# Dual-tree exponential nonuniqueness and all-\(m\) individual-neck classification

Status: mathematical proofs complete. The algebraic core (universal
block-shuttle, full literal W-block classification, genus-2 geography rigidity,
all-\(m\) individual-neck separation, and the Vandermonde/orbit-stabilizer
bounds) is formalized in Lean 4 without `sorry` in `Huang/BlockShuttle.lean`,
`Huang/WBlockClassification.lean`, and `Huang/TopologicalInvariants.lean`.
Exact small-\(m\) tree enumeration and replayable central-block insertion
certificates are implemented in `src/huang_hurwitz/dual_tree.py`.

This document upgrades the package's main geometric lower bound from the
linear \(m+1\) bound in `docs/04_embedded_system_invariant.md` to an
**exponential** lower bound (even at fixed summand multiset, fixed capped
Euler multiset \(\mathcal E_2\), and fixed interface count \(2m-1\)), and
closes the finite-range gap in the individual-neck orbit classification by
proving it for all \(m\ge1\).

---

## 1. Theorem A: Intrinsic vertex-weighted dual-tree invariant

Let \(\mathcal Y\) be any complete \(f\)-compatible genus-\(g\) fiber-sum
splitting system in a closed oriented \(4\)-manifold \(X\). Let \(T(\mathcal Y)\)
be its dual graph:

- vertices \(v\in V(T(\mathcal Y))\) correspond to the closures \(P_v\) of the
  connected components of \(X\setminus\bigcup_{Y\in\mathcal Y}Y\);
- edges \(e\in E(T(\mathcal Y))\) correspond to the connected hypersurfaces
  \(Y\in\mathcal Y\), joining the two complementary components incident to \(Y\).

Since \(\mathcal Y\) is an iterated fiber sum over \(S^2\), each interface
\(Y\) is the inverse image of a separating circle in \(S^2\), so
\(T(\mathcal Y)\) is a finite tree and the vertex degree satisfies
\(\deg_{T(\mathcal Y)}(v)=b_0(\partial P_v)\).

Define the **vertex-weighted dual tree**

\[
\mathcal T_g(\mathcal Y)
=
\bigl(T(\mathcal Y),\; w_g\bigr),
\qquad
w_g(v)=e(P_v)+\deg_{T(\mathcal Y)}(v)\,(2-2g).
\]

**Theorem A.** *If \(\Psi:X\to X\) is any self-diffeomorphism (orientation-preserving
or orientation-reversing) carrying \(\bigcup\mathcal Y\) onto
\(\bigcup\mathcal Y'\), then \(\Psi\) induces an isomorphism of vertex-weighted
trees \(\mathcal T_g(\mathcal Y)\cong\mathcal T_g(\mathcal Y')\).*

**Proof.** The restriction of \(\Psi\) to \(X\setminus\bigcup\mathcal Y\) is a
diffeomorphism onto \(X\setminus\bigcup\mathcal Y'\). It therefore induces
bijections on the connected hypersurfaces \(Y\in\mathcal Y\) and on the
closures \(P_v\) of the complementary components, preserving incidence. Hence
it induces a graph isomorphism \(\psi:T(\mathcal Y)\xrightarrow{\sim}T(\mathcal Y')\)
with \(\deg(\psi(v))=\deg(v)\). Moreover, \(\Psi|_{P_v}:P_v\to P_{\psi(v)}\)
is a diffeomorphism, so \(e(P_{\psi(v)})=e(P_v)\). Thus
\(w_g(\psi(v))=w_g(v)\) for every \(v\in V(T(\mathcal Y))\). \(\square\)

Note that \(\mathcal E_g(\mathcal Y)\) is precisely the forgetful image of
\(\mathcal T_g(\mathcal Y)\) obtained by discarding the edges and keeping
only the multiset of vertex weights. For genus two,
\(w_2(v)=e(P_v)-2\deg(v)=e(X_v)\), the Euler characteristic of the capped
summand \((X_v,f_v)\).

---

## 2. Theorem B: Central-block tree realization in \(\Gamma_2^1\)

Recall that each \(W_i\) (\(i\in\{1,2,3,4\}\)) is a positive factorization of
the central boundary twist \(t_\delta\in\Gamma_2^1\).

**Theorem B.** *Let \(T\) be any finite tree on \(k\ge1\) vertices and let
\(\ell:V(T)\to\{1,2,3,4\}\) be any vertex labeling with count vector
\(A=(a_1,a_2,a_3,a_4)\). Then the fixed sectioned genus-two Lefschetz
fibration \((X(A),f(A),S(A))\) encoded by \(W(A)=W_1^{a_1}W_2^{a_2}W_3^{a_3}W_4^{a_4}\)
admits a complete \(f(A)\)-compatible splitting system \(\mathcal Y_{T,\ell}\)
whose vertex-weighted dual tree is isomorphic to \((T,\,v\mapsto e(W_{\ell(v)}))\):*

\[
\mathcal T_2(\mathcal Y_{T,\ell})\cong \bigl(T,\,v\mapsto e(W_{\ell(v)})\bigr).
\]

*In particular, \(\mathcal Y_{T,\ell}\) has exactly \(k\) indecomposable
summands and \(k-1\) interfaces.*

**Proof.** We proceed by induction on \(k=|V(T)|\), showing more precisely
that the factorization corresponding to the rooted/planar-ordered tree \(T\)
is pure-Hurwitz equivalent in \(\Gamma_2^1\) to \(W(A)\).

- **Base case \(k=1\).** The single vertex \(v\) has label \(\ell(v)\), and
  the empty splitting system \(\emptyset\) in \(X_{W_{\ell(v)}}\) has dual
  tree a single vertex of weight \(e(W_{\ell(v)})\). It is complete because
  all four \(W_i\) are fiber-sum indecomposable (`docs/02_W_blocks.md`).

- **Inductive step (\(k\ge2\)).** Choose a leaf \(v\) of \(T\) attached to a
  unique neighbor \(u\in V(T')\), where \(T'=T\setminus\{v\}\) has \(k-1\)
  vertices and count vector \(A'=A-e_{\ell(v)}\). By induction,
  \((X(A'),f(A'),S(A'))\) contains a complete splitting system
  \(\mathcal Y_{T',\ell|_{T'}}\) realizing \((T',\,w\mapsto e(W_{\ell(w)}))\).

  Consider the base sphere \(S^2\) of \(f(A')\) decomposed by the \(k-2\)
  separating circles \(\gamma_e\) (\(e\in E(T')\)) corresponding to the
  interfaces of \(\mathcal Y_{T',\ell|_{T'}}\). The region \(U\subset S^2\)
  corresponding to the vertex \(u\) is a disk with \(\deg_{T'}(u)\) open
  subdisks removed, containing the critical values of the block
  \(W_{\ell(u)}\) (and no others). Choose a small closed disk
  \(D_p\subset\operatorname{int}(U)\) disjoint from all critical values and
  from all separating circles \(\gamma_e\), and choose a regular point
  \(p\in\operatorname{int}(D_p)\).

  Form the fiber sum along the regular fiber \(f(A')^{-1}(p)\): fix a
  basepoint \(q_0\in S^2\) and choose an embedded arc \(\alpha\) from \(q_0\)
  to \(\partial D_p\) disjoint from the existing Hurwitz arc tree \(\Gamma\)
  (possible since \(S^2\setminus\Gamma\cong\mathbb R^2\)). Remove
  \(\operatorname{int}(D_p)\) and glue in the punctured base of
  \(W_{\ell(v)}\) along \(\gamma_{\{u,v\}}=\partial D_p\) via the identity
  in \(\Gamma_2^1\) with respect to the fiber trivialization transported
  along \(\alpha\). Geometrically:
  1. every existing separating circle \(\gamma_e\) (\(e\in E(T')\)) remains a
     separating circle in the new base \(S^2\);
  2. \(\gamma_{\{u,v\}}\) is a new separating circle bounding a disk containing
     precisely the critical values of \(W_{\ell(v)}\) and lying inside \(U\),
     so it is adjacent solely to \(u\);
  3. the complement piece for \(v\) has capped fibration \(W_{\ell(v)}\)
     (indecomposable), and the complement piece for every \(w\in V(T')\) keeps
     the exact same capped fibration \(W_{\ell(w)}\) (only \(u\) gains one
     extra boundary component, corresponding to gluing \(W_{\ell(v)}\) in
     \(\operatorname{int}(D_p)\); because \(\pi_1(\operatorname{Diff}^+(\Sigma_2))=1\)
     by Earle--Eells, capping each \(\Sigma_2\times S^1\) boundary component
     with \(\Sigma_2\times D^2\) yields a unique closed fibration);
  4. hence the new system \(\mathcal Y'=\mathcal Y_{T',\ell|_{T'}}\cup\{f^{-1}(\gamma_{\{u,v\}})\}\)
     is complete and has dual tree \((T,\,w\mapsto e(W_{\ell(w)}))\).

  Finally, in a Hurwitz arc system on the summed base where the arc to
  \(D_p\) sits between some prefix \(L\) and suffix \(R\) of the inductive
  monodromy factorization \(LR\sim_H W(A')\), the new monodromy factorization
  is \(L\,W_{\ell(v)}\,R\). Because \(\Pi(W_{\ell(v)})=t_\delta\) is central
  in \(\Gamma_2^1\), forward block exchange gives a pure-Hurwitz equivalence

  \[
  L\,W_{\ell(v)}\,R
  \sim_H
  L\,R^{t_\delta}\,W_{\ell(v)}
  =
  L\,R\,W_{\ell(v)}
  \sim_H
  W(A')\,W_{\ell(v)}
  \sim_H
  W(A).
  \]

  By the marked monodromy correspondence (Baykur--Hayano), this pure-Hurwitz
  equivalence yields a section-preserving fibration isomorphism from the
  summed fibration to \((X(A),f(A),S(A))\). Pushing \(\mathcal Y'\) forward
  by this isomorphism produces \(\mathcal Y_{T,\ell}\) in \((X(A),f(A),S(A))\)
  with the claimed vertex-weighted dual tree. \(\square\)

**Remark on centrality.** The proof also works with any finite collection of
indecomposable positive factorizations of central elements (in particular,
powers of \(t_\delta\)) in \(\Gamma_g^1\); in our case all four blocks have
product \(t_\delta\), so every insertion preserves the exact section square
\(-k\).

**Remark on the Euler-characteristic invariance check.** For \(u\), removing
\(\operatorname{int}(D_p)\times\Sigma_2\) subtracts \(e(\Sigma_2)=-2\) from
\(e(P_u)\) and adds \(1\) to \(\deg(u)\), leaving \(w_2(u)=e(P_u)-2\deg(u)\)
unchanged.

---

## 3. Theorem C: Same-summand-profile and exponential lower bounds

Fix \(m\ge1\) and let \((X_m,f_m,S_m)\) be the fixed sectioned genus-two
Lefschetz fibration encoded by \(D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r}\)
(\(0\le r\le m\)), with type \((22m,4m)\) and section square \(-2m\).

Because the four capped Euler characteristics
\[
e(W_1)=3,\qquad e(W_2)=4,\qquad e(W_3)=14,\qquad e(W_4)=15
\]
are **pairwise distinct**, two vertex-weighted trees
\((T_1,v\mapsto e(W_{\ell_1(v)}))\) and \((T_2,v\mapsto e(W_{\ell_2(v)}))\)
are isomorphic if and only if the underlying 4-colored trees
\((T_1,\ell_1)\) and \((T_2,\ell_2)\) are isomorphic.

### 3.1. Path-only refinement (same dual graph \(P_{2m}\), same cardinality \(2m-1\))

Restricting \(T\) to the path graph \(P_{2m}\) gives complete splitting
systems that share the **same dual graph**, the **same interface count**
\(2m-1\), and (for fixed \(r\)) the **same capped summand multiset** and
**same \(\mathcal E_2\) invariant**.

- For fixed \(r\), the number of linear words of length \(2m\) with counts
  \((m-r,r,r,m-r)\) is
  \[
  \frac{(2m)!}{\bigl((m-r)!\,r!\bigr)^2}
  =
  \binom{2m}{m}\binom{m}{r}^2.
  \]
- The automorphism group of \(P_{2m}\) is \(\mathbb Z/2\) (reversal). A word
  is palindromic iff \(m\) and \(r\) are both even, in which case there are
  \(\binom{m}{m/2}\binom{m/2}{r/2}^2\) palindromes. By Burnside's lemma, the
  exact number of non-isomorphic colored paths for \((m,r)\) is
  \[
  P_{m,r}
  =
  \frac{1}{2}\!\left(
    \binom{2m}{m}\binom{m}{r}^2
    +
    \mathbf 1_{2\mid m,\,2\mid r}\,\binom{m}{m/2}\binom{m/2}{r/2}^2
  \right)
  \ge
  \frac{1}{2}\binom{2m}{m}\binom{m}{r}^2.
  \]
- In particular, at \(r=0\) (only \(W_1\) and \(W_4\) appear, \(m\) times
  each), there are \(P_{m,0}\ge\frac{1}{2}\binom{2m}{m}\) pairwise
  \(\operatorname{Diff}(X_m)\)-inequivalent complete splitting systems with
  identical dual graph \(P_{2m}\) and identical summand multiset
  \(\{W_1^m,W_4^m\}\).
- Summing over \(0\le r\le m\) and applying Vandermonde's identity
  \(\sum_{r=0}^m\binom{m}{r}^2=\binom{2m}{m}\), the path-only family yields at
  least
  \[
  \sum_{r=0}^m P_{m,r}
  \ge
  \frac{1}{2}\binom{2m}{m}^2
  \sim
  \frac{16^m}{2\pi m}
  \]
  pairwise \(\operatorname{Diff}(X_m)\)-inequivalent complete splitting
  systems.

### 3.2. Full dual-tree exponential bound

Let \(N_{m,r}\) be the number of isomorphism classes of 4-colored trees on
\(2m\) vertices with color counts \((m-r,r,r,m-r)\). Fix a coloring
\(\ell:\{1,\dots,2m\}\to\{1,2,3,4\}\) with those counts. The group
\[
G_r=S_{m-r}\times S_r\times S_r\times S_{m-r},
\qquad
|G_r|=\bigl((m-r)!\,r!\bigr)^2,
\]
acts on the set \(\mathcal L_{2m}\) of all labeled trees on
\(\{1,\dots,2m\}\) by permuting vertices of equal color. Two labeled trees
yield isomorphic 4-colored trees if and only if they lie in the same
\(G_r\)-orbit. Since every orbit has size at most \(|G_r|\) and
\(|\mathcal L_{2m}|=(2m)^{2m-2}\) by Cayley's formula,
\[
N_{m,r}
\ge
\left\lceil\frac{(2m)^{2m-2}}{\bigl((m-r)!\,r!\bigr)^2}\right\rceil.
\]

By Theorems A and B, each isomorphism class of 4-colored trees with counts
\((m-r,r,r,m-r)\) gives a distinct \(\operatorname{Diff}(X_m)\)-orbit of
complete \(f_m\)-compatible splitting systems in \((X_m,f_m,S_m)\) with
\(2m\) summands, \(2m-1\) interfaces, and the **same** \(\mathcal E_2\)
invariant \(\{3^{m-r},4^r,14^r,15^{m-r}\}\).

Summing over \(r=0,\dots,m\) and using Vandermonde's identity gives:

**Theorem C.** *For every \(m\ge1\), the sectioned genus-two Lefschetz
fibration \((X_m,f_m,S_m)\) satisfies*
\[
d_{\mathrm{emb}}(X_m,f_m,S_m)
\;\ge\;
\sum_{r=0}^m N_{m,r}
\;\ge\;
\sum_{r=0}^m
\left\lceil\frac{(2m)^{2m-2}}{\bigl((m-r)!\,r!\bigr)^2}\right\rceil
\;\ge\;
\frac{(2m)^{2m-2}\binom{2m}{m}}{(m!)^2}.
\]
*By Stirling's formula, the right-hand side satisfies*
\[
\frac{(2m)^{2m-2}\binom{2m}{m}}{(m!)^2}
\;\sim\;
\frac{(16e^2)^m}{8\pi^{3/2}m^{7/2}}
\qquad
\bigl(16e^2\approx118.22\bigr).
\]
*In particular, even restricting to a single fixed \(\mathcal E_2\) profile
\(r=\lfloor m/2\rfloor\), the number of ambiently inequivalent complete
splitting systems with \(2m-1\) interfaces grows exponentially at base
\(16e^2\approx118.22\): for even \(m\),
\(\frac{(2m)^{2m-2}}{((m/2)!)^4}\sim\frac{(16e^2)^m}{4\pi^2m^4}\).*

Exact small values (computed and verified in `src/huang_hurwitz/dual_tree.py`):

| \(m\) | old bound (\(m+1\)) | exact paths \(\sum_r P_{m,r}\) | Cayley lower bound | exact trees \(\sum_r N_{m,r}\) | per-\(r\) tree counts |
|---:|---:|---:|---:|---:|---|
| 1 | 2 | 2 | 2 | 2 | 1, 1 |
| 2 | 3 | 20 | 24 | 28 | 6, 16, 6 |
| 3 | 4 | 200 | 720 | 820 | 51, 359, 359, 51 |

---

## 4. Theorem D: All-\(m\) individual-neck orbit classification for \(D_{m,r}\)

Previously, `geometric_decomposition.py` verified the individual-neck orbit
count \((m+1)^2-2\) only for \(m\le6\). Here we prove it for **all** \(m\ge1\).

For \(m\ge1\), \(0\le r\le m\), and \(1\le e\le 2m-1\), let \(Y_{m,r,e}\) be
the \(e\)-th native interface in \(D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r}\),
separating the prefix \(L_{m,r,e}\) of length \(e\) from the suffix
\(R_{m,r,e}\) of length \(2m-e\).

### 4.1. Exact linear functionals

For any side of type \((n,s)\), define:
\[
w(n,s)=\frac{n+2s}{10},
\qquad
f(n,s)=8s-n.
\]
Their values on the four W-blocks are:

| block | \((n,s)\) | \(w=(n+2s)/10\) | \(f=8s-n\) |
|---|---|---:|---:|
| \(W_1\) | \((4,3)\) | 1 | \(+20\) |
| \(W_2\) | \((6,2)\) | 1 | \(+10\) |
| \(W_3\) | \((16,2)\) | 2 | \(0\) |
| \(W_4\) | \((18,1)\) | 2 | \(-10\) |

Notice \(w(L)+w(R)=3m\) and \(f(L)+f(R)=10m\) for every cut.

### 4.2. Classification of left and right sides

Partition the cuts into:

- **Left-pure** (\(1\le e\le m\)): \(L=W_1^{a_1}W_2^{a_2}\) with
  \(a_1=\min(e,m-r)\), \(a_2=e-a_1\ge0\);
  \(R=W_1^{m-r-a_1}W_2^{r-a_2}W_3^rW_4^{m-r}\) (note that
  \((m-r-a_1)+(r-a_2)=m-e\)).
  Here:
  \[
  w(L)=e\le m,
  \qquad
  w(R)=3m-e\ge 2m,
  \qquad
  f(L)=20a_1+10a_2\ge10.
  \]
- **Right-pure** (\(m<e\le 2m-1\)):
  \(L=W_1^{m-r}W_2^rW_3^{a_3'}W_4^{a_4'}\) with \(a_3'=\min(e-m,r)\) and
  \(a_4'=(e-m)-a_3'\ge0\); \(R=W_3^{a_3}W_4^{a_4}\) with
  \(a_4=\min(2m-e,m-r)\) and \(a_3=2m-e-a_4\ge0\).
  Here:
  \[
  w(L)=2e-m\ge m+2,
  \qquad
  w(R)=4m-2e\le 2m-2,
  \qquad
  f(L)=10m+10a_4\ge10m,
  \qquad
  f(R)=-10a_4\le0.
  \]

### 4.3. Proof of the exact collision structure

**Theorem D.** *For every \(m\ge1\), two native neck occurrences
\((r_1,e_1)\) and \((r_2,e_2)\) in the \(D_{m,r}\) family lie in the same
\(\operatorname{Diff}(X_m)\)-orbit if and only if they have the same
unordered capped-side \((n,s)\) pair, which holds if and only if one of the
following occurs:*
1. \((r_1,e_1)=(r_2,e_2)\);
2. \(e_1=e_2=j\) for some \(1\le j<m\) and \(r_1,r_2\le m-j\) (both prefixes
   equal \(W_1^j\)); or
3. \(e_1=e_2=2m-j\) for some \(1\le j<m\) and \(r_1,r_2\le m-j\) (both suffixes
   equal \(W_4^j\)).

*Consequently, the \((m+1)(2m-1)\) individual neck occurrences form exactly
\((m+1)^2-2\) orbits under \(\operatorname{Diff}(X_m)\), and each single
system \(\mathcal Y_{m,r}\) contains \(2m-1\) distinct orbits.*

**Proof.**

**Necessity (unordered \((n,s)\) invariant).** Because
\(\sigma(X_m)=-14m\ne0\), every self-diffeomorphism
\(\Psi\in\operatorname{Diff}(X_m)\) is orientation-preserving
(\(\operatorname{Diff}(X_m)=\operatorname{Diff}^+(X_m)\)). Any
\(\Psi\) carrying \(Y_1\) to \(Y_2\) therefore restricts to
orientation-preserving diffeomorphisms between the two complementary
pieces \(P_L,P_R\) (possibly swapped), preserving their Euler
characteristics and signatures. Since \(e(X_S)=e(P_S)-2\) and
\(\sigma(X_S)=\sigma(P_S)\) by Novikov additivity
(\(\sigma(\Sigma_2\times D^2)=0\)), \(\Psi\) preserves the unordered pair
\(\{(e(X_L),\sigma(X_L)),(e(X_R),\sigma(X_R))\}\). For genus two,
\(e(X_S)=n+s-4\) and \(\sigma(X_S)=-(3n+s)/5\) invert linearly to
\[
n=\frac{-e-5\sigma-4}{2},
\qquad
s=\frac{3e+5\sigma+12}{2},
\]
so the unordered pair \(\{(n_L,s_L),(n_R,s_R)\}\) is preserved.

**No orientation-flipped collisions.** Suppose \((n_{L_1},s_{L_1})=(n_{R_2},s_{R_2})\).
- If \(e_1\le m\) and \(e_2\le m\): \(w(L_1)\le m<2m\le w(R_2)\), contradiction.
- If \(e_1\le m\) and \(e_2>m\): \(f(L_1)\ge10>0\ge f(R_2)\), contradiction.
- If \(e_1>m\) and \(e_2\le m\): \(f(L_1)\ge10m\), while
  \(f(R_2)=10m-f(L_2)\le10m-10<10m\), contradiction (since \(f(L_2)\ge10\) for \(1\le e_2\le m\)).
- If \(e_1>m\) and \(e_2>m\): \(f(L_1)\ge10m>0\ge f(R_2)\), contradiction.

Thus any collision preserves left/right orientation:
\((n_{L_1},s_{L_1})=(n_{L_2},s_{L_2})\) and
\((n_{R_1},s_{R_1})=(n_{R_2},s_{R_2})\).

**Same-orientation collisions.** Since \(w(L)\le m\) for \(e\le m\) and
\(w(L)\ge m+2\) for \(e>m\), both cuts are in the same class.

- *Both left-pure (\(e_1,e_2\le m\)):* \(w(L_i)=e_i\) gives \(e_1=e_2=e\).
  Then \(f(L_i)=10e+10a_{1,i}\) gives \(a_{1,1}=a_{1,2}\). Since
  \(a_{1,i}=\min(e,m-r_i)\):
  - if \(a_1<e\), then \(m-r_1=a_1=m-r_2\), so \(r_1=r_2\) (case 1);
  - if \(a_1=e\), then \(r_1,r_2\le m-e\) (case 1 if \(e=m\), case 2 if \(e<m\)).

- *Both right-pure (\(e_1,e_2>m\)):* \(w(R_i)=4m-2e_i\) gives \(e_1=e_2=e\).
  Then \(f(R_i)=-10a_{4,i}\) gives \(a_{4,1}=a_{4,2}\). Since
  \(a_{4,i}=\min(2m-e,m-r_i)\):
  - if \(a_4<2m-e\), then \(m-r_1=a_4=m-r_2\), so \(r_1=r_2\) (case 1);
  - if \(a_4=2m-e\), then \(j=2m-e\in[1,m-1]\) and \(r_1,r_2\le m-j\) (case 3).

**Sufficiency.** In cases 2 and 3, the matching side is identically \(W_1^j\)
or \(W_4^j\), and the complementary side has identical \((k,n,s)\) invariants
\((2m-j,\,22m-n_{\text{match}},\,4m-s_{\text{match}})\). By the arbitrary
literal W-block classification theorem, the complementary sides are
pure-Hurwitz equivalent in \(\Gamma_2^1\) without moving any factor across
the cut. Realizing those moves inside the disk on the complementary side of
the separating circle yields a section-preserving fibration isomorphism
carrying one neck to the other.

**Counting.** Case 2 identifies \(m-j+1\) occurrences into \(1\) orbit for
each \(1\le j<m\) (saving \(m-j\) each); case 3 does the same independently.
Since \(j\le m-1<m+1\le 2m-j\), the two families are disjoint. The total
number of orbits is therefore
\[
(m+1)(2m-1)-2\sum_{j=1}^{m-1}(m-j)
=
(2m^2+m-1)-m(m-1)
=
(m+1)^2-2.
\]
Finally, every collision has \(e_1=e_2\), so within any single system
\(\mathcal Y_{m,r}\) all \(2m-1\) necks lie in distinct orbits. \(\square\)
