# Lab 02: Every gate from NAND in CircuitVerse

Writeup: [`docs/labs/lab-02-gates-from-one-gate-overview.md`](../../docs/labs/lab-02-gates-from-one-gate-overview.md)

This lab runs in the browser, in [CircuitVerse](https://circuitverse.org/simulator) (no account
needed) and Falstad CircuitJS. Nothing here installs.

## How to run it

1. Follow the writeup, Parts 1 to 8: build Nand, Not, And, Or and Xor from Nand Gates and write
   down each truth table.
2. Check the tables in the checker. Use the published copy,
   <https://uoftasic.com/dd101/check/gates-from-one-gate.html>, or double-click
   [`check.html`](check.html) here.

There are no make targets. `check.html` is the grader: one PASS or FAIL per table, a
`Show me a FAIL` button, and a count of tables finished. It is a single self-contained file with no
CDN, no network and no build step. It works from `file://`, stores nothing and uploads nothing;
reload to start over.

## Files

| File | What it is |
|---|---|
| [`check.html`](check.html) | The offline checker for the five tables. Same file as `docs/check/gates-from-one-gate.html`. |
| [`worksheet-gate-tables.md`](worksheet-gate-tables.md) | Printable version of the five tables and the lab's four questions. The writeup has the same sheet, collapsed under Before you start. |

## Regenerating `check.html`

[`scripts/build-truth-table-checkers.py`](../../scripts/build-truth-table-checkers.py) writes it
and computes every reference answer from arithmetic. If you change the tables, edit that script and
run it from the repo root:

```bash
python3 scripts/build-truth-table-checkers.py
```

The script writes only `labs/*/check.html`. Copy the result to `docs/check/gates-from-one-gate.html`
as well, because that is the copy the site serves.
