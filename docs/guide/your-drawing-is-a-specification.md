# Your drawing as a specification

Why would any of this matter to a real chip?

After Lab 04 you have a full adder in CircuitVerse (two half-adder blocks, an OR gate, five named
inputs and outputs, and a test that says 8 of 8) and, on paper, an eight-row table you filled in
yourself. That drawing is a complete, unambiguous, machine-readable description of a piece of
hardware. This page shows it by working out, to four decimal places, how much silicon it becomes.

## Specification or sketch

An architect's sketch needs an architect to interpret it. Yours doesn't, for two reasons:

1. **The table is total.** Eight rows, no gaps, no `x` left anywhere. There is no situation the
   circuit can be put in that you haven't already answered.
2. **The drawing is unambiguous.** Every wire goes from one named place to one named place.

Because of those two properties, a tool can read a description like this and build it without
asking you a single question. The chip industry is organised around that.

## Predicting the area

Your drawing has **five gates**: XOR, AND, XOR, AND, OR.

sky130 is a real, free, manufacturable chip process. Its cell library is a catalogue of pre-designed
logic gates, each a fixed rectangle of transistors with a measured area in square micrometres. Your
five gates are of three kinds:

| cell | what it does | area |
|---|---|---|
| `sky130_fd_sc_hd__xor2_1` | 2-input XOR | 8.7584 µm² |
| `sky130_fd_sc_hd__and2_0` | 2-input AND | 6.2560 µm² |
| `sky130_fd_sc_hd__or2_0` | 2-input OR | 6.2560 µm² |

So your half adder, one XOR and one AND, is **15.0144 µm²**: two cells, one per output column of
your four-row table.

Before you read on, work out the area of two half adders and an OR gate.

$$2 \times 15.0144 + 6.2560 = 36.2848\ \mu\text{m}^2$$

That isn't just arithmetic: build exactly those five cells and ask the tool to measure them, and it
reports `36.284800`.

## Yosys's result

Hand your full adder to a synthesis tool (the DD103 workbench runs Yosys 0.68 against the sky130
library) and ask for the same measurement. Here's the answer, as the tool prints it:

```
=== fa_struct ===

        4   33.782 cells
        2        -   $scopeinfo
        1    10.01   sky130_fd_sc_hd__maj3_1
        1   23.773   sky130_fd_sc_hd__xor3_1

   Area for cell type $scopeinfo is unknown!

   Chip area for module '\fa_struct': 33.782400
```

Ignore the two `$scopeinfo` entries. They're a note the tool keeps about where your two half-adder
blocks used to be, which is what `Area for cell type $scopeinfo is unknown!` means. It isn't an
error; they're bookkeeping, not hardware, and they occupy no area.

So the result is **two cells**, not five: the **majority** gate and the **three-input XOR**, the two
functions you read off your own table in [Where the carry goes](guide/where-the-carry-goes.md),
sold as physical objects. The `cout` column said *at least two of these three*; a foundry
manufactures that function as `maj3_1`, 10.0096 µm². The `sum` column said *an odd number of these
three*; that's `xor3_1`, 23.7728 µm².

### Accounting for the difference

You predicted 36.2848 and the answer is 33.7824. The difference, 2.5024 µm², accounts in full:

- Your two `xor2_1` gates ($2 \times 8.7584 = 17.5168$) became one `xor3_1` (23.7728). That cost
  **6.2560 µm² more**.
- Your two `and2_0` and one `or2_0` ($2 \times 6.2560 + 6.2560 = 18.7680$) became one `maj3_1`
  (10.0096). That saved **8.7584 µm²**.

$$6.2560 - 8.7584 = -2.5024 \qquad 36.2848 - 2.5024 = 33.7824$$

Your prediction was the correct answer to a slightly different question: what if the tool built
exactly the five gates you drew? It didn't, because it may build anything whose table matches yours,
and the catalogue had something cheaper.

