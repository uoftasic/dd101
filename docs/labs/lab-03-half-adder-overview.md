# Lab 03: The half adder

You'll have CircuitVerse build an XOR from its truth table, pack your own Xor into a reusable
block, and build a half adder from it. Then you'll check the half adder's four rows twice: with the
course checker, and with a test you attach inside CircuitVerse.

The half adder needs no new parts: it's an Xor and an And, both of which you built in Lab 02, side
by side, with their two outputs read together as a two-digit binary number. What's new is a
CircuitVerse skill, the **subcircuit**, which is a circuit packed into a single block that you can drop into
another drawing. [Lab 04](../labs/lab-04-full-adder-overview.md) is built from two half-adder
subcircuits.

Lab package (offline checker and worksheet):
[`labs/lab-03-half-adder/`](https://github.com/uoftasic/dd101/tree/main/labs/lab-03-half-adder)

## Before you start

- Finish [Lab 02](../labs/lab-02-gates-from-one-gate-overview.md): five green tables, and a saved Xor
  built from four Nand Gates. Work in the same browser you saved it in, or open your exported
  `.cv` file with **Project → Import file**.
- Read [Truth tables](../guide/the-table-is-the-design.md) and
  [Adding one bit](../guide/adding-one-bit.md).
- Allow pop-ups for `circuitverse.org` in your browser, because CircuitVerse's test creator in
  Part 6 opens in a pop-up window.
- Print the worksheet below, or copy it into a notes file. It has your two tables, the gate-count
  prediction and the lab's four questions.

<details>
<summary>Half adder worksheet (printable)</summary>

This is the same sheet as
[`worksheet-half-adder.md`](https://github.com/uoftasic/dd101/blob/main/labs/lab-03-half-adder/worksheet-half-adder.md)
in the lab package. Fill it in from your own circuit by toggling, then type the tables into
[`check.html`](https://uoftasic.com/dd101/check/half-adder.html).

Name: ______________________  Date: ____________

#### 1. Your Xor subcircuit

Check it still works before you build anything on top of it.

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Pins labelled: ☐ `a`  ☐ `b`  ☐ `out`

#### 2. Predict the gate count

```
Your Xor cost                        ____ Nand Gates   (Lab 02 target 4)
Your And cost                        ____ Nand Gates   (Lab 02 target 2)

Prediction for the half adder:       ____ Nand Gates
Lab 01's target for Half Adder:         5 Nand Gates

The gap:                             ____ gate(s)
```

Where does the gap come from? (One sentence, with the words "already" and "twice" in it.)

______________________________________________________________________

#### 3. The half adder

| a | b | carry | sum | read `carry sum` as binary | which is |
|---|---|-------|-----|----------------------------|----------|
| 0 | 0 | | | | |
| 0 | 1 | | | | |
| 1 | 0 | | | | |
| 1 | 1 | | | | |

Write out what the last row means:

`1 + 1 = ____`, which in binary is `____`, so carry is `____` and sum is `____`.

#### Tally

```
Tables finished in check.html:   ____ of 2
CircuitVerse Tests Passed:       ____ of 4
```

#### Saved

- ☐ Circuit named `xor4`, pins `a` `b` `out`
- ☐ Circuit named `half_adder`, pins `a` `b` `carry` `sum`
- ☐ **Project → Export as file** → a `.cv` on my own disk

#### Four questions

1. Which output is Xor, which is And, and why?

   ______________________________________________________________________

2. What does the `1` in the carry column mean? (Use the word "two".)

   ______________________________________________________________________

3. Why is the half adder 5 Nand Gates and not 6?

   ______________________________________________________________________

4. What has to be true about two circuits before one can be a subcircuit of the other?

   ______________________________________________________________________

</details>

Time: about 1 hour, not counting the optional build under Going further.

## Part 1: Generate an XOR from its table

What circuit does CircuitVerse draw from the XOR table, and is it still XOR?

1. Open your Lab 02 project in CircuitVerse. In the top menu bar choose
   **Tools → Combinational Analysis** (`Shift + A`). A small dialog appears. Fill it in:
   - *Enter Input names separated by commas:* type `a, b`
   - *Enter Output names separated by commas:* type `y`
   - *Enter Boolean Function:* leave this empty
   - *I need a decimal column.* is optional; it numbers the rows.

   Click **Next**.

2. You get a four-row table in which every cell of the `y` column shows `x` rather than `0`.
   That's normal: `x` means *don't care*, which is to say "I haven't said what this row should
   do." Clicking a cell cycles it `x` → `0` → `1` → `x`, so click your way to the XOR column:
   `0`, `1`, `1`, `0`, top to bottom.

3. Before you go on, write down what you think CircuitVerse will draw. You built XOR from four
   Nand Gates; do you expect four Nand Gates?

4. Press **Generate Circuit**. You should see two AND gates feeding a single OR gate, plus
   inverters so that both `a` and *not* `a` reach the AND gates. It's a different circuit from
   yours, with different gates, a different number of them and different wiring.

5. Toggle all four input combinations and check the output against the XOR table.

6. The generated circuit and your Lab 02 Xor use different gates. Are they both XOR?

   <details>
   <summary>Answer</summary>

   Yes. Both give the same four rows, and matching the table is what makes a circuit XOR.
   [Truth tables](../guide/the-table-is-the-design.md) explains why CircuitVerse drew this shape.

   </details>

7. When you're done looking, delete the generated circuit, since it was only a demonstration and
   isn't part of your design.

You should see the generated circuit give the same four rows as yours, `0`, `1`, `1`, `0`, from
different gates.

## Part 2: Type a Boolean expression

How do you give CircuitVerse an XOR as an expression, when its notation has no XOR symbol?

The same dialog has a second way in: type an expression into **Enter Boolean Function** and
CircuitVerse fills the table in for you. It uses a notation of its own:

| You want | You type |
|---|---|
| AND | put the letters together: `AB` |
| OR | `+`, as in `A+B` |
| NOT | a trailing apostrophe: `A'` |
| grouping | ordinary brackets: `(A+B)C` |

1. Open **Tools → Combinational Analysis** again. Leave both name boxes empty and type `A^B` into
   **Enter Boolean Function**.

   You get an alert:

   ```
   One of the characters is not allowed.
   ```

   The notation has no `^` and no `*`: the box accepts only letters, `0`, `1`, `+`, `'`,
   brackets and spaces.

2. Replace it with XOR spelled out the long way, `AB'+A'B`, and click **Next**. If the dialog
   gives you a different message,
   [CircuitVerse troubleshooting](../reference/circuitverse-survival-guide.md#combinational-analysis-messages)
   says what each one means.

You should see the same four rows you clicked in by hand in Part 1.

## Part 3: Pack the Xor into a block

How do you turn a circuit into a part you can reuse?

A CircuitVerse project holds several **circuits** at once, listed under the **Circuit** menu, and
any one of them can be inserted into another as a block. Once your Xor is a block, whoever uses it
doesn't need to know there are four Nand Gates inside, because it's a part with a name and an
interface. In DD102 the same step is called *instantiating a module*, and in DD103 the parts come
from a factory's library, with a datasheet as the interface.

1. Choose **Circuit → New Circuit +** (`Shift + N`). Name it `xor4`.
2. Draw your four-Nand-Gate Xor in it. The **Input** and **Output** elements you place become the
   *pins* of the block, and the **Label:** you give each one in the Properties panel becomes the
   pin's name. Label the inputs `a` and `b`, and the output `out`.
3. Switch back to your first circuit (the tabs are along the bottom).
4. Choose **Circuit → Insert SubCircuit** (`Shift + C`), pick `xor4`, and place it.

   If the dialog shows this instead, there is nothing eligible to insert:

   ```
   Looks like there are no other circuits which doesn't have this circuit as a dependency. Create a new one!
   ```

   That's CircuitVerse's own sentence, grammar and all, and it usually means you drew the Xor in
   the same circuit you're trying to insert it into. Make a new circuit, move the Xor into it, and
   try again.

5. Toggle the block's inputs and confirm you still get the Xor table before you build anything on
   top of it. Fill in table 1 on your worksheet.
6. On your worksheet, answer question 4: what has to be true about two circuits before one can be
   a subcircuit of the other?

   <details>
   <summary>Answer</summary>

   They have to be different circuits, and the one you insert must not have the other as a
   dependency. A circuit can't contain itself, and CircuitVerse blocks the loop rather than
   hanging.

   </details>

You should see one block with three named stubs, `a`, `b` and `out`, that behaves exactly like the
four gates inside it.

## Part 4: Predict the gate count

What should a half adder built from your blocks cost, and why does Lab 01 say less?

1. A half adder is `xor4` for the sum and an And for the carry, and you priced both of them in
   Lab 02. Write your predicted total in box 2 on your worksheet.

2. Compare it with your Lab 01 budget sheet, which says a half adder costs **5**, and write the
   gap in box 2.

3. There's one gate you're paying for twice. To find it, look at the first thing your Xor
   computes, and at what your And is made of. Write the answer in box 2 and as question 3 on
   your worksheet: why is a half adder 5 Nand Gates and not 6?

   <details>
   <summary>Answer</summary>

   The very first thing your Xor computes is $\overline{a \cdot b}$, a Nand of the two inputs.
   Your And is a Nand of the two inputs followed by an inverter, so the Nand at the front of your
   And is a gate you already have. You can delete it, take the Xor's first internal node instead,
   and invert that.

   $$\underbrace{4}_{\texttt{xor}} + \underbrace{2}_{\texttt{and}} - \underbrace{1}_{\text{the duplicate }\overline{a \cdot b}} = 5$$

   The saving came from noticing that two blocks were computing the same intermediate value and
   you were paying for it twice. That's called **common subexpression elimination**, and it's one
   of the first things a synthesizer does to your SystemVerilog. When two blocks sit next to each
   other, look at what each of them computes first.

   You can't reach inside the `xor4` block from outside, so building the 5-gate version means
   drawing the half adder from loose Nand Gates. The optional Going further section has the steps.

   </details>

You should see a prediction of $4 + 2 = 6$ in box 2, against Lab 01's 5: a gap of one gate,
and $6 - 1 = 5$ once you remove the duplicate.

## Part 5: Build the half adder and fill in its table

Does your half adder give the right two-bit answer for all four rows?

1. Make a new circuit called `half_adder` (**Circuit → New Circuit +**). Insert your `xor4` block
   with **Circuit → Insert SubCircuit**, and place an **And Gate** from the **Gates** group.
2. Place two Inputs and two Outputs, and label them before you wire anything: Inputs `a` and `b`,
   the Output on the Xor `sum`, the Output on the And `carry`. Click each element; the
   **Properties** panel on the right has a **Label:** field.

   Label them first because CircuitVerse's testbench finds your inputs and outputs only by their
   labels. [CircuitVerse's own
   documentation](https://docs.circuitverse.org/chapter7/chapter7-testcircuits) says: *"The
   testbench uses the element labels to identify Input and Output elements. So make sure they are
   labelled the same as that in the tests."* An unlabelled output is invisible to the testbench,
   and if you wire first and miss a label, the error you get later points at a component you're
   sure you built.
3. Wire it.
4. Walk all four input combinations in order, `00`, `01`, `10`, `11`, and write down both outputs
   each time in table 3 on your worksheet. Read them off the screen rather than filling the table
   in from memory, because the table is supposed to record what the circuit does, not what you
   expect it to do.
5. Open the checker,
   [`check.html`](https://uoftasic.com/dd101/check/half-adder.html), fill in both tables (your
   `xor4` from Part 3 and the half adder), and press **Check this table** on each.
6. On your worksheet, answer question 1: which output of the half adder is Xor, which is And, and
   why?

   <details>
   <summary>Answer</summary>

   `sum` is the Xor and `carry` is the And. If you cover the `carry` column, `sum` reads
   `0 1 1 0`, which is 1 when the inputs disagree, so it's XOR. If you cover `sum`, `carry` reads
   `0 0 0 1`, which is on only when both inputs are on, so it's AND.
   [Adding one bit](../guide/adding-one-bit.md) works through it.

   </details>

7. Answer question 2: what does the `1` in the carry column mean, in a sentence with the word
   "two" in it?

   <details>
   <summary>Answer</summary>

   `1 + 1` is `2`, and `2` in binary is `10`, so the circuit puts a `1` on the carry line and a
   `0` on the sum line: the carry's `1` is worth two. Nothing in the circuit changed when you
   decided to read those two wires as a number, and the gates have no way of knowing you did. The
   meaning is something you agree on from outside the circuit, and that agreement is what a
   *specification* is.

   </details>

You should see this table on screen:

| a | b | carry | sum | | read `carry sum` as binary | which is |
|---|---|-------|-----|---|---|---|
| 0 | 0 | 0 | 0 | | `00` | 0 |
| 0 | 1 | 0 | 1 | | `01` | 1 |
| 1 | 0 | 0 | 1 | | `01` | 1 |
| 1 | 1 | **1** | **0** | | `10` | **2** |

and in the checker:

```
Tables finished: 2 of 2.
```

If a row is wrong, the checker names it and does the arithmetic for you:

```
FAIL — 1 row disagrees, 0 still blank.
  * row 4 (a=1 b=1): you wrote sum=1; the reference says sum=0.  1 + 1 = 2, which is 10 in binary: carry=1, sum=0.
```

## Part 6: Attach a CircuitVerse test

Can CircuitVerse check your half adder by itself?

The checker page is the course's test of your circuit. CircuitVerse can also run a test of its
own inside the simulator, and attaching one is a habit that scales to circuits too big to toggle
by hand.

1. With the `half_adder` circuit open, find the **Testbench** panel at the bottom of the
   simulator. Before you've made a test it says:

   ```
   No Test is attached to the current circuit
   ```

2. Click **Attach Test**. The test creator opens in a pop-up window at
   `circuitverse.org/testbench`. If nothing happens at all, your browser blocked the pop-up
   without telling you or CircuitVerse. Allow pop-ups for `circuitverse.org` and click again.

3. In the creator: give the test a Title and choose **Combinational Test**. Add two inputs with
   the `+` next to **INPUTS** and label them `a` and `b`. Add two outputs under **OUTPUTS**
   labelled `carry` and `sum`. Leave every **Bitwidth** at 1. Type in your four rows, then attach
   the test.

4. Back in the simulator, press **Validate**. You want:

   ```
   All good. No validation errors
   ```

5. Press **Run All** and read the **Tests Passed** count.

You should see 4 out of 4 tests passed. A green Validate means only that the test *can find* your
inputs and outputs, and says nothing about whether they're correct; **Run All** is what checks
that.

## Part 7: Break the test on purpose

What does a test do when it can't find the thing it's testing?

Reading a FAIL is easiest to practise when you know exactly what you broke.

1. Click the Output you labelled `carry` and clear its **Label:** field. Before you press
   **Validate**, write down what you expect it to report.

2. Press **Validate**. Instead of `All good. No validation errors` you get *Please fix these
   errors to run tests*, and a two-column table:

   | Identifier | Error |
   |---|---|
   | `carry` | `Output is not present in the circuit` |

3. Is that a wrong answer from your circuit?

   <details>
   <summary>Answer</summary>

   No. Read the message literally: your gates are untouched and still correct, and the test
   can't find the thing it was told to look at. A wrong answer means the check ran and your
   circuit disagreed with it, whereas here the check never ran at all.
   [Adding one bit](../guide/adding-one-bit.md) explains why that difference matters: a test that
   can't find your circuit will never fail, so it tells you nothing.

   </details>

4. The dialog also offers an **Auto Fix** button, which invents the missing element for you.
   Don't use it here, because the point of this part is to see the error.

5. Put the label back, press **Validate**, then **Run All**.

You should see 4 of 4 tests passed again.

## Part 8: Save it

Is your half adder saved somewhere that survives a cleared browser?

Lab 04 is built from subcircuits, which is the case where **Tools → Export Verilog** is
known to go wrong ([details](../reference/circuitverse-survival-guide.md#export-verilog)), so keep
drawing in CircuitVerse and don't export code from it.

1. Choose **Project → Save Offline**.
2. Choose **Project → Export as file** and save a `.cv` to your disk. You'll insert this exact
   `half_adder` block twice in the next lab.

You should see a `.cv` file in your Downloads folder.

## Finishing

### You're done when

the checker says `Tables finished: 2 of 2.`, the CircuitVerse test on `half_adder` reports 4 of 4
tests passed, your project, with your first circuit, `xor4` and `half_adder` in it, is exported
to a `.cv` file on your own machine, and the four questions on your worksheet are answered.

### Questions

The four questions on your worksheet are asked, and answered, at the steps where they come up:
question 1 in Part 5 step 6, question 2 in Part 5 step 7, question 3 in Part 4 step 3, and
question 4 in Part 3 step 6.

### Submit

Nothing to submit. Keep the `.cv` file, though, because Lab 04 inserts your `half_adder` twice.

## Going further (optional)

Build the 5-gate half adder from Part 4.

1. Make a new circuit with **Circuit → New Circuit +**, so the `half_adder` you tested stays as
   it is.
2. Draw the half adder from loose Nand Gates: your four-gate Xor for `sum`, and one more Nand
   Gate wired as an inverter on the Xor's first internal node for `carry`. Label the pins `a`,
   `b`, `carry` and `sum`.
3. Walk the four rows and check them in the half adder table of the
   [checker](https://uoftasic.com/dd101/check/half-adder.html).

You should see the same four rows as Part 5, from 5 Nand Gates. Lab 04 is easier if your half
adder is a clean subcircuit, which is why it uses the `half_adder` from Part 5.

Stuck? Ask in the [team Discord](https://discord.gg/hrJnP5UsGz).

Next on the [Course path](../index.md#course-path): read
[Where the carry goes](../guide/where-the-carry-goes.md), then do
[Lab 04: The full adder](../labs/lab-04-full-adder-overview.md), whose drawing and table you take to
DD102.
