# Lab 03: The half adder

You'll have CircuitVerse build an XOR from its truth table, pack your own Xor into a reusable
block, and build a half adder from it. Then you'll check the half adder's four rows twice: with the
course checker, and with a test you attach inside CircuitVerse.

The half adder needs no new parts. It is the Xor and the And you built in Lab 02, side by side,
with their two outputs read together as a two-digit binary number. The new CircuitVerse skill is
the **subcircuit**: a circuit packed into a single block that you can drop into another drawing.
[Lab 04](labs/lab-04-full-adder-overview.md) is built from two of them.

Lab package (offline checker and worksheet):
[`labs/lab-03-half-adder/`](https://github.com/uoftasic/dd101/tree/main/labs/lab-03-half-adder)

## Before you start

- Finish [Lab 02](labs/lab-02-gates-from-one-gate-overview.md): five green tables, and a saved Xor
  built from four Nand Gates. Work in the same browser you saved it in, or open your exported
  `.cv` file with **Project → Import file**.
- Read [Truth tables](guide/the-table-is-the-design.md) and
  [Adding one bit](guide/adding-one-bit.md).
- Allow pop-ups for `circuitverse.org` in your browser. CircuitVerse's test creator in Part 6 opens
  in a pop-up window.
- Print the [worksheet](labs/lab-03-half-adder-overview.md#printable-worksheet) at the bottom of
  this page, or copy it into a notes file.

Time: about 1 hour.

## Part 1: Generate an XOR from its table

1. Open your Lab 02 project in CircuitVerse. In the top menu bar choose
   **Tools → Combinational Analysis** (`Shift + A`). A small dialog appears. Fill it in:
   - *Enter Input names separated by commas:* type `a, b`
   - *Enter Output names separated by commas:* type `y`
   - *Enter Boolean Function:* leave this empty
   - *I need a decimal column.* is optional; it numbers the rows.

   Click **Next**.

2. You get a four-row table, and every cell in the `y` column shows `x`, not `0`. That's normal:
   `x` means *don't care*, "I haven't said what this row should do." Click a cell to cycle it
   `x` → `0` → `1` → `x`. Click your way to the XOR column: `0`, `1`, `1`, `0`, top to bottom.

3. Before you go on, write down what you think CircuitVerse will draw. You built XOR from four
   Nand Gates; do you expect four Nand Gates?

4. Press **Generate Circuit**.

5. Toggle all four input combinations and check the output against the XOR table. When you're
   done looking, delete the generated circuit. It was a demonstration, not your design.

You should see two AND gates feeding a single OR gate, plus inverters so that both `a` and *not*
`a` reach the AND gates. It's a different circuit from yours, with different gates, a different
number of them and different wiring, and it gives the same four rows. Both circuits are XOR,
because both match the table. [Truth tables](guide/the-table-is-the-design.md) explains why
CircuitVerse drew this shape.

## Part 2: Type a Boolean expression

The same dialog has a second way in: type an expression into **Enter Boolean Function** and
CircuitVerse fills the table in for you. Its notation is its own:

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

   There is no `^` and no `*`. The box accepts letters, `0`, `1`, `+`, `'`, brackets and spaces,
   and nothing else.

2. Replace it with XOR spelled out the long way, `AB'+A'B`, and click **Next**.

You should see the same four rows you clicked in by hand in Part 1.

Three more messages the dialog can give you:

| What you see | What you did |
|---|---|
| `Use Either Combinational Analysis Or Boolean Function To Generate Circuit!` | You filled in the input/output names **and** the Boolean Function box. Pick one and clear the other. |
| `Enter Input / Output Variable(s) OR Boolean Function!` | You filled in neither, or only one of the two name boxes. |
| `You can only have 8 variables at a time.` | Your expression used more than eight different letters. Eight inputs is 256 rows, and that's the limit. |

## Part 3: Pack the Xor into a block

A CircuitVerse project holds several **circuits** at once, listed under the **Circuit** menu, and
any one of them can be inserted into another as a block.

1. Choose **Circuit → New Circuit +** (`Shift + N`). Name it `xor4`.
2. Draw your four-Nand-Gate Xor in it. The **Input** and **Output** elements you place become the
   *pins* of the block, and the **Label:** you give each one in the Properties panel becomes the
   pin's name. Label the inputs `a` and `b`, and the output `out`.
3. Switch back to your first circuit (the tabs are along the bottom).
4. Choose **Circuit → Insert SubCircuit** (`Shift + C`), pick `xor4`, and place it.
5. Toggle the block's inputs and confirm you still get the Xor table before you build anything on
   top of it. Fill in table 1 on your worksheet.

You should see one block with three named stubs, `a`, `b` and `out`, that behaves exactly like the
four gates inside it.

If the Insert SubCircuit dialog shows this instead, there is nothing eligible to insert:

```
Looks like there are no other circuits which doesn't have this circuit as a dependency. Create a new one!
```

That's CircuitVerse's own sentence, grammar and all. Usually it means you drew the Xor in the same
circuit you're trying to insert it into. A circuit can't contain itself, and CircuitVerse blocks
the loop rather than hanging. Make a new circuit, move the Xor into it, and try again.

On your worksheet, answer: what has to be true about two circuits before one can be a subcircuit
of the other?

`xor4` is now a part with a name and an interface, and whoever uses it doesn't need to know there
are four Nand Gates inside. In DD102 the same act is called *instantiating a module*. In DD103 the
parts come from a factory's library and the interface is a datasheet.

## Part 4: Predict the gate count

1. A half adder is `xor4` for the sum and an And for the carry. You priced both in Lab 02: Xor is
   4 Nand Gates and And is 2. Write the total in box 2 on your worksheet:

   $$4 + 2 = 6$$

2. Compare it with your Lab 01 budget sheet, which says a half adder costs **5**. You are one gate
   over.

3. Find the one. Look inside your Xor: the very first thing it computes is
   $\overline{a \cdot b}$, a Nand of the two inputs. Your And is a Nand of the two inputs followed
   by an inverter. The Nand at the front of your And is a gate you already have. Delete it, take
   the Xor's first internal node instead, and invert that. (You can't reach inside the `xor4`
   block from outside, so the 5-gate version means drawing the half adder from loose Nand Gates.)

   $$\underbrace{4}_{\texttt{xor}} + \underbrace{2}_{\texttt{and}} - \underbrace{1}_{\text{the duplicate }\overline{a \cdot b}} = 5$$

4. On your worksheet, answer: why is a half adder 5 Nand Gates and not 6?

You should see the gap close: 6 − 1 = 5, the Lab 01 target.

The saving came from noticing that two blocks were computing the same intermediate value and you
were paying for it twice. That's called **common subexpression elimination**, and it's one of the
first things a synthesizer does to your SystemVerilog. When two blocks sit next to each other,
look at what each of them computes first.

Building the 5-gate version is optional. Lab 04 is easier if your half adder is a clean
subcircuit, so build whichever you like, as long as it works and you know why the two numbers
differ.

## Part 5: Build the half adder and fill in its table

1. Make a new circuit called `half_adder` (**Circuit → New Circuit +**). Insert your `xor4` block
   with **Circuit → Insert SubCircuit**, and place an **And Gate** from the **Gates** group.
2. Place two Inputs and two Outputs, and label them before you wire anything: Inputs `a` and `b`,
   the Output on the Xor `sum`, the Output on the And `carry`. Click each element; the
   **Properties** panel on the right has a **Label:** field.

   Label first because CircuitVerse's testbench finds your inputs and outputs by their labels and
   by nothing else. [CircuitVerse's own
   documentation](https://docs.circuitverse.org/chapter7/chapter7-testcircuits) says: *"The
   testbench uses the element labels to identify Input and Output elements. So make sure they are
   labelled the same as that in the tests."* An unlabelled output is invisible to it, and if you
   wire first, the error later points at a component you're sure you built.
3. Wire it.
4. Walk all four input combinations in order, `00`, `01`, `10`, `11`, and write down both outputs
   each time in table 3 on your worksheet. Read them off the screen. Don't fill this in from
   memory: the circuit tells you, not the other way round.
5. Open the checker,
   [`check.html`](https://uoftasic.com/dd101/check/half-adder.html), fill in both tables (your
   `xor4` from Part 3 and the half adder), and press **Check this table** on each.
6. On your worksheet, answer: which output of the half adder is Xor, which is And, and why? And
   what does the `1` in the carry column mean, in a sentence with the word "two" in it?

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

The last row is the point of the lab. `1 + 1` is `2`, and `2` in binary is `10`, so the circuit
puts a `1` on the carry line and a `0` on the sum line. Nothing in the circuit changed when you
decided to read those two wires as a number; the gates don't know. Meaning is something you agree
on from outside, and that agreement is what a *specification* is.

## Part 6: Attach a CircuitVerse test

The checker page is the course's test. CircuitVerse can run its own, inside the simulator, and
that habit scales to circuits too big to toggle by hand.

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

You should see 4 out of 4 tests passed. A green Validate only means the test *can find* your
inputs and outputs; it says nothing about whether they're correct. **Run All** answers that.

## Part 7: Break the test on purpose

Reading a FAIL is easiest to practise when you know exactly what you broke.

1. Click the Output you labelled `carry`, clear its **Label:** field, and press **Validate**
   again.

   Instead of the tick you get *Please fix these errors to run tests*, and a two-column table:

   | Identifier | Error |
   |---|---|
   | `carry` | `Output is not present in the circuit` |

   Read it literally. Your gates are untouched and still correct; the test can't find the thing it
   was told to look at. That's the difference between a wrong answer and a check that never ran. A
   test that can't find your circuit will never fail, and a test that never fails tells you
   nothing.

2. The dialog also offers an **Auto Fix** button, which invents the missing element for you.
   Don't use it here; you want to see the error.

3. Put the label back, press **Validate**, then **Run All**.

You should see 4 of 4 tests passed again.

## Part 8: Save it

1. Choose **Project → Save Offline**.
2. Choose **Project → Export as file** and save a `.cv` to your disk. You'll insert this exact
   `half_adder` block twice in the next lab.

You should see a `.cv` file in your Downloads folder.

Lab 04 is made entirely of subcircuits, which is the case where **Tools → Export Verilog** is
known to go wrong ([details](reference/circuitverse-survival-guide.md#export-verilog)). Draw in
CircuitVerse; don't export code from it.

## Finishing

You're done when:

- the checker says `Tables finished: 2 of 2.`
- the CircuitVerse test on `half_adder` reports 4 of 4 tests passed
- your project has at least three circuits, your top-level sandbox, `xor4` and `half_adder`, and
  you have an exported `.cv` file on your own machine
- the four questions on your worksheet are answered.

Stuck? Ask in the [team Discord](https://discord.gg/hrJnP5UsGz).

Next: read [Where the carry goes](guide/where-the-carry-goes.md), then do
[Lab 04](labs/lab-04-full-adder-overview.md). Lab 04 is the one you keep.

## Printable worksheet

This is the same sheet as
[`worksheet-half-adder.md`](https://github.com/uoftasic/dd101/blob/main/labs/lab-03-half-adder/worksheet-half-adder.md)
in the lab package. Fill it in from your own circuit by toggling, then type the tables into
[`check.html`](https://uoftasic.com/dd101/check/half-adder.html).

Name: ______________________  Date: ____________

### 1. Your Xor subcircuit

Check it still works before you build anything on top of it.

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

Write out what the last row means:

`1 + 1 = ____`, which in binary is `____`, so carry is `____` and sum is `____`.

### Tally

```
Tables finished in check.html:   ____ of 2
CircuitVerse Tests Passed:       ____ of 4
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
