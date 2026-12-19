# The equal-cardinality embedded-system invariant for the W family

Status: ordinary geometric proof complete under the source-locked W-block
setup. This report proves a lower bound for the displayed complete systems;
it does not classify every decomposition of the fibration.

## 1. Putting all systems in one fixed fibration

For \(m\ge1\) and \(0\le r\le m\), recall

\[
D_{m,r}
=W_1^{m-r}W_2^rW_3^rW_4^{m-r}.
\]

Each word is a concatenation of exactly \(2m\) positive
\(t_\delta\)-factorizations. Its literal block boundaries therefore give an
iterated fiber-sum presentation and a simultaneous splitting system
\(\mathcal Y^{\mathrm{native}}_{m,r}\) with:

\[
2m\ \text{capped terminal pieces},\qquad
2m-1\ \text{connected interfaces}. \tag{1.1}
\]

All four block fibrations are fiber-sum indecomposable by
`02_W_blocks.md`, so every \(\mathcal Y^{\mathrm{native}}_{m,r}\) is
complete.

By `03_same_fibration_proof.md`, the \(D_{m,r}\) are pure-Hurwitz
equivalent in \(\Gamma_2^1\). Choose, for every \(r\), a
section-preserving fibration isomorphism

\[
\Phi_{m,r}:(X_{m,r},f_{m,r},S_{m,r})
\longrightarrow (X_m,f_m,S_m)
\]

to one fixed representative. Define

\[
\mathcal Y_{m,r}
=\Phi_{m,r}\bigl(\mathcal Y^{\mathrm{native}}_{m,r}\bigr)
\subset X_m. \tag{1.2}
\]

This is enough to realize all systems in one total space. Systems belonging
to different values of \(r\) are not asserted to be mutually disjoint.

## 2. An intrinsic complement invariant

Let \(\mathcal Y\) be any complete genus-\(g\) fiber-sum splitting system
in a closed oriented \(4\)-manifold \(X\). Let \(P_v\) range over the
closures of the connected components of

\[
X\setminus\bigcup_{Y\in\mathcal Y}Y,
\]

and put

\[
d_v=b_0(\partial P_v).
\]

Define the unordered multiset

\[
\boxed{
\mathcal E_g(\mathcal Y)
=
\left\{
e(P_v)+d_v(2-2g)
\right\}_v.
} \tag{2.1}
\]

This definition uses only the embedded pair
\((X,\bigcup\mathcal Y)\): the complement components, their Euler
characteristics, and their numbers of boundary components are intrinsic.
No product marking of a neck and no chosen extension over a cap enters
(2.1).

The name *cut-and-cap invariant* is explanatory. Capping each boundary
component of \(P_v\) by \(\Sigma_g\times D^2\) gives the corresponding
closed summand \(X_v\), and additivity of Euler characteristic gives

\[
e(X_v)=e(P_v)+d_v e(\Sigma_g)
=e(P_v)+d_v(2-2g). \tag{2.2}
\]

For genus two this specializes to

\[
\mathcal E_2(\mathcal Y)
=
\{\,e(P_v)-2d_v\,\}_v. \tag{2.3}
\]

## 3. Invariance under arbitrary ambient diffeomorphisms

