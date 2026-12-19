# A full-monodromy two-Matsumoto block and uniform gluing absorption

Date: 2026-10-21. Status: ordinary proof with exact raw braid controls
(`exact_external`); specialist review outstanding. Neither the infinite
stabilization theorem nor its geometric interpretation is formalized
in Lean. The generation replay is not an elementary-Hurwitz certificate.
No novelty claim or publication-snapshot update is made.

## 1. The exact short generation argument

Use the source-locked eight-factor Matsumoto tuple

$$F=(B_0,B_1,B_2,c)^2,\quad
B_0=(1234)5(1234)^{-1},\quad B_1=(1123)4(1123)^{-1},$$
$$B_2=(2112)3(2112)^{-1},\quad c=(21)^6,\quad
z=(12345)^6,\quad g=12,\quad P=F F^g.$$

Conjugation is $F^h=hFh^{-1}$, factorwise. Products are evaluated
in the displayed order. In actual $B_6$, $\operatorname{prod}(F)=z$
and $\operatorname{prod}(P)=z^2$. Write

$$A=B_0,\ B=B_1,\ C=B_2,\ D=gAg^{-1},\ E=gBg^{-1}.$$

Four literal Artin identities give

$$\boxed{
\sigma_1=D^{-1}AD,\quad \sigma_2=E^{-1}BE,\quad
\sigma_4=ECE^{-1},\quad \sigma_5=DBD^{-1}.}\tag{1}$$

Then the source definition of $C$ gives the fifth:

$$\sigma_3=(\sigma_2\sigma_1^2\sigma_2)^{-1}
C(\sigma_2\sigma_1^2\sigma_2).\tag{2}$$

All five equalities independently replay in the faithful Artin action
on the rank-six free group. Thus the FIVE actual factors $A,B,C,D,E$
already generate $B_6$, and

$$\boxed{\langle\text{factors of }P\rangle=B_6.}\tag{3}$$

This is a source-word generation proof, not an inference from the
720-element branch-permutation image, homology, or a universal
one-relator quotient. After closed capping its image is the full
genus-two mapping class group. With both cap centers retained its
image is the whole specified braid image $B_6/\langle z\rangle$.
It is NOT the entire pointwise two-boundary mapping class group.

## 2. Uniform absorption theorem

**Theorem.** Let $Q$ be any finite factor tuple in $B_6$ with CENTRAL
product. For every $h\in B_6$,

$$\boxed{P Q^h\sim_H P Q.}\tag{4}$$

The equivalence uses only elementary Hurwitz moves, with no primitive
global-conjugation operation. Consequently, for every $r\ge0$ and
arbitrary $h_1,\ldots,h_r\in B_6$,

$$\boxed{P F^{h_1}\cdots F^{h_r}\sim_H P F^r.}\tag{5}$$

The same statement holds with any fixed list of central-product
blocks $Q_i$ in place of the copies of $F$: it removes their gluing
conjugations, not their internal factorization differences.

### Proof

For a tuple $R$ of central product and a factor $x$ of $R$, elementary
Hurwitz moves give $R\sim_H R^{x^{\pm1}}$: cyclically bring $x$
to the front, sweep it right and back left, and undo the rotation.
Centrality makes the returning $x$ unchanged. Expressing $h$ as a
word in the factors shows $R\sim_H R^h$ for every $h$ in its
factor-generated subgroup. This is the standard central-factor lemma.

By (3) it applies to $P$ for every braid $h$. It also applies to
$PQ$, whose product is central and whose factors still generate
$B_6$. Hence

$$P Q^h\sim_H P^h Q^h=(P Q)^h\sim_H P Q.$$

The first step acts only on $P$; the last is a pure-Hurwitz realization
of the opposite conjugation on the whole tuple, not permission to add
a global-conjugation move. This proves (4). Normalize the blocks from
left to right. Each already normalized prefix begins with $P$, has
central product and still generates $B_6$, so the same argument removes
the next $h_i$. Induction proves (5).

