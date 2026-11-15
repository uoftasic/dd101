# Lab 01: NAND gates in Falstad and nandgame

You'll open a real CMOS NAND gate in a circuit simulator and watch its four transistors switch.
Then you'll play the first fourteen levels of nandgame: build a NAND out of two relays, build
every other gate and an adder out of NANDs, and write down what each one cost.

The printable budget sheet is in the lab package,
[`labs/lab-01-nand-is-enough/`](https://github.com/uoftasic/dd101/tree/main/labs/lab-01-nand-is-enough).

## Before you start

- Finish [IC101](https://uoftasic.com/ic101/).
- Read [Getting started](../guide/getting-started.md), [Why only two values?](../guide/why-two-values.md)
  and [Inside a CMOS gate](../guide/a-gate-is-four-transistors.md).
- All you need is a browser: there's nothing to install, no account to make and nothing to
  download. Use a laptop, or a tablet held sideways.
- Print the NAND budget sheet below, or copy it into a notes file. You fill in one row per
  nandgame level and answer four questions on it as you go.

<details>
<summary>NAND budget sheet (printable)</summary>

This is the same sheet as
[`worksheet-nand-budget.md`](https://github.com/uoftasic/dd101/blob/main/labs/lab-01-nand-is-enough/worksheet-nand-budget.md)
in the lab package, so you can print it from here.

Fill in a row as you finish each level, before you click `Next level`, because nandgame shows the
numbers for only about two seconds.

Name: ______________________  Started: ____________  Finished: ____________

The two target columns are nandgame's own best results. The last column asks whether you got the
best verdict: `This is optimal!`, or `This is the simplest possible solution!` on the four levels
where nandgame doesn't count NAND gates.

#### Group 1: Logic Gates

| # | Level | Your components | Your NAND total | Target components | Target NANDs | Best verdict? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------|
| 1 | Nand | | | 2 relays | — | ☐ |
| 2 | Invert | | | 1 | 1 | ☐ |
| 3 | And | | | 2 | 2 | ☐ |
| 4 | Or | | | 3 | 3 | ☐ |
| 5 | Xor | | | 3 | 4 | ☐ |

#### Group 2: Arithmetics

| # | Level | Your components | Your NAND total | Target components | Target NANDs | Best verdict? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------|
| 6 | Half Adder | | | 2 | 5 | ☐ |
| 7 | Full Adder | | | 3 | 9 | ☐ |
| 8 | Multi-bit Adder | | | 2 | 18 | ☐ |
| 9 | Increment | | | 2 | not tracked | ☐ |
| 10 | Subtraction | | | 3 | not tracked | ☐ |
| 11 | Equal to Zero | | | 4 | 10 | ☐ |
| 12 | Less than Zero | | | 0 | not tracked | ☐ |

#### Group 3: Switching

| # | Level | Your components | Your NAND total | Target components | Target NANDs | Best verdict? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------|
| 13 | Selector | | | 4 | 4 | ☐ |
| 14 | Switch | | | 3 | 4 | ☐ |

Stop here. Group 4 is the ALU and group 5 is Memory; both belong to later courses.

#### Tally

```
Levels finished:                    ____ of 14
Levels with the best verdict:       ____ of 14
```

These are counts for your own record. They are not marked, and there is no score to reach.

#### Full adder prediction

Fill this in when you reach level 7.

```
Your Half Adder cost                                ____ NAND gates   (target 5)
Your Or cost                                        ____ NAND gates   (target 3)

Two half adders and an Or:      ____ + ____ + ____ = ____ NAND gates   <- your prediction
What the game actually reported:                    ____ NAND gates
The target:                                            9 NAND gates

The gap:                                            ____ gates
```

#### Four questions

Answer each in one sentence, in your own words, from your own numbers.

1. Why can a NAND gate build an inverter when an AND gate cannot?

   ______________________________________________________________________

2. Your Xor cost 4 gates and your Half Adder cost 5. What is the fifth gate doing?

   ______________________________________________________________________

3. "Fewest components" and "fewest NAND gates" disagree on the full adder. Which one would a
   chip factory charge you for?

   ______________________________________________________________________

4. What does `Component did not reach a stable state` tell you that a wrong truth table would
   not?

   ______________________________________________________________________

</details>

Time: about 1 hour 45 minutes.

## Part 1: Open a CMOS NAND gate

Does a CMOS NAND give the NAND truth table, and does current flow while it holds an answer?

1. Open the CMOS NAND example in Paul Falstad's CircuitJS, a full analog circuit simulator that
   runs in a browser tab:

   **<https://www.falstad.com/circuit/circuitjs.html?startCircuit=cmosnand.txt>**

   The `?startCircuit=` part tells CircuitJS which of its built-in examples to open. If the link
   stops working, use the menu instead: **Circuits ▸ Logic Families ▸ CMOS ▸ CMOS NAND**.

   Don't use Falstad's tidier page for the same example, `falstad.com/circuit/e-cmosnand.html`:
   it embeds the simulator in a fixed 640 × 500 frame with `hideMenu=true`, so the menus Part 2
   needs are missing.

2. Before you click anything, compare the screen with this list:

   - The canvas is black, which is the default.
   - There are four transistor symbols: two across the top, and two stacked below them.
   - A 5 V rail runs across the top and a ground symbol sits at the bottom. Falstad's logic
     examples run at 5 V, which is what logic chips ran on for decades. SKY130 runs at 1.8 V, but
     the circuit works the same way.
   - On the left are two small boxes, both showing `L`. These are the inputs, although this
     example doesn't label them `A` and `B`.
   - On the right is one box showing `H`, which is the output.
   - Wire colour shows voltage, green for a positive voltage and grey for zero, and dots moving
     along a wire show current.

   Both inputs at `L` with the output at `H` is correct, because NAND of 0 and 0 is 1. If the
   output showed `L` here, that would mean the circuit is wrong.

3. Write down the output you expect for each of the other three input combinations.

4. Click directly on the upper of the two input boxes, and it flips from `L` to `H`. The output
   stays at `H`, and the short piece of wire between the two lower transistors turns from grey to
   green: one of those two transistors has switched on and connected that piece of wire up to the
   output, which is still high.

5. Click the second input box, so both read `H`. The output flips to `L`, and the whole path from
   the output down to ground turns grey, because it is now connected to 0 V.

6. Toggle the inputs through all four combinations and write down the output for each. Watch for
   moving dots while you do it.

7. Follow the wire out of each input box with your eyes. Each one goes to two transistors: one in
   the top pair and one in the bottom pair.

You should see the NAND table (output `H`, `H`, `H`, `L` for inputs `LL`, `LH`, `HL`, `HH`) and
almost no moving dots in any of the four states.
[Inside a CMOS gate](../guide/a-gate-is-four-transistors.md) explains why you see both.

## Part 2: Compare a NOR and an NMOS NAND

How does a NOR differ from a NAND, and what does the older NMOS NAND cost to run?

Stay in **Circuits ▸ Logic Families** for this part. The gate under **Draw ▸ Logic Gates, Input
and Output ▸ Add NAND Gate**, and everything under **Circuits ▸ Combinational Logic**, are
[ideal symbols](../guide/a-gate-is-four-transistors.md#ideal-gate-symbols) with no transistors
inside, so they can't show you any of this. You'll use the Combinational Logic examples later, in
[Lab 02, Part 8](../labs/lab-02-gates-from-one-gate-overview.md#part-8-compare-with-falstads-nand-only-circuits).

1. Open **Circuits ▸ Logic Families ▸ CMOS ▸ CMOS NOR**, or
   <https://www.falstad.com/circuit/circuitjs.html?startCircuit=cmosnor.txt>.

2. Count the transistors. There are four again, and again both inputs start at `L` with the
   output at `H`. This time the top two are chained one above the other, and the bottom two sit
   side by side, each with its own ground symbol.

3. Write down the outputs you expect for the four input combinations. Then toggle through them
   and write down what you get.

4. Open **Circuits ▸ Logic Families ▸ NMOS ▸ NMOS NAND**. It has the same truth table, built from
   two transistors and one 5 kΩ resistor.

5. Set both inputs to `H`, so the output goes to `L`, and watch the dots.

6. Go back to the CMOS NAND and try all four input combinations, looking for one that makes dots
   flow the same way.

7. What is the current you saw in step 5 costing the NMOS gate, and why does that matter?

   <details>
   <summary>Answer</summary>

   It is power the NMOS gate burns just to hold its answer, for as long as the output stays `L`.
   In each of the CMOS NAND's four input combinations one of its two networks is open, so there's
   never a path from the rail to ground. NMOS logic is cheaper per gate, but on a chip with a
   billion gates, each burning that current whenever its output is `L`, it doesn't scale. CMOS
   costs an extra transistor per input, and it does scale.
   [Inside a CMOS gate](../guide/a-gate-is-four-transistors.md#cmos-versus-nmos) makes the
   argument in full.

   </details>

You should see the NOR table (output `H`, `L`, `L`, `L`), and in the NMOS NAND, dots moving
continuously from the 5 V rail through the resistor and both transistors into ground for as long
as the output stays `L`. No input combination does that in the CMOS NAND.

## Part 3: Open nandgame and build the NAND

Can you wire two relays into a NAND gate?

1. Open <https://nandgame.com/>. You don't need an account, and there's nothing to download.

2. The tab bar on the left has **Solve Level** and **Levels**. Click **Levels**. You see the
   *Computer* track split into six named groups. You'll do the first three, fourteen levels in
   all, and then stop:

   | # | Group | Levels, in order |
   |---|---|---|
   | 1 | **Logic Gates** | Nand · Invert · And · Or · Xor |
   | 2 | **Arithmetics** | Half Adder · Full Adder · Multi-bit Adder · Increment · Subtraction · Equal to Zero · Less than Zero |
   | 3 | **Switching** | Selector · Switch |
   | 4 | ~~Arithmetic Logic Unit~~ | *stop before this one* |
   | 5 | ~~Memory~~ | |
   | 6 | ~~Processor~~ | |

   Everything in groups 1–3 is **combinational**: the output is a pure function of the inputs
   right now, and a truth table describes it completely. That is the only kind of circuit DD101
   covers. Group 5, Memory, runs SR Latch → D Latch → Data Flip-Flop → Register → Counter → RAM.
   Those are clocked circuits, whose output depends on what happened a moment ago. DD102 and
   DD103 teach clocked logic with a simulator, a waveform viewer and real flip-flops from a real
   process, and learning it first from a puzzle would give you a picture you'd later have to
   unlearn. Group 4 builds a 16-bit ALU, which is a computer-architecture topic.

3. Open the first level, **Nand**. You get a toolbox of components, a blue work area and a task
   about **relays**, which are electrically operated switches: wire two of them so that the
   output goes low only when both inputs are high.

4. Build it and press **Check solution**. If you get
   `Short circuit by connecting ground (0) directly to V (1)`, you've wired the power rail
   straight to ground. That message only appears in this first level, because it's the only one
   where you work with relays and a power rail.

5. Keep playing in this browser, on your own laptop, and finish each group in one sitting.
   nandgame keeps your progress only in this browser's local storage, under keys beginning
   `NandGame:Levels`, and has no login to recover it from. A private window, cleared site data, a
   different browser or a shared lab computer all start you back at level one.

You should see `Level successfully completed!` with a `Next level` button, the line
`This is the simplest possible solution!` (two relays is the minimum), and a ✓ next to Nand in
the **Levels** list. A level you have opened but not finished shows a pencil instead.

## Part 4: Build the logic gates and the half adder

How many NANDs does each gate cost, and how does nandgame tell you whether you've found the
cheapest design?

Each level's toolbox is made of the components you built in earlier levels. Do the levels in
order; nandgame locks a level until the ones before it are solved.

If you get stuck on a level:

- **Level Help** reopens the level's explanation. Below the specification is a hint hidden
  behind `(Click to reveal)`. It's a real hint, and it doesn't give away the answer.
- `Skip level` moves you to the next level without marking this one complete. You get no ✓, and
  because the gate counter works by expanding your own solutions all the way down, every later
  level that uses the skipped block can no longer give you a NAND total. It says this instead:

  ```
  Mission XOR is not completed, so the total number of gates could not be counted.
  ```

  Nothing in groups 1–3 needs the skip button, so use the hint instead.

1. Build the next level, **Invert**, and press **Check solution**. nandgame runs your diagram
   against a fixed set of input combinations, the same way a testbench does.

2. If the circuit is wrong, you get a dialog headed `Level is not correct.` with the line
   `The current diagram does not comply with the specification.` and a table showing the input
   row that failed and what your circuit produced. Note that row, press `Close`, and fix your
   circuit.

   A different message means you made a loop, where an output feeds back into its own input
   chain:

   ```
   Component did not reach a stable state. Output is oscillating between 1 and 0
   ```

   On your sheet, answer question 4: what does this message tell you that a wrong truth table
   would not?

   <details>
   <summary>Answer</summary>

   It tells you the circuit has no stable answer at all. A wrong truth table means the circuit settled on
   an answer and it was the wrong one. This message means it never settled, because an output
   feeds back into its own input chain, so the simulator gives up rather than show you a wrong
   answer.

   </details>

3. When it is right, the completion dialog reports two counts on one line, a number of
   `components used.` and a number of `nand gates in total.` The first is how many blocks you
   placed. The second is what the design would cost if every block were expanded all the way down
   into the NAND gates you built it from: your inverter is 1 NAND, your Xor is however many NANDs
   your Xor turned out to be, and so on. After the counts comes a single sentence giving
   nandgame's verdict on your design:

   | The game says | It means |
   |---|---|
   | `This is optimal!` | Your NAND total is the best known, so you're finished with this level. |
   | `This uses the fewest possible components. (But it is possible to solve with a lower total of nand-gates.)` | You used the fewest blocks, but a cheaper arrangement of NAND gates exists underneath them. |
   | `(But it is possible to solve using fewer components.)` | A design with fewer components exists. |
   | `This is the simplest possible solution!` | You used the fewest components, on a level where nandgame doesn't count NAND gates (Nand, Increment, Subtraction, Less than Zero). |

   A level with a verdict in brackets still gets its ✓, and the next one still unlocks, as
   [Getting started](../guide/getting-started.md) said. The brackets only tell you that a cheaper
   design exists, so don't move on from one unless you've decided, on purpose, that you don't
   care.

4. Write both counts on your budget sheet before you click `Next level`. The numbers stay on
   screen for only about two seconds, and after that your sheet is the only record of them
   you'll have. Its two target columns are nandgame's own best results, taken from its level data.

5. On your sheet, answer question 1: why can a NAND gate build an inverter, when an AND gate
   cannot?

   <details>
   <summary>Answer</summary>

   A NAND inverts, so if you tie its two inputs together you get NAND(a, a) = NOT a: with one
   signal on both inputs, "not both inputs are 1" just means "the input is not 1". An AND never
   inverts, so no arrangement of AND gates can ever produce an inversion.
   [Building every gate from NAND](../guide/one-gate-is-enough.md) has both tables.

   </details>

6. Build **And**, **Or** and **Xor** the same way, and record each one on your sheet.

7. Build **Half Adder**. nandgame calls its two outputs `h` and `l`, for high bit and low bit.
   The rest of this course, and DD102's SystemVerilog, calls them `carry` and `sum`, so `h` is
   `carry`.

8. On your sheet, answer question 2: your Xor cost 4 NAND gates and your Half Adder cost 5.
   What is the fifth gate doing?

   <details>
   <summary>Answer</summary>

   It makes the carry. The first thing a 4-gate Xor computes is `n = nand(a, b)`, and the carry,
   `a` AND `b`, is that same signal inverted. So the half adder reuses the Xor's first NAND and
   adds one more NAND that does nothing but flip it.

   </details>

You should see a ✓ on all five Logic Gates levels and on Half Adder, with six rows filled in on
your sheet.

## Part 5: Predict the full adder

What should a full adder built from your own blocks cost, and can you make it cheaper?

A full adder adds three bits: `a`, `b`, and a carry `c` coming in. The standard way to build one
is two half adders and an Or. nandgame puts your own `add` (half adder) block in the Full Adder
toolbox so that you can do exactly that, with three blocks. If you can't see how to wire them,
[Where the carry goes](../guide/where-the-carry-goes.md#two-half-adders-and-an-or-gate) lists
the connections; you'll read that page properly before Lab 04.

1. Before you build it, fill in the "Full adder prediction" box on your sheet. You solved Half
   Adder at 5 NAND gates and Or at 3 (use your own counts if yours were higher), so write down the
   total you expect for two half adders and an Or.

2. Build it from two half adders and an Or, and press **Check solution**.

   You should see `3 components used.` and `13 nand gates in total.`, followed by:

   ```
   This uses the fewest possible components. (But it is possible to solve with a lower total of nand-gates.)
   ```

   The target is 9, so you are 4 gates over.

3. Before you rebuild anything, work out where those 4 extra gates come from. Look at where the
   two carries come from, and at what the Or then does with them. Write the gap on your sheet.

   <details>
   <summary>Answer</summary>

   Inside a 5-gate half adder, the first thing that happens is `n = nand(a, b)`, and the carry out
   is that signal inverted: one extra NAND that does nothing but flip a bit. You have two of
   those, so that's 2 gates. Then the Or spends 3 more gates combining them. Call the two half
   adders' internal `n` signals `x` and `y`. That's five gates computing `or(not x, not y)`, and
   by De Morgan's law `or(not x, not y)` is `nand(x, y)`, which is one gate.

   $$\underbrace{2}_{\text{two carry inverters}} + \underbrace{3}_{\text{the OR}} \;-\; \underbrace{1}_{\text{one nand}} \;=\; 4
   \qquad\qquad 13 - 4 = 9$$

   </details>

4. Rebuild the full adder from raw NAND gates instead of `add` blocks, so that you can reach the
   first NAND inside each half adder (`x` and `y` in the answer above). Feed those two signals
   straight into one final NAND for the carry out, and press **Check solution** again.

5. On your sheet, answer question 3: "fewest components" and "fewest NAND gates" disagree on the
   full adder. Which one would a chip factory charge you for?

   <details>
   <summary>Answer</summary>

   The factory charges you for NAND gates. Your 13-gate version wasn't wrong: it used the fewest
   blocks, which is what a person wants to read. The 9-gate version uses the fewest gates, and
   gates are what silicon charges you for. In DD103 you'll watch a synthesizer make this trade
   for you.

   </details>

You should see `This is optimal!` at 9 NAND gates.

## Part 6: Finish Arithmetics and Switching

Can you finish groups 2 and 3, and what does each of the remaining levels cost?

1. Solve **Multi-bit Adder**, **Increment**, **Subtraction** and **Equal to Zero**, and record
   each one on your sheet.

2. **Less than Zero** (level 12) hands you a 16-bit signed number and asks whether it is
   negative. Before you build anything, write down what would have to be computed.
   [Binary and hex](../reference/binary-and-hex.md) explains which bit is the sign.

   <details>
   <summary>Answer</summary>

   Nothing has to be computed. In two's complement a number is negative exactly when its top bit
   is `1`, so the answer is already on a wire. Drop in a splitter and connect bit 15 to the
   output. A splitter doesn't decide anything; it only relabels wires you already had. Two's
   complement was designed so that this test is free.

   </details>

3. Build Less than Zero and press **Check solution**. You should see `0 components used.`
   followed by `(Not counting splitter which does not contain any logic.)`.

4. Solve **Selector** and **Switch**. Then stop.

You should see a ✓ on all fourteen levels of Logic Gates, Arithmetics and Switching.

## Finishing

### You're done when

the **Levels** list shows a ✓ on all fourteen levels of groups 1–3, and your budget sheet has
fourteen filled rows, the full adder box, the tally and four answers.

### Questions

The four questions on your budget sheet are asked, and answered, at the steps where they come up:
question 1 in Part 4 step 5, question 2 in Part 4 step 8, question 3 in Part 5 step 5, and
question 4 in Part 4 step 2.

### Submit

Nothing to submit; nobody marks this lab. Both tally numbers count things you finished, and
neither is a grade. Keep the sheet: Lab 02 compares your CircuitVerse gate counts against it.

DD102 starts by having you type your drawing into SystemVerilog by hand. nandgame has no export
that would let you skip that step ([Where to go deeper](../reference/where-to-go-deeper.md#the-rest-of-nandgame)
covers the third-party converters), so what you take forward is the paper drawing you make in
[Lab 04](../labs/lab-04-full-adder-overview.md).

## Going further (optional)

- The rest of nandgame, from group 4 on, is worth coming back to after DD103.
  [Where to go deeper](../reference/where-to-go-deeper.md) says more about it.
- Two short side groups outside the main track, **Transistor level** (3 levels) and **Functional
  completeness** (2 levels), are DD101 material if you want extra practice.

Stuck? Ask in the [team Discord](https://discord.gg/hrJnP5UsGz).

Next on the [Course path](../index.md#course-path): read
[Building every gate from NAND](../guide/one-gate-is-enough.md), then do
[Lab 02: Every gate from NAND in CircuitVerse](../labs/lab-02-gates-from-one-gate-overview.md), where
you build the same gates again in a tool that lets you keep the drawing.
