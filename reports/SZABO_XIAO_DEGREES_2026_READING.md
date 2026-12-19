# Szabo's Xiao monodromy paper: relevance and a scope check

Source: Zoltan Szabo, *The monodromy of Xiao's genus-two fibrations in
degrees 3, 4 and 5*, [arXiv:2609.34042v1](https://arxiv.org/html/2609.34042v1).
Version date: 28 September 2026. Retrieved PDF SHA-256:
`e96469e4d93cc91f367a97f16f69e2126ca7f46aca1a7464de1460b47d6d504e`.

## What the source supplies

Theorem B gives types (4,3), (6,7), (12,19). Section 3.1 specifies
hexagon transport; Section 8.2 describes a sphere-action check followed
by a homology check of the hyperelliptic ambiguity. Section 9.5 asserts
a smooth degree-four section but leaves its pointed-lift verification
to the reader. These are source statements, not fresh project certificates.

## A consequence we can prove without reading curves from pictures

For a positive literal product of the four Baykur--Korkmaz W-blocks,

\[
3n-4s=10a_2+40a_3+50a_4\geq0.
\]

This follows directly from their source-locked types (4,3), (6,2),
(16,2), (18,1). A Hurwitz move conjugates twists, preserving whether
each vanishing cycle is separating; simultaneous conjugation does too.
Therefore the inequality is necessary for equivalence to ANY such product,
not merely for a particular ordering or search depth.

The degree-four and degree-five types give -10 and -40 respectively.
They cannot be Hurwitz equivalent, even with global conjugation, to a
positive W-block product. This is a simple obstruction from existing
type data, not a new classification or a novelty claim. Substitutions
outside the W-family, inverse blocks and stabilization are not excluded.

## How to use this while retaining the present correctness boundary

The concrete follow-up is a source-locked pointed lift in degree four,
and then, separately, a boundary-framed lift recording section square.
Existence of a section and uniqueness/equivalence of sections are different
questions. Neither a pointed identity nor a homology identity by itself
identifies section disks in the current Matsumoto pair.

Implementing the hexagon operation would also provide an exact
figure-to-combinatorics route for a review app. It must retain the marked
isotopy information, not only endpoint labels or a partition of punctures.
No such curve encoding or hexagon engine has yet been implemented here.
The new paper does not by itself repair or refute our separate ordinary
boundary-relative comparison. The current working paper should cite it
as nearby geometric context and an explicitly different verification task.

The finite type/cone check is reproducible with
`uv run python reports/diagnostics/szabo_w_block_scope.py`. This checker
does NOT verify Theorem B, its illustrated curves, or the section assertion.
