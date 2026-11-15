# Adding one bit

This page shows what addition looks like as logic, which is where gates start doing arithmetic.
You won't design the adder so much as write down its truth table, and once the table is written
the adder is already in it. Get a pen, because you'll fill in four rows yourself.

## Adding by hand

Add two one-bit numbers. There are four sums, and you can do all four in your head:

$$0 + 0 = 0 \qquad 0 + 1 = 1 \qquad 1 + 0 = 1 \qquad 1 + 1 = \;?$$

In decimal the last one is 2. Binary writes 2 as `10`, which needs two bits, so adding two
one-bit numbers always gives a two-bit answer. In the other three sums the left-hand bit is a
leading zero, and you don't usually notice it.

The circuit therefore needs two outputs. Call the right-hand bit **`sum`**, and the left-hand bit
**`carry`**, because it's the digit you carry into the next column, the same way you do on paper.
These are the names you'll put on the pins in Lab 03, the names Lab 03's CircuitVerse test looks
for, and the names DD102's SystemVerilog uses.

> Textbooks usually shorten them to `s` and `c`, and nandgame called them `h` and `l`, but they're
> the same two wires every time. This course spells the names out so that the label you type into a
> tool is the word you've just read.

## The table

Write down all four situations, with both output columns:

| a | b | carry | sum |
|---|---|-------|-----|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

Those four rows are a complete specification of one-bit addition. There are no other cases, so
once you've written them down you're finished.

## One column at a time

Rather than reading the table as a whole, look at one output column at a time and pretend the
other one isn't there.

Cover the `carry` column with your thumb. What's left is `a`, `b` and a column reading `0 1 1 0`,
which is 1 when the inputs disagree. That's XOR, the table from
[Truth tables](../guide/the-table-is-the-design.md).

Now cover `sum` instead. The `carry` column reads `0 0 0 1`, so it's on only when *both* inputs
are on, and that's AND.

$$\text{sum} = a \oplus b \qquad\qquad \text{carry} = a \wedge b$$

Nobody had to decide that XOR felt right for sums. Both gates came out of a table you wrote by
copying down four sums you already knew how to do. This circuit is called the **half adder**, but
the name came after the table, and so did the picture.

The same method works for any number of outputs, because a circuit with three outputs is three
separate problems that happen to share their inputs. You split the table by column, solve each
column on its own, and then draw the results side by side. You'll use this on the next page, and
it's also what a synthesis tool does in DD103.

## Building and testing it

In [Lab 03](../labs/lab-03-half-adder-overview.md) you build this half adder in CircuitVerse from the
Xor you made in Lab 02 and an And gate, label its pins `a`, `b`, `carry` and `sum`, and check its
four rows.

The labels matter more than you might expect. CircuitVerse's testbench finds your inputs and
outputs by their labels and by nothing else, so it can't see an output that has no label. In
[Lab 03, Part 7](../labs/lab-03-half-adder-overview.md#part-7-break-the-test-on-purpose) you remove a
label on purpose and watch the test fail to find the output. That's a different kind of failure
from a wrong answer, because the check never ran at all. A test that can't find your circuit will
never fail on a mistake in it, and a test that never fails tells you nothing.

## The missing carry input

The half adder has two inputs, `a` and `b`. Now go back to adding on paper, and add `11 + 01`. In the right-hand column you add two digits,
but in the next column you add two digits plus the carry that came in from the right, which makes
three things to add.

The half adder has nowhere to put the third one. Without an input for the incoming carry, it can
only ever handle the first column of a sum, and that's why it's called a *half* adder.

## Common mistakes

*"Addition is one operation, so it has one answer."* Its answer has two bits, and the second bit
is the reason [Where the carry goes](../guide/where-the-carry-goes.md) exists. If you see
something that adds and has only one output, look harder, because the carry will be somewhere.

*"I'll label things later."* Later means after you've wired everything, and by then the
testbench can't see your circuit, and its error message points at a component you're sure you
built.

Next: do [Lab 03](../labs/lab-03-half-adder-overview.md), where you build this half adder and test it.
Then read [Where the carry goes](../guide/where-the-carry-goes.md), which covers the three-input
version with its eight-row table and explains why adders are built in chains.
