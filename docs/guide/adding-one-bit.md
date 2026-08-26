# Adding one bit

**Question this page answers:** *What does addition actually look like as logic?*

Everything so far has been gates for their own sake. This page is where it turns into
arithmetic — and the surprise is that you do not design the adder. **You write down the table
and the adder is already in it.**

Get a pen. You are going to fill in four rows.

## Do it by hand first

Add two one-bit numbers. There are four sums, and you can do all four in your head:

$$0 + 0 = 0 \qquad 0 + 1 = 1 \qquad 1 + 0 = 1 \qquad 1 + 1 = \;?$$

The last one is the interesting one. In decimal it is 2. In binary, 2 is written `10` — and
that will not fit in one bit.

This is the first genuinely important thing on the page: **adding two one-bit numbers gives you
a two-bit answer.** Not sometimes. Always — you just usually get a leading zero and do not
notice.

So the circuit needs two outputs, not one. Call the right-hand bit **`sum`**, and the
left-hand bit **`carry`**, because it is the digit you carry into the next column, the
same way you do on paper. Those are the names Lab 03 had you put on the pins, the names its
checker looks for, and the names DD102's SystemVerilog will use.

> Textbooks usually shorten them to **`s`** and **`c`**, and nandgame called them **`h`** and
> **`l`**. Same two wires every time. This course spells them out so that the label you type
> into a tool is always the word you just read.

## The table

Now write down all four situations, with both output columns:

| a | b | carry | sum |
|---|---|-------|-----|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

That is a complete specification of one-bit addition. There is nothing else to say about it,
ever. Four rows, and you are finished.

## Read the columns one at a time

Here is the move. Do not look at the table as a table. **Look at one output column at a time,
and pretend the other one is not there.**

Cover the `carry` column with your thumb. What is left is `a`, `b`, and a column reading
`0 1 1 0`.

You have seen that. It is XOR — 1 when the inputs disagree. Exactly the table from
[The table is the design](guide/the-table-is-the-design.md).

Now cover `sum` instead. The `carry` column reads `0 0 0 1` — on only when *both* inputs are on.
That is AND.

$$\text{sum} = a \oplus b \qquad\qquad \text{carry} = a \wedge b$$

**Nobody designed that.** Nobody chose XOR because it felt right for sums. The two gates fell
out of a table you wrote down by copying four sums you already knew how to do. This circuit has
a name — the **half adder** — but the name came afterwards, and so did the picture.

> **The habit worth stealing:** a circuit with three outputs is three separate problems that
> happen to share inputs. Split the table by column, solve each column on its own, then draw
> them side by side. You will use this again on the very next page, and it is exactly what a
> synthesis tool does in DD103.

## Build it

Open **[CircuitVerse](https://circuitverse.org/simulator)**. The panel on the left is
**Circuit Elements**, and it is grouped into **Input**, **Output**, **Gates**,
**Decoders & Plexers**, **Sequential Elements**, **Annotation** and **Misc**.

You need six elements:

- two **Input** from the *Input* group
- one **Xor Gate** and one **And Gate** from the *Gates* group
- two **Output** from the *Output* group

Drag them out, wire them, and click an input to toggle it between 0 and 1.

### Label everything, now, before you wire anything

Click each element. A **Properties** panel appears on the right with the element's type at the
top and a field called **Label:**. Set them:

| element | Label |
|---|---|
| first Input | `a` |
| second Input | `b` |
| Output on the Xor Gate | `sum` |
| Output on the And Gate | `carry` |

This feels like tidiness. It is not. CircuitVerse's testbench **finds your inputs and outputs
by their labels and by nothing else** — [CircuitVerse's own
documentation](https://docs.circuitverse.org/chapter7/chapter7-testcircuits) says so outright:
*"The testbench uses the element labels to identify Input and Output elements. So make sure
they are labelled the same as that in the tests."* An unlabelled output is invisible to it.

## Let the tool tell you it is right

You could toggle four combinations by hand. Do that first — it takes ten seconds and it is the
honest check. Then make the machine do it, because that is the habit that scales.

At the bottom of the simulator there is a **Testbench** panel. Before you have made a test it
says:

```
No Test is attached to the current circuit
```

Click **Attach Test**.

> **If nothing happens, it is not you.** The test creator opens in a **pop-up window** at
> `circuitverse.org/testbench`. A browser with pop-ups blocked swallows it silently and you
> get no error at all. Allow pop-ups for `circuitverse.org` and click again.

In the creator: give it a Title, choose **Combinational Test**, add two inputs with the `+`
next to **INPUTS** and label them `a` and `b`, add two outputs under **OUTPUTS** labelled `carry`
and `sum`, leave every **Bitwidth** at 1, and type in your four rows. Then attach it.

Back in the simulator, press **Validate**. What you want is:

```
All good. No validation errors
```

Then press **Run All**, and read the **Tests Passed** count. Four out of four is the verdict.
Nothing else counts as done.

### Now cause a failure on purpose

Reading a FAIL is a skill, and the cheapest time to practise is when you know exactly what you
broke.

Click the Output you labelled `carry`, clear its **Label:** field, and press **Validate** again.
Instead of the tick you get *Please fix these errors to run tests*, and a two-column table:

| Identifier | Error |
|---|---|
| `carry` | `Output is not present in the circuit` |

Read that literally. It is not saying your circuit is wrong — your gates are untouched and
still correct. It is saying **the test cannot find the thing it was told to look at.** That
distinction, between *a wrong answer* and *a check that never ran*, is worth more than the
adder. A test that cannot find your circuit will never fail, and a test that never fails tells
you nothing.

Put the label back. Validate. Run All. Four of four.

> The dialog also offers an **Auto Fix** button, which will invent the missing element for you.
> Resist it here. You want to see the error, not have it tidied away.

## What this thing cannot do

Look at your half adder and count its inputs. Two.

Now go back to adding on paper. Add `11 + 01`. In the right-hand column you add two digits. In
the *next* column you add two digits **and the carry that came in from the right** — that is
three things, not two.

Your circuit has nowhere to put the third one. It has no input for a carry coming in, so it can
only ever be used for the very first column of a sum, and every column after that is beyond it.

**That is why it is called a *half* adder.** The name is a warning label.

## The part that trips people up

**"Addition is one operation, so it has one answer."** It has two bits of answer, and the
second one is the entire reason the next page exists. Anywhere you see a single output on
something that adds, look harder — the carry is somewhere.

**"I'll label things later."** Later is after you have wired everything, and by then the
testbench cannot see your circuit and the error message points at a component you are sure
you built.

**A green Validate is not a passing test.** `All good. No validation errors` means the test
*can find* your inputs and outputs. It says nothing about whether they are correct. **Run All**
is the one that answers that.

---

Next: [Where the carry goes](guide/where-the-carry-goes.md) — the three-input version, an eight-row
table, and the reason adders are built in chains.
