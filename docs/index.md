# DD101 — Intro to Digital Logic

Everything a computer does is built from one kind of switch, wired to itself in a pattern you can
draw on paper. In this course you draw that pattern yourself, starting from a single gate and
working up to a full adder.

Part of the UofT ASIC Team education materials, published at <https://uoftasic.com/dd101/>.

## At a glance

| | |
|---|---|
| **Who it's for** | Students starting the digital track; DD101 is its first course |
| **Prerequisites** | [IC101](https://uoftasic.com/ic101/). You won't use Docker, and you don't need any programming or prior electronics. |
| **Math** | High-school level: truth tables and counting in twos, with no algebra |
| **Tools** | [nandgame](https://nandgame.com/) · [CircuitVerse](https://circuitverse.org/simulator) · [Falstad CircuitJS](https://www.falstad.com/circuit/circuitjs.html) · one 18-minute video ([Sebastian Lague, *Exploring How Computers Work*](https://www.youtube.com/watch?v=QZwneRb-zqA)). All of them are free and run in the browser. |
| **Time** | About 7 h 40 min, self-paced |
| **Machine** | Any laptop with a browser and a mouse or trackpad |

You don't install anything for DD101, and you won't need Docker, a container, any accounts or the
command line; four browser tabs and a sheet of paper are enough. [IC101](https://uoftasic.com/ic101/)
is still the prerequisite for the whole digital track, because [DD102](https://uoftasic.com/dd102/)
needs the container workbench you set up there, even though DD101 itself doesn't use it.

> **You'll need more than a phone for most of the labs.** CircuitVerse won't open in portrait
> orientation; instead of the canvas it shows the line *"Please switch to the landscape mode and
> refresh to access the simulator"*. nandgame works fine on a phone, but Labs 02–04 need a laptop
> or a tablet held sideways, and Lab 01 asks for one too.

> **Your work is saved only in your browser.** nandgame keeps your progress in this browser's
> local storage, and there's no login to recover it from. CircuitVerse's Save Offline works the
> same way. So a private window, a cleared cache, a different browser or a shared lab machine will
> all lose your work. End every CircuitVerse session with **Project → Export as file**, which puts
> a `.cv` file in your Downloads folder for you to keep.

## What you'll do

1. Build a NAND gate out of two relays, then build NOT, AND, OR and XOR out of nothing but that
   NAND, and see that NAND is the only kind of gate you ever need
2. Look inside a NAND gate and count the four transistors it's made of
3. Turn a truth table into a drawing, then watch a tool do the same translation in one click
4. Build a half adder, name it, and drop it into a bigger circuit as a single block
5. Build a full adder out of two half adders, which is the circuit every later course in this
   track builds on

## Course path

Work down this table in order. Read rows are guide pages: concepts, figures and worked examples,
with nothing to run. Do rows are labs, where all the hands-on work happens. Each lab's "Before you
start" section lists the pages it expects you to have read. The times add up to about 7 h 40 min.

| # | | What | Time |
|---|---|---|---|
| 1 | Read | [Getting started](guide/getting-started.md) (it opens with the 18-minute video) · [Why only two values?](guide/why-two-values.md) · [Inside a CMOS gate](guide/a-gate-is-four-transistors.md) | 1 h |
| 2 | Do | [Lab 01: NAND gates in Falstad and nandgame](labs/lab-01-nand-is-enough-overview.md). Open a real CMOS NAND, then build every gate and an adder from NAND in nandgame. | 1 h 45 min |
| 3 | Read | [Building every gate from NAND](guide/one-gate-is-enough.md) | 30 min |
| 4 | Do | [Lab 02: Every gate from NAND in CircuitVerse](labs/lab-02-gates-from-one-gate-overview.md). Rebuild Not, And, Or and Xor from Nand Gates, check them, and save your work. | 1 h |
| 5 | Read | [Truth tables](guide/the-table-is-the-design.md) · [Adding one bit](guide/adding-one-bit.md) | 30 min |
| 6 | Do | [Lab 03: The half adder](labs/lab-03-half-adder-overview.md). Generate a circuit from a table, make a subcircuit, build and test a half adder. | 1 h |
| 7 | Read | [Where the carry goes](guide/where-the-carry-goes.md) | 20 min |
| 8 | Do | [Lab 04: The full adder](labs/lab-04-full-adder-overview.md). Build it from two half adders, check all eight rows, and put it on paper. | 1 h 15 min |
| 9 | Read | [Your drawing as a specification](guide/your-drawing-is-a-specification.md) | 20 min |

Keep these reference pages open while you work. They're for looking things up, not for reading
start to finish:

- [The gates on one card](reference/the-gates.md)
- [Binary and hex](reference/binary-and-hex.md)
- [CircuitVerse troubleshooting](reference/circuitverse-survival-guide.md)
- [Where to go deeper](reference/where-to-go-deeper.md)

## Checking your own work

There are no grades or exams, and nobody marks your work, but every lab still tells you whether
you got it right:

- nandgame checks your circuits for you. Every level runs its own test vectors against the
  circuit you drew, and it won't unlock the next level until they pass. That's what a testbench
  is, and in Lab 03 you'll attach one of your own to a CircuitVerse circuit.
- The truth table checks you too. In every CircuitVerse lab you toggle the inputs through every
  row and write down what the circuit does, on paper, and each of those labs links a checker page
  that compares your rows with the right answers. Wherever the two disagree there's a bug, and
  finding it is the skill you're learning.

## What you take to DD102

You don't carry any CircuitVerse file, export or download from DD101 into DD102. What you hand
forward is:

1. your hand-drawn full-adder diagram, on paper, photographed, and
2. your filled-in 8-row truth table, also on paper.

DD102 opens by putting that drawing on the desk next to an empty `full_adder.sv` and asking you to
type it out, and doing that transcription yourself is the lesson. Your eight rows then become the
expected values in the testbench that checks your SystemVerilog.

So don't lose the paper: photograph it at the end of Lab 04, and keep the picture somewhere you'll
still have it in a month.

> CircuitVerse has a **Tools → Export Verilog** button that looks like the bridge to DD102, but
> don't use it. It's known to export subcircuit designs such as your full adder wrongly,
> without any error message, and in any case typing the design out yourself is DD102's first
> lesson.
> [CircuitVerse troubleshooting](reference/circuitverse-survival-guide.md#export-verilog) has the
> details.

## Where this goes

In Lab 01, nandgame has you build a full adder out of parts you built yourself, and its scoreboard
counts the whole thing back down to NAND gates; its reference solution comes to nine of them. In
Lab 04 you draw the same function again on paper, your own way.

In DD103 you hand that logic to a synthesis tool aimed at a real 130 nm chip process, and it comes
back as two cells:

```
        2   33.782 cells
        1    10.01   sky130_fd_sc_hd__maj3_1
        1   23.773   sky130_fd_sc_hd__xor3_1

   Chip area for module '\fulladder': 33.782400
```

The adder that took nine gates by hand becomes two cells on silicon, and together they cover
33.7824 square micrometres. A human hair is roughly 70 µm across, so the cross-section of one hair,
about 3,800 µm², has room for something like 110 of those adders. You won't run that tool in this
course, only draw the full adder it was given.

If you get stuck, ask in the [team Discord](https://discord.gg/hrJnP5UsGz).
[Getting help](guide/getting-started.md#getting-help) says what to include in your question.

## Next courses

- [DD102](https://uoftasic.com/dd102/), Digital Logic & FPGAs: your drawing, transcribed into
  SystemVerilog, simulated, and ending on a 4-bit ripple adder
- DD103, RTL on FPGAs & ASICs
- DD104, Pre-Silicon Verification

Start with [Getting started](guide/getting-started.md).
