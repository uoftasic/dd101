# Building every gate from NAND

In [Lab 01](../labs/lab-01-nand-is-enough-overview.md) nandgame gave you a NAND gate and nothing else,
and you built every other gate and an adder from it. This page explains why that always works, and
then checks the same constructions against a real synthesis tool.

The claim is a strong one:

> Every computation ever performed by any digital computer could have been built out of nothing
> but NAND gates, and that's true not just in principle, given enough cleverness, but
> mechanically: there is a procedure that does it for any truth table you can write down.

You'll build the result up one gate at a time, and then watch the synthesis tool do the same
thing on its own. You need a pen and about half an hour.

## Video: everything from NAND

This video is 2 min 52 s long, silent and captioned. The captions are the narration, so read rather
than listen.

<video controls loop muted playsinline preload="none"
       poster="../assets/img/everything-from-nand.poster.png"
       style="width:100%;max-width:820px;border-radius:8px">
  <source src="../assets/img/everything-from-nand.web.mp4" type="video/mp4">
</video>

Count along as you watch. Every gate the animation builds carries a running price in NANDs: NOT is
one, AND is two and OR is three. Before the XOR section starts, write down what you think XOR will
cost. It isn't three, and the reason it isn't is the same reason `and2_1` costs six transistors
where `nand2_1` costs four, which the next section counts out of the PDK.

The rest of this page is the same construction in text, at your own pace, with truth tables you can
fill in.

## NAND and AND in SKY130

You probably arrived thinking AND, OR and NOT are the basic operations and NAND is a compound one,
"AND, but backwards". That's how school maths introduces them, and the name agrees: NAND is spelled
*not-and*.

Physically it's the other way round. Here are the two cells from SKY130, with their transistors
counted device by device:

| cell | transistors | area |
|---|---|---|
| `sky130_fd_sc_hd__nand2_1` | **4** | 3.7536 µm² |
| `sky130_fd_sc_hd__and2_1` | **6** | 6.2560 µm² |

The netlist for `and2_1` is a NAND (two `pfet`s in parallel, two `nfet`s in series meeting at an
internal node) followed by two more transistors that invert it. That's four transistors plus two,
so in silicon AND is a NAND with an inverter added on the end.

In CMOS, inverting comes for free, because it falls out of the way the transistors work, and it's
*not* inverting that costs extra.

## Building NOT

A NAND has two inputs, so start by wiring them together:

| a | a | NAND(a, a) |
|---|---|---|
| 0 | 0 | **1** |
| 1 | 1 | **0** |

Those two rows are the whole truth table of NOT. NAND(a, a) = NOT a, because "not both of them are
1" and "it is not 1" say the same thing when there is only one of them. So a single NAND with its
inputs tied together is an inverter.

## Building AND

To get AND, notice that you have a gate that computes *not*-AND, and you've just built NOT. So
NAND the inputs, then NOT the result:

$$\text{AND}(a,b) = \text{NOT}(\text{NAND}(a,b)) = \text{NAND}\big(\text{NAND}(a,b),\ \text{NAND}(a,b)\big)$$

That takes two NANDs. Cover the last column with your hand and fill it in yourself before you read
it:

| a | b | NAND(a,b) | AND = NAND of that with itself |
|---|---|---|---|
| 0 | 0 | 1 | **0** |
| 0 | 1 | 1 | **0** |
| 1 | 0 | 1 | **0** |
| 1 | 1 | 0 | **1** |

This is the same four-plus-two as the real `and2_1` cell, so by reasoning about truth tables you've
rediscovered its netlist.

## Building OR

OR needs an idea, and Augustus De Morgan wrote it down in the 1840s, a century before anyone had a
transistor to use it on.

Two bits of notation first: in boolean algebra **`·` means AND** and **`+` means OR**. They aren't
multiplication and addition, though they behave a lot like them.

Start from a sentence about ordinary language:

> "a or b" is false in exactly one case: when a is false and b is false.

So OR is the opposite of an AND of the opposites of the inputs:

$$a + b = \text{NOT}\big(\text{NOT}(a) \cdot \text{NOT}(b)\big)$$

"NOT of an AND" is exactly what a NAND is. So:

$$a + b = \text{NAND}\big(\text{NOT}(a),\ \text{NOT}(b)\big)$$

