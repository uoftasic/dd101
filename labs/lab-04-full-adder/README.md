# Lab 04: The full adder

Writeup: [`docs/labs/lab-04-full-adder-overview.md`](../../docs/labs/lab-04-full-adder-overview.md)

This lab runs in the browser, in [CircuitVerse](https://circuitverse.org/simulator), and ends on
paper. Nothing here installs. The filled-in handoff sheet is what students bring to DD102.

## How to run it

1. Follow the writeup, Parts 1 to 7: build `full_adder` from two `half_adder` subcircuits and an Or
   Gate, check all eight rows, compare with a generated circuit, export it, and redraw it on paper.
2. Check the eight rows in the checker. Use the published copy,
   <https://uoftasic.com/dd101/check/full-adder.html>, or double-click [`check.html`](check.html)
   here.
3. Print [`worksheet-full-adder.md`](worksheet-full-adder.md) and fill it in by hand.

There are no make targets. When the table passes, the checker shows
`PASS — all 8 rows match the reference. This table is finished.` and `Tables finished: 1 of 1.`

## Files

| File | What it is |
|---|---|
| [`check.html`](check.html) | The offline checker for the eight-row table. Same file as `docs/check/full-adder.html`. |
| [`worksheet-full-adder.md`](worksheet-full-adder.md) | The handoff sheet to print: the drawing box, the blank eight-row table, the rival-circuit count and four questions. The writeup has the same sheet, collapsed under Before you start. |

## Regenerating `check.html`

```bash
python3 scripts/build-truth-table-checkers.py
```

Run it from the repo root, then copy the result to `docs/check/full-adder.html`, which is the copy
the site serves.
