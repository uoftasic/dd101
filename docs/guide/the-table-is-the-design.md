# Truth tables

How do you know when your circuit is right? When you wire five gates together and the light turns
on, how do you know it's the light that was supposed to turn on? The answer is the most useful idea
in this course, and it is simple: you check it against a table.

## Every input combination

A circuit with two inputs can be handed four different situations, `00`, `01`, `10` and `11`, and
that's all. There is no fifth, no input you forgot, no edge case waiting six months to appear, no
value a user might type that you didn't think of.

Three inputs give eight situations, four give sixteen. In general, $n$ inputs give exactly $2^n$.

| inputs | situations |
|---|---|
| 2 | 4 |
| 3 | 8 |
| 4 | 16 |
| 8 | 256 |

Write down every situation and what the output should be, and you've said everything there is to
say about the circuit. That list is a **truth table**, and it is the complete design.

This doesn't work in most of engineering. If you write a program that adds two numbers, you can't
test every pair of numbers. If you design a bridge, you can't try every load. In digital logic you
can check all of the cases and then stop.

## Two circuits for the XOR table

Here is the XOR table: the output is 1 when the inputs disagree.

| a | b | y |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

You built this out of four NAND gates in Lab 02. CircuitVerse can also build a circuit straight
from a table: its Tools → Combinational Analysis dialog takes input and output names, gives you
a blank table, and generates a circuit from whatever you fill in. You'll do this in
[Lab 03, Part 1](../labs/lab-03-half-adder-overview.md#part-1-generate-an-xor-from-its-table).

Given the XOR table, it doesn't draw four NANDs. It draws two AND gates feeding a single OR
gate, plus inverters so that both `a` and *not* `a` are available to the AND gates. That's a
different circuit from yours, with different kinds of gate, a different number of them, wired a
different way. Toggle all four input combinations and it gives the same four rows. It is also XOR.

Both circuits are correct, because correctness was never about the picture. It was about the
table, and both pictures satisfy the same four rows.

CircuitVerse draws that shape because it reads your table one row at a time. Every row you marked
`1` becomes one AND gate that fires on exactly that combination, and the OR gate at the end says
"fire if any of them did". Then it simplifies. A row of ANDs into one OR is called sum of
products, and it's the standard way to turn any table into a circuit. It's the same procedure as
in [Building every gate from NAND](../guide/one-gate-is-enough.md), and it's why any table can be
built.

> A circuit is right when it matches the table on all $2^n$ rows, not when it looks like the one
> you were shown.

The same dialog also accepts a Boolean expression in CircuitVerse's own notation (no `^` for XOR;
you spell it out as `AB'+A'B`). Lab 03, Part 2 covers the notation, and
[CircuitVerse troubleshooting](../reference/circuitverse-survival-guide.md#combinational-analysis-messages)
lists the dialog's error messages.

## Truth tables and timing

A truth table says what comes out. It says nothing about when. It doesn't tell you that the
answer takes a moment to settle, that one output arrives later than another, or that a long circuit
is slower than a short one. Every row is written as though the answer were instant.

It isn't instant, and [Where the carry goes](../guide/where-the-carry-goes.md) shows the circuit where
that stops being a detail.

## Common mistakes

*"There is a correct circuit for this job."* There is a correct *table*, and usually dozens of
circuits that satisfy it: yours, CircuitVerse's, and whatever a synthesis tool picks in DD103. They
are all right. They differ in size and speed, not in correctness.

A half-filled table is a bug, not a draft. Any row still showing `x` (*don't care*) is a row
where you haven't said what the circuit should do, so whatever it does there wasn't your decision.
Fill in every row before you build.

Checking three rows out of four is not checking. The row you skipped is where the fault will
be. There are only four; check all four.

Next: [Adding one bit](../guide/adding-one-bit.md), where you write down a table for addition and find
you've already built both of the gates it needs.
