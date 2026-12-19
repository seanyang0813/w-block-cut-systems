# BK block-family discoveries (new certificates)

I generated additional exact certificates using the same universal block-shuttle model.
These were not in the current repository artifacts before this run.

## New exact equivalences

- `W_4 W_1 W_4 W_1 -> W_2 W_3 W_2 W_3`

  - Certificate: `certificates/family_test_w4w1w4w1_to_w2w3w2w3.json`
  - Move count: `154`
  - Construction: two local Baykur–Korkmaz substitutions on disjoint `W_4 W_1` patterns.

- `W_1 W_4 W_1 W_1 -> W_2 W_3 W_1 W_1`

  - Certificate: `certificates/family_test_w1w4w1w1_to_w2w3w1w1.json`
  - Move count: `210`
  - Construction: one block swap `W_1|W_4` to `W_4|W_1`, then one local substitution.

- Previously existing checkpoints kept: `77`-move `W_4W_1 -> W_2W_3`, `210`-move `W_1W_4 -> W_2W_3`, and `221`-move `W_4W_1W_2 -> W_3W_2W_2`.

## Extra combinatorial signal

At pure block-string level (symbols `{W_1,W_2,W_3,W_4}`), treating moves as:
- adjacent swaps,
- local rewrite `W_4W_1 <-> W_2W_3`,
I checked connectivity for lengths `4,5,6`:

- every connected component is exactly classified by `(a,b,r)`.
- there are `25,36,49` classes for lengths `4,5,6` respectively (matching class counts by invariants).
- no class split was found in these lengths.

This is experimental support for the family picture from the algebraic block theorem.

## Reproducible checks run

- `uv run pytest tests/test_substitution_transport.py -q`
- replay verification of the two new certificates via `replay_certificate` in the
  combined instance model.
- block-level connectivity script (lengths 4, 5, 6) over the rewrite system.
