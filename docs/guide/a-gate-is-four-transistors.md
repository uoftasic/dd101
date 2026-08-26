# A gate is four transistors

**Question this page answers:** *What is actually inside the little D-shaped symbol?*

[The last page](guide/why-two-values.md) ended with a promise: something on the chip has to
*enforce* the rule that anything under about 0.79 V is a 0. A symbol cannot enforce anything. A
symbol is a promise that a mechanism exists somewhere.

This page is you going to look at the mechanism. It takes one click, it runs in your browser,
and by the end of it "gate" should stop being a shape and start being **four switches wired in
a particular pattern**.

## Open it

Go here:

**<https://www.falstad.com/circuit/circuitjs.html?startCircuit=cmosnand.txt>**

That is Paul Falstad's CircuitJS, a full analog circuit simulator that runs entirely in a
browser tab. No account, no install, nothing to accept. The `?startCircuit=` part tells it
which of its built-in examples to open.

If that link ever stops working, the example is still in the menu:
**Circuits ▸ Logic Families ▸ CMOS ▸ CMOS NAND**.

> **Use that link and not the other one.** Falstad also publishes a tidier wrapper page for
> every example — `falstad.com/circuit/e-cmosnand.html`, with a paragraph of explanation next to
> the circuit. [Getting started](guide/getting-started.md) sent you to it, and it is a good page.
> But it embeds the simulator in a fixed 640 × 500 frame with `hideMenu=true` in the URL, so
> **the menu bar is gone** — and this page is about to send you into two menus. Open the link
> above instead and you get the whole application.

## What you are looking at, before you look at it

Here is the whole screen, described before you get there, so that nothing on it can worry you.

- The canvas is **black**. That is the default, not a broken stylesheet.
- **Four transistor symbols**: two across the top, two stacked below them.
- A **5 V rail** across the top and a **ground symbol** at the bottom. (Falstad's logic examples
  run at 5 V, which is what logic chips ran on for decades. SKY130 runs at 1.8 V. Nothing about
  the argument changes.)
- On the left, **two small boxes, both showing `L`**. Those are the inputs. They have no `A`/`B`
  labels — this example does not name them.
- On the right, **one box showing `H`**. That is the output.
- Wire **colour** is voltage: green for a positive voltage, grey for zero. Little **dots**
  moving along a wire would show current — and in this circuit you will see almost none. Hold
  that thought; it turns out to be the entire reason chips are possible.

**Read that again: both inputs say `L`, and the output says `H`.** Nothing is broken. NAND of 0
and 0 is 1. If the output said `L` with both inputs `L`, *that* would be the bug.

## Click the top input box

Click directly on it. It flips from `L` to `H`.

Watch what happens, and watch what *doesn't*:

- The output box stays at **`H`**.
- The short piece of wire *between* the two lower transistors changes colour, from grey to
  green. That transistor has just switched on and connected it up to the output.

Now click the second input box, so both read `H`.

- The output box flips to **`L`**.
- The whole path from the output down to ground goes grey — it is now connected to 0 V.

Toggle back and forth a few times. Four combinations, one output. **You have just operated a
NAND gate by hand, at the level of the actual switches.**

And notice the thing that is *not* happening: essentially nothing is flowing anywhere, in any
of the four states. That is not a bug in the simulation, and it comes back below.

## Why that pattern gives you NAND, and not something else

There are exactly two kinds of transistor here and they are opposites.

- The **bottom pair** conducts when its gate voltage is **high**.
- The **top pair** conducts when its gate voltage is **low**.

Now look at how they are wired.

The bottom two are in **series** — one after the other, in a single chain from the output down
to ground. A chain conducts only if *every* link conducts. So the output gets pulled down to 0
**only when both inputs are high**.

The top two are in **parallel** — two separate paths, side by side, from the 5 V rail to the
output. A pair of parallel paths conducts if *either* one does. So the output gets pulled up to
5 V **whenever at least one input is low**.

Put those two sentences together and you have the entire truth table:

| input 1 | input 2 | bottom chain | top pair | output |
|---|---|---|---|---|
| L | L | open | conducting | **H** |
| L | H | open | conducting | **H** |
| H | L | open | conducting | **H** |
| H | H | **conducting** | open | **L** |

