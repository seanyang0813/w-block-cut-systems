# Controlled frontier: gluings by the full known subgroup S

**Superseded proposal:** the two-block recognition and closed canonical
classification now have the ordinary proof in
[the full-S report](MATSUMOTO_FULL_CLOSED_CLASSIFICATION.md). The subsequent
[positive capping-kernel theorem](MATSUMOTO_CAPPING_KERNEL_STABILIZER.md)
also proves the upgrade to the specified two-labelled-section BRAID
family; the earlier noncentral kernel control is a stabilizer, not a
counterexample to that upgrade. Arbitrary factorwise lifts or sections
are not classified. This proposal is retained as a historical pre-proof
gate record, not the current frontier.

Date: 2026-10-20. The research status below is historical. The
[F(b,c,d) theorem](MATSUMOTO_THREE_GENERATOR_CLASSIFICATION.md) was the
complete family result at drafting; the later full-S and braid-lift
theorems above supersede that boundary.

The natural next domain is the already proved subgroup

$$ S=\langle a,b,c,d,j\mid j^2=1,
       [j,a]=[j,b]=[j,c]=[a,d]=1\rangle=\langle H,d\rangle. $$

This uses all original Matsumoto factor maps and the same extra separating
twist. It does not add new curve encodings or initiate neighboring searches.
The useful question is whether its gluing double cosets and monodromy groups
have one complete structural description, rather than separate word examples.

## What is already available

The new relative-support proof applies to every u in S outside H. Thus
any relevant ambient conjugator preserves O_d; no new normalizer word ball
is needed. On the locus where the **natural** map H*H->K(u) is injective,
the earlier common-inner alignment and full normalizer calculation give
the conditional closed-group criterion

$$ FF^u\sim_{H,\mathrm{conj}}FF^v
       \iff v\in H\alpha^q(u^{\pm1})H\quad\text{for some }q\in\mathbb Z,
       \qquad \alpha=\operatorname{Ad}_{t_3}. $$

This deduction requires the natural free-product hypothesis for both u,v.
An abstract guess about a group type is not enough to recover its embedded
H factors. It is not yet a classification for all S inputs.

## The first obstruction to reusing the existing core argument

In L=F(b,c)*(Z_a x F(d0,d1)), the previous proof kills a and uses a
rank-five core in E=F(b,c,d0,d1). This projection need not retain a
general S conjugator. For example

$$ u=d b a b^{-1}d^{-1} $$

has a nontrivial five-syllable normal form outside H, but maps to the
identity in E. That exact normal form was checked with the existing
engine. The old rank-five Q argument cannot be applied unchanged.
This is a verified limitation of that proof method, not a counterexample
to a proposed classification or evidence of inequivalence.

## Next proof gate

Analyze K(u) using the full graph-of-groups decomposition, retaining the
kernel lost by that projection. A useful regrouping is

$$ S=H*_{\langle a,j\rangle}
       \bigl(\langle a\rangle\times(\langle j\mid j^2=1\rangle*\langle d\rangle)\bigr). $$

The two presentations are mutually inverse on the named generators.
Determine the complete two-block generated group, its involution classes,
and whether it has additional relations beyond the visible H intersection.
Only after that recognition gate should H double cosets be normalized.
Conjugacy inside S alone still does not decide ambient conjugacy in Gamma_2.

## Boundary and stopping discipline

Closed normal forms kill j^2 and [j,c]; the latter is noncentral in raw
B6. They must not silently normalize the boundary-sensitive conjugators.
Even a successful closed S classification needs a separate audit of the
specified sectioned lifts. The F(b,c,d) theorem avoids this problem by an
explicit raw positive algorithm and verified raw alpha actions.

Stop or narrow this beam if it reveals genuinely new monodromy types
without intrinsic factor recovery, or if only a tautological double-coset
reformulation remains without a constructive decision. Preserve those
negative boundaries and the completed three-generator theorem. No total-
space, arbitrary embedded-neck or novelty conclusion is presently claimed.
