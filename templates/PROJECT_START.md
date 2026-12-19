# Project start: [short project name]

Status: `scoping | active | redirected | complete | stopped`

Owner/session:

Date opened:

Last updated:

## 1. Exact research question

State one question with explicit quantifiers and the intended equivalence
relation.

> [Question]

## 2. Why specialists care

- Literature context:
- Structural gap:
- Consequence of a positive answer:
- Consequence of a negative/rigidity answer:
- Why this is more than an isolated identity or computation:

## 3. Primary sources to read before implementation

| source | exact sections/results needed | purpose | read? |
|---|---|---|---|
| [citation/link] | [theorem/definition/pages] | [question/mechanism/convention] | no |

Full details belong in [`LITERATURE_MAP.md`](LITERATURE_MAP.md).

## 4. Objects and category

- Objects:
- Marked/labeled/oriented/framed data:
- Ambient category:
- Exact equivalence relation:
- Operations not included in equivalence:
- Acting group or symmetry:
- Target geometric/semantic category:

Complete [`CATEGORY_AND_EQUIVALENCE.md`](CATEGORY_AND_EQUIVALENCE.md) before
claiming a theorem.

## 5. Inputs and source locks

| input | primary source/version | textual or figure-derived? | exact encoding | status |
|---|---|---|---|---|
| [input] | [source] | [kind] | [path/definition] | `verified | assumption | missing` |

## 6. Smallest meaningful test case

- Instance:
- Why it is not already settled:
- What a successful computation would prove:
- What a failed bounded computation would prove:
- Expected expert audit cost:

## 7. Initial representation hypotheses

Potential compressions:

- common blocks/subobjects:
- additive invariants:
- quotient/forgetful maps:
- likely kernels:
- stabilizer/orbit formulation:
- possible move-local invariants:

These are hypotheses, not accepted structure, until audited in
[`REPRESENTATION_LADDER.md`](REPRESENTATION_LADDER.md).

## 8. Outcome space

### Desired theorem

[Exact strongest meaningful statement.]

### Useful fallback theorem

[Rigidity, obstruction, classification reduction, or counterexample.]

### Honest inconclusive outcome

[What finite or structural information would still be worth preserving.]

## 9. Evidence plan

| claim component | required evidence | independent check |
|---|---|---|
| [component] | [human proof/exact computation/external theorem/etc.] | [check] |

## 10. Search contract

- Search is allowed to discover:
- Search is allowed to falsify:
- Search is not allowed to establish:
- Move set:
- Bounds/caps:
- Canonicalization:
- Stop condition:

## 11. Risk register

| risk | consequence | early test | response if triggered |
|---|---|---|---|
| wrong category/encoding | theorem about wrong object | independent calibration | stop and repair model |
| lossy invariant | false classification | search for collisions/kernel | weaken claim or refine invariant |
| literature duplication | low significance | mechanism-level source search | reframe or redirect |
| search escalation | wasted work | fixed decision budget | seek structure or stop |

## 12. First three actions

1. [Read/source-lock action]
2. [Category/representation action]
3. [Small falsification experiment]

## 13. Start gate

- [ ] Exact literature question identified.
- [ ] Category and equivalence named.
- [ ] Smallest unresolved case identified.
- [ ] Source/figure assumptions separated.
- [ ] Success, fallback, and stopping outcomes stated.
- [ ] First computation has a declared mathematical decision role.

