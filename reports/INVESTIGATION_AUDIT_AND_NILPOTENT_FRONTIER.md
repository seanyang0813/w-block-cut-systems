# Investigation audit and the zero profile Matsumoto tower

Date: 2026-10-20. Scope: the Huang, W-block and Matsumoto investigation in
this repository. The new statements below are `exact_external`: ordinary
proofs using the explicitly retained source inputs. They are not Lean
theorems. Novelty remains unconfirmed (`conjecture`).

Subsequent same-day results: the
[equal-nonzero-profile proof](MATSUMOTO_EQUAL_NONZERO_PROFILE.md) now gives
an explicit counterexample to sufficiency of a nonzero polynomial profile.
The [closed graph-product theorem](MATSUMOTO_GRAPH_PRODUCT_STRUCTURE.md)
also supplies the exact containing subgroup and a mathematical word normal
form. The broader arbitrary equal-profile classification remains open;
read the frontier statements below with these advances in mind.

The normal form is now implemented and calibrated, and the
[all-word subgroup theorem](MATSUMOTO_ALL_WORD_SUBGROUP_TYPES.md) classifies
the generated monodromy groups for every b,d word into three abstract types.
The subsequent [all-word audit](MATSUMOTO_WORD_CLASSIFICATION_AUDIT.md)
supplies the additional ambient-normalizer proof and classifies every b,d
input by its reduced middle up to inversion. Frontier statements below
retain their original checkpoint scope; general Torelli conjugators outside
this b,d family are not classified by that sharpening.

Marked-source follow-up (2026-10-21): the
[constructive marked/raw normal form](MATSUMOTO_MARKED_NORMAL_FORM.md),
[non-finite-presentability calculation](MATSUMOTO_MARKED_FINITENESS.md)
and [ambient virtual-centralizer recognition](MATSUMOTO_AMBIENT_COMMENSURATOR.md)
now supply further structural answers. They retain both cap centers
and framing where appropriate. None promotes the truncated-image
collisions below to equivalence, recovers arbitrary factor blocks
from joins, or resolves the withdrawn total-space extension.

The worthwhile improvement is a higher-degree detector for **equal zero
Mess profiles**. It gives an exactly classified family with sixteen
positive twists, even though every member beyond the first level has the
same full degree-one generated Torelli image. It also shows why no fixed
nilpotent monodromy truncation can classify all members of this small
factorization family.

For nonzero \(n\), the hierarchy is:

| Family | Ordinary Mess image of the generated Torelli subgroup | First nonzero projected tensor degree | Integer content there |
|---|---|---:|---:|
| \(FF\) | \(\mathbb Z[O_c]\) | none | 0 |
| \(Q_{1,n}\) | \(\mathbb Z[O_c]\oplus nI(O_d)\) | 1 | \(|n|\) |
| \(Q_{2,n}\) | \(\mathbb Z[O_c]\) | 2 | \(|n|\) |
| \(Q_{k,n}\), \(k\ge3\) | \(\mathbb Z[O_c]\) | \(k\) | \(|n|\) |

## 1. Audit of the principal investigation branches

