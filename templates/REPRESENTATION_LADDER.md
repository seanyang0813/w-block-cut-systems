# Representation and forgetful-map ladder: [project]

## 1. Diagram

```text
[rich/original object]
    |
    | map_1
    v
[representation/quotient 1]
    |
    | map_2
    v
[representation/quotient 2]
```

Include lateral independent models when the maps are not a chain.

## 2. Map ledger

| map | exact domain | exact codomain | formula/construction | kernel | meaning of kernel | proved faithfulness scope |
|---|---|---|---|---|---|---|
| [map] | [domain] | [codomain] | [formula] | [kernel/unknown] | [meaning] | [scope] |

## 3. Claim permissions

| model | can certify | cannot certify | reason |
|---|---|---|---|
| [model] | [claims] | [claims] | [kernel/loss] |

## 4. Calibration witnesses

For each model include:

| model | positive relation | kernel-sensitive element | convention test | result |
|---|---|---|---|---|
| [model] | [known equality] | [element] | [orientation/order] | pass/fail |

At least one test should distinguish the model from its nearest quotient.

## 5. Canonical state representation

- Mathematical state:
- Serialized state:
- Equality test:
- Canonicalization:
- Proof canonicalization is safe:
- Hash role (commitment only or equality?):
- Versioning:

## 6. Independent model

- Independent mathematical construction:
- Independent implementation path:
- Shared assumptions:
- Different kernels/failure modes:
- Cross-check suite:

Independence is weakened if both models share the same parser, source
transcription, or normalization routine.  Record those shared dependencies.

## 7. Disagreement protocol

If two models disagree:

1. stop theorem search;
2. minimize the disagreeing word/object;
3. check action/product conventions;
4. compare domains and marked data;
5. identify relations imposed by each model;
6. locate the disagreement in a kernel if possible;
7. repair or replace the model;
8. rerun every result that used the affected layer; and
9. record which earlier results survive and why.

## 8. Additive invariant matrix, if applicable

- Building blocks:
- Invariant vector for each block:
- Matrix:
- Rank:
- Smith/Hermite normal form:
- Primitive integer kernel:
- Saturation/index issues:
- Legal nonnegative moves realizing kernel directions:
- Candidate normal form:

## 9. Representation gate

- [ ] Kernels are explicit or limitations are declared.
- [ ] Conventions are calibrated rather than inferred from names.
- [ ] State equality is canonical and exact.
- [ ] Independent models do not merely repeat one implementation.
- [ ] Disagreements have been resolved before claims proceed.
- [ ] Every theorem cites a model strong enough for its category.