That is NAND. Not "NAND is represented by this symbol" — *this is where NAND comes from*. The
function is a consequence of series-versus-parallel, and of nothing else.

Follow the wire out of either input box with your eyes. It goes to **two** transistors: one in
the top pair and one in the bottom. Each input is steering one switch in each network, and the
two networks are exact opposites of each other, so **they are never both on**. There is never a
path from the 5 V rail straight through to ground.

That last property is the reason the technology is called **CMOS** — *complementary* MOS. The
two networks complement each other. A CMOS gate that is sitting still draws almost no current
at all; it only costs you power in the instant it changes its mind. That is why you can put
billions of them on one die without it melting.

## Same four transistors, different gate

Open this one: **Circuits ▸ Logic Families ▸ CMOS ▸ CMOS NOR** — or
<https://www.falstad.com/circuit/circuitjs.html?startCircuit=cmosnor.txt>.

Count them. **Four transistors again**, and both inputs start at `L` with the output at `H`
again. What changed is which pair is in series: now the *top* two are chained one above the
other, and the *bottom* two sit side by side with a ground symbol each. Work it through with the same two
sentences and you get:

| input 1 | input 2 | output |
|---|---|---|
| L | L | **H** |
| L | H | L |
| H | L | L |
| H | H | L |

NOR.

**Four transistors, two arrangements, two different gates.** A gate is not a component you buy.
It is a *shape you wire transistors into*, and the shape is the logic.

## The dead end — the thing that looks right and isn't

There is a menu in CircuitJS called
**Draw ▸ Logic Gates, Input and Output ▸ Add NAND Gate**.

It looks like exactly what this page is about. It is not, and you should know why before you
spend twenty minutes on it.

That element is a **D-shaped symbol with no power pin and no ground pin and no transistors
inside it**. Falstad computes its output in software: it reads the inputs, applies a boolean
function, and drives the answer out. It has no tipping point. It draws no supply current. It
cannot be made to fail. It is arithmetic wearing a picture of a circuit.

Everything under **Circuits ▸ Combinational Logic** is built from those ideal symbols too. That
menu is genuinely useful — [the next page](guide/one-gate-is-enough.md) lives in it — but it
will never answer the question this page asked. Only **Logic Families** contains real
transistors.

> The general lesson is worth more than the specific one. Every tool you will use in this track
> has two layers: a fast idealised one that is right about *behaviour*, and a slow physical one
> that is right about *cost and failure*. Both are correct. They answer different questions, and
> most confusion in digital design comes from reading an answer to one as an answer to the other.

## A brief detour: this is why CMOS won

Open **Circuits ▸ Logic Families ▸ NMOS ▸ NMOS NAND**.

Same truth table. **Two transistors and one 5 kΩ resistor** — three components instead of four,
so it is smaller and it was easier to fabricate, and it is how a lot of 1970s logic was built.

Set both inputs to `H`, so the output goes `L`, and now you will see what you did not see in the
CMOS version: **dots, moving, continuously.** Current runs from the 5 V rail, through that 5 kΩ
resistor, down through both transistors and into ground, and it does not stop for as long as the
output stays low. That gate is burning power just for *holding* an answer.

Go back to the CMOS NAND and try to find a state that does that. There isn't one — in every one
of its four combinations, one of the two networks is open, so there is never a path from the rail
to ground.

Multiply that by a billion gates. That is the whole story: NMOS logic is cheaper per gate and it
does not scale, CMOS costs an extra transistor per input and it does. The extra transistor is
what buys you a chip that can hold its state without dissipating heat.

## The same four transistors, on a real chip

The thing you just toggled is not a teaching cartoon. Here is the corresponding cell out of the
SkyWater SKY130 process design kit — the transistor-level netlist that a foundry actually
prints:

```
.subckt sky130_fd_sc_hd__nand2_1 A B VGND VNB VPB VPWR Y
X0 Y A VPWR VPB sky130_fd_pr__pfet_01v8_hvt w=1e+06u l=150000u
X1 VPWR B Y VPB sky130_fd_pr__pfet_01v8_hvt w=1e+06u l=150000u
X2 VGND B a_113_47# VNB sky130_fd_pr__nfet_01v8 w=650000u l=150000u
X3 a_113_47# A Y VNB sky130_fd_pr__nfet_01v8 w=650000u l=150000u
.ends
```

