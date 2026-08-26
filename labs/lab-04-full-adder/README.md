# Lab 04 — The full adder

Writeup: [`docs/labs/lab-04-full-adder-overview.md`](../../docs/labs/lab-04-full-adder-overview.md)

**This is the course artifact.** Everything else in DD101 exists to get you here with a drawing
and eight rows on a piece of paper. DD102 opens by putting that paper next to an empty
`full_adder.sv`.

## What's here

| File | What it is |
|---|---|
| [`check.html`](check.html) | **The grader.** Double-click it. One table, eight rows, PASS or FAIL with the arithmetic. |
| [`worksheet-full-adder.md`](worksheet-full-adder.md) | **Print this.** The drawing box and the blank eight-row table. This sheet is the deliverable. |

## How to run it

```
1. New circuit  full_adder
2. Three Inputs: a, b, cin.  Two half_adder subcircuits.  One Or Gate.
   Two Outputs: cout, sum.
3. a,b -> first half adder.  its sum + cin -> second half adder.
   second half adder's sum -> sum.  both carrys -> Or Gate -> cout.
4. Toggle all eight combinations, read cout and sum off the screen
5. Double-click check.html and type them in
6. Tools -> Download Image -> PNG, Full Circuit View, 2x
7. Print the worksheet, redraw it by hand, copy the eight rows in, keep it
```

## The verdict

```
PASS — all 8 rows match the reference. This table is finished.

Tables finished: 1 of 1.
```

and a FAIL names the row and does the arithmetic for you:

```
FAIL — 1 row disagrees, 0 still blank.
  * row 8 (a=1 b=1 cin=1): you wrote sum=0; the reference says sum=1.  1 + 1 + 1 = 3, which is 11 in binary: cout=1, sum=1.
```

Press **Show me a FAIL** once, on purpose, before you ever earn one by accident.

## Reference numbers

```
a  b  cin   cout  sum     "cout sum"      a + b + cin
0  0   0      0    0        00  =  0          0
0  0   1      0    1        01  =  1          1
0  1   0      0    1        01  =  1          1
0  1   1      1    0        10  =  2          2
1  0   0      0    1        01  =  1          1
1  0   1      1    0        10  =  2          2
1  1   0      1    0        10  =  2          2
1  1   1      1    1        11  =  3          3
```

Eight rows is the complete behaviour of this circuit — not a sample. It is the last design in
your career small enough for that to be true.

## Two things worth doing on purpose

**Generate a rival.** `Tools → Combinational Analysis` (`Shift + A`), inputs `a, b, cin`,
outputs `cout, sum`, type your eight rows into the grid (clicking an output cell cycles
`x → 0 → 1 → x`), then `Generate Circuit`. You get a sum-of-products circuit — Not gates, a
bank of And gates, an Or per output — that looks nothing like yours and disagrees with it on
**zero** of the eight rows. A truth table does not have *a* circuit; it has infinitely many.

**Do not use `Tools → Export Verilog`.** It sits right there in the menu and it looks like the
shortcut past DD102. CircuitVerse issue
[#5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328) — open since 2025-01-17,
still open, labelled *pending product review* — is triggered by editing a subcircuit's layout
after wiring it, which is exactly what you just did. The reporter's example is a half adder and
the export emitted `assign xor_0_out = B ^ B;`, which is `0` for every input, silently, with no
error. Draw here; type in DD102.

## What you carry into DD102

- ☐ The **hand-drawn diagram**, on paper or photographed
- ☐ The **eight-row truth table**, filled in from your own circuit
- ☐ (optional but useful) `full_adder.cv` and `full_adder.png`

Your eight rows become the expected values in the testbench DD102 supplies. Your own table is
what proves your own SystemVerilog correct — so get the rows from your circuit, not from this
file.

## Regenerating `check.html`

```bash
python3 scripts/build-truth-table-checkers.py
```
