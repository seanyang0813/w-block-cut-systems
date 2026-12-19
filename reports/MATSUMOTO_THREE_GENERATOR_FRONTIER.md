# Next structural gate: allowing the separating factor c

**Superseded research proposal:** the relative projection and exact anchor
have now been proved in the
[three-generator classification](MATSUMOTO_THREE_GENERATOR_CLASSIFICATION.md).
The conjecture language below records the pre-proof gates and is retained
as history, not the current theorem boundary. Consult that proof and its
verification record for the completed scope and remaining limitations.

Date: 2026-10-20. Research direction, **not a proved classification**
(`conjecture`). The completed b,d result and its evidence are in
[the all-word audit](MATSUMOTO_WORD_CLASSIFICATION_AUDIT.md). No new
publication export, neighboring search, or novelty claim is proposed here.

## Why this is the next natural question

The proved closed subgroup S contains the actual free subgroup
F(b,c,d)=F(b,c)*<d>. Thus adding c uses the same original Matsumoto
factors and the same exact model, not new curves or geography guesses.
The source action of s=t3 fixes d and acts on A=F(b,c) by conjugation
with (bc)^-1. Consequently a literal-middle classifier that ignores this
action cannot extend unchanged: d b d and

$$ d\,(bc)^{-1}b(bc)\,d $$

are closed generalized-Hurwitz equivalent, but their reduced b,c,d words
are different. This equivalence follows from the proved pure stabilizer
of F, not from numerical invariants. The raw B6 equality for the action
on b was additionally checked in the faithful S0,7-plus-exponent model.
No conclusion about arbitrary sectioned lifts is drawn from this one check.

## Candidate structural statement

Freely reduce u in F(b,c,d) and strip its maximal initial and final
A words. Write its remaining middle as

$$ r(u)=d^{n_0}w_1d^{n_1}\cdots w_td^{n_t},
       \quad n_i\ne0,\quad 1\ne w_i\in A. $$

The expected extension is classification by the orbit of this middle under
inversion and the single simultaneous action

$$ w_i\longmapsto(bc)^{-q}w_i(bc)^q\qquad(q\in\mathbb Z), $$

with the empty and pure-d cases handled separately. This is a conjecture,
not an inference from the b,d theorem. A deterministic simultaneous
free-group conjugacy algorithm would be a further implementation step;
enumerating more Hurwitz move balls is not the relevant first gate.

## The first proof obstruction, and a plausible repair

The pure-O_d tensor projection used in the b,d proof is insufficient here.
The leading tensor of [c,d] is x_c tensor x_d minus x_d tensor x_c;
projecting **every** factor onto O_d kills it. No claim of ambient orbit
recognition for general b,c,d inputs follows from that particular projection.

Inside the proved free Torelli kernel T=S cap I, the base N=H cap I is
the free factor on the O_c basis and the other basis is indexed by O_d.
There is an actual retraction T->N here, distinct from the earlier merely
abelianized retraction into the full Torelli group. After removing the
homology image of u by a left H multiplier, a right multiplier in N can
put its Torelli part in the kernel of that retraction without changing K.
A first nonzero leading tensor of such a word has no pure-O_c component.

The next proof gate is to replace the all-O_d projection by projection
onto tensor words with **at least one** profile-{1,1} letter. Establish the
exact whole-subgroup image, its first nonzero degree, and recovery of O_d
from the union of the profile-{1,1} letters in its support. Check naturality
under all relevant M conjugators before applying the existing normalizer
reduction. Only then compare the H double cosets in A*(Z x F(d0,d1)).

The core-graph proof of the three subgroup types appears to extend when
internal b letters are replaced by arbitrary reduced b,c runs; this too
must be written out, including full Schreier generators and endpoint
stabilizers, before using it to recognize the two block groups.

## Lift and stopping gates

If the closed iff statement survives, verify the raw actions on both b and
c from the four-move source certificate and give the exact boundary-fixed
positive construction. Do not infer that lift merely from a closed normal
form or a central correction. No total-space or arbitrary-ambient-neck
classification is asserted.

Stop this beam if the relative leading image fails to be exact/natural,
the full normalizer admits an omitted action, or the proposed middle orbit
has a counterexample. Retain the completed b,d classification regardless.