Centrality of $Q$ is essential: otherwise its product may change under
conjugation, and a pure-Hurwitz equivalence cannot assert (4).

## 3. A deterministic constructive procedure

The five expressions (1)--(2) expand any signed standard braid word
into the factors at the fixed zero-based $P$ positions $(0,1,2,8,9)$.
Free cancellation is used only on words, not as a substitute for
braid-group equality.

For a prefix of length $N$ and a selected factor at position $i$,
the compiler rotates left $i$ times, sweeps forward through positions
$0,\ldots,N-2$, sweeps back through $N-2,\ldots,0$, and undoes
the rotations. This takes $2(i+1)(N-1)$ moves and realizes conjugation
by that factor. Reverse and invert the operations for its inverse.

To strip a leftmost signed factor $x$ from a conjugator $xw$ of the
next block, perform this transport on the prefix by $x$ and then on
the whole prefix-plus-block by $x^{-1}$. The endpoint restores the
prefix exactly and changes $Q^{xw}$ to $Q^w$. Repeat. For (5), the
prefix lengths are $16,24,32,\ldots$. This is a deterministic compiler,
not a reachability search. Its list of positions is explicitly NOT
advertised as a standalone move certificate.

## 4. What is stronger than the earlier stabilization result

The [earlier report](MATSUMOTO_FRESH_AUDIT_AND_FOLLOWUP.md) already
proved that $R=F^{(12345)^2}$ contains the separating twist
$d=(43)^6$ and absorbs the PARTICULAR power-twist family
$W_n=F F^{d^n}$:

$$W_n R\sim_H F^2R.$$

It also already proved noncancellation and infinitely many
fiber-preserving neck and prime-system orbits. Those are NOT newly
discovered consequences of the present calculation. One tailored
Matsumoto summand already suffices for that power family; (5) is
not an improvement in its stabilization count.

The advance here is UNIFORM absorption of arbitrary braid-model
gluing words using the explicit two-Matsumoto $P$. Two summands are
minimal for this uniform property within Matsumoto-block stabilizers:
a single $F$ cannot absorb $h=12$ with $Q=F$, since $F^2$ has
proper monodromy $\widetilde H$ whereas $F F^{12}$ has monodromy
$B_6$. The same argument applies to any conjugate single summand.
This is not minimality among all positive genus-two factorizations.

There is a concrete reason the older two-block $C_0=FR$ was not
already universal. In the ordered homology basis $(a_1,b_1,a_2,b_2)$,
the Matsumoto vanishing lattice has columns

$$L=((1,0,1,0),(0,1,0,1)).$$

For $g=12$, the other two columns are $(0,-1,1,0)$ and $(1,1,0,1)$;
the four-column determinant is $1$. For $q=(12345)^2$ they are
$(-2,0,1,0)$ and $(0,-1,0,0)$, with determinant $3$.
The older lattice is $a_1-a_2=0\pmod3$ and is not preserved by
$\sigma_1$: it takes $(0,1,0,1)$ to $(1,1,0,1)$.
Indeed $C_0F$ has total fundamental group $\mathbb Z/3$, whereas
$C_0F^{\sigma_1}$ has trivial fundamental group. These claims use
the known ABELIAN Matsumoto fiber quotient before using homology;
homology is not generally a complete fundamental-group invariant.
So the older stabilizer cannot absorb even that gluing. Both its
branch image and the new one's are $S_6$; that finite quotient alone
misses the distinction.

## 5. Geometry and the remaining recognition obstruction

Under the source-locked cover $B_6\hookrightarrow\Gamma_2^2$,
$z=t_{\delta_+}t_{\delta_-}$. Equation (5) therefore gives the
SAME oriented genus-two fibration with two individually preserved
sections, of squares $-(r+2)$, for all its displayed gluing lists.
Its type is $(6r+12,2r+4)$ and its boundary product is $z^{r+2}$.
This section-preserving conclusion comes from actual raw Hurwitz
equivalence, not just equality after forgetting the marks.

