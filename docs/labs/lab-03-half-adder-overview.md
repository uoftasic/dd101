# Lab 03 — The half adder

Lab package (offline checker + worksheet):
[`labs/lab-03-half-adder/`](https://github.com/uoftasic/dd101/tree/main/labs/lab-03-half-adder).

**The question this lab answers:** *At what point does a pile of gates become arithmetic?*

Nothing in [Lab 02](labs/lab-02-gates-from-one-gate-overview.md) knew what a number was. You wired up
four truth tables and none of them meant anything; `1` was just the name of a voltage.

This lab changes that with **no new parts**. You are going to take the Xor and the And you
already built, put them side by side, and then *read their two outputs together as a two-digit
binary number*. That single act of reading is the whole difference between logic and
arithmetic, and it is worth slowing down for.

Along the way you learn the one CircuitVerse feature the rest of the course depends on:
**subcircuits**. A circuit you have drawn can be packed into a single block and dropped into
another drawing. That is how [Lab 04](labs/lab-04-full-adder-overview.md) fits on one page.

## Prerequisites

- [Lab 02](labs/lab-02-gates-from-one-gate-overview.md) finished — five green tables, and a working
  Xor built from four Nand Gates that you saved
- The same browser you saved it in, or your exported `.cv` file

## Objectives

- Turn a circuit you drew into a reusable **subcircuit** with named pins
- Build a half adder and verify all four rows by toggling
- Read a pair of output bits as a single binary number
- Predict a gate count from parts you already priced, be off by one, and find the one

## Theory (short)

Add two single bits. There are exactly four cases:

$$0+0=0 \qquad 0+1=1 \qquad 1+0=1 \qquad 1+1=2$$

Three of those fit in one bit. The fourth does not — `2` is `10` in binary, and it needs two.
So a one-bit adder has **two** outputs: the low bit, called **sum**, and the high bit, called
**carry**.

Now look at the two columns separately.

- **sum** is `1` exactly when the inputs differ. That is Xor.
- **carry** is `1` exactly when both inputs are `1`. That is And.

You built both last lab. The adder is not a new invention; it is two old circuits and a
decision about how to read them.

> nandgame called these two outputs **`h`** and **`l`** — high and low. Same wires. From here
> on this course calls them **carry** and **sum**, because that is what DD102's SystemVerilog
> will call them.

## Procedure

### 1 — Pack the Xor into a block

CircuitVerse projects hold several **circuits** at once, listed under the **Circuit** menu,
and any one of them can be inserted into another as a block.

- **Try this:**
  1. **Circuit → New Circuit +** (`Shift + N`). Name it `xor4`.
  2. Draw your four-Nand-Gate Xor in it. The **Input** and **Output** elements you place
     become the *pins* of the block, and the **Label:** you give each one in the Properties
     panel becomes the pin's name. Label the inputs `a` and `b`, and the output `out`.
  3. Switch back to your first circuit (the tabs are along the bottom).
  4. **Circuit → Insert SubCircuit** (`Shift + C`), pick `xor4`, place it.

- **What you should see:** one block with three named stubs — `a`, `b`, `out` — that behaves
  exactly like the four gates inside it. Toggle its inputs and confirm you still get the Xor
  table before you build anything on top of it.

- **The message that means "you have not made one yet":**

  ```
  Looks like there are no other circuits which doesn't have this circuit as a dependency. Create a new one!
  ```

  That is CircuitVerse's own sentence, grammar and all. It appears in the Insert SubCircuit
  dialog when there is nothing eligible to insert — usually because you drew the Xor in the
  *same* circuit you are trying to insert it into. A circuit cannot contain itself, and
  CircuitVerse blocks the loop rather than hanging. Make a new circuit, move the Xor into it,
  try again.

- **Why an engineer cares:** you have just done, by hand, the thing that every level of this
  industry is built on. `xor4` is now a part with a name and an interface, and whoever uses it
  does not need to know there are four Nand Gates inside. In DD102 the same act is called
  *instantiating a module*; in DD103 the parts come from a factory's library and the interface
  is a datasheet. Same gesture, all the way up.

### 2 — Predict the gate count

- **Try this:** A half adder is `xor4` for the sum and an And for the carry. You priced both in
  [Lab 02](labs/lab-02-gates-from-one-gate-overview.md): Xor is 4 Nand Gates, And is 2. **Write your
  total down.**

$$4 + 2 = 6$$

- **What you should see:** your Lab 01 budget sheet says a half adder costs **5**. You are one
  gate over.

- **Where the one goes.** Look inside your Xor. The very first thing it computes, before
  anything else, is $\overline{a \cdot b}$ — a Nand of the two inputs. Now look at your And:
  it is a Nand of the two inputs, followed by an inverter. **The Nand at the front of your And
  is a gate you already have.** Delete it, tap the Xor's internal first node instead, and
  invert that.

$$\underbrace{4}_{\texttt{xor}} + \underbrace{2}_{\texttt{and}} - \underbrace{1}_{\text{the duplicate }\overline{a \cdot b}} = 5$$

- **Why an engineer cares:** the saving did not come from a cleverer adder. It came from
  noticing that two blocks you had already drawn were computing the same intermediate value,
  and that you were paying for it twice. That is called **common subexpression elimination**,
  it is one of the first things a synthesizer does to your SystemVerilog, and you just did it
  by looking.

  > **The reflex:** when two blocks sit next to each other, look at what each of them computes
  > *first*. Shared front ends are the cheapest optimisation there is, and they are invisible
  > from outside the blocks.

  Keeping the tidy 5-gate version is optional. **Keeping a version that works is not**, and
  [Lab 04](labs/lab-04-full-adder-overview.md) is easier if your half adder is a clean subcircuit rather
  than a clever one. Build whichever you like; just know why the two numbers differ.

### 3 — Fill the table by toggling

Make a new circuit called `half_adder` containing the Xor and the And, with Inputs labelled
`a` and `b` and Outputs labelled `carry` and `sum`.

- **Try this:** Walk all four input combinations in order — `00`, `01`, `10`, `11` — and write
  down both outputs each time. Read them off the screen. Do **not** fill this in from memory;
  the point of the exercise is that the circuit tells you, not that you tell the circuit.

- **What you should see:**

  | a | b | carry | sum | | read `carry sum` as binary | which is |
  |---|---|-------|-----|---|---|---|
  | 0 | 0 | 0 | 0 | | `00` | 0 |
  | 0 | 1 | 0 | 1 | | `01` | 1 |
  | 1 | 0 | 0 | 1 | | `01` | 1 |
  | 1 | 1 | **1** | **0** | | `10` | **2** |

  The last row is the entire lab. `1 + 1` is not `1`, and it is not an error — it is `2`, and
  `2` in binary is `10`, and the circuit put a `1` on the carry line and a `0` on the sum line
  because that is what `10` means.

- **Get the verdict.** Open
  [`check.html`](https://uoftasic.com/dd101/check/half-adder.html)
  from the lab package, fill in both tables, press **Check this table**.

  ```
  Tables finished: 2 of 2.
  ```

  If a row is wrong, the checker tells you which one and does the arithmetic for you:

  ```
  FAIL — 1 row disagrees, 0 still blank.
    * row 4 (a=1 b=1): you wrote sum=1; the reference says sum=0.  1 + 1 = 2, which is 10 in binary: carry=1, sum=0.
  ```

- **Why an engineer cares:** nothing in the circuit changed when you decided to call those two
  wires a number. The gates do not know. **Meaning is something you impose on wires from
  outside**, by agreeing what the bits stand for — and that agreement is exactly what a
  *specification* is. Every argument you will ever have about a chip is an argument about what
  the wires are supposed to mean, not about what they do.

### 4 — Save it as a subcircuit

Save `half_adder` the way you saved everything else: **Project → Save Offline** and
**Project → Export as file** to a `.cv` on your disk. You will insert this exact block twice
in the next lab.

## Expected results

```
Tables finished: 2 of 2.
```

Plus a project containing at least three circuits — your top-level sandbox, `xor4`, and
`half_adder` — and a `.cv` file on your own machine.

You are done when you can answer these in one sentence each:

1. Which output of the half adder is Xor, which is And, and why?
2. What does the `1` in the carry column *mean*, in a sentence with the word "two" in it?
3. Why is a half adder 5 Nand Gates and not 6?
4. What has to be true about two circuits before one can be a subcircuit of the other?


## The blank worksheet

Print from here if you would rather not open the repo. Everything you need is on this page — you never have to download anything to finish this lab.

Fill in from your own circuit, by toggling. Then type it into [`check.html`](https://uoftasic.com/dd101/check/half-adder.html).

Name: ______________________  Date: ____________

### 1. Your Xor subcircuit

Check it still works *before* you build anything on top of it.

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Pins labelled: ☐ `a`  ☐ `b`  ☐ `out`

### 2. Predict the gate count

```
Your Xor cost                        ____ Nand Gates   (Lab 02 target 4)
Your And cost                        ____ Nand Gates   (Lab 02 target 2)

Prediction for the half adder:       ____ Nand Gates
Lab 01's target for Half Adder:         5 Nand Gates

The gap:                             ____ gate(s)
```

Where does the gap come from? (One sentence, with the words "already" and "twice" in it.)

______________________________________________________________________

### 3. The half adder

| a | b | carry | sum | read `carry sum` as binary | which is |
|---|---|-------|-----|----------------------------|----------|
| 0 | 0 | | | | |
| 0 | 1 | | | | |
| 1 | 0 | | | | |
| 1 | 1 | | | | |

The last row is the whole lab. Write out what it means:

`1 + 1 = ____`, which in binary is `____`, so carry is `____` and sum is `____`.

### Tally

```
Tables finished in check.html:  ____ of 2
```

### Saved

- ☐ Circuit named `xor4`, pins `a` `b` `out`
- ☐ Circuit named `half_adder`, pins `a` `b` `carry` `sum`
- ☐ **Project → Export as file** → a `.cv` on my own disk

### Four questions

1. Which output is Xor, which is And, and why?

   ______________________________________________________________________

2. What does the `1` in the carry column mean? (Use the word "two".)

   ______________________________________________________________________

3. Why is the half adder 5 Nand Gates and not 6?

   ______________________________________________________________________

4. What has to be true about two circuits before one can be a subcircuit of the other?

   ______________________________________________________________________

## Links

- [Lab package](https://github.com/uoftasic/dd101/tree/main/labs/lab-03-half-adder) ·
  [offline checker](https://uoftasic.com/dd101/check/half-adder.html) ·
  [worksheet](https://github.com/uoftasic/dd101/blob/main/labs/lab-03-half-adder/worksheet-half-adder.md)
- Reminder from [Lab 02](labs/lab-02-gates-from-one-gate-overview.md): **Tools → Export Verilog** is
  broken for subcircuits ([issue #5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328)),
  and you are about to build a design made entirely of subcircuits. Draw; do not export code.
- Stuck? [Team Discord](https://discord.gg/hrJnP5UsGz).
- Read next: [Adding one bit](guide/adding-one-bit.md) and
  [Where the carry goes](guide/where-the-carry-goes.md) — the same arithmetic on paper, and where
  the third input comes from.
- Next lab: [Lab 04 — The full adder](labs/lab-04-full-adder-overview.md). It is the one you keep.
