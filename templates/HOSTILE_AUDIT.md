# Hostile audit: [theorem/project]

Auditor/date:

Theorem version audited:

## 1. Exact theorem under attack

> [Copy the exact quantified statement.]

Declared category/equivalence:

Evidence status claimed:

## 2. Dependency graph

| dependency | role in proof | evidence | failure consequence |
|---|---|---|---|
| [lemma/input] | [role] | [path/source] | theorem false/weaker/unknown |

## 3. Quantifier audit

Check explicitly:

- [ ] all versus displayed/constructed objects;
- [ ] existence versus uniqueness;
- [ ] at least versus exactly;
- [ ] fixed object versus a family of objects;
- [ ] uniform versus instance-dependent bounds;
- [ ] labeled versus unlabeled data;
- [ ] orientation-preserving versus arbitrary equivalence;
- [ ] relative versus non-relative moves.

Findings:

## 4. Category and implication audit

| inference used | valid? | theorem/counterexample | repair needed |
|---|---|---|---|
| [A implies B] | yes/no/unknown | [evidence] | [repair] |

Pay special attention to reverse implications and forgetful maps.

## 5. Representation and kernel audit

For every computational model:

- exact domain/codomain:
- kernel:
- faithfulness scope:
- category-sensitive calibration:
- claim depending on it:
- independent model agreement:

Attempt to construct two distinct source objects with the same represented
state.

## 6. Invariant completeness audit

- Exact invariant tuple used by the theorem:
- Projection actually checked in the proof:
- Integer/rational/modular kernel:
- Candidate collisions:
- Is necessity proved?:
- Is sufficiency separately proved?:
- Smallest adversarial collision found:

## 7. Local-move audit

- Are all move generators covered?
- Are inverses covered?
- Are boundary positions and empty blocks covered?
- Are named relations versioned?
- Does the proof accidentally use global symmetry as a local move?
- Does a relative statement keep moves away from the separator?

## 8. Edge and symmetry cases

Test at least:

- empty/minimal object;
- smallest nontrivial object;
- repeated/equal components;
- side/component exchange;
- orientation reversal;
- central/kernel elements;
- boundary of the nonnegative parameter region;
- degenerate invariant values.

## 9. Computational evidence audit

| artifact | claimed scope | actual scope | complete? | independent replay? | overclaim? |
|---|---|---|---|---|---|
| [artifact] | [scope] | [scope] | yes/no | yes/no | [finding] |

Tamper tests performed:

## 10. Geometry bridge audit

- What structured object does the algebra classify?
- Which theorem translates it to geometry?
- Are all marked/framed/boundary hypotheses matched?
- Is the chosen embedded structure preserved relative to the moves?
- Does the claimed ambient invariant depend only on the pair/complement?
- Could a forgetful map kill the distinction?

## 11. Source audit

- Primary definitions rechecked:
- Figure-derived assumptions:
- Version drift:
- Typographical/transcription issues:
- Claims relying on secondary summaries:

## 12. Strongest attempted counterexamples

| target | construction/test | result | consequence |
|---|---|---|---|
| [claim] | [attempt] | [result] | survives/correct/refute |

## 13. Verdict by claim

| claim | verdict | exact correction or surviving scope |
|---|---|---|
| [claim] | `survives | corrected | weakened | refuted | insufficient` | [text] |

## 14. Required repairs

1. [repair]

## 15. Post-repair completion gate

- [ ] theorem text corrected;
- [ ] specification corrected;
- [ ] generated artifacts regenerated;
- [ ] contradictory old claims removed or marked superseded;
- [ ] adversarial regression test added;
- [ ] full verification rerun.

