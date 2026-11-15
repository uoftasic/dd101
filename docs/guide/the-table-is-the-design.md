# Truth tables

How do you know when your circuit is right? When you wire five gates together and the light turns
on, how do you know it's the light that was supposed to turn on? You check it against a table,
which is a simple idea and also the most useful one in this course.

## Every input combination

A circuit with two inputs can only ever be handed four different situations: `00`, `01`, `10` and
`11`. Because there is no fifth, there's no input you forgot, no edge case waiting six months to
appear, and no value a user might type that you didn't think of.

Each input you add doubles the count, since every earlier situation can now happen with the new
input at 0 or at 1. Three inputs give eight situations and four give sixteen, and in general $n$
inputs give exactly $2^n$.

| inputs | situations |
|---|---|
| 2 | 4 |
| 3 | 8 |
| 4 | 16 |
| 8 | 256 |

If you write down every situation and what the output should be in each one, you've said everything
there is to say about what the circuit does. That list is called a **truth table**, and it is the
complete design.

Most of engineering doesn't work this way. If you write a program that adds two numbers, you can't
test it on every pair of numbers, and if you design a bridge, you can't try it under every load. In
digital logic the list of cases is finite, so you can check all of them and then stop.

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

Given the XOR table, it doesn't draw your four NANDs. It draws two AND gates feeding a single OR
gate, plus inverters so that both `a` and *not* `a` are available to the AND gates. That circuit
uses different kinds of gate from yours, a different number of them, wired a different way, and
yet when you toggle all four input combinations it gives the same four rows, so it is also XOR.

Both circuits are correct, because a circuit is judged by its table rather than by its picture,
and both pictures satisfy the same four rows.

CircuitVerse draws that shape because it reads your table one row at a time. Every row you marked
`1` becomes one AND gate that fires on exactly that combination, and the OR gate at the end says
"fire if any of them did". Then it simplifies the result: wherever two of those rows differ in
only one input, it draws a single AND gate that ignores that input instead of two. The two XOR
rows that give 1, `01` and `10`, differ in both inputs, so nothing merges, and you get one AND
gate per row. A row of AND gates feeding one OR gate is called a sum of products, and it's the
standard way to turn any table into a circuit. It's the same procedure as the one in
[Building every gate from NAND](../guide/one-gate-is-enough.md), and it's the reason any table
can be built.

> A circuit is right when it matches the table on all $2^n$ rows, not when it looks like the one
> you were shown.

The same dialog also accepts a Boolean expression in CircuitVerse's own notation (it has no `^` for
XOR, so you spell XOR out as `AB'+A'B`). Lab 03, Part 2 covers the notation, and
[CircuitVerse troubleshooting](../reference/circuitverse-survival-guide.md#combinational-analysis-messages)
lists the dialog's error messages.

## Truth tables and timing

A truth table says what comes out of a circuit, but nothing about when it comes out. It doesn't
tell you that the answer takes a moment to settle, that one output arrives later than another, or
that a long circuit is slower than a short one, because every row is written as though the answer
were instant. In a real circuit it isn't instant, and
[Where the carry goes](../guide/where-the-carry-goes.md) shows the circuit where that delay stops
being a detail you can ignore.

## Common mistakes

*"There is a correct circuit for this job."* There is a correct *table*, and usually dozens of
circuits that satisfy it, including yours, CircuitVerse's and whatever a synthesis tool picks in
DD103. All of them are right; they differ in size and speed, but not in correctness.

Treat a half-filled table as a bug rather than a draft. Any row still showing `x` (*don't care*)
is a row where you haven't said what the circuit should do, so whatever the circuit ends up doing
there wasn't your decision. Fill in every row before you build.

Checking three rows out of four doesn't count as checking the circuit, because the row you skipped
is where the fault will be. There are only four rows, so check all four.

Next: [Adding one bit](../guide/adding-one-bit.md), where you write down a table for addition and find
that you've already built both of the gates it needs.
