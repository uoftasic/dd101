# Inside a CMOS gate

What is inside the little D-shaped symbol for a NAND gate?

[The last page](../guide/why-two-values.md) said that something on the chip has to *enforce* the rule
that anything under about 0.79 V is a 0. A symbol can't enforce anything, because all it does is
promise that a mechanism exists somewhere. This page is about the mechanism itself. By the end
of it, the word "gate" should make you think of four switches wired in a particular pattern
rather than of a shape.

You'll open the circuit on this page yourself in
[Lab 01, Part 1](../labs/lab-01-nand-is-enough-overview.md#part-1-open-a-cmos-nand-gate), in Paul
Falstad's CircuitJS, an analog circuit simulator that runs in a browser tab. Its CMOS NAND
example has four transistor symbols, two across the top and two stacked below them, with a 5 V
rail across the top and ground at the bottom. (Falstad's logic examples run at 5 V, which is what
logic chips ran on for decades, while SKY130 runs at 1.8 V. The argument works the same way at
either voltage.)

## Two networks of switches

A CMOS NAND has exactly two kinds of transistor, and they behave in opposite ways:

- The bottom pair conducts when its gate voltage is high.
- The top pair conducts when its gate voltage is low.

The two pairs are also wired differently. The bottom two are in **series**: one after the other,
in a single chain from the output down to ground. A chain conducts only if every link conducts,
so the output is pulled down to 0 only when both inputs are high.

The top two are in **parallel**: two separate paths, side by side, from the 5 V rail to the output.
Parallel paths conduct if either one does, so the output is pulled up to 5 V whenever at least
one input is low.

Those two rules, one for the chain and one for the parallel paths, give you the whole truth
table between them:

| input 1 | input 2 | bottom chain | top pair | output |
|---|---|---|---|---|
| L | L | open | conducting | **H** |
| L | H | open | conducting | **H** |
| H | L | open | conducting | **H** |
| H | H | **conducting** | open | **L** |

That is the truth table of NAND. The function comes entirely from which pair is in series and which
is in parallel, and the symbol is just a name for the result.

Each input goes to two transistors, one in the top pair and one in the bottom pair. The two
networks are exact opposites, so they are never both on, and there is never a path from the 5 V
rail straight through to ground. That's why the technology is called **CMOS**, *complementary*
MOS: the two networks complement each other. Because of this, a CMOS gate that is sitting still
draws almost no current. It costs power only at the moment it switches, which is why you can put
billions of them on one die without it melting. You can see this in the simulator, which shows
almost no moving dots (current) in any of the four input states.

## The CMOS NOR

Falstad's CMOS NOR example also has four transistors, and it also starts with both inputs at `L`
and the output at `H`. What differs is which pair is in series: now the *top* two are chained one
above the other, and the *bottom* two sit side by side, each with its own ground symbol. The same
two rules, for series and for parallel, give you this table:

| input 1 | input 2 | output |
|---|---|---|
| L | L | **H** |
| L | H | L |
| H | L | L |
| H | H | L |

That is NOR. The same four transistors in two different arrangements make two different gates,
so a gate is really a pattern you wire transistors into, and the pattern determines the logic.

## Ideal gate symbols

CircuitJS also has a menu item Draw ▸ Logic Gates, Input and Output ▸ Add NAND Gate. It looks
like the gate this page is about, but it has none of the transistors.

That element is a D-shaped symbol with no power pin, no ground pin and no transistors inside it.
Falstad computes its output in software: it reads the inputs, applies a boolean function, and
drives the answer out. It has no tipping point, draws no supply current and can't be made to fail.
Everything under Circuits ▸ Combinational Logic is built from these ideal symbols too. That menu
is still useful (you'll open circuits from it in Lab 02), but only Circuits ▸ Logic Families
contains real transistors.

Every tool in this track has these two layers: a fast idealised one that is right about
*behaviour*, and a slow physical one that is right about *cost and failure*. Both are correct,
because they answer different questions, and a lot of confusion in digital design comes from
reading an answer to one as an answer to the other.

## CMOS versus NMOS

Falstad's NMOS NAND example has the same truth table with two transistors and one 5 kΩ
resistor, which is three components instead of four. It is smaller and was easier to fabricate,
and a lot of 1970s logic was built this way.

If you set both inputs to `H` so that the output goes `L`, current runs continuously from the 5 V
rail, through the 5 kΩ resistor, down through both transistors and into ground, for as long as the
output stays low. That gate burns power just to *hold* an answer. The CMOS NAND has no such state:
in each of its four input combinations, one of the two networks is open, so there's never a path
from the rail to ground.

Multiply that standing current by a billion gates and you can see why NMOS logic, though it is
cheaper per gate, doesn't scale. CMOS costs an extra transistor per input and does scale, because
the extra transistor buys you a chip that can hold its state without dissipating heat.

## The same four transistors on a real chip

Here is the matching cell from the SkyWater SKY130 process design kit. It is the transistor-level
netlist that a foundry publishes for the cell:

```
.subckt sky130_fd_sc_hd__nand2_1 A B VGND VNB VPB VPWR Y
X0 Y A VPWR VPB sky130_fd_pr__pfet_01v8_hvt w=1e+06u l=150000u
X1 VPWR B Y VPB sky130_fd_pr__pfet_01v8_hvt w=1e+06u l=150000u
X2 VGND B a_113_47# VNB sky130_fd_pr__nfet_01v8 w=650000u l=150000u
X3 a_113_47# A Y VNB sky130_fd_pr__nfet_01v8 w=650000u l=150000u
.ends
```

> This is an excerpt for reading; you don't need to save it anywhere. The full file lives in the
> workbench image at `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice`,
> and you'll open it yourself in DD103, but nothing in DD101 needs it.

Read it alongside the Falstad circuit:

- There are four devices, `X0` to `X3`.
- `X0` and `X1` are `pfet`s, the pull-up pair. Both connect `VPWR` to `Y`, so they are in
  parallel.
- `X2` and `X3` are `nfet`s, the pull-down pair. They meet at an internal node called `a_113_47#`
  that appears nowhere else, so they are in series.
- Each input, `A` and `B`, appears exactly twice, once on a `pfet` and once on an `nfet`.

It's the same circuit, device for device, so the example in your browser is the real cell drawn
in a different program rather than an analogy for it.

The netlist also connects to the last page. The pull-down `nfet`s are `w=650000u` and the pull-up
`pfet`s are `w=1e+06u`, a ratio of about 1.54. The pull-ups are the wider pair, and yet the
pull-downs still win the tug-of-war, which is why the inverter on
[the last page](../guide/why-two-values.md) changed its mind at 0.790872 V instead of at half of
1.8 V. Someone chose those two widths, and the tipping point follows from them.

> Falstad's *ideal* output box does use exactly half: it reports `H` above 2.5 V on a 5 V supply
> and `L` below. An idealisation like this gives the right answer to a different question.

## Transistor count and area

The SKY130 inverter has 2 transistors and the SKY130 NAND has 4. Before you look at the table,
guess how much more silicon the NAND takes.

Here are the two cell rectangles, from the same PDK's physical library:

| cell | transistors | rectangle | area |
|---|---|---|---|
| `sky130_fd_sc_hd__inv_1` | 2 | 1.380 × 2.720 µm | **3.7536 µm²** |
| `sky130_fd_sc_hd__nand2_1` | 4 | 1.380 × 2.720 µm | **3.7536 µm²** |

The NAND has twice the transistors in exactly the same area, a ratio of 1.000.

The arithmetic is exact: $1.380 \times 2.720 = 3.7536$, for both. That's because cells in this
library aren't drawn freehand. Every one is exactly 2.720 µm tall and a whole number of 0.460 µm
steps wide, so that they snap together into rows. One step is $0.460 \times 2.720 = 1.2512$ µm²
of silicon, and both of these cells are exactly three steps: $3 \times 1.2512 = 3.7536$. The
inverter's box was already that size, so it gets no discount for the two transistors it doesn't
have.

Transistor count, then, doesn't tell you area. If someone tells you a design is cheaper because it
uses fewer transistors, ask for the rectangle. In DD103 you'll do this for real, on your own
design, in square micrometres.

## Price, logic and delay

1. Every gate has a physical price, and the price is a rectangle you can look up, so adding an
   AND gate means buying another rectangle of silicon.
2. Logic is built from series and parallel transistors. When you write `a & b` in SystemVerilog,
   what you get is a chain of transistors. That's why some functions are cheap and others
   aren't.
3. A gate takes time, because the pull-up or pull-down network has to move real charge onto a
   real wire before the next gate can read it. That delay is what sets a chip's maximum clock
   speed, and in DD103 you'll measure your own design's, in nanoseconds.

## Summary

- A CMOS gate is two complementary networks: a pull-up made of `pfet`s and a pull-down made of
  `nfet`s, controlled by the same inputs, never on together.
- Series means AND-ish and parallel means OR-ish. NAND and NOR are the same four transistors with
  the arrangement of the two networks swapped.
- The Falstad CMOS NAND example is the real `sky130_fd_sc_hd__nand2_1`, device for device: two
  `pfet`s in parallel and two `nfet`s in series through `a_113_47#`.
- Ideal gate symbols (Draw ▸ Logic Gates) have no supply, no threshold and no failure mode.
  They're useful, but for a different question.
- `inv_1` (2 transistors) and `nand2_1` (4 transistors) are both 3.7536 µm², so transistor count
  doesn't tell you area.

Next: [Lab 01](../labs/lab-01-nand-is-enough-overview.md), where you open these circuits in Falstad
and then build every gate out of NAND in nandgame.
