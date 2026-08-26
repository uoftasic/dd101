# Lab 02 — Every gate, from one gate

Lab package (offline checker + worksheet):
[`labs/lab-02-gates-from-one-gate/`](https://github.com/uoftasic/dd101/tree/main/labs/lab-02-gates-from-one-gate).

**The question this lab answers:** *I proved it on a puzzle board — why am I doing it again?*

Because you cannot keep what you built in [Lab 01](labs/lab-01-nand-is-enough-overview.md). nandgame
has no export and no print button; when you close the tab, the picture in your head is the
only copy. DD102 opens by putting a drawing of yours on the desk next to an empty file, so
somewhere in the next three labs you have to *make a drawing*.

[CircuitVerse](https://circuitverse.org/simulator) is where you make it. Same gates, same
truth tables, but this time you place the parts yourself, you name the wires, and at the end
there is a picture you can export and a circuit you can drop into a bigger one.

This lab rebuilds Not, And, Or and Xor out of Nand Gates. You already know the answers. That is
deliberate — the point of this lab is the *tool*, and the cheapest way to learn a tool is on a
problem whose answer you can already check.

## Prerequisites

- [Lab 01](labs/lab-01-nand-is-enough-overview.md) finished — all fourteen levels ✓ and a filled
  budget sheet
- A browser. **No account.** CircuitVerse has a *Sign In* button in the top right; you never
  need it. Drawing, simulating, exporting an image and saving to your own machine all work
  signed out.
- A laptop, or a tablet **held sideways**

## Objectives

- Build Not, And, Or and Xor out of Nand Gates only, and count the gates
- Read a truth table off a running circuit by toggling inputs
- Get a machine verdict on each table, alone, with no instructor
- Learn where CircuitVerse keeps your work, and how to get a copy off the website

## Theory (short)

Two facts do all the work, and both are De Morgan's laws:

$$\overline{a \cdot b} = \overline{a} + \overline{b} \qquad\qquad \overline{a + b} = \overline{a} \cdot \overline{b}$$

Read the first one right to left: **an OR of two inverted things is a NAND.** Read the second
the same way: **an AND of two inverted things is a NOR.** A NAND gate has an inversion built
into its *output*, so "invert the output" is free — you just stop inverting. Putting an
inversion on an *input* costs you a whole extra gate.

That asymmetry is why And and Or do not cost the same, which is step 4.

## Procedure

Open <https://circuitverse.org/simulator>. It loads straight into an empty circuit called
*Untitled*.

### 0 — Things you will see that are not errors

- **On a phone or a tablet in portrait**, the canvas is replaced by
  `Please switch to the landscape mode and refresh to access the simulator`. That is
  CircuitVerse refusing to draw in a shape it cannot draw in. Turn the device and reload; it is
  not a browser problem and there is nothing to fix.

- **When you leave the page** with unsaved work you get a browser confirmation beginning
  `You have unsaved changes on this page.` — expected, and step 6 is how to stop losing work.

- **`Contention Error: One or more bus contentions in the circuit (check highlighted nodes)`**
  means two outputs are driving the same wire. In this lab it almost always means you dropped
  a second element on top of a wire, or wired two gate outputs into one node. The offending
  nodes are highlighted; delete one of the two drivers.

  > **The rule:** a wire may be *read* by any number of inputs, but it may be *written* by
  > exactly one output. Fan-out is free; fan-in is a bug.

### 1 — The warm-up you cannot get wrong

Build a bare Nand Gate first. This is calibration: you already know its truth table, so if
the checker agrees with you here, you can trust it later.

- **Try this:**
  1. In the left **Circuit Elements** panel, open **Input** and click **Input**. Click on the
     canvas to place it. Do it again for a second Input.
  2. Open **Gates** and place one **Nand Gate**.
  3. Open **Output** and place one **Output**.
  4. Wire them: drag from an element's output stub to the gate's input stub.
  5. Click the first Input, and in the **Properties** panel on the right set **Label:** to
     `a`. Label the second one `b` and the Output `out`. (Keyboard: `Ctrl + L` jumps straight
     to the label box.)
  6. Toggle an Input by **clicking on it** — its own tooltip says
     *"Input ToolTip: Toggle the individual bits by clicking on them."* There is no run button;
     the circuit is always live.

- **What you should see:** the Output reads `1` for three of the four input combinations, and
  `0` only when `a` and `b` are both `1`.

- Open
  [`check.html`](https://uoftasic.com/dd101/check/gates-from-one-gate.html)
  from the lab package — **it opens in a new tab — nothing to download** — type your four rows
  into the first table and press **Check this table**.

  ```
  PASS — all 4 rows match the reference. This table is finished.
  ```

- **Try this too, once:** press **Show me a FAIL** on that same table, then **Check this
  table** again.

  ```
  FAIL — 1 row disagrees, 0 still blank.
    * row 4 (a=1 b=1): you wrote out=1; the reference says out=0.  Nand is 0 only when both inputs are 1.
  ```

  **Reading a FAIL is a skill, and the best time to practise it is when you caused it on
  purpose.** Notice what the message gives you: which row, which output, what you said, what it
  should be, and why. That is the shape of every good error message you will ever get. Press
  **Clear** and do the table for real.

### 2 — Not, from one Nand Gate

- **Try this:** One Input, one Nand Gate, one Output. Feed the *same* input into **both** of
  the Nand Gate's input pins.

  The new skill is the branch. Drag a wire from the Input to the first pin, then start a
  second drag **from a point on that existing wire** to the second pin. A wire in CircuitVerse
  can fan out to as many inputs as you like.

- **What you should see:** two rows, `0 → 1` and `1 → 0`. Gate count: **1**.

- **Why an engineer cares:** you just spent a two-input part to do a one-input job, and it
  cost you nothing extra, because the part was already there. That is exactly what an FPGA
  does with a lookup table and what a standard-cell library does with its inverter — and it is
  why DD103 can tell you the price of an inverter in square micrometres.

### 3 — And

- **Try this:** And is a Nand with its output inverted. You built the inverter in step 2.

- **What you should see:** **2** Nand Gates, and the And truth table. Matches your Lab 01
  budget sheet, which says And costs 2.

### 4 — Or: predict first

- **Try this:** And cost you 2 Nand Gates. **Write down what you think Or will cost** before
  you draw it.

- **What you should see:** not 2. **Or costs 3.**

  Here is the whole of it. And is one Nand plus one inversion on the **output** — 1 + 1 = 2.
  Or, by De Morgan, is one Nand with an inversion on **each input** — 1 + 1 + 1 = 3. A NAND
  gate already inverts its output for you, so an output inversion is one gate you can often
  delete. An input inversion is one gate per input, every time, and Or needs two of them.

$$\underbrace{1}_{\texttt{nand}} + \underbrace{1}_{\overline{a}} + \underbrace{1}_{\overline{b}} = 3$$

  Your Lab 01 sheet said And 2, Or 3, from a completely different tool. Two independent
  sources, same two numbers.

- **Why an engineer cares:** "AND and OR are mirror images" is true in algebra and false in
  hardware. Which one is cheap depends entirely on which gate the technology actually builds,
  and every real technology builds inverting gates, because they are smaller.

  > **The reflex:** when a design needs an inversion, ask whether you can move it to an
  > *output* instead of an *input*. That question is worth real area, and in DD103 you will
  > watch a synthesizer ask it for you thousands of times a second.

### 5 — Xor

- **Try this:** Xor is `1` when the inputs differ. Your Lab 01 sheet says the answer is **4**
  Nand Gates. Do not look it up — you already solved this once.

- **What you should see:** four Nand Gates, and this table:

  | a | b | out |
  |---|---|-----|
  | 0 | 0 | 0 |
  | 0 | 1 | 1 |
  | 1 | 0 | 1 |
  | 1 | 1 | 0 |

  If yours works but took 5 or 6 gates, it is not wrong — it is the same thing that happened
  in Lab 01 when the dialog said *"(But it is possible to solve using fewer components.)"*
  Keep going; you will need this Xor again in
  [Lab 03](labs/lab-03-half-adder-overview.md), and a tidy one is easier to reuse.

### 6 — Keep it

You are going to need this circuit tomorrow, so learn the three ways out of the browser now.

| Menu | What it does | Where it goes |
|---|---|---|
| **Project → Save Offline** (`Ctrl + Alt + S`) | Toast: `We have saved your project: <name> in your browser's localStorage` | This browser only. Reopen with **Project → Open Offline**. |
| **Project → Export as file** | Dialog with a **File Name** box defaulting to `<name>.cv`, then **Save** | A real `.cv` file on your disk. Reopen with **Project → Import file**. |
| **Tools → Download Image** (`Ctrl + D`) | PNG, JPEG, **SVG**, BMP, GIF or TIFF; *Full Circuit View* or *Current View*; 1x / 2x / 4x | A picture. This is the one DD102 wants. |

- **Do both of the first two.** "Save Offline" is convenient and lives in one browser's
  storage; clearing site data deletes it and there is no cloud copy without an account.
  "Export as file" is the copy that survives.

## The dead end

There is a **Tools → Export Verilog** menu item. It looks like the shortcut past DD102.
**Do not build anything on it.**

CircuitVerse issue [#5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328) —
*"Verilog Embed and Export Errors: Incorrect Logic and Contention Issues"* — has been open
since **2025-01-17**, is still open, and is labelled *pending product review*. The bug is
triggered by **editing a subcircuit's layout after wiring it**, which is precisely what you do
in [Lab 03](labs/lab-03-half-adder-overview.md) and [Lab 04](labs/lab-04-full-adder-overview.md). The reporter's
example is a half adder, and the export it produced contains this line:

```verilog
assign xor_0_out = B ^ B;
```

`B ^ B` is `0`, always, for every input. That is not a crash and not an error message — it is
a file that looks like Verilog, compiles like Verilog, and computes the wrong thing silently.

A first-year should never be the first person to discover a silently wrong netlist, because
the first thing you will do is blame yourself. Use CircuitVerse to draw and to simulate. Do
not use it to generate code. The thing that crosses into DD102 is your drawing and your truth
table, and [Lab 04](labs/lab-04-full-adder-overview.md) explains why that is the right design rather
than a workaround.

## Expected results

Five tables in
[`check.html`](https://uoftasic.com/dd101/check/gates-from-one-gate.html),
all green:

```
Tables finished: 5 of 5.
```

and a gate count that matches Lab 01 exactly:

| Gate | Nand Gates | Your Lab 01 sheet said |
|------|-----------:|-----------------------:|
| Not  | 1 | 1 |
| And  | 2 | 2 |
| Or   | 3 | 3 |
| Xor  | 4 | 4 |

You are done when you can answer these in one sentence each:

1. Why does And cost 2 Nand Gates and Or cost 3, when they look symmetric on paper?
2. What is the difference between **Save Offline** and **Export as file**, and which one
   survives clearing your browser data?
3. `Contention Error` — what did you do wrong, in terms of drivers and readers?
4. Why does this course tell you not to use a menu item that the tool ships?


## The blank worksheet

Print from here if you would rather not open the repo. Everything you need is on this page — you never have to download anything to finish this lab.

Fill these in from your CircuitVerse circuits, by toggling. Then type them into
[`check.html`](https://uoftasic.com/dd101/check/gates-from-one-gate.html) for the verdict.

Name: ______________________  Date: ____________

### 1. Nand Gate (the warm-up)

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Nand Gates used: ____  (there is one)

### 2. Not, from Nand Gates

| a | out |
|---|-----|
| 0 | |
| 1 | |

Nand Gates used: ____  (target 1)

### 3. And, from Nand Gates

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Nand Gates used: ____  (target 2)

### 4. Or, from Nand Gates

**Before you draw it — And cost 2. Your prediction for Or: ____ gates.**

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Nand Gates used: ____  (target 3)

Why is it not 2? ________________________________________________

### 5. Xor, from Nand Gates

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Nand Gates used: ____  (target 4)

### Tally

```
Tables finished in check.html:   ____ of 5
Gate counts matching Lab 01:     ____ of 4
```

Counts, not scores.

### Saved

- ☐ **Project → Save Offline** (this browser's storage)
- ☐ **Project → Export as file** → a `.cv` on my own disk

The second one is the copy that survives clearing browser data.

## Links

- [Lab package](https://github.com/uoftasic/dd101/tree/main/labs/lab-02-gates-from-one-gate) ·
  [offline checker](https://uoftasic.com/dd101/check/gates-from-one-gate.html) ·
  [worksheet](https://github.com/uoftasic/dd101/blob/main/labs/lab-02-gates-from-one-gate/worksheet-gate-tables.md)
- [CircuitVerse simulator](https://circuitverse.org/simulator) ·
  [CircuitVerse docs](https://docs.circuitverse.org/)
- Stuck? [Team Discord](https://discord.gg/hrJnP5UsGz).
- Read next: [The table is the design](guide/the-table-is-the-design.md) — why the table you
  filled in, not the drawing, is the thing that decides whether a circuit is right.
- Next lab: [Lab 03 — The half adder](labs/lab-03-half-adder-overview.md), where four gates stop being
  gates and start being arithmetic.
