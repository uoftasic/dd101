# DD101 — Intro to Digital Logic

Everything a computer does is built out of one kind of switch, wired to itself in a pattern
you can draw on paper. This course is you drawing it.

Part of the **UofT ASIC Team** education materials. Published at **https://uoftasic.com/dd101/**.

## The promise

**Nothing in DD101 gets installed.** No Docker, no container, nothing to install, no accounts, no
command line. Four browser tabs and a sheet of paper. That is the entire tool story, and it
holds for every page and every lab in the course.

You will still need [IC101](https://uoftasic.com/ic101/) first — it is the gate for the whole
track and [DD102](https://uoftasic.com/dd102/) genuinely needs the workbench you build there.
DD101 does not touch it.

## At a glance

| | |
|---|---|
| **Track** | Digital — this is the first course in it |
| **Prerequisites** | [IC101](https://uoftasic.com/ic101/). No Docker use, no programming, no prior electronics. |
| **Math** | High-school. Truth tables and counting in twos. No algebra. |
| **Tools** | [nandgame](https://nandgame.com/) · [CircuitVerse](https://circuitverse.org/simulator) · [Falstad CircuitJS](https://www.falstad.com/circuit/circuitjs.html) · one 18-minute video. All free, all browser. |
| **Time** | 6–8 hours, self-paced |
| **Machine** | Any laptop with a browser and a mouse or trackpad. |

> **A phone is not enough for half of this course.** CircuitVerse refuses to open in portrait
> orientation — it replaces the canvas with the line *"Please switch to the landscape mode and
> refresh to access the simulator"*. That message is the tool working correctly, not a crash.
> nandgame is fine on a phone; Labs 02–04 need a laptop, or a tablet held sideways.

> **Your work lives in your browser, not in the cloud.** nandgame keeps your progress in this
> browser's local storage and has no login to recover it from. CircuitVerse's **Save Offline**
> is the same thing. A private window, a cleared cache, a different browser, or a shared lab
> machine all lose it. **Reflex check:** end every CircuitVerse session with
> **Project → Export as file** — you get a `.cv` file in your Downloads folder. That file is
> yours; local storage is not.

## What you'll do

1. Build a **NAND gate out of two relays**, then build NOT, AND, OR and XOR out of nothing but
   that NAND — and find out that there is no fifth thing you need
2. Look *inside* a NAND gate and count the transistors. There are **four**.
3. Turn a truth table into a drawing, then watch a machine do the same translation in one click
4. Build a **half adder**, name it, and drop it into a bigger circuit as a single block
5. Build a **full adder** out of two half adders — the thing every later course in this track
   is built on top of

## Path

The guide pages and the labs interleave. Read down this table.

| Part | Guide | Lab |
|------|-------|-----|
| 0 | [Getting started](guide/getting-started.md) | — |
| I — What digital is | [Why only two values?](guide/why-two-values.md) · [A gate is four transistors](guide/a-gate-is-four-transistors.md) · [One gate is enough](guide/one-gate-is-enough.md) | [Lab 01 — Nand is enough](labs/lab-01-nand-is-enough-overview.md) · [Lab 02 — Every gate, from one gate](labs/lab-02-gates-from-one-gate-overview.md) |
| II — Drawing what you mean | [The table is the design](guide/the-table-is-the-design.md) | [Lab 03 — The half adder](labs/lab-03-half-adder-overview.md) |
| III — Building an adder | [Adding one bit](guide/adding-one-bit.md) · [Where the carry goes](guide/where-the-carry-goes.md) | [Lab 04 — The full adder](labs/lab-04-full-adder-overview.md) |
| Wrap-up | [Your drawing is a specification](guide/your-drawing-is-a-specification.md) | — |

Reference: [The gates, on one card](reference/the-gates.md) ·
[Binary and hex without tears](reference/binary-and-hex.md) ·
[When CircuitVerse misbehaves](reference/circuitverse-survival-guide.md) ·
[Where to go deeper](reference/where-to-go-deeper.md)

## How you know you got it right

There are no grades, no exams, and nobody marking your work. There is still a verdict on every
lab, and it does not come from a human:

- **nandgame checks you.** Every mission runs its own test vectors against the circuit *you*
  drew and refuses to unlock the next one until they pass. You met your first testbench in
  hour one; DD104 will just tell you its name.
- **The truth table checks you.** Every drawing lab in DD101 starts by filling in a table on
  paper and ends by toggling the switches until the circuit agrees with it, row for row.
  A disagreement is a bug, and it is *yours to find* — which is the entire skill.

## Keep your drawing. That is the deliverable.

**Nothing digital crosses from DD101 into DD102.** No file, no export, no download. What you
hand forward is:

1. Your **hand-drawn full-adder diagram**, on paper, photographed
2. Your **filled-in 8-row truth table**, also on paper

DD102 opens by putting that drawing on the desk next to an empty `full_adder.sv` and asking
you to type it out. **The transcription is the lesson** — a tool that did it for you would
delete the course. And your eight rows become the expected values in the testbench that proves
your SystemVerilog correct. Those rows are how you will find out you were right.

So: do not lose the paper. Photograph it at the end of Lab 04 and put the picture somewhere you
will still have it in a month.

> There is a **Tools → Export Verilog** button in CircuitVerse. It looks exactly like the
> bridge to DD102. Do not use it — [Getting started](guide/getting-started.md#the-button-that-looks-like-the-bridge)
> explains why, and it is not only about the lesson.

## Where this goes

In Lab 01, nandgame has you build a full adder out of parts you built yourself — and its
scoreboard counts the whole thing back down to NAND gates. Its reference solution comes to
**nine**. In Lab 04 you draw the same function again, your way, on paper.

In DD103 you will hand that logic to a synthesis tool aimed at a real 130 nm chip process, and
it will come back as **two** cells:

```
        2   33.782 cells
        1    10.01   sky130_fd_sc_hd__maj3_1
        1   23.773   sky130_fd_sc_hd__xor3_1

   Chip area for module '\fulladder': 33.782400
```

Nine gates by hand; two shapes on silicon; **33.7824 square micrometres**. A human hair is
roughly 70 µm across, so the cross-section of one hair — about 3,800 µm² — has room for
something like **110** of those adders.

You are not going to run that command in this course. You are going to draw the thing it is
describing.

**Stuck?** Ask in the [team Discord](https://discord.gg/hrJnP5UsGz). This course is self-paced,
which is not the same as alone — see [Getting help](guide/getting-started.md#getting-help).

## Next courses

- **[DD102](https://uoftasic.com/dd102/)** — Digital Logic & FPGAs: your drawing, transcribed
  into SystemVerilog, simulated, and ending on a 4-bit ripple adder
- **DD103** — RTL on FPGAs & ASICs · **DD104** — Pre-Silicon Verification

Start here: **[Getting started](guide/getting-started.md)**.
