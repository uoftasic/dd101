# DD101 Lab 04: full adder handoff sheet

Print this. It is the thing DD102 asks you to bring. The lab writeup is
[`docs/labs/lab-04-full-adder-overview.md`](../../docs/labs/lab-04-full-adder-overview.md).

Name: ______________________  Date: ____________

## My full adder

Redraw your CircuitVerse circuit here by hand. Three blocks or nine gates, either is fine; boxes
and lines are fine too. Label every wire: `a`, `b`, `cin`, `cout`, `sum`, and the two signals
running between the two half adders.

```
┌──────────────────────────────────────────────────────────────────────────┐
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

Parts I used:  ____ half adders,  ____ Or Gate(s)

## My truth table

Read every row off your own circuit, by toggling. Eight rows, in this order. Don't fill this in
from arithmetic; a table you worked out in your head can't test anything.

| a | b | cin | cout | sum | `cout sum` as binary | = | a + b + cin |
|---|---|-----|------|-----|----------------------|---|-------------|
| 0 | 0 | 0 | | | | | |
| 0 | 0 | 1 | | | | | |
| 0 | 1 | 0 | | | | | |
| 0 | 1 | 1 | | | | | |
| 1 | 0 | 0 | | | | | |
| 1 | 0 | 1 | | | | | |
| 1 | 1 | 0 | | | | | |
| 1 | 1 | 1 | | | | | |

**Verdict from `check.html`:** ☐ `PASS — all 8 rows match the reference.`

**CircuitVerse test:** ☐ 8 of 8 tests passed

## The rival circuit

`Tools → Combinational Analysis` → type this table in → `Generate Circuit`.

```
Rows where the generated circuit disagreed with mine:   ____ of 8
```

In one sentence: if two circuits that look nothing alike are both correct, what is the thing they
are both correct about?

______________________________________________________________________

## Files I kept

- ☐ `full_adder.cv`  (Project → Export as file)
- ☐ `full_adder.png` (Tools → Download Image → PNG, Full Circuit View, 2x)
- ☐ this sheet, drawn on and filled in

## Four questions

1. Why is the half adder called *half*?

   ______________________________________________________________________

2. Why is an Or enough for the carry out? What makes it impossible for both half adders to
   carry at the same time?

   ______________________________________________________________________

3. My circuit and the generated one look nothing alike and disagree on nothing. Which of them
   is the specification?

   ______________________________________________________________________

4. Which row has `cout` and `sum` both `1`, and what number is that?

   ______________________________________________________________________

## For DD102

Bring this sheet. DD102 starts with you putting it next to an empty file called `full_adder.sv`
and typing your drawing into it, line by line. Your eight rows then become the expected values in
a testbench, and your own table is what proves your own SystemVerilog correct.

There is no export button in this course, on purpose: the transcription is the lesson.
