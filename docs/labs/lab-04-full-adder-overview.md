# Lab 04: The full adder

You'll build a full adder from two of your `half_adder` blocks and an Or Gate, check all eight
rows with the course checker and with a CircuitVerse test, and compare it with a circuit
CircuitVerse generates from the same table. Then you'll put the drawing and the table on paper.

This is the lab whose results you keep: the drawing and the eight-row table are what you bring
to DD102, which opens by putting them on the desk next to an empty `full_adder.sv`.

Lab package (offline checker and the handoff sheet):
[`labs/lab-04-full-adder/`](https://github.com/uoftasic/dd101/tree/main/labs/lab-04-full-adder)

## Before you start

- Finish [Lab 03](../labs/lab-03-half-adder-overview.md): a working `half_adder` subcircuit with pins
  labelled `a`, `b`, `carry`, `sum`, exported to a `.cv` file.
- Read [Where the carry goes](../guide/where-the-carry-goes.md).
- Have a printer, or a sheet of paper and a pen, and your phone's camera. You need these in
  Part 7.
- Keep pop-ups allowed for `circuitverse.org`, which you'll need when you attach a test in Part 4.
- Print the handoff sheet below, or
  [`worksheet-full-adder.md`](https://github.com/uoftasic/dd101/blob/main/labs/lab-04-full-adder/worksheet-full-adder.md)
  from the lab package. You answer its questions as you go, and draw on it in Part 7.

<details>
<summary>Full adder handoff sheet (printable)</summary>

This is the same sheet as
[`worksheet-full-adder.md`](https://github.com/uoftasic/dd101/blob/main/labs/lab-04-full-adder/worksheet-full-adder.md)
in the lab package, and it's the sheet DD102 asks you to bring.

Name: ______________________  Date: ____________

#### My full adder

Redraw your CircuitVerse circuit here by hand. Three blocks or five gates, either is fine; boxes
and lines are fine too. Label every wire: `a`, `b`, `cin`, `cout`, `sum`, and the three inside
the circuit: `s1`, which runs from the first half adder to the second, and the two carries `c1`
and `c2`, which run into the Or Gate.

```
┌──────────────────────────────────────────────────────────────────────────┐
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

Parts I used:  ____ half adders,  ____ Or Gate(s)

#### My truth table

Read all eight rows off your own circuit by toggling its inputs, in the order below. Don't fill
the table in from arithmetic, because a table you worked out in your head can't test your circuit.

| a | b | cin | cout | sum | `cout sum` as binary | = | a + b + cin |
|---|---|-----|------|-----|----------------------|---|-------------|
| 0 | 0 | 0 | | | | | |
| 0 | 0 | 1 | | | | | |
| 0 | 1 | 0 | | | | | |
| 0 | 1 | 1 | | | | | |
| 1 | 0 | 0 | | | | | |
| 1 | 0 | 1 | | | | | |
| 1 | 1 | 0 | | | | | |
| 1 | 1 | 1 | | | | | |

**Verdict from `check.html`:** ☐ `PASS — all 8 rows match the reference.`

**CircuitVerse test:** ☐ 8 of 8 tests passed

#### The rival circuit

`Tools → Combinational Analysis` → type this table in → `Generate Circuit`.

```
Rows where the generated circuit disagreed with mine:   ____ of 8
```

In one sentence: if two circuits that look nothing alike are both correct, what is the thing they
are both correct about?

______________________________________________________________________

#### Files I kept

- ☐ `full_adder.cv`  (Project → Export as file)
- ☐ `full_adder.png` (Tools → Download Image → PNG, Full Circuit View, 2x)
- ☐ this sheet, drawn on and filled in

#### Four questions

1. Why is the half adder called *half*?

   ______________________________________________________________________

2. Why is an Or enough for the carry out? What makes it impossible for both half adders to
   carry at the same time?

   ______________________________________________________________________

3. My circuit and the generated one look nothing alike and disagree on nothing. Which of them
   is the specification?

   ______________________________________________________________________

4. Which row has `cout` and `sum` both `1`, and what number is that?

   ______________________________________________________________________

#### For DD102

Bring this sheet. DD102 starts with you putting it next to an empty file called `full_adder.sv`
and typing your drawing into it, line by line. Your eight rows then become the expected values in
a testbench, and your own table is what proves your own SystemVerilog correct.

We gave this course no export button on purpose, because doing that transcription yourself is the
lesson.

</details>

Time: about 1 hour 15 minutes.

## Part 1: Fix the half adder's pins before you use it

Are your `half_adder`'s pins labelled and placed where they'll stay?

CircuitVerse can lose wires if you change a subcircuit's layout after you've wired it into
another circuit. [CircuitVerse's own
documentation](https://docs.circuitverse.org/chapter5/chapter5-usingsubcircuits) says: *"any
changes to the circuit layout must be done before inserting a circuit and making the wire
connections. If the node positions within the circuit layout are edited after making the wiring
connections, then some of the wiring connections across different nodes or ports in the
integrated circuit schematic may be lost."*

In other words, if you go back into the `half_adder` tab and move a pin after you've wired the
block into your full adder, some of the wires in the full adder can come undone. CircuitVerse
gives you no error when this happens; the wires simply stop being connected. So get the half
adder's pins labelled and placed before you use it anywhere.

1. Open the `half_adder` circuit.
2. Check that its pins are labelled exactly `a`, `b`, `carry` and `sum`, because CircuitVerse
   identifies a subcircuit's pins by their labels.
3. Move its Input and Output elements to where you want the pins to sit. After this part, leave
   them where they are. You can still change what's inside the half adder, as long as you don't
   move the pins.

You should see a `half_adder` circuit with four labelled pins, laid out the way you want to keep
it.

## Part 2: Draw the full adder

Can you build a full adder from two half adders and one Or Gate?

1. Choose **Circuit → New Circuit +** and name it `full_adder`.
2. Place three **Input** elements and label them `a`, `b`, `cin`.
3. Choose **Circuit → Insert SubCircuit** (`Shift + C`) and pick `half_adder`. It arrives as one
   rectangle with `a`, `b`, `carry` and `sum` on its edges. Insert a second one the same way.
4. Place one **Or Gate**.
5. Place two **Output** elements and label them `cout` and `sum`.
6. Wire it:
   - `a` and `b` into the first half adder.
   - The first half adder's `sum` and `cin` into the second half adder.
   - The second half adder's `sum` to your `sum` output.
   - Both half adders' `carry` outputs into the Or Gate, and the Or Gate into `cout`.

   [Where the carry goes](../guide/where-the-carry-goes.md) calls the first half adder's sum and
   carry `s1` and `c1`, and the second half adder's carry `c2`. Those three are wires inside your
   circuit that nothing outside has to find by name, so in CircuitVerse they don't need labels.

   If you get
   `Contention Error: One or more bus contentions in the circuit (check highlighted nodes)`, two
   outputs are fighting over one wire. The most likely cause is that both `carry` outputs went
   straight to `cout` instead of through the Or Gate. Every wire should have exactly one output
   driving it.
7. On your worksheet, answer question 1: why is the half adder called *half*?

   <details>
   <summary>Answer</summary>

   It has only two inputs, so it has nowhere to put a carry coming in from the column to its
   right, which means it can only ever handle the first column of a sum. In your full adder, it's
   the second half adder that takes `cin`.

   </details>

8. Answer question 2: why is an Or enough for the carry out? What makes it impossible for both
   half adders to carry at once?

   <details>
   <summary>Answer</summary>

   `c1` is 1 only when `a` and `b` are both 1, and if both are 1, then `s1` is 0, so
   `c2 = s1 AND cin` is 0 too. Since `c1` and `c2` are never both 1, an Or of the two gives the
   exact answer.
   [Where the carry goes](../guide/where-the-carry-goes.md#why-an-or-is-enough) checks it against all
   eight cases.

   </details>

You should see a drawing that fits on one screen, with eight elements, eight wires and no red
highlighting. It has three blocks, which is the same shape nandgame scored at 3 components in
[Lab 01](../labs/lab-01-nand-is-enough-overview.md).

## Part 3: Walk all eight rows

Does your circuit give the right two-bit answer on every input it can ever be given?

Eight rows are the entire behaviour of this circuit, because every input it can ever be given is
a row of your table. This is the last design in the track small enough to check that way, by
hand. DD102's 4-bit adder has 512 input combinations, which a simulator checks for you, and
bigger designs soon have too many combinations to try every one, at which point you can no
longer answer yes to "have I tested everything?".

1. Toggle through `000`, `001`, `010`, `011`, `100`, `101`, `110`, `111` (that's `a b cin`) in
   that order, and write down `cout` and `sum` each time in the table on your sheet. Read them off
   the screen, one row at a time. Don't fill this in from arithmetic: you're testing your
   circuit, and a table you worked out in your head can't test anything.
2. Open the checker,
   [`check.html`](https://uoftasic.com/dd101/check/full-adder.html). It opens in a new tab, with
   nothing to download. (The lab package has the same file, and if you double-click your own copy
   it runs with the network off.) Type your eight rows in and press **Check this table**.
3. On your worksheet, answer question 4: which row has `cout` and `sum` both `1`, and what number
   is that?

   <details>
   <summary>Answer</summary>

   The last row, `a b cin` = `1 1 1`. Three ones add up to 3, which is `11` in binary, so both outputs
   are 1.

   </details>

You should see these rows as you toggle your circuit, where every row satisfies
$\text{sum} + 2 \times \text{cout} = a + b + c_{\text{in}}$:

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

and in the checker:

```
PASS — all 8 rows match the reference. This table is finished.

Tables finished: 1 of 1.
```

If a row is wrong, the checker names it and shows the arithmetic:

```
FAIL — 1 row disagrees, 0 still blank.
  * row 8 (a=1 b=1 cin=1): you wrote sum=0; the reference says sum=1.  1 + 1 + 1 = 3, which is 11 in binary: cout=1, sum=1.
```

## Part 4: Test it in CircuitVerse

Does CircuitVerse's own test agree with your eight rows?

1. With the `full_adder` circuit open, click **Attach Test** in the **Testbench** panel, the same
   way you did in [Lab 03, Part 6](../labs/lab-03-half-adder-overview.md#part-6-attach-a-circuitverse-test).
2. Choose **Combinational Test**. Add three inputs labelled `a`, `b`, `cin` and two outputs
   labelled `cout` and `sum`, all with **Bitwidth** 1. Type in your eight rows and attach the
   test.
3. Press **Validate**, then **Run All**.

You should see `All good. No validation errors` after Validate, and 8 of 8 tests passed after Run
All. Don't go on until you have 8 of 8.

## Part 5: Generate a rival circuit

What circuit does CircuitVerse build from your table, and does it agree with yours?

1. Choose **Tools → Combinational Analysis** (`Shift + A`).
2. Fill in `Enter Input names separated by commas:` with `a, b, cin` and
   `Enter Output names separated by commas:` with `cout, sum`. Leave the boolean-function box
   empty. Tick `I need a decimal column.` if you want row numbers. Press **Next**. If you get an
   alert instead, [CircuitVerse troubleshooting](../reference/circuitverse-survival-guide.md#combinational-analysis-messages)
   explains what it means.
3. A table appears with eight rows and both output columns full of `x`. Clicking an output cell
   cycles it `x` → `0` → `1` → `x`. Enter your eight rows.
4. Before you press **Generate Circuit**, write down two predictions: what the circuit will look
   like, and on how many of the eight rows it will disagree with yours.
5. Press **Generate Circuit**, then toggle the generated circuit through all eight rows.
   CircuitVerse draws your three inputs in a row along the top, plus a stray constant element
   labelled `_C_`, with a **Not** gate under each of the four. Below them is a column of seven
   **And** gates, and on the right one **Or** gate per output. It has no half adders, no shared
   structure and no carry. Instead, each And gate fires on some of the input combinations that
   produce a `1`, and the And gates for each output are Or'd together. This is called
   **sum of products**, and it's the most mechanical way to turn a table into gates.

   The two outputs show the simplification that
   [Truth tables](../guide/the-table-is-the-design.md#two-circuits-for-the-xor-table) describes.
   No two of the four rows where `sum` is `1` differ in only one input, so `sum` gets four
   three-input And gates, one per row. The four `cout` rows do pair up, so `cout` gets three
   two-input And gates instead, for `a`·`b`, `a`·`cin` and `b`·`cin`: at least two of the three
   inputs are 1, which is the majority function.
6. In the rival circuit box on your worksheet, record how many rows disagreed and answer its
   one-sentence question: if two circuits that look nothing alike are both correct, what are they
   both correct about? Then answer question 3: your circuit and the generated one look nothing
   alike and disagree on nothing. Which of them is the specification?

   <details>
   <summary>Answer</summary>

   Neither of them. The table is the **specification**, and each drawing is one
   **implementation** of it. A truth table doesn't have just one circuit: infinitely many circuits
   match it, and they are all correct. Yours is small and made of reusable parts, while the
   generated one is large, flat and regular. Both are right, because right means
   "agrees with the table". In DD102 a synthesizer will choose a third implementation from your
   SystemVerilog, and in DD103 you'll make it choose more and measure how
   much silicon each one costs. When someone shows you a circuit and asks "is it right?", ask for
   the table first.

   </details>

7. Delete the generated circuit when you're done looking at it. It was only there as a
   demonstration, and your own three blocks are the design you keep.

You should see zero disagreements, from a sum-of-products circuit that looks nothing like your
three blocks.

## Part 6: Get it out of the browser

Do you have copies of your full adder that survive a cleared browser?

Make three copies, because a browser can lose your work.

1. **Project → Export as file** → `full_adder.cv` on your disk. This is the copy that survives
   clearing your browser data.
2. **Tools → Download Image** (`Ctrl + D`) → **PNG**, **Full Circuit View**, resolution **2x**,
   *Transparent Background* **off**. It has to be off because a transparent PNG looks blank
   in a lot of image viewers, and you'll want to look at this one on a phone. CircuitVerse also
   offers SVG, which is sharper if you have something to open it with.
3. **Project → Save Offline**, for convenience.

You should see `full_adder.cv` and a PNG of your circuit in your Downloads folder.

## Part 7: Put it on paper

Is your full adder on paper, ready to carry into DD102?

We have you use paper on purpose. In DD102, whose one-line brief is
"create your diagram and transcribe it to RTL", you'll type the drawing into SystemVerilog by
hand. That transcription is the lesson, and a tool that did it for you would skip the only part
that teaches you anything. The course also has no export path from a drawing to code: nandgame
doesn't offer one, and CircuitVerse's **Tools → Export Verilog** is known to get exactly this
kind of subcircuit design wrong
([CircuitVerse troubleshooting](../reference/circuitverse-survival-guide.md#export-verilog) has the
issue and the example).

1. Take the handoff sheet you printed or copied in Before you start.
2. Redraw your full adder in the box **by hand**. Boxes and lines are fine; it doesn't have to be
   pretty. Label every wire: `a`, `b`, `cin`, `cout`, `sum`, and the three inside the circuit,
   `s1`, `c1` and `c2`. CircuitVerse didn't need names for those three, but on paper every wire
   needs one, because in DD102 you can't type out a wire you have no name for.
3. Copy your eight rows into the table, taking them from your own circuit rather than from this
   page. Your eight rows have a second job in DD102: they become the expected values in a
   testbench the course supplies, so your own table is what proves your SystemVerilog correct.
4. Photograph the sheet, and keep the paper somewhere you'll find it in a month.

You should see a sheet with a labelled drawing, eight filled-in rows and four answers, and a photo
of it on your phone.

## Finishing

### You're done when

the checker shows `Tables finished: 1 of 1.`, CircuitVerse reports 8 of 8 tests passed on your
`full_adder` (two `half_adder` subcircuits and one Or Gate), `full_adder.cv` and a `.png` are on
your own machine, and you have a sheet of paper with your drawing, eight filled-in rows and four
answers, and a photo of it.

### Questions

The four questions on your sheet are asked, and answered, at the steps where they come up:
questions 1 and 2 in Part 2 steps 7 and 8, question 3 in Part 5 step 6, and question 4 in Part 3
step 3.

### Submit

Nothing to submit in DD101. Bring the sheet and its photo to DD102.

Stuck, or want someone to look at your drawing? Ask in the
[team Discord](https://discord.gg/hrJnP5UsGz).

Next on the [Course path](../index.md#course-path): read
[Your drawing as a specification](../guide/your-drawing-is-a-specification.md), then go on to
[DD102: Digital Logic & FPGAs](https://uoftasic.com/dd102/).