For example $P W_n\sim_H P F^2$ for every integer $n$, but the
earlier one-summand result is more economical for that particular
family. The [cyclic-tail follow-up](MATSUMOTO_CYCLIC_NECK_STABILIZATION.md)
uses a tailored summand instead to improve the fundamental group
of those earlier cut-system examples.

No claim is made for arbitrary gluings in the FULL two-boundary
mapping class group, which is larger than the braid image, or that
one $P$ identifies arbitrary different factorizations of the same type.
Nor need the isomorphisms preserve the original native cut systems.

The original closed block-recognition argument also has a precise
limitation here. The new joined group is $\Gamma_2$, and the
centralizer of its elliptic $J$ is the larger normalizer $M$, not
the factor group $H$; $M/H\cong SL(2,\mathbb Z)$. Thus the old
rule recovering endpoint $H$'s as involution centralizers cannot
be extended unchanged. Full monodromy does not classify a Hurwitz
tuple or recover its chosen pair of fiber-sum blocks.

## 6. Sources, replay and evidence boundary

The central-factor mechanism is standard: Denis Auroux,
[A stable classification of Lefschetz fibrations](https://people.math.harvard.edu/~auroux/papers/stabslf.pdf),
Lemma 6(b)--(c). The inspected author PDF is
`papers/auroux_2005_stable_classification.pdf`, SHA-256
`d522ee6baf013d1917dd55986618227527bca9eb83a796f9938fad828e9f03d2`.
Pages 4--5 were rendered and read. Auroux's conjugation notation is
the opposite of ours; replacing $h$ by $h^{-1}$ leaves the universal
statement unchanged, while the compiler uses our fixed convention.
The source-word input remains Korkmaz's algebraic definitions, not
an interpretation of a figure. The literature already treats
twisted Matsumoto self-sums as $X(2,f)$; see
[Akhmedov--Monden, Section 3](https://arxiv.org/html/1509.01853v3#S3).
No smooth total-space identification is inferred from that comparison.

The full-generation and uniform-absorption proofs do not depend on
the older $W_n$ classification or the marked-centralizer structure
theorems. The infinite-neck follow-up DOES use the retained $W_n$
classification as an ordinary source-dependent input.

The separate [three-block ambient prime-cut theorem](MATSUMOTO_INFINITE_AMBIENT_PRIME_CUTS.md)
needs NEITHER that classification NOR this report's full-generation
theorem. Its one conjugate Matsumoto block already contains the
particular conjugator $4$, and its ambient obstruction uses actual
cut-piece groups rather than fibration-only capped-side data.

```bash
make matsumoto-full-monodromy
uv run pytest -q tests/test_matsumoto_full_monodromy.py
```

The 14,053-byte generation artifact
`search/matsumoto_full_monodromy.json` has six ordered registered
operations, each with exact position, input, output and checker result.
SHA-256: `588576b2b16b0e8d9e8590fb7b98d203492d0915cfb94e8023d8cc1c7442b82e`.
Its independent standard-library checker evaluates raw braids on
the full rank-six free group, importing neither the producer nor
the project model nor flipper. It rejects malformed replay data.

Two deterministic faithful-Artin diagnostics absorb $\sigma_1$ and
$\sigma_1^{-1}$ into $P$: each checks all 1,444 adjacent moves,
every local AND whole ordered product, and the exact endpoint.
These reproducible probes are not saved standalone Hurwitz logs.
The final 86 tests cover signed compilation, longer prefixes,
malformed operations/coordinates/scope, and these raw diagnostics.
The post-change broad checkpoint is terminal success: 2,145 Python
tests in 1,152.79 seconds; all 57 selected non-search artifact and
certificate targets, including the new generation/probes; and the
3,017-job Lean build. These 86 new tests are INCLUDED in that total.
Historical extension-artifact regeneration does not restore its
withdrawn geometry. None of these finite controls formally proves
the infinite family or geometry.
