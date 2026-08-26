# Lab 02 — Every gate, from one gate

Writeup: [`docs/labs/lab-02-gates-from-one-gate-overview.md`](../../docs/labs/lab-02-gates-from-one-gate-overview.md)

Browser work, in [CircuitVerse](https://circuitverse.org/simulator). Nothing here installs and
nothing here needs a network connection.

## What's here

| File | What it is |
|---|---|
| [`check.html`](check.html) | **The grader.** Double-click it; it opens in your browser. Five truth tables, PASS/FAIL per table, and a `Show me a FAIL` button. |
| [`worksheet-gate-tables.md`](worksheet-gate-tables.md) | Printable version of the same five tables, for filling in away from a screen. |

## How to run it

```
1. Open https://circuitverse.org/simulator      (no account needed)
2. Build Nand, Not, And, Or and Xor — using only Nand Gates
3. Toggle the inputs, read the Output, write the rows down
4. Double-click check.html and type them in
```

`check.html` is a single self-contained file: no CDN, no network, no build step. It works from
`file://`, it stores nothing, and it uploads nothing. Reload to start over.

## The verdict

Per table:

```
PASS — all 4 rows match the reference. This table is finished.
```

or

```
FAIL — 1 row disagrees, 0 still blank.
  * row 4 (a=1 b=1): you wrote out=1; the reference says out=0.  Nand is 0 only when both inputs are 1.
```

and at the top of the page, a count of tables finished — never a percentage and never a mark.

## Reference numbers

Gate cost, in Nand Gates. These agree with your Lab 01 budget sheet, which came from a
different tool.

```
Not   1
And   2
Or    3      <- not 2. The writeup explains the extra gate.
Xor   4
```

## Regenerating `check.html`

It is written by [`scripts/build-truth-table-checkers.py`](../../scripts/build-truth-table-checkers.py),
which computes every reference answer from arithmetic rather than typing it. If you edit the
tables, edit that script and re-run it:

```bash
python3 scripts/build-truth-table-checkers.py
```