| Branch | Current mathematical boundary | Action |
|---|---|---|
| Huang equivalence paths and shortest paths | Exact replay and bounded geodesic claims remain conditional on the figure-to-curve inputs; a search does not discharge that gate | Keep the encoding gate visible; no more blind path searches |
| W-block transport and literal-word classification | The central/equal-product transport proof and `(k,n,s)` classification survive | Retain the conceptual proof and independent certificates |
| Broad ambient cut-system unboundedness | Already implied by the published Auroux two-versus-three block relation, as recorded in the [stabilization verdict](stabilization_audit/09_verdict.md) | Stop treating the broad unboundedness statement as a novelty target |
| Equal-cardinality W systems | Their complement Euler multisets distinguish the displayed complete systems under arbitrary ambient diffeomorphisms | A valid structured refinement; not an exhaustive prime-decomposition theorem |
| Individual W necks | The relative-sidewise proof must match full `(k,n,s)`, including the boundary exponent | Preserve the audited relative cap/lift hypotheses |
| Matsumoto normalizer | The closed normalizer and untwisted Torelli orbit have structural answers | Stop expanding normalizer word balls |
| Original Matsumoto exponent theorem | The exact intersection, mod-two profile and content argument survives under its source inputs | Use it as a base theorem, not as evidence for a total-space diffeomorphism |
| Laurent profile extension | The normalizer law controls the polynomial up to a monomial unit and reciprocity; arbitrary equal-polynomial words are unclassified | Pursue the zero-profile gap below |
| Point pushes and pointed lifts | Forgetting points can erase their effect; pointed stabilizer questions and ambient neck questions are different | Do not transfer a pointed nonmembership result into an unmarked geometric claim |
| Barbell extension and original total spaces | The proper-disk step failed; the larger extension and unstabilized diffeomorphism questions remain open | No repair by collar straightening, outside support, or numerical framing cancellation |
| Park comparison | Matching geography does not identify the blocks; the `(16,2)` candidates already have different fundamental groups and six curve encodings remain figure inputs | Source-coordinate work only if it supplies a specific geometric payoff |

This is an audit of claim dependencies and current proof opportunities, not
a declaration that every old figure or imported theorem has been independently
formalized. In particular, passing historical extension-artifact tests does
not restore the failed extension. The detailed source conventions remain in
[the specification](../docs/MATHEMATICAL_SPEC.md) and the
[source ledger](../matsumoto-genus2-classification/docs/SOURCE_LEDGER.md).

## 2. The next theorem

Retain the source-locked words

\[
F=(B_0,B_1,B_2,c)^2,\quad H=\langle B_0,B_1,B_2,c\rangle,
\quad d=(43)^6,\quad b=B_2,\quad e=bdb^{-1}.
\]

Here \(c=(21)^6\), \(B_0=(1234)5(1234)^{-1}\),
\(B_1=(1123)4(1123)^{-1}\), and \(B_2=(2112)3(2112)^{-1}\).
Work in the closed oriented genus-two group \(G=\Gamma_2\), and write
\(I=\mathcal I_2\), \(\gamma_jI\) for its lower central series.
Conjugation is \(F^u=uFu^{-1}\) factorwise, and
\([x,y]=xyx^{-1}y^{-1}\).

Define actual **Torelli** commutators by

\[
v_1=d,\qquad v_{k+1}=[v_k,e],\qquad Q_{k,n}=FF^{v_k^n}.
\tag{1}
\]

Both entries in each commutator lie in \(I\). This differs from the earlier
relative commutators \([u,B_2]\), whose second entry is not Torelli.

> **Theorem.** For \(k,\ell\ge1\) and \(m,n\in\mathbb Z\),
> \[
> Q_{k,m}\sim_{H,\mathrm{conj}}Q_{\ell,n}
> \iff (m=n=0)\ \text{or}\ (k=\ell\text{ and }|m|=|n|).
> \tag{2}
> \]
> Equivalence permits all elementary Hurwitz moves and arbitrary
> orientation-preserving simultaneous conjugation in \(G\).

Every member has type \((12,4)\), fundamental group \(\mathbb Z^2\), and
the same individual factor images on integral first homology. For every
\(k\ge2\), \(\mu(v_k)=0\), and the **full** first-degree image of the
generated Torelli subgroup is the same as for \(FF\). Thus this theorem
supplies an explicit family beyond the degree-one polynomial detector.

The proof's critical additional gate is strict lower-central intersection
for \(H\cap I\); a single visible higher commutator would not suffice.

## 3. The base Torelli kernel has an injective abelianization

From the existing sourced subgroup calculation,

\[
H=F(B_0,B_1,B_2)\times\langle J\rangle,\quad J^2=1,
\qquad R=\rho(H)=F(A,B)\times\langle j\rangle,
\]