> This is an excerpt, not a file you are meant to save. It lives in the workbench image at
> `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice`, and you will open
> it yourself in DD103. Nothing in DD101 requires it.

Read it against what you just clicked:

- **Four devices**, `X0` to `X3`.
- `X0` and `X1` are `pfet` — the pull-up pair. Both connect `VPWR` to `Y`: **parallel**.
- `X2` and `X3` are `nfet` — the pull-down pair. They meet at an internal node called
  `a_113_47#` that appears nowhere else: **series**.
- Each input, `A` and `B`, appears exactly twice — once on a `pfet`, once on an `nfet`.

That is the same circuit, device for device. The toy in your browser is not an analogy for the
real cell. It **is** the real cell, drawn in a different program.

And now the two pages connect. The pull-down `nfet`s are `w=650000u`; the pull-up `pfet`s are
`w=1e+06u` — a ratio of about **1.54**. The pull-ups are the wider pair, and the pull-downs
still win the tug-of-war, which is exactly why the inverter on
[the last page](guide/why-two-values.md) changed its mind at **0.790872 V** instead of at half
of 1.8 V. Somebody chose those two widths. The tipping point is the consequence.

> Falstad's *ideal* output box does use exactly half: it reports `H` above **2.5 V** on a 5 V
> supply and `L` below. That is what an idealisation is — the right answer to the wrong question.

## Predict, then check

The SKY130 inverter has **2** transistors. The SKY130 NAND has **4**.

**How much more silicon does the NAND take? Say a ratio out loud before you scroll.**

Here are the two rectangles, straight out of the same PDK's physical library:

| cell | transistors | rectangle | area |
|---|---|---|---|
| `sky130_fd_sc_hd__inv_1` | 2 | 1.380 × 2.720 µm | **3.7536 µm²** |
| `sky130_fd_sc_hd__nand2_1` | 4 | 1.380 × 2.720 µm | **3.7536 µm²** |

**Twice the transistors. Identical area. A ratio of exactly 1.000.**

The arithmetic closes to the digit: $1.380 \times 2.720 = 3.7536$, for both. And the reason is
that cells in this library are not drawn freehand — every one is exactly **2.720 µm** tall and a
whole number of **0.460 µm** steps wide, so that they snap together into rows. One step is
$0.460 \times 2.720 = 1.2512$ µm² of silicon, and both of these cells are exactly **three steps**:
$3 \times 1.2512 = 3.7536$.

The inverter did not get charged for the two transistors it doesn't have. Its box was already
the size it was.

> **The reflex to keep:** *transistor count is not area.* If someone tells you a design is
> cheaper because it uses fewer transistors, ask for the rectangle. DD103 makes you do this for
> real, on your own design, in square micrometres.

## Why an engineer cares

Three things follow from this page and you will use all of them.

1. **Every gate has a physical price**, and the price is a rectangle you can look up. "Add an
   AND gate" is a purchase.
2. **Logic is series-and-parallel.** When you eventually write `a & b` in SystemVerilog, a chain
   of transistors is what happens. That is why some functions are cheap and others are not, and
   it is not arbitrary.
3. **A gate takes time**, because the pull-up or pull-down network has to move actual charge onto
   an actual wire before the next gate can read it. That delay is where a chip's maximum clock
   speed comes from — DD103 measures your own design's, in nanoseconds.

## What to remember

- A CMOS gate is **two complementary networks**: a pull-up made of `pfet`s and a pull-down made
  of `nfet`s, controlled by the same inputs, never on together.
- **Series means AND-ish, parallel means OR-ish.** NAND and NOR are the same four transistors
  with the two networks swapped.
- The Falstad **CMOS NAND** example is the real `sky130_fd_sc_hd__nand2_1`, device for device:
  two `pfet` in parallel, two `nfet` in series through `a_113_47#`.
- **Ideal gate symbols** (Draw ▸ Logic Gates) have no supply, no threshold and no failure mode.
  Useful, and a different question.
- `inv_1` (2 transistors) and `nand2_1` (4 transistors) are **both 3.7536 µm²**. Transistor count
  is not area.

Next: [One gate is enough](guide/one-gate-is-enough.md) — where it turns out that this one
four-transistor object, and nothing else, is sufficient to build every computer that has ever
been built.
