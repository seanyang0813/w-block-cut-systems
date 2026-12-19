# Working proof: a literal reduced-word Hurwitz classifier

**Superseded working record:** the additional gates below now have the
ordinary source-dependent proof in
[the all-word audit](MATSUMOTO_WORD_CLASSIFICATION_AUDIT.md). The candidate
language in this historical assembly is retained to show what the earlier
342-test checkpoint did not establish. Consult the audit for the theorem,
full ambient scope and subsequent verification record, not this draft.

Date: 2026-10-20. Status: **working proof / dedicated audit pending**
(`conjecture` until the additional gates below are discharged). This is
not part of the frozen publication export and is not yet used to label
the finite core table as a complete Hurwitz census.

The proved [three subgroup types](MATSUMOTO_ALL_WORD_SUBGROUP_TYPES.md)
and implemented normal form suggest a stronger endpoint. In this note
input letters b,d refer to B_2 and (43)^6 as before. Let r(u) be the
freely reduced word with outer b-powers stripped, and set

$$ I(u)=\min_{\mathrm{lex}}\{r(u),r(u)^{-1}\}. $$

Candidate statement:

$$ FF^u\sim_{H,\mathrm{conj}}FF^v\quad\Longleftrightarrow\quad I(u)=I(v)
\qquad(u,v\in F(b,d)). $$

The following is the assembled argument to audit, not an extrapolation
from the short-word tables.

## A. The full pure-Hurwitz stabilizer is already known

The retained closed-normalizer proof establishes

$$ M=N_{\Gamma_2}(H)=C_{\Gamma_2}(j)
=\{g:F^g\sim_H F\}. $$

The last equivalence is **pure** Hurwitz, not the tautology allowing a
global conjugation. See [the source-locked normalizer proof](../matsumoto-proof/docs/NORMALIZER_INPUT.md).

## B. A complete gluing-double-coset criterion on the mixed locus

When the middle word is mixed, the natural join is H*H and its factors
are recovered as centralizers of its two involution classes. If g
conjugates two such K groups, those factors are individually conjugate
to the two target factors, possibly swapped.

There is an elementary common-inner lemma. In A*B, if
$\langle A,wBw^{-1}\rangle=A*B$, then w belongs to AB. Strip its
initial A and final B syllables. If a nonempty middle remains, it begins
in B and ends in A. Every reduced alternating word in A and its conjugate
B then expands with no cancellations at the internal boundaries and
cannot equal a nontrivial element of B. The join is proper, a contradiction.
Thus w=a b, and a single common inner conjugation makes both factors
the standard pair.

Consequently a subgroup conjugacy between mixed K(u),K(v) can be adjusted
to carry both canonical factors exactly, with or without swapping. It
forces

$$ v\in M u M\ \cup\ M u^{-1}M. \tag{A} $$

Conversely (A) gives generalized Hurwitz equivalence because M is the
full pure-Hurwitz stabilizer of F, and swapping the two identity-product
blocks realizes u -> u^-1. This would prove a full gluing classification
on the free-product monodromy locus, not merely a necessary normalizer
union. The common-inner proof must be checked carefully before use.

## C. Uniform recognition of O_d for every nontrivial b,d word

Let m be the total b-exponent in u. Left multiplication by b^-m changes
K(u) by an H conjugation and makes u_T=b^-m u Torelli. For u outside
<b>, u_T is a nontrivial word in the actual separating twists
$d_k=b^k d b^{-k}$. These are among the proved free basis of S intersect I.

The split abelianization embedding gives strict lower-central intersection
with the free Torelli group. Choose the first nonzero Magnus degree k
of u_T; its leading tensor w uses only O_d labels. The exact projected
image formula gives first nonzero subgroup tensor D_R(w). This span
cannot vanish: a nonzero finite tensor cannot be fixed by R, since its
finite support would project to a nonempty finite R-invariant subset of
the infinite transitive orbit O_d. D_R(w) is R-stable, so the union of
all its tensor-letter supports is exactly O_d.

Thus every actual ambient conjugator between the K groups must preserve
O_d on homology, even for a zero degree-one Mess profile. Inner target
adjustments and the optional u/v block swap preserve this conclusion,
since their homology belongs to R. Audit that no hidden base tensor
contribution or vanishing projected degree was omitted here.

## D. The entire O_d-preserving part of M

Use distinct names for the standard-chain elements

$$ p_0=t_1t_5,\qquad s=t_3,\qquad \iota=1234554321. $$

These are not the abstract graph letters a,b,c. The old source calculation
gives lambda(p_0)=T, lambda(s)=T^2, lambda(iota)=-I, and ker(lambda)=H.