where \(A=\rho(B_0)=U^2\), \(B=\rho(B_2)=T^2\), and
\(j=\rho(J)=(-I_L,I_{L^\perp})\). Put \(z=B_0B_1B_2\).
The triple \((B_0,B_2,z)\) is another free basis, since
\(B_1=B_0^{-1}zB_2^{-1}\). Moreover \(\rho(z)=j\) and
\(c=z^{-1}J\).

Let \(N=H\cap I\). Projecting \(H\) onto its free factor identifies
\(N\) with the kernel of
\(F(B_0,B_2,z)\to F(A,B)\), which kills \(z\): a word \(w\) in that
kernel has the unique lift \(wJ^{\operatorname{exp}_z(w)\bmod2}\)
in \(N\). The kernel is free on
\(gzg^{-1}\), \(g\in F(B_0,B_2)\), by free-product normal form.
Taking inverses and the displayed lifts proves that

\[
N\text{ is free on }c_g=gcg^{-1},\qquad g\in F(B_0,B_2).
\tag{3}
\]

These elements have distinct splitting labels. In fact
\(\operatorname{Stab}_R(s_c)=\langle j\rangle\): on the rational
decomposition \(L\oplus L^\perp\), the two planes for \(s_c\) are
\(\langle a_1,b_1\rangle\), \(\langle a_2,b_2\rangle\). Projection
of either plane to \(L^\perp\) is an isomorphism. Since \(R\) fixes
\(L^\perp\) pointwise, preserving each plane forces identity on \(L\).
Exchanging them differs from this by \(j\), which exchanges the two
planes. Hence the orbit is indexed exactly by \(F(A,B)\).

Write \(\mathcal A=I_{\mathrm{ab}}=\mathbb Z[\mathscr S]\) for the
Mess lattice, and \(\mathcal B=\mathbb Z[O_c]\). Equation (3) and these
distinct labels show that

\[
N_{\mathrm{ab}}\longrightarrow I_{\mathrm{ab}}
\text{ is an injection with image the direct summand }\mathcal B.
\tag{4}
\]

No arbitrary set of separating curves is being asserted to be a Mess free
basis of \(I\). The free basis in (3) is proved inside \(N\), and (4)
only describes its abelianization map.

## 4. Strictness in every lower-central degree

Here is a useful elementary lemma.

> If \(P\) is free and \(N\le P\) has free abelianization whose map
> into \(P_{\mathrm{ab}}\) is a split injection, then
> \[
> N\cap\gamma_jP=\gamma_jN\qquad(j\ge1).
> \tag{5}
> \]

Choose a homomorphism \(f:P\to N\) whose abelianization is a left inverse
to the inclusion on \(N_{\mathrm{ab}}\). Such a homomorphism exists by
choosing images of a free basis of \(P\). The composite
\(N\hookrightarrow P\xrightarrow{f}N\) acts as identity on abelianization.
The graded Lie ring of a lower central series is generated in degree one,
so the composite acts as identity on every graded piece. Thus the graded
inclusion from \(N\) to \(P\) is injective. Induction on \(j\) proves
(5): an element of \(N\cap\gamma_{j+1}P\) already belongs to
\(\gamma_jN\), and injectivity of the degree-\(j\) map forces its class
to vanish there. The reverse inclusion is automatic.

Only a retraction **on abelianization** is constructed; no group retraction
or geometric retraction is asserted, and no free-factor claim is used.
Apply (5) using Mess freeness and (4):

\[
N\cap\gamma_jI=\gamma_jN\quad\text{for every }j.
\tag{6}
\]

## 5. Higher Magnus tensors of the generated subgroup

For a free group, the degree-\(j\) Magnus term induces a natural map

\[
\lambda_j:\gamma_jI/\gamma_{j+1}I\longrightarrow\mathcal A^{\otimes j}.
\]

