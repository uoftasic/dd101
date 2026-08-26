# The table is the design

**Question this page answers:** *How do I know when my circuit is right?*

You have built gates out of NAND. You know what AND does and what XOR does. Here is the
question nobody has answered yet: when you wire five gates together and the light turns on,
**how do you know it is the light that was supposed to turn on?**

The answer is the most useful idea in this course, and it is almost embarrassingly simple.

## Digital logic has a finite number of questions

Think about what you are actually building. A circuit with two inputs can be handed four
different situations, and that is all: `00`, `01`, `10`, `11`. There is no fifth. There is no
input you forgot, no edge case waiting six months to appear, no value the user might type that
you did not think of.

Three inputs give you eight situations. Four give sixteen. In general, $n$ inputs give exactly
$2^n$.

| inputs | situations |
|---|---|
| 2 | 4 |
| 3 | 8 |
| 4 | 16 |
| 8 | 256 |

**Write down every situation and what the output should be, and you have said everything there
is to say about the circuit.** That list is called a **truth table**, and it is not a way of
describing a design. It *is* the design.

> This is worth sitting with for a moment, because it does not work anywhere else. If you write
> a program that adds two numbers, you cannot test every pair of numbers. If you design a
> bridge, you cannot try every load. Here you can. Digital logic is one of the very few places
> a human being gets to check **all** of the cases and then stop.

## Two different pictures, one table

Here is the XOR table — output is 1 when the inputs disagree:

| a | b | y |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

You have already built this out of four NAND gates. Now watch a machine build it a completely
different way, and get the same table.

Open **[CircuitVerse](https://circuitverse.org/simulator)**. In the top menu bar choose
**Tools → Combinational Analysis**. A small dialog appears with these fields:

- *Enter Input names separated by commas:* — type `a, b`
- *Enter Output names separated by commas:* — type `y`
- *OR*
- *Enter Boolean Function:* — leave this **empty**
- a checkbox, *I need a decimal column.* — tick it if you like, it just numbers the rows

Click **Next**.

### The thing that will confuse you first

You now get a four-row table, and **every cell in the `y` column says `x`**, not `0`.

That is normal and it is not a bug. `x` means *don't care* — "I have not told you what this row
should do." **Click a cell to cycle it: `x` → `0` → `1` → `x`.** Click your way to the XOR
column: `0`, `1`, `1`, `0`, top to bottom.

Then press **Generate Circuit**.

### Predict before you look

Before you read on, commit to an answer: **what will it draw?** You built XOR out of four NAND
gates. Write down whether you expect four NANDs.

It will not be four NANDs. It draws **two AND gates feeding a single OR gate**, plus inverters,
so that both `a` and *not* `a` are available to those AND gates. That is a different circuit
from yours. Different kinds of gate, a different number of them, wired a different way.

Toggle all four input combinations and check the output against the table above.

**It is also XOR.** Both circuits are correct, because correctness was never about the picture.
It was about the table, and both pictures satisfy the same four rows.

> **Why it drew *that* one.** CircuitVerse reads your table one row at a time. Every row you
> marked `1` becomes one AND gate that fires on exactly that combination, and the OR gate at
> the end says "fire if any of them did." Then it simplifies. This shape — a row of ANDs into
> one OR — is called **sum of products**, and it is the standard way to turn any table into a
> circuit. Which is why *any* table can be built: you now have a recipe that never fails.

**The reflex to keep:**

> A circuit is right when it matches the table on all $2^n$ rows — not when it looks like the
> one you were shown.

## The Boolean Function box, and the trap in it

That same dialog has a second way in: type an expression into **Enter Boolean Function** and
CircuitVerse fills the table in for you. Its notation is not the notation you may have seen:

| you want | you type |
|---|---|
| AND | put the letters together — `AB` |
| OR | `+` — as in `A+B` |
| NOT | a trailing apostrophe — `A'` |
| grouping | ordinary brackets — `(A+B)C` |

**There is no `^` and no `*`.** Type `A^B` for XOR and you get an alert that says:

```
One of the characters is not allowed.
```

The characters it will accept are letters, `0`, `1`, `+`, `'`, brackets and spaces —
nothing else. XOR has to be spelled out the long way, as `AB'+A'B`. Try it: you get the same
four rows you just clicked in by hand.

Three more messages from that dialog, so they do not surprise you:

| What you see | What you did |
|---|---|
| `Use Either Combinational Analysis Or Boolean Function To Generate Circuit!` | You filled in the input/output names **and** the Boolean Function box. Pick one, clear the other |
| `Enter Input / Output Variable(s) OR Boolean Function!` | You filled in neither, or only one of the two name boxes |
| `You can only have 8 variables at a time.` | Your Boolean expression used more than eight different letters. Eight is 256 rows, and that is its ceiling |

## What a table cannot tell you

Be honest about the limits of the idea, because you will meet them in the next courses.

A truth table says **what** comes out. It says nothing about **when**. It does not tell you that
the answer takes a moment to settle, or that one output arrives later than another, or that a
long circuit is slower than a short one. Every row is written as though the answer were
instant.

It is not instant, and in [Where the carry goes](guide/where-the-carry-goes.md) you will build the
exact circuit where that stops being a detail.

## The part that trips people up

**"There is a correct circuit for this job."** There is not. There is a correct *table*, and
usually dozens of circuits that satisfy it — yours, CircuitVerse's, and whatever a synthesis
tool picks in DD103. They are all right. They differ in size and speed, not in truth.

**A half-filled table is a bug, not a draft.** Any row still showing `x` is a row where you have
not said what the circuit should do — so whatever it does there is not your decision any more.
Fill in every row before you build.

**Checking three rows out of four is checking nothing.** The one you skipped is where the fault
lives. There are only four. Do all four.

---

Now put the idea to work on something you actually want: next is
[Adding one bit](guide/adding-one-bit.md), where you write down a table for addition — and discover
you have already built both of the gates it asks for.