The version written as two equations, with no half adders anywhere in it, synthesizes to
`33.782400` and the same two cells. Your drawing and somebody else's algebra land on identical
silicon, because they were two ways of writing the same eight rows.

> You don't specify the gates. You specify the table. What gets built is whatever satisfies it most
> cheaply, and it usually isn't what you drew.

### Four in a chain

Four of these in a chain, the 4-bit ripple adder, ought to be $4 \times 33.7824 = 135.1296$ µm².
The tool reports **110.1056 µm²**, built from four `maj3_1` and eight `xnor2_1`, with no `xor3_1`
left in it. Something happened when you put four side by side. Working out what, and closing that
gap to the last digit, is a page of DD103.

## The handoff to DD102

DD102 begins with your diagram and your eight-row table on one side of the screen and an empty file
called `full_adder.sv` on the other. You type it out, by hand, line by line, from your own drawing.

That can feel like busywork for a few minutes. It's the lesson: writing a hardware description means
saying a diagram in words, and there's no way to learn that by pressing a button. A tool that did it
for you would skip the only thing DD102 teaches.

Your table gets a second job too. It becomes the list of expected values in the testbench DD102
hands you, so your own eight rows are what prove your SystemVerilog correct. If the table is right
on paper, you'll know within seconds of your first simulation.

Nothing digital crosses from DD101 into DD102. The handoff is the two things you made in
[Lab 04, Part 7](labs/lab-04-full-adder-overview.md#part-7-put-it-on-paper):

1. **A photograph or scan of the hand-drawn diagram**, with the pins `a`, `b`, `cin`, `sum` and
   `cout` labelled and the two half-adder blocks visible as blocks.
2. **The completed eight-row truth table**, in your handwriting.

Keep both somewhere you'll still have them next month. The exported `full_adder.cv` is for you:
DD102 never asks for it, but it lets you reopen the circuit instead of redrawing it.

CircuitVerse's **Tools → Export Verilog** produces something that looks like the file DD102 asks you
to write. Don't use it. It is known to mis-export hierarchical subcircuit designs like yours, without
an error message, and even if it worked it would skip the transcription.
[CircuitVerse troubleshooting](reference/circuitverse-survival-guide.md#export-verilog) has the bug
report and the example.

## Embedding your circuit in a page

If you want your adder live in a lab report, a write-up or a club wiki, use the **Embed Your
Circuit** dialog on your project's page on CircuitVerse. It gives you a URL with `/embed/` in it.
The ordinary editing address won't display inside anyone else's page; you just get an empty box.
[CircuitVerse troubleshooting](reference/circuitverse-survival-guide.md#the-embed-shows-nothing)
explains why and shows the iframe. The same page covers lost work, the portrait-mode message and
blocked pop-ups.

## Common mistakes

**"A drawing is a rough idea; the real design comes later."** The real design is the table, and you
finished it. Everything after this (SystemVerilog in DD102, standard cells in DD103, a GDSII layout
at the end) is translation: faithful, checkable translation of eight rows you wrote with a pen.

**"33.78 µm² is so small the number is meaningless."** It's the area of a square 5.8 µm on a side,
and about **29,600 of your full adders would fit in one square millimetre**. That smallness is why
the number matters: it's the unit chips are budgeted in, and once a design contains a hundred
thousand of these, the gap between 33.7824 and 36.2848 adds up.

**"I should check whether my drawing matches the tool's answer."** Check whether it matches the
**table**. That is the only agreement anyone is entitled to expect, and it held all the way from
your pen to two rectangles of silicon.

Stuck, or want to show someone what you built? Ask in the
[team Discord](https://discord.gg/hrJnP5UsGz).

Next course: [DD102, Digital Logic & FPGAs](https://uoftasic.com/dd102/). Bring the photo and the
table. The first thing DD102 does is put your diagram next to an empty `full_adder.sv` and ask you
to say it in words.