The unique plane of any splitting in O_d having a one-dimensional
intersection with the fixed space V=L^perp has that intersection equal
to <a_->. Thus n in M preserving O_d has lambda(n)=plus/minus T^k.
Write n=h p_0^k iota^epsilon. The selected plane of p_0^k(s_d) is

$$ \langle a_-, b_2+k a_2\rangle
=\langle a_-,b_2+(k/2)a_+\rangle. $$

An R element taking s_d to this plane would send b_+ to b_+ + k a_+;
its L matrix lies in Gamma(2), so k must be even. Conversely even k
is realized by rho(b)^(k/2). The unequal V-intersection dimensions
exclude exchanging the two splitting planes. Since iota is central,

$$ M_{O_d}=H\langle s,\iota\rangle. \tag{B} $$

This is meant as an all-integer orbit calculation, not a bounded matrix
search. The coordinate identification of lambda with the V action and
the parity implication are additional audit gates.

## E. Its remaining action is a partial inner automorphism

Let z=bc. Exact closed representation checks already confirm

$$
s a s^{-1}=a,\quad s d s^{-1}=d,\quad s j s^{-1}=j,\quad
s b s^{-1}=z^{-1}bz,\quad s c s^{-1}=z^{-1}cz.
\tag{C}
$$

They also follow by replaying the stored four inverse-Hurwitz positions
(6,2,2,6) on the source F tuple. Thus alpha=Ad_s fixes the
Z_a x F(d0,d1) free-product factor and acts by the inner z^-1 on F(b,c).

In (A), the first M factor is an actual subgroup conjugator after the
common-inner adjustment, so C forces it into (B). The other M factor
has inverse lambda image, because u,v act identically on V. Central iota
cancels. Hence (A) reduces to

$$ v\in H\,\alpha^k(u^{\pm1})\,H. \tag{D} $$

No equality in a boundary-sensitive lift is being inferred from (B)--(D).

## F. Rigidity of the H double coset on these words

Normalize u,v by stripping outer b-powers. They begin and end with a
nontrivial d0 syllable. In the index-two free product L=A*B, with
A=F(b,c) and B=Z_a x F(d0,d1), every H0 element has only pure a powers
in its B syllables. Such left/right multipliers cannot cancel a nontrivial
d syllable. Comparing normal forms in
$v=h_1\alpha^k(u)h_2$ therefore forces h_1,h_2 to be pure a powers.
For a mixed u those powers must separately vanish, since they occur at
different endpoint B syllables and v has zero a exponents.

Allowing the odd H coset introduces tau, swapping d0,d1. Its endpoint
syllables cannot match v, so it is excluded. The remaining internal A
syllables would require

$$ z^{-k}b^m z^k=b^{m'},\qquad m,m'\ne0. $$

Abelianization gives m=m'. The centralizer of b^m in F(b,c) is <b>,
whereas z^k has c exponent k, so k=0. The middle words are then
literally equal. Apply the same argument to u^-1 for the swapped case.
The pure-power stratum is already classified by abs(N), and the empty,
pure and mixed strata cannot meet by the proved subgroup types.

## G. Constructivity and sections

Sufficiency in the literal-word candidate needs only stripping outer
b-powers and inversion; it does not need arbitrary M lifts. Those moves
have explicit elementary implementations already in raw B6: b belongs
to the factor-generated stabilizer of F with central product Delta^2;
global b conjugation and the central block exchange handle the rest.
Thus a correct proof of the candidate would classify the specified
two-labelled-section lifts as well: necessity holds after forgetting the
sections and sufficiency uses actual boundary-fixed lifts. This does not
compute the stabilizer for all possible pointed/sectioned lifts.

## Next finite audits before promoting the candidate

- Independently reconstruct (C) from the stored four elementary moves,
  and verify every resulting source word in the actual closed model.
- Check the parity-plane formulas for several signed k, with the proof
  of all k kept separate from those finite checks.
- Generate fingerprints for all 1,457 reduced inputs through length six.
  Predicted class count: 183 = 1 empty + 6 pure-power + 176 mixed.
- Falsify (D)--F against exact normal forms for several alpha powers;
  do not call a finite search a proof against arbitrary M conjugators.
- Supply a few full replay certificates for positive same-fingerprint
  examples, or explicitly retain only the constructive ordinary algorithm.
- Recheck all mathematical gates, malformed-input rejection, deterministic
  artifacts, Python and Lean scopes. The existing 342-test pass predates
  these additional candidate-specific audits and does not certify them.