In other words, invert both inputs and then NAND them. Each inverter is itself a NAND, so that's
three NANDs in total.

Checking all four rows is the entire proof:

| a | b | NOT a | NOT b | NAND(NOT a, NOT b) | a OR b |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | **0** | 0 |
| 0 | 1 | 1 | 0 | **1** | 1 |
| 1 | 0 | 0 | 1 | **1** | 1 |
| 1 | 1 | 0 | 0 | **1** | 1 |

Columns five and six agree on every row. For a boolean identity, that's what "proved" means: there
are only four cases and you checked all of them, with no algebra needed.

> This is **De Morgan's law**, and the mirror version is just as useful:
> $\text{NOT}(a + b) = \text{NOT}(a) \cdot \text{NOT}(b)$. In words, *breaking the bar over an
> expression flips every operation underneath it.* It is the most-used identity in digital design,
> and you'll see it again the first time a synthesis tool hands you a netlist that looks nothing
> like what you wrote.

## From three gates to any function

You now have NOT, AND and OR, all made of NANDs, and those three are enough for the general result.

Take any function you like, of any number of inputs, as long as you can write it as a truth table.
Say this one:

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

Build it mechanically:

1. Look at every row where the output is 1. There are four here.
2. For each of those rows, write an AND that is true for that row and no other. Row four is
   $a{=}0, b{=}1, c{=}1$, so its AND is $\text{NOT}(a) \cdot b \cdot c$. Row six is
   $a \cdot \text{NOT}(b) \cdot c$, and the other rows work the same way.
3. OR all of those ANDs together. The result is 1 exactly when you're in one of the rows that
   should give 1, and 0 otherwise, which is what it means to have built the function.

That procedure never fails and never needs insight, and it works for a truth table with eight rows
or eight billion. It uses only AND, OR and NOT, and you built all three out of NANDs, so NAND is
sufficient to build any digital circuit from any truth table.

A gate you can build everything else from is called **functionally complete**. NAND is one, and
so is NOR. AND on its own is not, and neither is OR, because no arrangement of them can ever
produce an inversion. That's why NAND is the building block, rather than something
friendlier-looking.

The function in the table above is 1 when at least two of its three inputs are 1, and it's called
the **majority** function. It is also exactly the carry-out of a one-bit full adder, so you'll meet
it again in [Where the carry goes](../guide/where-the-carry-goes.md) and in the full adder you
build in Lab 04, and after that in DD102, and in DD103 when you synthesize it yourself.

### What about memory?

Everything so far has no memory: the output depends only on what the inputs are right now. You can
build memory from NANDs too. Falstad's SR Flip-Flop example is two NAND gates, with each one's
output wired back into the other's input, buttons labelled `set` and `reset`, and an output `Q`.
If you press `set` and let go, `Q` stays high after your finger has left the button. That circuit
remembers one bit using two NANDs and four wires, and the same idea, two gates holding each other's
outputs in place, is how the registers inside a processor keep their bits. DD103 builds one
properly and calls it a *latch*.

## NAND-only XOR and majority

