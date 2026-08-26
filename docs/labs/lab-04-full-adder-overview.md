# Lab 04 — The full adder

Lab package (offline checker + the handoff worksheet):
[`labs/lab-04-full-adder/`](https://github.com/uoftasic/dd101/tree/main/labs/lab-04-full-adder).

**The question this lab answers:** *How do you add numbers that are bigger than one bit?*

**This is the lab you keep.** Everything before it was practice for this one page. At the end
you will have a drawing and an eight-row table, on paper, and DD102 opens by putting them on
the desk next to an empty `full_adder.sv`. That is not a metaphor — it is literally the first
thing that happens in the next course.

## Prerequisites

- [Lab 03](labs/lab-03-half-adder-overview.md) finished — a working `half_adder` subcircuit with pins
  labelled `a`, `b`, `carry`, `sum`, saved to a `.cv` file
- A printer, or a phone camera, or a sheet of paper and a pen. **You will need one of these.**

## Objectives

- Build a three-input adder from two half adders and an Or
- Verify **all eight** rows by toggling, and get a machine verdict on them
- Watch a second, completely different circuit compute the identical table
- Produce the drawing and the table that DD102 begins with

## Theory (short)

Your half adder is called *half* because of what it cannot do: there is nowhere to put a carry
coming *in* from the column to its right.

Adding two four-bit numbers is four one-bit additions in a row, and each one needs three
inputs — the two bits from this column, and whatever the previous column carried. So:

$$\text{sum} + 2 \times \text{cout} \;=\; a + b + c_{\text{in}}$$

Three inputs. Two outputs. The largest total is $1+1+1 = 3$, which is `11` in binary, so two
output bits is still enough.

**Build it out of the thing you already have.** Add `a` and `b` with one half adder. Add that
result to `cin` with a second half adder. Then notice that *at most one* of those two half
adders can ever produce a carry — so an Or of the two carries is the carry out.

$$\text{full adder} \;=\; \text{half adder} + \text{half adder} + \text{Or}$$

That is three blocks, and it is exactly the shape [Lab 01](labs/lab-01-nand-is-enough-overview.md)
scored at 3 components.

## Procedure

### 1 — Draw it

- **Try this:** New circuit, call it `full_adder`.
  1. Three **Input** elements, labelled `a`, `b`, `cin`.
  2. Two **Insert SubCircuit** copies of `half_adder` (`Shift + C`, twice).
  3. One **Or Gate**.
  4. Two **Output** elements, labelled `cout` and `sum`.
  5. Wire it: `a` and `b` into the first half adder. That half adder's `sum` and `cin` into
     the second. The second half adder's `sum` is your `sum` output. Both half adders'
     `carry` outputs into the Or Gate, and the Or Gate into `cout`.

- **What you should see:** a drawing that fits on one screen — eight elements and eight
  wires — with no red highlighting.

  If you get
  `Contention Error: One or more bus contentions in the circuit (check highlighted nodes)`,
  two outputs are fighting over one wire — most likely both `carry` outputs went straight to
  `cout` instead of through the Or Gate. One driver per wire.

### 2 — Walk all eight rows

- **Try this:** Toggle through `000`, `001`, `010`, `011`, `100`, `101`, `110`, `111` in that
  order and write down `cout` and `sum` each time. **Read them off the screen**, one row at a
  time, in order. Do not fill this in from arithmetic — you are testing your circuit, and a
  table you derived cannot test anything.

- **What you should see:**

  | a | b | cin | cout | sum | | `cout sum` in binary | = | a + b + cin |
  |---|---|-----|------|-----|---|---|---|---|
  | 0 | 0 | 0 | 0 | 0 | | `00` | = | 0 |
  | 0 | 0 | 1 | 0 | 1 | | `01` | = | 1 |
  | 0 | 1 | 0 | 0 | 1 | | `01` | = | 1 |
  | 0 | 1 | 1 | 1 | 0 | | `10` | = | 2 |
  | 1 | 0 | 0 | 0 | 1 | | `01` | = | 1 |
  | 1 | 0 | 1 | 1 | 0 | | `10` | = | 2 |
  | 1 | 1 | 0 | 1 | 0 | | `10` | = | 2 |
  | 1 | 1 | 1 | 1 | 1 | | `11` | = | 3 |

  Every row of the right-hand column is just $a+b+c_{\text{in}}$ counted on your fingers. The
  circuit agrees with your fingers eight times out of eight. That is the whole claim.

- **Get the verdict.** Open
  [`check.html`](https://uoftasic.com/dd101/check/full-adder.html) — **it opens in a new tab,
  nothing to download.** (The lab package ships the same file, so if you would rather have a
  copy on your own machine you can double-click that one and it runs with the network off.)
  Type your eight rows in.

  ```
  PASS — all 8 rows match the reference. This table is finished.

  Tables finished: 1 of 1.
  ```

  A wrong row is named, with the arithmetic:

  ```
  FAIL — 1 row disagrees, 0 still blank.
    * row 8 (a=1 b=1 cin=1): you wrote sum=0; the reference says sum=1.  1 + 1 + 1 = 3, which is 11 in binary: cout=1, sum=1.
  ```

- **Why an engineer cares:** eight rows is the *entire* behaviour of this circuit. Not a
  sample, not a spot check — every input it can ever be given is on that page. This is the last
  design in your career small enough for that to be true, and it is worth noticing how it
  feels, because from here on "have I tested everything?" stops having a yes.

### 3 — Predict, then watch it be right for the wrong reasons

CircuitVerse can build a circuit *from* a truth table. You are going to give it yours and see
what it comes up with.

- **Try this:** **Tools → Combinational Analysis** (`Shift + A`).
  1. `Enter Input names separated by commas:` → `a, b, cin`
  2. `Enter Output names separated by commas:` → `cout, sum`
  3. Leave the boolean-function box empty. Tick `I need a decimal column.` if you want the row
     numbers. Press **Next**.
  4. A truth table appears with eight rows and both output columns full of `x`. **Clicking an
     output cell cycles it `x` → `0` → `1` → `x`.** Enter your eight rows.
  5. **Before you press `Generate Circuit`, predict two things**: what the circuit will look
     like, and how many of the eight rows it will disagree with yours on.

- **What you should see:** the row disagreement count is **zero**, and the circuit looks
  nothing like yours.

  You drew three blocks. CircuitVerse draws a column of **Not** gates on the left, a bank of
  **And** gates in the middle, and one **Or** gate per output on the right, plus a stray
  constant element labelled `_C_`. No half adders, no shared structure, no carry — one And gate
  per combination that produces a `1`, all Or'd together. It is called **sum of products**, and
  it is the most mechanical possible way to turn a table into gates.

  Toggle it through all eight rows. It matches your circuit every time.

- **Why an engineer cares.** This is the most important sentence in DD101:

  > **A truth table does not have *a* circuit. It has infinitely many, and they are all
  > correct.**

  Your version is small and made of reusable parts. The generated version is large, flat, and
  utterly regular. Both are right, because *right* means "agrees with the table". The table is
  the **specification**; a drawing is one **implementation**; and the gap between those two
  words is where the entire rest of this track lives.

  In DD102 you will hand the same table to a computer as SystemVerilog, and a tool called a
  synthesizer will choose a *third* implementation you did not draw. In DD103 you will make it
  choose a fourth, and a fifth, and measure how much silicon each one costs. You will not be
  surprised, because you already saw two.

  > **The reflex:** when someone shows you a circuit and asks "is it right?", the only
  > answerable version of that question is "does it match the table?" Ask for the table first.

  **Delete the generated circuit when you are done looking at it.** It is a demonstration, not
  your design.

### 4 — Get it out of the browser

Three copies, because browsers lose things.

1. **Project → Export as file** → `full_adder.cv` on your disk. This is the copy that survives
   clearing your browser data.
2. **Tools → Download Image** (`Ctrl + D`) → **PNG**, **Full Circuit View**, resolution **2x**,
   *Transparent Background* **off** (a transparent PNG looks blank in a lot of viewers, and you
   will want to look at this on a phone). SVG is also offered and is sharper if you have
   somewhere to open it.
3. **Project → Save Offline** for convenience.

### 5 — Put it on paper. This is the deliverable.

- **Try this:** Print
  [`worksheet-full-adder.md`](https://github.com/uoftasic/dd101/blob/main/labs/lab-04-full-adder/worksheet-full-adder.md)
  (or print this page — the blank version is below). Then, **by hand**:

  1. Redraw your full adder in the box. Boxes and lines are fine; it does not have to be
     pretty. Label every wire: `a`, `b`, `cin`, `cout`, `sum`, and the two internal signals
     between the half adders.
  2. Copy your eight rows into the blank table, from your own circuit.
  3. Photograph it, or keep the sheet somewhere you will find it in a month.

- **Why an engineer cares — and why this is paper on purpose.** You will type this out by hand
  in DD102. **That is deliberate.** There is no export button in this course, not because the
  tools lack one but because we turned it off:

  - nandgame has no export at all — the word `verilog` does not appear anywhere in its program.
  - CircuitVerse's **Export Verilog** is broken in exactly the way this design would break it
    ([issue #5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328), open since
    2025-01-17, still open, and reported *with a half adder*: it emitted `assign xor_0_out = B ^ B;`,
    which is `0` for every input, with no error message).
  - Most importantly, **the transcription is the lesson.** DD102's one-line brief is "create
    your diagram and transcribe it to RTL". A tool that did that for you would not be a bridge
    across the gap between a picture and a language. It would be a detour around the only part
    that teaches you anything.

  Your eight rows have a second job waiting for them, too: in DD102 they become the expected
  values in a testbench we supply. Your own table is what proves your own SystemVerilog
  correct. Get them from your circuit, not from this page.

## The blank worksheet

Print from here if you would rather not open the repo.

**Name:** ____________________  **Date:** ____________

### My full adder

> Draw it. Three blocks or nine gates, either is fine. Label `a`, `b`, `cin`, `cout`, `sum`,
> and the two wires running between the half adders.

```
┌────────────────────────────────────────────────────────────────────┐
│                                                                    │
│                                                                    │
│                                                                    │
│                                                                    │
│                                                                    │
│                                                                    │
│                                                                    │
│                                                                    │
│                                                                    │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
```

### My truth table

> Read every row off your own circuit. Eight rows, in this order.

| a | b | cin | cout | sum | `cout sum` = | a + b + cin = |
|---|---|-----|------|-----|--------------|---------------|
| 0 | 0 | 0 |   |   |   |   |
| 0 | 0 | 1 |   |   |   |   |
| 0 | 1 | 0 |   |   |   |   |
| 0 | 1 | 1 |   |   |   |   |
| 1 | 0 | 0 |   |   |   |   |
| 1 | 0 | 1 |   |   |   |   |
| 1 | 1 | 0 |   |   |   |   |
| 1 | 1 | 1 |   |   |   |   |

**Checked in `check.html`:** ☐ PASS, all 8 rows

**Files I kept:** ☐ `full_adder.cv`  ☐ `full_adder.png`  ☐ this sheet

## Expected results

```
Tables finished: 1 of 1.
```

- A `full_adder` circuit built from two `half_adder` subcircuits and one Or Gate
- A `.cv` file and a `.png` on your own machine
- **A sheet of paper with a drawing and eight filled-in rows**

You are done when you can answer these in one sentence each, without looking:

1. Why is the half adder called *half*?
2. Why is an Or enough for the carry out — what makes it impossible for both half adders to
   carry at once?
3. Your circuit and the generated one look nothing alike and disagree on nothing. Which of
   them is the specification?
4. What is the row of the table where `cout` and `sum` are both `1`, and what number is that?

## What happens next

DD102 starts with your sheet of paper and an empty file called `full_adder.sv`. You will type
your drawing into it, line by line, and then run it against a testbench built out of your eight
rows. Bring the paper.

## Links

- [Lab package](https://github.com/uoftasic/dd101/tree/main/labs/lab-04-full-adder) ·
  [offline checker](https://uoftasic.com/dd101/check/full-adder.html) ·
  [printable worksheet](https://github.com/uoftasic/dd101/blob/main/labs/lab-04-full-adder/worksheet-full-adder.md)
- Previous: [Lab 03 — The half adder](labs/lab-03-half-adder-overview.md)
- Stuck, or want someone to look at your drawing? [Team Discord](https://discord.gg/hrJnP5UsGz).
- Next course: [DD102 — Digital Logic & FPGAs](https://uoftasic.com/dd102/).
