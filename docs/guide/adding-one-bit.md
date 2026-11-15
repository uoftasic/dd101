# Adding one bit

What does addition look like as logic? This page turns gates into arithmetic, and you don't design
the adder: you write down its table, and the adder is already in it. Get a pen; you'll fill in four
rows.

## Adding by hand

Add two one-bit numbers. There are four sums, and you can do all four in your head:

$$0 + 0 = 0 \qquad 0 + 1 = 1 \qquad 1 + 0 = 1 \qquad 1 + 1 = \;?$$

In decimal the last one is 2. In binary, 2 is written `10`, and that doesn't fit in one bit. So
adding two one-bit numbers gives a two-bit answer, always. You usually get a leading zero and
don't notice.

The circuit therefore needs two outputs. Call the right-hand bit **`sum`**, and the left-hand bit
**`carry`**, because it's the digit you carry into the next column, the same way you do on paper.
These are the names you'll put on the pins in Lab 03, the names its checker looks for, and the names
DD102's SystemVerilog uses.

> Textbooks usually shorten them to `s` and `c`, and nandgame called them `h` and
> `l`. They're the same two wires every time. This course spells them out so that the label you
> type into a tool is the word you just read.

## The table

Write down all four situations, with both output columns:

| a | b | carry | sum |
|---|---|-------|-----|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

That is a complete specification of one-bit addition. Four rows, and you're finished.

## One column at a time

Don't read the table as a table. Look at one output column at a time and pretend the other one
isn't there.

Cover the `carry` column with your thumb. What's left is `a`, `b`, and a column reading `0 1 1 0`.
That's XOR, 1 when the inputs disagree: the table from [Truth tables](../guide/the-table-is-the-design.md).

Now cover `sum` instead. The `carry` column reads `0 0 0 1`, on only when *both* inputs are on.
That's AND.

$$\text{sum} = a \oplus b \qquad\qquad \text{carry} = a \wedge b$$

Nobody chose XOR because it felt right for sums. The two gates fell out of a table you wrote down by
copying four sums you already knew how to do. This circuit is called the **half adder**, but the
name came afterwards, and so did the picture.

A circuit with three outputs is three separate problems that happen to share inputs. Split the
table by column, solve each column on its own, then draw them side by side. You'll use this on the
next page, and it's what a synthesis tool does in DD103.

## Building and testing it

In [Lab 03](../labs/lab-03-half-adder-overview.md) you build this half adder in CircuitVerse from the
Xor and And you made in Lab 02, label its pins `a`, `b`, `carry` and `sum`, and check its four rows.

Labels matter more than they look. CircuitVerse's testbench finds your inputs and outputs by their
labels and by nothing else, so an unlabelled output is invisible to it. In
[Lab 03, Part 7](../labs/lab-03-half-adder-overview.md#part-7-break-the-test-on-purpose) you remove a
label on purpose and watch the test fail to find the output. That's a different failure from a
wrong answer: the check never ran. A test that can't find your circuit will never fail, and a test
that never fails tells you nothing.

## The missing carry input

Count the half adder's inputs: two.

Now go back to adding on paper. Add `11 + 01`. In the right-hand column you add two digits. In the
next column you add two digits and the carry that came in from the right: three things, not
two.

The half adder has nowhere to put the third one. With no input for a carry coming in, it can only
ever handle the first column of a sum. That's why it's called a *half* adder.

## Common mistakes

*"Addition is one operation, so it has one answer."* It has two bits of answer, and the second
one is the reason the next page exists. Anywhere you see a single output on something that adds,
look harder: the carry is somewhere.

*"I'll label things later."* Later is after you've wired everything, and by then the testbench
can't see your circuit and the error message points at a component you're sure you built.

Next: do [Lab 03](../labs/lab-03-half-adder-overview.md), where you build this half adder and test it.
Then read [Where the carry goes](../guide/where-the-carry-goes.md): the three-input version, an
eight-row table, and why adders are built in chains.
