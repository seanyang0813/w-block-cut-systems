# Claim ledger: [project]

Last updated:

## Status vocabulary

- `human_proof`
- `formal_proof`
- `exact_computation`
- `bounded_experiment`
- `external_theorem`
- `assumption`
- `conjecture`
- `refuted`
- `superseded`

## 1. Active claims

| id | exact statement | category/equivalence | status | dependencies | authoritative evidence | checker/reproduction | limitations |
|---|---|---|---|---|---|---|---|
| C-001 | [statement] | [category] | [status] | [ids] | [path/citation] | [command] | [scope] |

## 2. Implication dependencies

| bridge id | from claim/category | to claim/category | theorem or proof | hypotheses checked? | unresolved risk |
|---|---|---|---|---|---|
| B-001 | [from] | [to] | [source/proof] | yes/no | [risk] |

## 3. Computational evidence

| artifact id | claim supported | finite scope | complete within scope? | independent verifier | negative inference allowed? |
|---|---|---|---|---|---|
| A-001 | [claim] | [bounds/inputs] | yes/no | [path] | [exact bounded sentence] |

## 4. Assumptions

| id | assumption | source | affected claims | discharge evidence needed | status |
|---|---|---|---|---|---|
| H-001 | [assumption] | [source] | [claim ids] | [check] | open |

## 5. Counterexample and falsification attempts

| target claim | adversarial case/search | result | consequence | evidence |
|---|---|---|---|---|
| [claim] | [test] | [result] | survives/corrected/refuted | [path] |

## 6. Superseded and refuted claims

Never delete a material claim silently.

| old id | former statement | former status | why wrong/incomplete | replacement claim | date |
|---|---|---|---|---|---|
| [id] | [statement] | [status] | [reason] | [id] | [date] |

## 7. Scope boundaries

The current package does **not** prove:

- [nearby stronger statement]

## 8. Completion audit

For every active theorem claim:

- [ ] Exact statement matches the proof.
- [ ] Category/equivalence is explicit.
- [ ] All dependencies have adequate evidence.
- [ ] Computational scope matches the claim scope.
- [ ] Assumptions are visible at the point of use.
- [ ] No superseded wording remains in reports or generated artifacts.

