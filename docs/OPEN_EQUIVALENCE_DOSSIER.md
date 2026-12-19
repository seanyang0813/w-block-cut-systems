# Equivalence-target dossier

## Decision

The two initially advertised cross-family pairs are not open targets.
Sakallı--Van Horn-Morris explicitly state that

```text
phi_2^8 ~ phi_1^10,
phi_4^5 ~ phi_3^6
```

by Hurwitz equivalence in the proof of Corollary 1.5
([arXiv:2303.01554v1, line 224 in the HTML version](https://arxiv.org/html/2303.01554v1)).
They are useful certificate benchmarks, but optimizing them would not settle an
unknown equivalence.

The selected comparison is the Baykur--Korkmaz substitution-location pair

```text
W_1 W_4  versus  W_2 W_3.
```

More precisely, the primary source actually publishes
`hat(W)_6=W_4 W_1`; the comparison with `W_2 W_3` is the sharper source-level
question.

This is not advertised as an open problem in the source. It is a natural
unclassified comparison among factorizations the source places side by side.
The repository therefore calls it a *novelty candidate*, not a documented
open problem.

## Primary-source reconstruction

The source is R. İnanç Baykur and Mustafa Korkmaz, *Small Lefschetz
fibrations and exotic 4-manifolds*, arXiv:1510.00089v2. The PDF used for the
independent audit has SHA-256

```text
63297b4a2d54a3ae8605e4486d2d6719b7faca48b020541f7367f5641a3beb3b.
```

All required input is textual:

```text
W_1 = e x_1 x_2 x_3 d c x_4,
W_2 = (B_0 B_1 B_2 c)^2,
W_3 = e x_1 x_2 x_3 d (c_1 c_2)^6 x_4,
W_4 = B_0 B_1 B_2 c B_0 B_1 B_2 (c_1 c_2)^6.
```

Each word is a factorization of `t_delta` in `Gamma_2^1`. The same section
also explicitly uses the 2-chain relation

```text
(t_c1 t_c2)^6 = t_c.
```

See the source's displayed definitions of
[`W_1`](https://arxiv.org/html/1510.00089v2),
[`W_2`](https://arxiv.org/html/1510.00089v2),
[`W_3`](https://arxiv.org/html/1510.00089v2), and
[`W_4`](https://arxiv.org/html/1510.00089v2). Section 5.2 publishes
`hat(W)_6=W_4W_1`, of type `(22,4)`.

No figure-to-curve transcription is used in the equivalence proof. In
particular, it does not depend on the conditional Huang figure encodings in
`data/factorizations.json`.

## Openness and novelty boundary

The Baykur--Korkmaz paper does not compare `W_4W_1` with `W_2W_3`; the latter
word does not occur in its list. Exact-expression searches for
`W_1W_4`, `W_4W_1`, and `W_2W_3`, together with searches by type `(22,4)`,
did not locate a later paper classifying this pair.

The search was refreshed on 21 August 2026. It included exact-string variants
of `W_1W_4`, `W_4W_1`, and `W_2W_3`; type `(22,4)` genus-two searches; the
Baykur--Korkmaz citation neighborhood; later surveys and constructions using
the four `W_i`; and recent genus-two topology notes. The closest standard
result located was Auroux's central-factorization block exchange, Lemma 6 of
[*A stable classification of Lefschetz fibrations*](https://msp.org/gt/2005/9-1/gt-v9-n1-p06-p.pdf).
It explains the optional exchange `W_1W_4~W_4W_1`, but does not state the
substitution-transfer comparison with `W_2W_3`.

That negative literature search is not a theorem. The repository therefore
labels the absence of a prior result `conjecture`, not `formal` or
`exact_external`. The algebraic equivalence below is independent of that
novelty judgment and is machine-replayable.

## Cheap invariant audit

Both 26-factor words have the same literal factor multiset, type `(22,4)`,
and total `t_delta^2`. Standard genus-two formulas give

```text
e=22,  signature=-14,  c_1^2=2,  chi_h=2.
```

The one-boundary lift records a distinguished section of self-intersection
`-2`. Thus no numerical, homological, vanishing-cycle-type, or section-square
obstruction separates the pair. The complete deterministic record is
[`search/substitution_transport_audit.json`](../search/substitution_transport_audit.json).

## Resolution

The pair is pure-Hurwitz equivalent. The structural proof and certificates are
in [`reports/SUBSTITUTION_TRANSPORT_EQUIVALENCE.md`](../reports/SUBSTITUTION_TRANSPORT_EQUIVALENCE.md).