Suppose a self-diffeomorphism \(\Psi:X\to X\) carries the embedded union
\(\bigcup\mathcal Y\) onto \(\bigcup\mathcal Y'\). Then \(\Psi\) induces a
bijection between complement components and restricts to diffeomorphisms
of their closures. It therefore preserves both \(e(P_v)\) and
\(b_0(\partial P_v)\), up to permutation. Hence

\[
\mathcal E_g(\mathcal Y)=\mathcal E_g(\mathcal Y'). \tag{3.1}
\]

This proof does not require \(\Psi\) to preserve the fibration, section,
decomposition graph, coorientations, or gluing coordinates. It actually
works for orientation-reversing diffeomorphisms as well; the theorem below
only quotients by \(\operatorname{Diff}^+(X_m)\).

## 4. Evaluation on the W systems

The four capped block total spaces have Euler characteristics

\[
e(W_1)=3,\qquad e(W_2)=4,\qquad
e(W_3)=14,\qquad e(W_4)=15.
\]

Equation (2.2) therefore gives

\[
\boxed{
\mathcal E_2(\mathcal Y_{m,r})
=
\{\,3^{\,m-r},\,4^r,\,14^r,\,15^{\,m-r}\,\}.
} \tag{4.1}
\]

Here exponents denote multiplicities. The multiplicity of \(4\) is exactly
\(r\). Thus equality of the ambient invariant forces equality of \(r\).

Notice why this is stronger than the Auroux competitor relevant to the
broad theorem: every W system has the same \(2m-1\) interface components,
so component count provides no separation.

## 5. Small example

For \(m=2\):

| \(r\) | displayed terminal blocks | \(\mathcal E_2\) |
|---:|---|---|
| \(0\) | \(W_1^2W_4^2\) | \(\{3,3,15,15\}\) |
| \(1\) | \(W_1W_2W_3W_4\) | \(\{3,4,14,15\}\) |
| \(2\) | \(W_2^2W_3^2\) | \(\{4,4,14,14\}\) |

These are three complete decompositions of the same sectioned fibration.
No ambient self-diffeomorphism of the underlying total space carries one
complete splitting system to another.

## 6. Exact W-family theorem

**Theorem.** For every \(m\ge1\), one fixed sectioned genus-two Lefschetz
fibration

\[
(X_m,f_m,S_m)
\]

contains at least \(m+1\) pairwise
\(\operatorname{Diff}^+(X_m)\)-inequivalent complete fiber-sum splitting
systems into fiber-sum-indecomposable fibrations. All displayed systems
have exactly \(2m\) terminal pieces and \(2m-1\) interfaces.

**Proof.** Existence in one fixed fibration is (1.2), completeness follows
from the indecomposability of the four W-blocks, and pairwise ambient
inequivalence follows from (3.1), (4.1), and the multiplicity of \(4\).
\(\square\)

## 7. Scope and auxiliary total-space properties

The total space \(X_m\) satisfies the following standard properties for every
\(m\ge1\):

- **Orientation rigidity (\(\operatorname{Diff}(X_m)=\operatorname{Diff}^+(X_m)\)):**
  the signature is \(\sigma(X_m)=-14m\ne0\). Because an orientation-reversing
  diffeomorphism negates the signature, every self-diffeomorphism of \(X_m\)
  is orientation-preserving.
- **Simple connectivity (\(\pi_1(X_m)=1\)):** because \((X_m,f_m,S_m)\) is a
  closed Lefschetz fibration over \(S^2\) admitting a section \(S_m\), the
  inclusion of a regular fiber \(F\hookrightarrow X_m\) induces a surjection
  \(\pi_1(F)\twoheadrightarrow\pi_1(X_m)\) whose kernel is normally generated
  by the vanishing cycles of \(D_{m,0}=W_1^mW_4^m\) (Gompf--Stipsicz,
  Proposition 8.1.9). Since \(D_{m,0}\) contains a copy of \(W_4\) and
  \(\pi_1(X_{W_4})=1\) (so the vanishing cycles of \(W_4\) already normally
  generate \(\pi_1(F)\)), it follows immediately that \(\pi_1(X_m)=1\).
- **Symplectic Kodaira dimension (\(\kappa(X_m)=2\)):** as a fiber sum of
  \(2m\ge2\) nontrivial relatively minimal genus-two Lefschetz fibrations,
  \(X_m\) is symplectically minimal by Usher's theorem. Using
  \(e(X_m)=26m-4\), \(\sigma(X_m)=-14m\), and \(b_1(X_m)=0\), we obtain
  \(c_1^2(X_m)=2e(X_m)+3\sigma(X_m)=10m-8>0\) and
  \(b_2^+(X_m)=(e(X_m)+\sigma(X_m)-2)/2=6m-3\ge3\), so \(\kappa(X_m)=2\)
  (general type).

The theorem establishes a lower bound for a specified family of displayed
systems. It does not prove:

- that these are all complete decompositions of \(X_m\);
- uniqueness of the four capped summands as abstract fibrations;
- classification of individual splitting hypersurfaces;
- inequivalence up to isotopy rather than ambient diffeomorphism; or
- novelty of the equal-cardinality refinement.

The section is needed to state the strongest same-fibration result furnished
by the \(\Gamma_2^1\) calculation. The ambient invariant itself forgets the
section completely.

For a strictly stronger refinement replacing the multiset \(\mathcal E_2\)
by the full vertex-weighted dual tree, yielding exponential and
same-summand-profile lower bounds on \(d_{\mathrm{emb}}(X_m,f_m,S_m)\),
together with the all-\(m\) proof of the individual-neck orbit
classification, see
[dual-tree exponential nonuniqueness](06_dual_tree_exponential_nonuniqueness.md).
