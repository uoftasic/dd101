# One gate is enough

**Question this page answers:** *If NAND is just one gate among several, how does anybody get
AND, OR and everything else out of it?*

You now know what a NAND is made of: [four transistors, two networks, series against
parallel](guide/a-gate-is-four-transistors.md).

Here is the claim this page is going to make you believe rather than accept:

> **Every piece of computation ever performed by any digital computer could have been built out
> of nothing but NAND gates.** Not "in principle, with enough cleverness" — mechanically, by a
> procedure, from any truth table you can write down.

That is a strange claim, so we are going to build it, one gate at a time, and then watch a real
synthesis tool do the same thing by itself.

Nothing to install. A browser, a pen, and about half an hour.

## Watch it built first

**2 min 52 s**, silent, captioned. The captions are the narration, so read rather than
listen.

<video controls loop muted playsinline preload="none"
       poster="assets/img/everything-from-nand.poster.png"
       style="width:100%;max-width:820px;border-radius:8px">
  <source src="assets/img/everything-from-nand.web.mp4" type="video/mp4">
</video>

**Count along.** Every gate the animation builds carries a running price in NANDs: NOT is
one, AND is two, OR is three. Before the XOR beat starts, write down what you think XOR
will cost. It is not three — and the reason it is not is the same reason `and2_1` costs
six transistors where `nand2_1` costs four, which the next section counts out of the PDK.

Everything after this heading is that same construction in text, at your own pace, with
the truth tables left for you to fill in.

## First, name the thing you already believe

You almost certainly arrived thinking AND, OR and NOT are the **basic** operations and NAND is a
compound one — "AND, but backwards". That is how school maths introduces them, and it is how
they are written: NAND is literally spelled *not-and*.

Physically it is the other way round, and the evidence is sitting in the PDK. Here are the two
cells from SKY130, counted device by device:

| cell | transistors | area |
|---|---|---|
| `sky130_fd_sc_hd__nand2_1` | **4** | 3.7536 µm² |
| `sky130_fd_sc_hd__and2_1` | **6** | 6.2560 µm² |

**AND is the expensive one.** And it is expensive in exactly the way you would guess if you
believe this page: the netlist for `and2_1` is a NAND — two `pfet`s in parallel, two `nfet`s in
series meeting at an internal node — followed by two more transistors that invert it. Four plus
two. AND is not a primitive that got negated. **AND is a NAND with an apology bolted on the
end.**

Keep that in your head. Inverting is *free* in CMOS; it falls out of the way transistors work.
Not inverting costs extra.

## Build NOT

The first move is the one that makes everything else possible, and it is almost a joke.

A NAND has two inputs. **Wire them together.**

| a | a | NAND(a, a) |
|---|---|---|
| 0 | 0 | **1** |
| 1 | 1 | **0** |

Two rows, and they are the whole truth table of NOT. NAND(a, a) = NOT a, because "not both of
them are 1" and "it is not 1" are the same sentence when there is only one of them.

**One NAND is an inverter.**

## Build AND

You want AND. You have a gate that computes *not*-AND, and you have just built NOT.

So: NAND it, then NOT it.

$$\text{AND}(a,b) = \text{NOT}(\text{NAND}(a,b)) = \text{NAND}\big(\text{NAND}(a,b),\ \text{NAND}(a,b)\big)$$

**Two NANDs.** Fill this in yourself before reading the last column — cover it with your hand.

| a | b | NAND(a,b) | AND = NAND of that with itself |
|---|---|---|---|
| 0 | 0 | 1 | **0** |
| 0 | 1 | 1 | **0** |
| 1 | 0 | 1 | **0** |
| 1 | 1 | 0 | **1** |

That is AND. And notice it is the same **four-plus-two** you read off the real cell a moment
ago — you have just rediscovered the SKY130 `and2_1` netlist by reasoning about truth tables.

## Build OR

This one needs an actual idea, and Augustus De Morgan wrote it down in the 1840s, a century
before anyone had a transistor to use it on.