One can define it by sending a chosen free generator with abelianization
\(X\) to \(1+X\), expanding its inverse geometrically and retaining the
first possible nonzero degree. This leading term is additive, independent
of the Magnus expansion, and natural under group automorphisms. Conjugation
by \(g\in G\) therefore acts by \(\rho(g)^{\otimes j}\) on its target.
Here \(\rho(g)\) means its induced permutation of the splitting basis of
\(\mathcal A\); the tensor space is not a tensor power of the four-dimensional
surface homology representation.
The classical statements, including the integral leading-tensor embedding,
are given in [Kawazumi, Section 3, equations (3.1)--(3.2)](https://arxiv.org/pdf/math/0505497v3).
Here the free group is the Torelli group, not the fundamental group of the
surface. For its countable free basis the statements extend by finite
support; each word uses only finitely many basis generators.

Let \(p:\mathcal A\to\mathcal A_1=\mathbb Z[\mathscr S_1]\) be projection
onto the profile-\(\{1,1\}\) splitting labels. The common fixed space of
\(R\) is \(L^\perp\), so every possible symplectic normalizer of \(R\)
preserves \(L\), its reduction modulo two, and \(\mathscr S_1\).
It follows that for a subgroup \(K\) with \(\rho(K)=R\),

\[
\Lambda_j(K)=p^{\otimes j}\lambda_j(K\cap\gamma_jI)
\subseteq\mathcal A_1^{\otimes j}
\tag{7}
\]

is transported by a basis permutation whenever \(K\) is conjugated to
another subgroup with the same homology image. In particular the least
degree where (7) is nonzero, and its integer coordinate content there,
are invariant under every relevant global conjugator.

For \(u\in\gamma_kI\), put \(K_n(u)=\langle H,u^nHu^{-n}\rangle\)
and \(w=\lambda_k(u)\). Let \(Q\) be the normal closure in \(K_n(u)\)
of \(a_h=u^nhu^{-n}h^{-1}\), \(h\in H\). Then
\(Q\subseteq\gamma_kI\) and \(K_n(u)=QH\). Using (6), for \(j\le k\),

\[
K_n(u)\cap\gamma_jI=Q\gamma_jN.
\tag{8}
\]

For \(j<k\), the \(Q\) contribution has zero degree-\(j\) term.
The degree-\(j\) image of \(\gamma_jN\) lies in
\(\mathcal B^{\otimes j}\), which the projection kills. At degree
\(k\), the exact equality is

\[
\Lambda_j(K_n(u))=0\ (j<k),\qquad
\Lambda_k(K_n(u))=nD_R(p^{\otimes k}w),
\tag{9}
\]

where \(D_R(z)=\langle z-rz:r\in R\rangle_{\mathbb Z}\). Indeed,
\(\lambda_k(a_h)=n(w-\rho(h)^{\otimes k}w)\). Its normal conjugates
add precisely the \(R\)-span, which equals this difference span; there
are no missing elements by (8). This is the higher-degree analogue of
the original exact Mess-image calculation.

## 6. Primitive witnesses and proof of the classification

Put \(x_j=e_{\rho(b)^j s_d}\). The three labels \(x_0,x_1,x_2\) are
distinct and all have profile \(\{1,1\}\). For example their selected
rational planes have bases
\(\{-a_-,b_2+j a_+\}\), for \(j=0,1,2\); each still contains
\(-a_-\), so none is the orthogonal plane of another.

The leading term of \(v_k\) is the iterated tensor bracket

\[
w_k=[\cdots[[x_0,x_1],x_1],\ldots,x_1]
=\sum_{j=0}^{k-1}(-1)^j\binom{k-1}{j}
 x_1^{\otimes j}\otimes x_0\otimes x_1^{\otimes(k-1-j)}.
\tag{10}
\]

The tensor word \(x_0\otimes x_1^{\otimes(k-1)}\) has coefficient one.
The translate \(\rho(b)^{\otimes k}w_k\) contains only \(x_1,x_2\).
Thus \(w_k-\rho(b)^{\otimes k}w_k\) has a coordinate equal to one.
In particular \(v_k\in\gamma_kI\setminus\gamma_{k+1}I\), and
\(D_R(w_k)\) is nonzero with coordinate content one.

For \(n\ne0\), (9) consequently has first nonzero degree \(k\), and
content \(|n|\) in that degree. Hurwitz equivalence preserves the full
generated subgroup; global conjugation conjugates it. Formula (7) therefore
forces equality of \((k,|n|)\) under equivalence. For \(n=0\), all the
projected groups vanish because the subgroup is \(H\), and the word is
literally \(FF\). Finally conjugation by \(v_k^{-n}\) and a central-product
block exchange realize \(n\leftrightarrow -n\). This proves (2).

For \(k\ge2\), degree one is exactly the old image
\(\mu(K_n(v_k)\cap I)=\mathcal B\) for every \(n\). Thus zero Mess
profiles really contain pairwise inequivalent fibrations, including pairs
with identical full degree-one subgroup images. This does not yet classify
arbitrary words with the same **nonzero** Laurent polynomial.

## 7. What fixed nilpotent monodromy data cannot see

First, for any fixed \(s\ge1\) and \(k\ge s\), the ordered tuple of
images of \(Q_{k,n}\) in \(G/\gamma_sI\) is literally the tuple of
images of \(FF\), for every \(n\). The quotient's Torelli kernel is
nilpotent; the entire ambient quotient need not be a nilpotent or finite
group. These identical truncated tuples still represent infinitely many
actual Hurwitz classes as \(n\ge1\) varies.

There is also a statement about the **surface** fundamental group. Lift
the braid words to \(\Gamma_2^1\) by capping one boundary of the canonical
\(\Sigma_2^2\) braid cover. Let \(\pi=\pi_1(\Sigma_2^1)\cong F_4\),
with basepoint on its boundary, and write

\[
\mathcal J_c=\ker\bigl(\operatorname{Aut}(\pi)
\longrightarrow\operatorname{Aut}(\pi/\gamma_{c+1}\pi)\bigr).
\]

A separating twist lies in \(\mathcal J_2\). In an adapted basis it
conjugates the two generators inside its one-holed torus by their
commutator, and fixes the other handle generators. Its changes therefore
lie in \(\gamma_3\pi\). Both \(d\) and \(e\) have this property.
The Johnson filtration is strongly central:
\([\mathcal J_p,\mathcal J_q]\subseteq\mathcal J_{p+q}\).
See [Satoh, Section 2.4](https://www.math.kyoto-u.ac.jp/preprint/2009/26satoh.pdf).
It also follows directly by composing filtered substitutions whose first
changes raise tensor degree by \(p\) and \(q\). Consequently

\[
v_k\in\mathcal J_{2k}.
\tag{11}
\]

For any prescribed nilpotent class \(c\), choose \(2k\ge c\). Applying
\(\operatorname{Aut}(\pi/\gamma_{c+1}\pi)\) to the lifted factorizations
\(Q_{k,n}\) gives identical factor-by-factor data for every \(n\).
The boundary product is the same \(t_\delta^2\) in all these lifts.
After closing the surface the same conclusion holds in
\(\operatorname{Out}(\pi_1(\Sigma_2)/\gamma_{c+1}\pi_1(\Sigma_2))\).

> **Representation-depth consequence.** No fixed nilpotent class of the
> surface-group monodromy representation suffices to classify these
> genus-two fibrations, even restricted to type \((12,4)\) and
> fundamental group \(\mathbb Z^2\).

The universal integral nilpotent quotients here are infinite groups. The
limitation concerns a fixed nilpotent class, rather than a finite target's
cardinality.

This is not an assertion that the full infinite tower is unfaithful, nor
that (11) is the exact surface Johnson depth of \(v_k\). The Torelli
lower-central degree detected in (10) and the surface Johnson membership
bound (11) are different assertions about different groups.

There is a relevant comparison with
[Baykur--Margalit, Theorem 4.1 and Proposition 3.3](https://margalit.droppages.net/papers/LefschetzTorelli.pdf).
They place whole surface-bundle monodromy groups in deep Johnson terms
for higher fiber genus, and rule out Torelli-valued Lefschetz monodromy in
genus two. Here only the **conjugating maps** are deep. The positive
factorizations still contain nonseparating twists and have homological
monodromy \(R\ne1\). There is no conflict with their nonexistence result.
No claim of priority for the representation-depth consequence is made.

## 8. Geometric scope and the common stabilization

The canonical braid lift supplies two labelled sections of square \(-2\)
for every \(Q_{k,n}\). Necessity in (2) already holds after forgetting
them, and its sign-symmetry proof lifts, so the same classification holds
with those sections. All total-space fundamental groups are \(\mathbb Z^2\):
the fiber quotient for \(F\) is abelian, and a Torelli conjugator preserves
its kernel, as in the previous report. No mutual total-space diffeomorphism
is inferred.

Put \(P=F^{(12345)^2}\) and \(C=FP\). The block \(C\) contains both
\(d\) and \(b\). Every \(v_k\) is a word in those factors, so the
elementary central-product absorption argument gives

\[
Q_{k,n}C\sim_H F^3P\quad\text{for every }k,n.
\tag{12}
\]

Thus the previously fixed type-\((24,8)\) fibration, with two sections
of square \(-4\), also contains the displayed complete prime cut systems
\(F|F^{v_k^n}|F|P\). Their unique \(16+16\) neck has sides distinguished
by homological fixed-space dimensions two and zero. Capping the first side
recovers \(Q_{k,n}\). Taking \(n\ge1\) gives inequivalent systems under
fiber-preserving ambient diffeomorphisms for distinct \((k,n)\).
All four prime summands are Matsumoto fibrations. This remains a displayed
lower bound, not an exhaustive decomposition classification.

For any fixed surface-group nilpotent class, choose a sufficiently large
\(k\). These capped-side nilpotent monodromy tuples then agree, although
the cut systems are inequivalent in that fiber-preserving category.
Arbitrary ambient diffeomorphisms need not preserve those capped fibrations;
the stronger ambient-inequivalence question remains open.

## 9. Finite verification and remaining frontier

```bash
uv run python scripts/generate_matsumoto_nilpotent.py
make matsumoto-nilpotent
uv run pytest tests/test_matsumoto_nilpotent.py
```

The generator directly expands formal free-group words through degree six.
The independent checker uses the closed binomial formula instead, validates
the actual chain-word substitutions and integral homology, and calls flipper
through fresh application code for closed negative controls at degree two.
Both applications share the external flipper library. The symbolic variables
represent Torelli elements with known degree-one Mess labels; they are not
surface-homology generators. The all-degree correspondence is the ordinary
Magnus argument above, not a computer construction of a global Mess basis.

In particular \([d,bdb^{-1}]\) is checked nontrivial in the actual closed
mapping-class quotient and does not commute with the elliptic \(J\), despite
having zero Mess abelianization. This independently corroborates its departure
from the untwisted factorization orbit. Malformed tensor/word/content rows
must fail the checker. No symbolic row is described as a Hurwitz or isotopy
certificate.

The source ledger for the base H calculation is unchanged. The additional
standard input is integer Magnus calculus (Kawazumi Section 3); its finite-rank
statements extend to the countable free Torelli group by finite support.
For surface monodromy only strong centrality of the Johnson filtration is
used (Satoh Section 2.4), not an equality with the IA lower central series.
The strict-intersection lemma, explicit N basis and projected-image equality
are proved here.

This is a better next direction than more Laurent slopes: it handles an
explicit zero-profile family and gives a limitation theorem for finite
nilpotent monodromy data. Equal **nonzero** polynomial cases, arbitrary
ambient neck equivalence and the unstabilized smooth total-space question
remain separate research problems. They have not been resolved by (2).