Falstad's Exclusive OR example computes XOR ("one or the other, but not both") with four
gates, every one of them a NAND. XOR isn't one of the three operations above, but the circuit still
uses nothing but NANDs. Its Majority Logic example is the function from the table above, also from
four NANDs: three two-input ones feeding one three-input one. You'll open all three of these
circuits in [Lab 02, Part 8](../labs/lab-02-gates-from-one-gate-overview.md#part-8-compare-with-falstads-nand-only-circuits).

These examples are built from Falstad's ideal gate symbols, the ones
[Inside a CMOS gate](../guide/a-gate-is-four-transistors.md) warned you about. Here that doesn't
matter, because this page is about logic rather than voltages, and real transistors would change
nothing except the runtime.

## Yosys with a NAND-only kit

**Yosys** is the open-source synthesizer this track runs on, and you'll use it yourself in DD103.
It takes a description of what you want and produces a netlist of gates, and it has an option that
says, in effect, *the only two-input gate you may use is NAND*.

We ran this on the team workbench so that you don't have to, since DD101 needs no Docker and no
install. Here is the design file:

```systemverilog
module xor2 (input logic a, input logic b, output logic y);
    assign y = a ^ b;
endmodule
```

and here is the script:

```
read_verilog -sv xor2.sv
synth -top xor2
abc -g NAND
opt_clean
stat
```

`abc -g NAND` restricts the technology mapper to a NAND-only kit. Here is what came back, verbatim:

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

Yosys built XOR from three NANDs and two inverters. Each inverter is one more NAND with its
inputs tied together, so that's five NAND gates. Nobody told it how to do this: all it was given
was the operator `^` and a kit whose only two-input gate was NAND.

When you ask for the netlist, it writes:

```verilog
assign _0_ = ~a;
assign _1_ = ~b;
assign _2_ = ~(a & _1_);
assign _3_ = ~(_0_ & b);
assign y = ~(_2_ & _3_);
```

Apply De Morgan to the last line and `~(_2_ & _3_)` becomes `(a & ~b) | (~a & b)`: *"a and not b,
or not a and b."* That's the English definition of exclusive-or, and the tool got there through the
same law you did.

The same script on the other three designs:

| you asked for | Yosys, NAND-only | NANDs once the inverters are counted | you built on this page |
|---|---|---|---|
| `a & b` | 1 `$_NAND_` + 1 `$_NOT_` | **2** | **2** |
| `a \| b` | 1 `$_NAND_` + 2 `$_NOT_` | **3** | **3** |
| `a ^ b` | 3 `$_NAND_` + 2 `$_NOT_` | **5** | — |
| majority | 4 `$_NAND_` + 2 `$_NOT_` | **6** | — |

Both of the constructions you did by hand came back identical, two gates for AND and three for OR,
so you and an industrial synthesis tool arrived at the same circuits independently.

## Four NANDs or five?

Falstad's XOR uses four NAND gates, and Yosys used five. Before reading on, decide which one is
wasting a gate, and why a tool would ever return the worse answer.

The answer comes from a price list: Yosys hands its mapper a small catalogue of what it may use,
with a cost against each entry. Here is the one `abc -g NAND` generated for that run, verbatim:

```
GATE ZERO    1 Y=CONST0;
GATE ONE     1 Y=CONST1;
GATE BUF    1 Y=A;                  PIN * NONINV  1 999 1 0 1 0
GATE NOT    2 Y=!A;                 PIN * INV     1 999 1 0 1 0
GATE NAND   4 Y=!(A*B);             PIN * INV     1 999 1 0 1 0
```

The number after each gate name is its price: `NOT` costs 2, `NAND` costs 4. In this price list
an inverter is worth half a NAND. Here are the two designs scored in that currency:

- Yosys's answer: $3 \times 4 + 2 \times 2 = \mathbf{16}$
- Falstad's answer: $4 \times 4 = \mathbf{16}$

The two designs tie at 16, which means the tool found one of two equally priced answers in the
only currency it was given.

Now score them in silicon. On [Inside a CMOS gate](../guide/a-gate-is-four-transistors.md) you saw
that `inv_1` and `nand2_1` are both 3.7536 µm², so in real silicon an inverter costs exactly what a
NAND costs, not half as much:

- Yosys's answer: $5 \times 3.7536 = \mathbf{18.7680}$ µm²
- Falstad's answer: $4 \times 3.7536 = \mathbf{15.0144}$ µm²
- Difference: $18.7680 - 15.0144 = \mathbf{3.7536}$ µm², exactly one NAND gate.

In silicon the textbook construction wins by one gate. The tool minimised a cost model in which
inverters are cheap, and that model doesn't describe this process.

A tool minimises the cost you handed it, rather than the thing you care about. So when an
automated answer looks wrong, read the price list before you argue with the answer. You'll use
this in every course after this one.

## Yosys with the real cell library

If NAND is sufficient, why does anyone build anything else?

The SKY130 standard cell library ships 428 cells: 158 distinct cell types once you collapse
the drive-strength variants (`and2_0`, `and2_1`, `and2_2` and `and2_4` are one type sold in four
sizes). Its authors could have shipped a single type, and instead they shipped 158.

> In DD103 you'll see the number 143 for the same library, and both are right. 158 counts
> distinct *names*. 143 counts distinct values of the library's own `cell_footprint` field, which
> files a few families under one entry: nine names (`buf`, `bufbuf`, four `clkdlybuf4s*` and three
> `dlygate4sd*`) all share the footprint `buf`. Six such groupings absorb 15 names, and
> 158 − 15 = 143. Both numbers describe the same 428 cells; they just count what is distinct about
> them in two different ways.

So here are the same designs run again with the real library instead of a NAND-only kit, starting
with XOR:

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

This time Yosys used a single cell. The `0.00%` on the last line says the design contains no
memory, which is true, since XOR remembers nothing, and DD103 makes reading that line a habit.

Here are all four designs, compared against the cheapest NAND-only build of each on this page,
counting every NAND as one `nand2_1` at 3.7536 µm²:

| function | as NAND gates | what Yosys chose from the library | area |
|---|---|---|---|
| AND | 2 (yours) = 7.5072 µm² | `sky130_fd_sc_hd__and2_0` | **6.2560 µm²** |
| OR | 3 (yours) = 11.2608 µm² | `sky130_fd_sc_hd__lpflow_inputiso1p_1` | **6.2560 µm²** |
| XOR | 4 (the simulator's) = 15.0144 µm² | `sky130_fd_sc_hd__xor2_1` | **8.7584 µm²** |
| majority | 6 (Yosys's) = 22.5216 µm² | `sky130_fd_sc_hd__maj3_1` | **10.0096 µm²** |

The OR row isn't a typo. Instead of the cell called `or2_1`, Yosys picked a power-management
isolation cell, whose job in a real chip is to hold an input steady while part of the die is
asleep. Its liberty entry gives its function as `(A) | (SLEEP)`, which is an OR with the pins named
after what someone intended it for. It is 6.2560 µm², the same as `or2_1`, and its six transistors
are wired the same way. The tool looks at a cell's function and price and ignores its name.

The differences in area are exact too:

- NOT is the one case where building from NAND costs nothing extra. A NAND with its inputs tied
  is 3.7536 µm², and the library's own `inv_1` is also 3.7536 µm². They are different circuits,
  four transistors against two, but they sit in identical rectangles, for the reason given on
  [Inside a CMOS gate](../guide/a-gate-is-four-transistors.md).
- AND: $7.5072 - 6.2560 = 1.2512$ µm², exactly one of the 0.460 × 2.720 steps these cells are
  drawn on. `and2_0` has the same six transistors you'd have built, a NAND followed by an inverter,
  but fits them in one box instead of two, which saves one step of width.
- XOR: $15.0144 - 8.7584 = 6.2560$ µm² saved, exactly the area of one AND gate. `xor2_1` does
  it with 10 transistors where four NANDs need 16.

"Can be built from" and "should be built from" are different questions. The first is a proof, and
it's why you can be shown the foundation of computing in an afternoon. The second is engineering: a
long argument about area, delay and power that nobody ever finishes. Sufficiency tells you the
floor exists, but it doesn't tell you to build everything on it.

## Summary

- NAND(a, a) = NOT a, so one gate with its inputs tied together is an inverter.
- AND takes 2 NANDs, and OR takes 3 (invert both inputs, then NAND them, which is De Morgan's
  law). You checked both row by row, and that is the whole proof.
- Any truth table can be written as an OR of ANDs of the inputs and their inversions, so NOT, AND
  and OR are enough for everything, and therefore so is NAND.
- Yosys, restricted to NAND, produced 2, 3, 5 and 6 gates for AND, OR, XOR and majority. The
  first two are the circuits you built by hand.
- Yosys's XOR and the textbook's XOR tied at 16 in the tool's own price list and differed by
  exactly one 3.7536 µm² gate in real silicon. Read the price list before you argue.
- Real libraries ship 158 cell types (143 distinct `cell_footprint` values), not one, because
  `xor2_1` is 8.7584 µm² and 10 transistors against 15.0144 µm² and 16 transistors for the
  NAND version. The proof that NAND is sufficient doesn't tell you how to build a chip.
- A cell's name records what someone meant it for, but the tool matches on function and area,
  which is how a plain `a | b` came back as `lpflow_inputiso1p_1`.

Next: [Lab 02](../labs/lab-02-gates-from-one-gate-overview.md), where you build these gates again in
CircuitVerse and keep the drawing.