Two bits of notation first, because they are about to appear: in boolean algebra **`·` means
AND** and **`+` means OR**. They are not multiplication and addition, though they behave
suspiciously like them.

Start from a sentence about ordinary language:

> "**a or b**" is false in exactly one case: when **a is false and b is false**.

Read that again, because the whole construction is hiding in it. It says that OR is the
*opposite* of an AND — an AND of the *opposites* of the inputs.

$$a + b = \text{NOT}\big(\text{NOT}(a) \cdot \text{NOT}(b)\big)$$

And "NOT of an AND" is exactly what a NAND already is. So:

$$a + b = \text{NAND}\big(\text{NOT}(a),\ \text{NOT}(b)\big)$$

Invert both inputs, then NAND them. Since each inverter is itself a NAND, that is **three
NANDs** in total.

Do not take it on faith. Check all four rows, which is the entire proof:

| a | b | NOT a | NOT b | NAND(NOT a, NOT b) | a OR b |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | **0** | 0 |
| 0 | 1 | 1 | 0 | **1** | 1 |
| 1 | 0 | 0 | 1 | **1** | 1 |
| 1 | 1 | 0 | 0 | **1** | 1 |

Columns five and six agree on every row. That is what "proved" means for a boolean identity —
there are only four cases and you checked all of them. No algebra required, ever.

> This is **De Morgan's law**, and the mirror version is just as useful:
> $\text{NOT}(a + b) = \text{NOT}(a) \cdot \text{NOT}(b)$. In words: *breaking the bar over an
> expression flips every operation underneath it.* It is the single most-used identity in
> digital design, and you will see it again the first time a synthesis tool hands you a netlist
> that looks nothing like what you wrote.

## Therefore: everything

You now have NOT, AND and OR, all made of NANDs. That is enough for the general result, and the
argument is short enough to hold in your head.

Take **any** function you like, of any number of inputs — anything you can write as a truth
table. Say this one:

| a | b | c | out |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | **1** |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | **1** |
| 1 | 1 | 0 | **1** |
| 1 | 1 | 1 | **1** |

Now build it, mechanically:

1. **Look at every row where the output is 1.** There are four here.
2. **For each of those rows, write an AND** that is true for that row and no other. Row four is
   $a{=}0, b{=}1, c{=}1$, so its AND is $\text{NOT}(a) \cdot b \cdot c$. Row six is
   $a \cdot \text{NOT}(b) \cdot c$. And so on.
3. **OR all of those ANDs together.** The result is 1 exactly when you are in one of the rows
   that should give 1, and 0 otherwise — which is the definition of having built the function.

That procedure never fails, never requires insight, and works for a truth table with eight rows
or eight billion. It uses only AND, OR and NOT. And you just built all three out of NANDs.

**So: NAND is sufficient.** Any digital circuit, ever, from any truth table. That is the result,
and you built it rather than being told it.

(The function in the table above is worth a name: it is 1 when **at least two of the three
inputs** are 1. It is called the **majority** function, and it is not a toy — it is exactly the
carry-out of a one-bit adder. You will meet it again in DD102 and then, with a price tag, in
DD103.)

> **"But that only covers things that have no memory."** Correct, and it is the right objection.
> The answer is one more click: **Circuits ▸ Sequential Logic ▸ Flip-Flops ▸ SR Flip-Flop**, or
> <https://www.falstad.com/circuit/circuitjs.html?startCircuit=nandff.txt>. **Two NAND gates**,
> each one's output wired back into the other's input, labelled `set`, `reset` and `Q`. Press
> `set` and let go — the two buttons are momentary, so they spring back — and `Q` stays high
> after your finger has left. That circuit **remembers**, and it is two NANDs and four wires.
> That is one bit of every memory in every computer you have ever used. DD103 builds one
> properly, and gives it a bad name: a *latch*.

## Go and click one

Enough paper. Open this:

**Circuits ▸ Combinational Logic ▸ Exclusive OR** in
[CircuitJS](https://www.falstad.com/circuit/circuitjs.html) — or straight there:
<https://www.falstad.com/circuit/circuitjs.html?startCircuit=xor.txt>

Count the gates. **Four, and every one of them is a NAND.**

That circuit computes XOR — "one or the other, but not both" — which is not one of the three
operations you built above, and it is doing it with nothing but the gate you have been studying.

**What you will see, before you see it:** both input boxes start at **`H`**, and the output
therefore starts at **`L`**. XOR of 1 and 1 is 0. That is correct, and it is the one starting
state most likely to make you think you opened the wrong example.

Toggle the inputs through all four combinations and confirm the truth table by hand:

| a | b | XOR |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | 0 |

Then open **Circuits ▸ Combinational Logic ▸ Majority Logic**
(<https://www.falstad.com/circuit/circuitjs.html?startCircuit=majority.txt>) — the very function
from the table above. Four NANDs again: three two-input ones feeding one three-input one. It
opens with **two of its three inputs already at `H`**, so the output is `H` before you touch
anything. That is the majority rule doing its job, not a stuck circuit.

> Everything in that menu is built from **ideal** gate symbols, the ones
> [the last page](guide/a-gate-is-four-transistors.md) warned you about. That is exactly right
> here: this page is an argument about *logic*, not about volts. Swapping in real transistors
> would change nothing except the runtime.

## A machine agrees with you

Here is the same claim, checked by an industrial tool instead of by hand.

**Yosys** is the open-source synthesizer this whole track runs on; DD103 makes you use it. It
takes a description of what you want and produces a netlist of gates. It has an option that says
*you may use NAND, and nothing else*.

We ran this on the team workbench so you don't have to — DD101 needs no Docker and no install.
The design file, complete:

```systemverilog
module xor2 (input logic a, input logic b, output logic y);
    assign y = a ^ b;
endmodule
```

The script, complete:

```
read_verilog -sv xor2.sv
synth -top xor2
abc -g NAND
opt_clean
stat
```

`abc -g NAND` is the blindfold: it restricts the technology mapper to a NAND-only kit. And here
is what came back, verbatim:

```
=== xor2 ===

        +----------Local Count, excluding submodules.
        | 
        7 wires
        7 wire bits
        3 public wires
        3 public wire bits
        3 ports
        3 port bits
        5 cells
        3   $_NAND_
        2   $_NOT_
```

Yosys built XOR out of **three NANDs and two inverters** — and since each of those inverters is
one more NAND with its inputs tied together, that is **five NAND gates**. Nobody told it how.
It was handed the word `^` and a kit containing one gate.

Asked for the netlist, it writes:

```verilog
assign _0_ = ~a;
assign _1_ = ~b;
assign _2_ = ~(a & _1_);
assign _3_ = ~(_0_ & b);
assign y = ~(_2_ & _3_);
```

Apply De Morgan to that last line — the identity you proved four rows at a time a moment ago —
and `~(_2_ & _3_)` becomes `(a & ~b) | (~a & b)`. *"a and not b, **or** not a and b."* Read it
out loud: it is the English definition of exclusive-or, and the tool arrived at it through the
same law you did.

The same script on the other three designs:

| you asked for | Yosys, NAND-only | NANDs once the inverters are counted | you built by hand |
|---|---|---|---|
| `a & b` | 1 `$_NAND_` + 1 `$_NOT_` | **2** | **2** |
| `a \| b` | 1 `$_NAND_` + 2 `$_NOT_` | **3** | **3** |
| `a ^ b` | 3 `$_NAND_` + 2 `$_NOT_` | **5** | — |
| majority | 4 `$_NAND_` + 2 `$_NOT_` | **6** | — |

**Both of the constructions you did by hand came back identical** — two gates for AND, three for
OR. You and an industrial synthesis tool independently arrived at the same circuits.

## Predict, be wrong, then close the gap exactly

Look at that XOR row again next to the circuit you just clicked in the simulator.

**Falstad's XOR uses four NAND gates. Yosys used five.** One of them is wasting a gate. Decide
which before you scroll — and, more usefully, decide *why a tool would ever return the worse
answer*.

The answer is on a price list, and you can read it. Yosys hands its mapper a tiny catalogue of
what it is allowed to use, with a cost against each entry. Here is the one `abc -g NAND`
generated for that run, verbatim:

```
GATE ZERO    1 Y=CONST0;
GATE ONE     1 Y=CONST1;
GATE BUF    1 Y=A;                  PIN * NONINV  1 999 1 0 1 0
GATE NOT    2 Y=!A;                 PIN * INV     1 999 1 0 1 0
GATE NAND   4 Y=!(A*B);             PIN * INV     1 999 1 0 1 0
```

The number after each gate name is its price. **`NOT` costs 2. `NAND` costs 4.** In this price
list an inverter is worth *half* a NAND.

So score the two designs in the money the tool was actually spending:

- Yosys's answer: $3 \times 4 + 2 \times 2 = \mathbf{16}$
- Falstad's answer: $4 \times 4 = \mathbf{16}$

**A dead tie.** The tool was not wrong and it was not lazy. It found one of two equally-priced
answers, in the only currency it was given.

Now score them in the currency you actually care about. Back on
[the last page](guide/a-gate-is-four-transistors.md) you read the two rectangles out of the
SKY130 library and found that `inv_1` and `nand2_1` are **both 3.7536 µm²**. In real silicon,
an inverter is not half the price of a NAND. It is exactly the same price.

- Yosys's answer: $5 \times 3.7536 = \mathbf{18.7680}$ µm²
- Falstad's answer: $4 \times 3.7536 = \mathbf{15.0144}$ µm²
- Difference: $18.7680 - 15.0144 = \mathbf{3.7536}$ µm² — **exactly one NAND gate.**

The textbook construction wins by one gate, and the arithmetic closes to the last digit. Not
because a human out-thought a machine, but because the machine was answering a different
question — it minimised a cost model in which inverters are cheap, and that model is not this
process.

> **The reflex to keep, and you will use it in every course after this one:** a tool minimises
> the cost you handed it, not the thing you care about. When an automated answer looks wrong,
> the first move is never to argue with the answer. It is to **go and read the price list.**

## So why does anybody build anything but NAND?

You have just proved NAND is sufficient. Here is why nobody does it.

The SKY130 standard cell library ships **428 cells** — **158 distinct cell types**, once you
collapse the drive-strength variants (`and2_0`, `and2_1`, `and2_2`, `and2_4` are one type sold
in four sizes). Somebody could have shipped one. They shipped 158.

> **If you go on to DD103, you will meet the number 143 for the same library, and both are
> right.** 158 counts distinct *names*. 143 counts distinct values of the library's own
> `cell_footprint` field, which files a few families under one entry — nine names
> (`buf`, `bufbuf`, four `clkdlybuf4s*` and three `dlygate4sd*`) all share the footprint `buf`.
> Six such groupings absorb 15 names, and 158 − 15 = 143. Same 428 cells, two honest ways to
> count what is distinct about them.

So run the same designs again with the blindfold off. The script is the same except that the
mapper is handed the real library instead of a NAND-only kit:

```
read_verilog -sv xor2.sv
synth -top xor2
abc -liberty /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
opt_clean
stat -liberty /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
```

```
=== xor2 ===

        +----------Local Count, excluding submodules.
        |        +-Local Area, excluding submodules.
        |        | 
        3        - wires
        3        - wire bits
        3        - public wires
        3        - public wire bits
        3        - ports
        3        - port bits
        1    8.758 cells
        1    8.758   sky130_fd_sc_hd__xor2_1

   Chip area for module '\xor2': 8.758400
     of which used for sequential elements: 0.000000 (0.00%)
```

**One cell.** (The `0.00%` on the last line is not a failure — it says this design contains no
memory, which is true: XOR remembers nothing. DD103 turns that line into a habit.)

Here are all four, against the cheapest NAND-only build of each that this page has produced —
counting every NAND as one `nand2_1` at 3.7536 µm²:

| function | as NAND gates | what Yosys chose from the library | area |
|---|---|---|---|
| AND | 2 (yours) = 7.5072 µm² | `sky130_fd_sc_hd__and2_0` | **6.2560 µm²** |
| OR | 3 (yours) = 11.2608 µm² | `sky130_fd_sc_hd__lpflow_inputiso1p_1` | **6.2560 µm²** |
| XOR | 4 (the simulator's) = 15.0144 µm² | `sky130_fd_sc_hd__xor2_1` | **8.7584 µm²** |
| majority | 6 (Yosys's) = 22.5216 µm² | `sky130_fd_sc_hd__maj3_1` | **10.0096 µm²** |

> **That OR row is not a typo, and it is the best accident on this page.** Yosys did not pick
> the cell called `or2_1`. It picked a *power-management isolation cell*, whose job in a real
> chip is to hold an input steady while part of the die is asleep. Look up its liberty entry and
> its function is `(A) | (SLEEP)` — which is an OR, with the pins named after somebody's
> intention rather than after the maths. It is 6.2560 µm², the same as `or2_1`, and its six
> transistors are wired the same way. **The tool reads the function and the price. It does not
> read the name.** Names are for humans, and this one belonged to a different human.

The gaps are exact too:

- **NOT:** the one case where the trick is genuinely free. A NAND with its inputs tied is
  3.7536 µm² and the library's own `inv_1` is **also 3.7536 µm²**. Different circuits — four
  transistors against two — identical rectangle, for the reason on
  [the last page](guide/a-gate-is-four-transistors.md).
- **AND:** $7.5072 - 6.2560 = 1.2512$ µm², **exactly one of the 0.460 × 2.720 steps** these cells
  are drawn on. `and2_0` has the same six transistors you would have built — a NAND followed by
  an inverter — it just fits them in one box instead of two, and the box saves one step of width.
- **XOR:** $15.0144 - 8.7584 = 6.2560$ µm² saved — **exactly the area of one whole AND gate**.
  And `xor2_1` does it with **10 transistors** where four NANDs would need **16**.

That is the honest end of the story, and it is where this stops being philosophy and starts
being engineering.

**"Can be built from" and "should be built from" are different questions.** The first is a
proof, and it is beautiful, and it is why a first-year can be shown the entire foundation of
computing in an afternoon. The second is engineering, and it is a long argument about area and
delay and power that nobody ever finishes.

Sufficiency tells you the floor exists. It does not tell you to live on it.

## What to remember

- **NAND(a, a) = NOT a.** One gate, inputs tied together. Everything starts here.
- **AND = 2 NANDs. OR = 3 NANDs** (invert both, then NAND — De Morgan). Both checked row by row,
  which is the whole proof.
- Any truth table becomes an **OR of ANDs of inputs and their inversions**, so NOT + AND + OR is
  enough for everything, so **NAND is enough for everything**.
- Yosys, blindfolded to NAND, independently produced **2, 3, 5 and 6** gates for AND, OR, XOR and
  majority. The first two are exactly the circuits you built by hand.
- Yosys's XOR and the textbook's XOR **tied at 16** in the tool's own price list and differed by
  **exactly one 3.7536 µm² gate** in real silicon. Read the price list before you argue.
- Real libraries ship **158 cell types** (143 distinct `cell_footprint` values), not one, because `xor2_1` is **8.7584 µm² and 10
  transistors** against **15.0144 µm² and 16 transistors** for the NAND version. Sufficiency is a
  proof, not a plan.
- A cell's **name** is a human's note about what it was for. The tool matches on **function and
  area** — which is how a plain `a | b` came back as `lpflow_inputiso1p_1`.

Next: [Lab 01 — NAND is enough](labs/lab-01-nand-is-enough-overview.md), where you stop reading about it
and build a working circuit out of NANDs yourself, in a browser, with a checker that tells you
the moment it is right.
