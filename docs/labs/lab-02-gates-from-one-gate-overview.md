# Lab 02: Every gate from NAND in CircuitVerse

You'll rebuild Not, And, Or and Xor out of Nand Gates in CircuitVerse, check each truth table
with the course checker, and save a copy of your work that survives a cleared browser. Then you'll
open three NAND-only circuits in Falstad and compare them with yours.

You already know the answers from [Lab 01](../labs/lab-01-nand-is-enough-overview.md), so this lab
is really about the tool. nandgame has no export and no print button, and DD102 starts from a
drawing of yours, so from here on you build in a tool where you place the parts yourself, name the
wires and keep the result.

Lab package (offline checker and worksheet):
[`labs/lab-02-gates-from-one-gate/`](https://github.com/uoftasic/dd101/tree/main/labs/lab-02-gates-from-one-gate)

## Before you start

- Finish [Lab 01](../labs/lab-01-nand-is-enough-overview.md), with all fourteen levels ✓ and your
  budget sheet filled in. Keep the sheet next to you, because you'll compare your gate counts with
  it.
- Read [Building every gate from NAND](../guide/one-gate-is-enough.md).
- Use a laptop, or a tablet held sideways. You don't need an account: CircuitVerse has a
  *Sign In* button in the top right, and drawing, simulating, exporting an image and saving to
  your own machine all work signed out.
- Print the worksheet below, or copy it into a notes file. It has your five tables and the lab's
  four questions.

<details>
<summary>Gate tables worksheet (printable)</summary>

This is the same sheet as
[`worksheet-gate-tables.md`](https://github.com/uoftasic/dd101/blob/main/labs/lab-02-gates-from-one-gate/worksheet-gate-tables.md)
in the lab package. Fill the tables in from your CircuitVerse circuits by toggling, then type them
into [`check.html`](https://uoftasic.com/dd101/check/gates-from-one-gate.html).

Name: ______________________  Date: ____________

#### 1. Nand Gate (the warm-up)

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Nand Gates used: ____  (there is one)

#### 2. Not from Nand Gates

| a | out |
|---|-----|
| 0 | |
| 1 | |

Nand Gates used: ____  (target 1)

#### 3. And from Nand Gates

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Nand Gates used: ____  (target 2)

#### 4. Or from Nand Gates

Before you draw it: And cost 2. Your prediction for Or: ____ gates.

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Nand Gates used: ____  (target 3)

Why is it not 2? ________________________________________________

#### 5. Xor from Nand Gates

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Nand Gates used: ____  (target 4)

#### Tally

```
Tables finished in check.html:   ____ of 5
Gate counts matching Lab 01:     ____ of 4
```

These are counts, not scores.

#### Saved

- ☐ **Project → Save Offline** (this browser's storage)
- ☐ **Project → Export as file** → a `.cv` on my own disk

Only the exported file survives clearing your browser data.

#### Four questions

Answer each in one sentence.

1. Why does And cost 2 Nand Gates and Or cost 3, when they look symmetric on paper?

   ______________________________________________________________________

2. What is the difference between **Save Offline** and **Export as file**, and which one
   survives clearing your browser data?

   ______________________________________________________________________

3. `Contention Error`: what did you do wrong, in terms of drivers and readers?

   ______________________________________________________________________

4. Why does this course tell you not to use a menu item that the tool ships?

   ______________________________________________________________________

</details>

Time: about 1 hour.

## Part 1: Open CircuitVerse

Does CircuitVerse open on your screen, and where does it put a file you save?

1. Open <https://circuitverse.org/simulator>. It loads straight into an empty circuit called
   *Untitled*.

2. Check the screen. You should get a canvas with a **Circuit Elements** panel on the left and
   four menus across the top: **Project**, **Circuit**, **Tools**, **Help**. The panel is grouped
   into **Input**, **Output**, **Gates**, **Decoders & Plexers**, **Sequential Elements**,
   **Annotation** and **Misc**; this course uses the first three.

   If you get this line instead of a canvas, your window is taller than it is wide:

   ```
   Please switch to the landscape mode and refresh to access the simulator
   ```

   CircuitVerse won't run in portrait orientation. It hasn't crashed and there's nothing to fix in
   the browser, so turn the tablet sideways and reload, or use a laptop.

3. Choose **Project → Export as file**. A dialog asks for a **File Name** (it defaults to
   `<name>.cv`); press **Save**. Look in your Downloads folder for the `.cv` file. The circuit is
   still empty, and so is the file; you're exporting it now only to find out where your browser
   puts it.

You should see the canvas with the four menus, and a `.cv` file in your Downloads folder.

## Part 2: Warm up with one Nand Gate

Does the checker agree with a table you already know?

Build a bare Nand Gate first. You know its truth table, so if the checker agrees with you here,
you can trust it later.

Two messages you may see from here on:

- When you leave the page with unsaved work, the browser asks for confirmation with a message
  beginning `You have unsaved changes on this page.` That's expected, and Part 7 shows you how to
  save so that you stop losing work.
- `Contention Error: One or more bus contentions in the circuit (check highlighted nodes)`. In
  this lab it almost always means you dropped a second element on top of a wire, or wired two gate
  outputs into one node. CircuitVerse highlights the nodes involved, so find them and delete one of
  the two drivers. On your worksheet, answer question 3: in terms of drivers and readers, what did
  you do wrong when you see `Contention Error`?

  <details>
  <summary>Answer</summary>

  Two outputs are driving the same wire. Any number of inputs may *read* a wire, but only one
  output may *drive* it.

  </details>

1. In the **Circuit Elements** panel, open **Input** and click **Input**, then click on the
   canvas to place it. Place a second Input the same way. Then place one **Nand Gate** from
   **Gates** and one **Output** from **Output**.
2. Wire them: drag from an output stub to an input stub, from each Input to the gate and from the
   gate to the Output.
3. Click the first Input, and in the **Properties** panel on the right set **Label:** to `a`.
   Label the second Input `b` and the Output `out`. (`Ctrl + L` jumps straight to the label box.)
4. Toggle an Input by clicking on it. Its tooltip says *"Input ToolTip: Toggle the individual
   bits by clicking on them."* There is no run button, because the circuit is always live.
5. Write the four rows on your worksheet.
6. Open the checker,
   [`check.html`](https://uoftasic.com/dd101/check/gates-from-one-gate.html). It opens in a new
   tab, with nothing to download. Type your four rows into the first table and press
   **Check this table**.

   ```
   PASS — all 4 rows match the reference. This table is finished.
   ```

7. Press **Show me a FAIL** on the same table. It replaces your rows with the correct table, flips
   the output on the last row, and checks the result:

   ```
   FAIL — 1 row disagrees, 0 still blank.
     * row 4 (a=1 b=1): you wrote out=1; the reference says out=0.  Nand is 0 only when both inputs are 1.
   ```

   The best time to practise reading a FAIL is when you caused it on purpose, because you already
   know what's wrong. The message tells you which row and which output disagree, what you wrote,
   what it should be, and why. Press **Clear**, enter your four rows again and press **Check this
   table**.

You should see the Output read `1` for three of the four input combinations and `0` only when `a`
and `b` are both `1`, and a PASS for the first table.

## Part 3: Not from one Nand Gate

How do you make a one-input gate out of a two-input one?

1. Place one Input, one Nand Gate and one Output. Feed the same input into both of the Nand
   Gate's input pins.

   The new skill here is branching a wire. Drag a wire from the Input to the first pin, then start
   a second drag from a point on that existing wire to the second pin. A wire in CircuitVerse can
   fan out to as many inputs as you like.

2. Toggle the input, fill in the table, and check it.

3. You spent a two-input part on a one-input job. Did that cost anything extra?

   <details>
   <summary>Answer</summary>

   No. The count is still one Nand Gate, and its second input pin came with it whether you used it
   or not. An FPGA does the same with a lookup table, and a standard-cell library does it with its
   inverter, which is why DD103 can give you the price of an inverter in square micrometres.

   </details>

You should see two rows, `0 → 1` and `1 → 0`, from **1** Nand Gate.

## Part 4: And

Can you build And from the gates you have so far?

1. Build And. It is a Nand with its output inverted, and you built the inverter in Part 3.
2. Fill in the table and check it.

You should see the And truth table from **2** Nand Gates, which matches your Lab 01 sheet.

## Part 5: Or

Does Or cost the same as And?

1. And cost you 2 Nand Gates. Before you draw Or, write on your worksheet what you think it will
   cost.
2. Build Or, fill in the table and check it.
3. On your worksheet, answer question 1: why does And cost 2 Nand Gates and Or cost 3, when they
   look symmetric on paper?

   <details>
   <summary>Answer</summary>

   And is one Nand plus one inversion on the **output**: 1 + 1 = 2. Or, by De Morgan, is one Nand
   with an inversion on **each input**: 1 + 1 + 1 = 3. A NAND already inverts its output, so an
   output inversion is a gate you can often delete. An input inversion costs one gate per input,
   every time, and Or needs two of them.

   $$\underbrace{1}_{\texttt{nand}} + \underbrace{1}_{\overline{a}} + \underbrace{1}_{\overline{b}} = 3$$

   Your Lab 01 sheet gave the same counts, And 2 and Or 3, from a different tool.
   "AND and OR are mirror images" is true in algebra but not in hardware, because which one is
   cheap depends on which gate the technology builds, and every real technology builds inverting
   gates because they're smaller. When a design needs an inversion, ask whether you can move it to
   an output instead of an input. In DD103 you'll watch a synthesizer ask that question for you.

   </details>

You should see the Or table from **3** Nand Gates, one more than And took.

## Part 6: Xor

Can you rebuild Xor at its Lab 01 price?

1. Build Xor: `1` when the inputs differ. Your Lab 01 sheet says the answer is **4** Nand Gates.
   Don't look it up; you solved this once already.
2. Fill in the table and check it.

You should see four Nand Gates and this table:

| a | b | out |
|---|---|-----|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

If yours works but took 5 or 6 gates, it's still correct, in the same way that nandgame accepts a
solution and adds *"(But it is possible to solve using fewer components.)"* Keep going, but it's
worth tidying it up if you can, because you'll reuse this Xor in
[Lab 03](../labs/lab-03-half-adder-overview.md) and a tidy one is easier to reuse.

## Part 7: Save your work

Which way of saving survives a cleared browser?

You'll need these circuits in the next lab, so it matters which way you save them. CircuitVerse
has three ways to get work out of the page:

| Menu | What it does | Where it goes |
|---|---|---|
| **Project → Save Offline** (`Ctrl + Alt + S`) | Toast: `We have saved your project: <name> in your browser's localStorage` | This browser only. Reopen with **Project → Open Offline**. |
| **Project → Export as file** | Dialog with a **File Name** box defaulting to `<name>.cv`, then **Save** | A real `.cv` file on your disk. Reopen with **Project → Import file**. |
| **Tools → Download Image** (`Ctrl + D`) | PNG, JPEG, **SVG**, BMP, GIF or TIFF; *Full Circuit View* or *Current View*; 1x / 2x / 4x | A picture of the circuit. |

1. Choose **Project → Save Offline**.
2. Choose **Project → Export as file**. Type a name you'll recognise into the **File Name** box
   rather than keeping the default, so you don't end up with several files all called
   `untitled.cv`. Make exporting the last thing you do in every CircuitVerse session.
3. On your worksheet, answer question 2: what is the difference between Save Offline and Export
   as file, and which one survives clearing your browser data?

   <details>
   <summary>Answer</summary>

   Save Offline keeps the project in one browser's storage, so clearing site data deletes it, and
   without an account there is no cloud copy to fall back on. Export as file writes a real `.cv`
   file to your disk, and that's the copy that survives.

   </details>

4. Don't use **Tools → Export Verilog**. It looks like a shortcut past DD102, but it's known to
   produce wrong Verilog for the subcircuit designs you build in Labs 03 and 04, and it gives no
   error message when it does. [CircuitVerse troubleshooting](../reference/circuitverse-survival-guide.md#export-verilog)
   has the details. On your worksheet, answer question 4: why does this course tell you not to use
   a menu item that the tool ships?

   <details>
   <summary>Answer</summary>

   There are two reasons, and either one is enough. The button is known to give wrong results on
   the circuits this course builds, without any warning, so you'd get a wrong netlist and probably
   blame yourself. And typing out your own diagram is the lesson DD102 is built around, so a button
   that does it for you skips the lesson.
   [Getting started](../guide/getting-started.md#circuitverses-export-verilog-button) has both.

   </details>

You should see the toast message, and a named `.cv` file in your Downloads folder.

## Part 8: Compare with Falstad's NAND-only circuits

Do Falstad's NAND-only circuits use the same number of gates as yours?

[Building every gate from NAND](../guide/one-gate-is-enough.md) refers to three circuits from
Falstad's examples. They're built from Falstad's ideal gate symbols rather than from transistors,
which is fine here because this part is about logic, not voltages.

1. Open **Circuits ▸ Combinational Logic ▸ Exclusive OR** in
   [CircuitJS](https://www.falstad.com/circuit/circuitjs.html), or go straight there:
   <https://www.falstad.com/circuit/circuitjs.html?startCircuit=xor.txt>. Before you count the
   gates, write down how many you expect, then count them.

   Both input boxes start at `H`, so the output starts at `L`, because XOR of 1 and 1 is 0. That's
   the correct starting state, even though it can make you think you've opened the wrong example.
   Toggle the inputs through all four combinations and compare with your table from Part 6.

2. Open **Circuits ▸ Combinational Logic ▸ Majority Logic**
   (<https://www.falstad.com/circuit/circuitjs.html?startCircuit=majority.txt>). This is the
   majority function from the guide: 1 when at least two of its three inputs are 1. It opens with
   two of its three inputs already at `H`, so the output is `H` before you touch anything. Toggle
   the inputs and check that the output follows the majority rule.

3. Open **Circuits ▸ Sequential Logic ▸ Flip-Flops ▸ SR Flip-Flop**
   (<https://www.falstad.com/circuit/circuitjs.html?startCircuit=nandff.txt>). It's two NAND
   gates, with each one's output wired back into the other's input, and its labels are `set`,
   `reset` and `Q`. The two buttons are momentary, so they spring back when you let go. Write down
   what you expect `Q` to do after you let go of `set`, then press `set` and let go.

4. What does `Q` do after you let go, and what does that tell you about this circuit?

   <details>
   <summary>Answer</summary>

   `Q` stays high after your finger has left `set`, so the circuit remembers one bit, and it does
   that with two NANDs and four wires. DD103 builds one properly and calls it a *latch*.

   </details>

You should see four NAND gates in the Exclusive OR circuit, the same count as yours. The Majority
Logic circuit is four NANDs as well: three two-input ones feeding one three-input one. In the SR
flip-flop, `Q` stays high after you let go of `set`.

## Finishing

### You're done when

[`check.html`](https://uoftasic.com/dd101/check/gates-from-one-gate.html) shows all five tables
green with `Tables finished: 5 of 5.`, your gate counts match your Lab 01 sheet (Not 1, And 2,
Or 3, Xor 4), a named `.cv` file of your circuits is on your own disk, and the four questions on
your worksheet are answered.

### Questions

The four questions on your worksheet are asked, and answered, at the steps where they come up:
question 1 in Part 5 step 3, question 2 in Part 7 step 3, question 3 in the Contention Error note
at the start of Part 2, and question 4 in Part 7 step 4.

### Submit

Nothing to submit. Keep your `.cv` file, because Lab 03 starts from it.

If you're stuck, ask in the [team Discord](https://discord.gg/hrJnP5UsGz). The
[CircuitVerse docs](https://docs.circuitverse.org/) cover the tool itself.

Next on the [Course path](../index.md#course-path): read
[Truth tables](../guide/the-table-is-the-design.md) and [Adding one bit](../guide/adding-one-bit.md),
then do [Lab 03: The half adder](../labs/lab-03-half-adder-overview.md).
