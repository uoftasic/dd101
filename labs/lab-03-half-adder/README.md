# Lab 03: The half adder

Writeup: [`docs/labs/lab-03-half-adder-overview.md`](../../docs/labs/lab-03-half-adder-overview.md)

This lab runs in the browser, in [CircuitVerse](https://circuitverse.org/simulator), so there is
nothing to install.

## How to run it

1. Follow the writeup, Parts 1 to 8: generate an XOR from its table, pack your Xor into an `xor4`
   subcircuit, build `half_adder` from it and an And, and attach a CircuitVerse test.
2. Check your two tables (the `xor4` block and the half adder) in the checker. Use the published
   copy, <https://uoftasic.com/dd101/check/half-adder.html>, or double-click
   [`check.html`](check.html) here.

When both tables pass, the checker shows `Tables finished: 2 of 2.` There are no make targets.

## Files

| File | What it is |
|---|---|
| [`check.html`](check.html) | The offline checker for the two tables. Same file as `docs/check/half-adder.html`. |
| [`worksheet-half-adder.md`](worksheet-half-adder.md) | Printable version of both tables, the gate-count prediction and the lab's four questions. The writeup has the same sheet, collapsed under Before you start. |

## Regenerating `check.html`

```bash
python3 scripts/build-truth-table-checkers.py
```

Run it from the repo root. It writes only the `check.html` in each lab package, so copy this one to
`docs/check/half-adder.html` as well: that is the copy the site serves, and `docs/_quarto.yml`
lists it under `resources` so Quarto publishes it.
