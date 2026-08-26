# Lab 01 — Nand is enough

Lab package (worksheet + reference numbers):
[`labs/lab-01-nand-is-enough/`](https://github.com/uoftasic/dd101/tree/main/labs/lab-01-nand-is-enough).

**The question this lab answers:** *If a computer is made of switches, how many different
kinds of switch do you actually need?*

The honest answer is **one**, and you are not going to believe it until you have built the
second thing out of the first thing with your own hands. That is what this afternoon is for.

You are going to play [nandgame.com](https://nandgame.com/). It gives you a NAND gate and
nothing else, and asks you to build an inverter. Then it takes your inverter and asks for an
AND. Then an OR, an XOR, an adder. Every level's toolbox is made of the things you built in
the previous levels, all the way down to two electric relays.

Nobody grades this. The game does the checking, and it does it better than a grader would.

## Prerequisites

- [IC101](https://uoftasic.com/ic101/) complete
- A browser. **Nothing installs.** No account, no sign-in, no download.
- A laptop, or a tablet held sideways. Read [Getting started](guide/getting-started.md) first
  if you have not.

## Objectives

- Build every basic logic gate out of NAND gates, and know why that is possible
- Read a machine's verdict on your own circuit — pass, fail, and *"pass, but"*
- Predict a gate count, be wrong, and account for the difference exactly
- Produce a **filled-in NAND budget sheet** you keep for the rest of the course

## Theory (short)

A NAND gate is an AND followed by a NOT: its output is `0` **only** when both inputs are `1`.

$$\text{nand}(a,b) = \overline{a \cdot b}$$

Tie both inputs together and $\text{nand}(a,a) = \overline{a}$ — you just built a NOT out of a
NAND. Invert a NAND's output and you have AND. Invert both of a NAND's *inputs* and you have
OR. Keep going and you reach an adder.

A gate you can build everything else from is called **functionally complete**. NAND is one.
So is NOR. AND on its own is not, and neither is OR — no arrangement of them can ever produce
an inversion. That is the whole reason NAND is the atom and not something friendlier-looking.

## Procedure

Open [nandgame.com](https://nandgame.com/) and start at the first level. Do them in order —
the game locks levels until their prerequisites are solved.

### 1 — The map, and where you stop

nandgame does not use the word "chapter". The left tab bar has **Solve Level** and **Levels**;
click **Levels** and you see the *Computer* track split into six named groups.

**You do the first three groups. Fourteen levels. Then you stop.**

| # | Group | Levels, in order |
|---|---|---|
| 1 | **Logic Gates** | Nand · Invert · And · Or · Xor |
| 2 | **Arithmetics** | Half Adder · Full Adder · Multi-bit Adder · Increment · Subtraction · Equal to Zero · Less than Zero |
| 3 | **Switching** | Selector · Switch |
| 4 | ~~Arithmetic Logic Unit~~ | *stop before this one* |
| 5 | ~~Memory~~ | |
| 6 | ~~Processor~~ | |

**Why stop.** Group 5 is called Memory, and its levels are SR Latch → D Latch → Data Flip-Flop
→ Register → Counter → RAM. Those are *clocked* circuits: things whose output depends on what
happened a moment ago, not just on what the inputs are right now. Everything in groups 1–3 is
**combinational** — the output is a pure function of the inputs, and a truth table describes it
completely. That is the only kind of circuit DD101 is about.

Clocked logic is DD102's and DD103's job, with a simulator, a waveform viewer, and real
flip-flops out of a real process. Learning it here first, in a puzzle, means learning a picture
you would later have to unlearn. Group 4 builds a 16-bit ALU, which is a computer-architecture
topic and not a first-afternoon one.

You lose nothing by stopping at fourteen. Come back for the rest after DD103, when it will be
a victory lap instead of a cliff.

### 2 — How to read the verdict

This is the part that matters, because there is no instructor. nandgame ships its own
testbench: every level has a fixed set of input combinations and the correct output for each,
and the button runs your diagram against all of them.

- **The button is `Check solution`.** (Its own hover text: *"Click here when you believe you
  have designed the component correctly."*)

- **If it is wrong**, you get a dialog headed **`Level is not correct.`** with the line
  **`The current diagram does not comply with the specification.`**, then a table showing the
  input row that failed and what your circuit produced. Fix that row. Press `Close`.

- **If it is right**, you get **`Level successfully completed!`** and a `Next level` button,
  and the level picks up a **✓** in the **Levels** list. A level you have opened but not
  finished shows a pencil instead.

- **Two messages that mean you wired something impossible, not something wrong:**

  ```
  Component did not reach a stable state. Output is oscillating between 1 and 0
  ```

  means you made a loop — an output feeding back into its own input chain. There is no such
  thing as a stable answer for that circuit, so the simulator gave up rather than lying to you.

  ```
  Short circuit by connecting ground (0) directly to V (1)
  ```

  only happens in the very first level, where you are still working with relays and there is a
  power rail to short.

- **Stuck?** The **`Level Help`** button opens the level's explanation again. Below the
  specification there is a spoiler, hidden behind **`(Click to reveal)`** — a real hint, not
  the answer.

  There is also a `Skip level` button, and it is worth knowing exactly what it does: it moves
  you to the next level **without marking this one complete**. No ✓, and — because the gate
  counter in step 3 works by expanding your own solutions all the way down — every later level
  that uses the skipped block stops being able to give you a number at all. It says this
  instead:

  ```
  Mission XOR is not completed, so the total number of gates could not be counted.
  ```

  That is not a bug and not a scolding; the count genuinely does not exist. Nothing in groups
  1–3 needs the skip button. Use the spoiler.

> **Where your progress lives.** In this browser's local storage, under keys beginning
> `NandGame:Levels`. That means: same browser, same profile, no private window, and clearing
> site data wipes it. There is no account and nothing to log into.

### 3 — The number the game gives you for free

When you finish a level, the completion dialog reports two counts and then one sentence. The
counts look like this:

```
3 components used.  13 nand gates in total.
```

The first is how many blocks you dragged out. The second is what your design would cost **if
every block were expanded all the way down into the raw NAND gates you built it from** — your
inverter is 1 NAND, your XOR is however many NANDs *your* XOR turned out to be, and so on
recursively. It is the true price of your design.

Then one of three sentences, which are the actual verdict:

| The game says | It means |
|---|---|
| `This is optimal!` | Your NAND total is the best known. Done. |
| `This uses the fewest possible components. (But it is possible to solve with a lower total of nand-gates.)` | You wired it with the fewest blocks, but a cheaper arrangement exists underneath. |
| `(But it is possible to solve using fewer components.)` | There is a smaller design. |

**Here are the targets.** These come from nandgame's own level data, not from us:

| # | Group | Level | Fewest components | Fewest NAND gates |
|---|-------|-------|------------------:|------------------:|
| 1 | Logic Gates | Nand | 2 relays | — you are building the NAND |
| 2 | | Invert | 1 | **1** |
| 3 | | And | 2 | **2** |
| 4 | | Or | 3 | **3** |
| 5 | | Xor | 3 | **4** |
| 6 | Arithmetics | Half Adder | 2 | **5** |
| 7 | | Full Adder | 3 | **9** |
| 8 | | Multi-bit Adder | 2 | **18** |
| 9 | | Increment | 2 | — not tracked |
| 10 | | Subtraction | 3 | — not tracked |
| 11 | | Equal to Zero | 4 | **10** |
| 12 | | Less than Zero | **0** | — not tracked |
| 13 | Switching | Selector | 4 | **4** |
| 14 | | Switch | 3 | **4** |

- **Try this:** Write your two numbers into the
  [NAND budget sheet](https://github.com/uoftasic/dd101/blob/main/labs/lab-01-nand-is-enough/worksheet-nand-budget.md)
  as you go, before you click `Next level`. It takes five seconds a level and it is the only
  record you will have.

- **Why an engineer cares:** "It works" is the beginning of the question, not the end of it.
  Every design you ever hand over gets weighed — in gates here, in square micrometres in
  DD103. The habit of writing the cost down next to the answer starts now, on a puzzle, where
  it costs you nothing.

### 4 — Predict, then be wrong: the full adder

Do **Half Adder** first, then stop before you click `Check solution` on **Full Adder**.

A full adder adds three bits: `a`, `b`, and a carry `c` coming in. The standard way to build
one is two half adders and an OR, and nandgame hands you your own `add` (half adder) block in
the Full Adder toolbox precisely so you can do that. Three blocks.

- **Try this:** You solved Half Adder at **5** NAND gates and Or at **3**. Two half adders and
  an OR. **Write down the NAND total you expect** before you press the button.

$$5 + 5 + 3 = 13$$

- **What you should see:** `3 components used.` and `13 nand gates in total.` — your
  arithmetic was right — followed by:

  ```
  This uses the fewest possible components. (But it is possible to solve with a lower total of nand-gates.)
  ```

  The target in the table above is **9**. You are **4** gates over, and the game just told you
  so without telling you why.

- **What the 4 is.** Look at where your two carries come from. Inside a 5-gate half adder,
  the first thing that happens is `n = nand(a, b)`, and the carry out is that signal
  *inverted* — one extra NAND doing nothing but flipping a bit. You have two of those, so two
  gates. Then you spend an OR — 3 more gates — combining them. Five gates to compute
  `or(not x, not y)`.

  But `or(not x, not y)` **is** `nand(x, y)`. That is De Morgan's law, and it is one gate.

$$\underbrace{2}_{\text{two carry inverters}} + \underbrace{3}_{\text{the OR}} \;-\; \underbrace{1}_{\text{one nand}} \;=\; 4
\qquad\qquad 13 - 4 = 9$$

  Rebuild the full adder from raw NAND gates, feed the two internal signals straight into one
  final NAND, and the dialog says `This is optimal!` at **9**.

- **Why an engineer cares:** Your 13-gate version was not wrong and it was not sloppy — it was
  the fewest *blocks*, which is what a human wants to read. The 9-gate version is the fewest
  *gates*, which is what silicon charges you for. Those are two different definitions of
  "best", they disagree, and a tool that reports both is telling you something real. In DD103
  you will watch a synthesizer make exactly this trade on your behalf, and you will already
  know what it is doing.

> **The reflex to keep:** if a completion dialog says *"(But it is possible to…)"*, there is a
> number you have not found yet. Do not move on from a level whose verdict starts with a
> bracket unless you have decided, on purpose, that you do not care.

### 5 — The zero-component level

**Less than Zero** is the twelfth level, at the end of Arithmetics. It hands you a 16-bit
signed number and asks whether it is negative.

- **Try this:** Before you build anything, ask what would have to be *computed*.

- **What you should see:** nothing, because there is nothing to compute. In two's complement,
  a number is negative exactly when its top bit is `1`. The answer is already a wire. Drop in a
  splitter and connect bit 15 to the output.

  The completion dialog reports **`0 components used.`** and adds
  **`(Not counting splitter which does not contain any logic.)`** A splitter does not decide
  anything; it just re-labels the wires you already had.

- **Why an engineer cares:** The cheapest circuit is the one you did not build. Half of digital
  design is noticing that the thing you were about to compute is already sitting there in the
  representation you chose. Two's complement was *designed* so that this level is free.

## The dead end

Somebody will tell you to export your nandgame designs to Verilog and skip DD102's typing.

**There is no export.** The string `verilog` appears **zero** times in nandgame's entire
program — we checked the shipped bundle. Third-party converters exist; one was tested against
our own toolchain and the design it produced optimises away to **zero cells**, because the
clock it generates is a simulation-only oscillator with no connection to the outside world.

That is fine, because **the thing that crosses from DD101 into DD102 is a drawing on paper.**
Not a file. [Lab 04](labs/lab-04-full-adder-overview.md) explains why, and DD102 opens by putting your
sheet of paper next to an empty `full_adder.sv`. Typing it out **is** the next course's first
lesson. A tool that did it for you would not be a bridge, it would be a detour around the
thing you came for.

## Expected results

You are done when the **Levels** list shows a **✓** on all fourteen levels of Logic Gates,
Arithmetics and Switching, and your budget sheet has fourteen filled rows.

There is no score and no passing mark. What there is:

```
Levels finished:  ___ of 14
Levels where the game said "This is optimal!":  ___ of 14
```

Both numbers are counts of things you completed. Neither is a grade.

Answer these in one sentence each, from your own sheet:

1. Why can a NAND gate build an inverter, when an AND gate cannot?
2. Your Xor cost 4 NAND gates. Your Half Adder cost 5. What is the fifth gate doing?
3. What is the difference between "fewest components" and "fewest NAND gates", and which one
   would a chip factory charge you for?
4. What does `Component did not reach a stable state` tell you that a wrong truth table would
   not?

> **A naming difference to notice now**, because it will save you a confused minute later.
> nandgame calls the half adder's two outputs **`h`** and **`l`** — high bit and low bit.
> Everywhere else in this course, and in DD102's SystemVerilog, they are called **`carry`** and
> **`sum`**. Same two wires, same two bits, read as a two-digit binary number. `h` is `carry`.


## The blank worksheet

Print from here if you would rather not open the repo. Everything you need is on this page — you never have to download anything to finish this lab.

**Print this, or copy it into a notes file.** Fill a row in as you finish each level, *before*
you click `Next level` — the numbers are on screen for about two seconds and then they are
gone.

Name: ______________________  Started: ____________  Finished: ____________

The two right-hand columns are nandgame's own targets. Yours match, or they do not; that is the
whole verdict, and nobody else has to see it.

### Group 1 — Logic Gates

| # | Level | Your components | Your NAND total | Target components | Target NANDs | `This is optimal!`? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------------|
| 1 | Nand | | | 2 relays | — | ☐ |
| 2 | Invert | | | 1 | 1 | ☐ |
| 3 | And | | | 2 | 2 | ☐ |
| 4 | Or | | | 3 | 3 | ☐ |
| 5 | Xor | | | 3 | 4 | ☐ |

### Group 2 — Arithmetics

| # | Level | Your components | Your NAND total | Target components | Target NANDs | `This is optimal!`? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------------|
| 6 | Half Adder | | | 2 | 5 | ☐ |
| 7 | Full Adder | | | 3 | 9 | ☐ |
| 8 | Multi-bit Adder | | | 2 | 18 | ☐ |
| 9 | Increment | | | 2 | not tracked | ☐ |
| 10 | Subtraction | | | 3 | not tracked | ☐ |
| 11 | Equal to Zero | | | 4 | 10 | ☐ |
| 12 | Less than Zero | | | 0 | not tracked | ☐ |

### Group 3 — Switching

| # | Level | Your components | Your NAND total | Target components | Target NANDs | `This is optimal!`? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------------|
| 13 | Selector | | | 4 | 4 | ☐ |
| 14 | Switch | | | 3 | 4 | ☐ |

**Stop here.** Group 4 is the ALU and group 5 is Memory. Both are DD102/DD103 material.

### Tally

```
Levels finished:                                  ____ of 14
Levels where the game said "This is optimal!":    ____ of 14
```

Counts, not scores. There is no mark to reach.

### The full adder, worked out

Fill this in when you get to level 7. It is the point of the lab.

```
Your Half Adder cost                                ____ NAND gates   (target 5)
Your Or cost                                        ____ NAND gates   (target 3)

Two half adders and an Or:      ____ + ____ + ____ = ____ NAND gates   <- your prediction
What the game actually reported:                    ____ NAND gates
The target:                                            9 NAND gates

The gap:                                            ____ gates
```

The gap is two carry inverters (2 gates) plus one Or (3 gates), which together compute
`or(not x, not y)` — and `or(not x, not y)` is one `nand(x, y)`. Five gates become one, so the
saving is four, and $13 - 4 = 9$.

### Four questions

Answer in one sentence each, in your own words, from your own numbers.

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

## Links

- [Lab package](https://github.com/uoftasic/dd101/tree/main/labs/lab-01-nand-is-enough) ·
  [NAND budget sheet](https://github.com/uoftasic/dd101/blob/main/labs/lab-01-nand-is-enough/worksheet-nand-budget.md)
- [nandgame.com](https://nandgame.com/)
- Stuck at 1 a.m.? [Team Discord](https://discord.gg/hrJnP5UsGz).
- Next lab: [Lab 02 — Every gate, from one gate](labs/lab-02-gates-from-one-gate-overview.md), where you
  build the same gates again in a tool that lets you keep the drawing.
