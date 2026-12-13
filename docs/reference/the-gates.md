# The gates on one card

Which gate is which, and when all you have is NAND, what do you wire to what?

This is a reference card to print once and keep next to the keyboard for the rest of the track.
The ideas are in [Building every gate from NAND](../guide/one-gate-is-enough.md), and you build these
gates in [Lab 02](../labs/lab-02-gates-from-one-gate-overview.md). We checked every number and wiring
list below by running it, and [How this card was checked](../reference/the-gates.md#how-this-card-was-checked)
at the bottom explains how we did that and how you can check them yourself.

## The seven symbols

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 280" width="100%" style="max-width:720px;height:auto;display:block;margin:1.2em auto" role="img" aria-label="The seven logic gate symbols: NOT, AND, OR, XOR, NAND, NOR, XNOR" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round">
<g transform="translate(0,0)">
<path d="M60 30 L130 62.5 L60 95 Z"/><circle cx="136.0" cy="62.5" r="6"/><path d="M142.0 62.5 H172"/><path d="M28 62.5 H60"/>
<text fill="currentColor" stroke="none" font-family="system-ui,sans-serif" x="100" y="126" text-anchor="middle" font-size="17" font-weight="600">NOT</text>
</g>
<g transform="translate(200,0)">
<path d="M60 30 H105 A32.5 32.5 0 0 1 105 95 H60 Z"/><path d="M137.5 62.5 H172"/><path d="M28 46 H60"/><path d="M28 79 H60"/>
<text fill="currentColor" stroke="none" font-family="system-ui,sans-serif" x="100" y="126" text-anchor="middle" font-size="17" font-weight="600">AND</text>
</g>
<g transform="translate(400,0)">
<path d="M55 30 Q95 30 137 62.5 Q95 95 55 95 Q75 62.5 55 30 Z"/><path d="M137.0 62.5 H172"/><path d="M28 46 H63"/><path d="M28 79 H63"/>
<text fill="currentColor" stroke="none" font-family="system-ui,sans-serif" x="100" y="126" text-anchor="middle" font-size="17" font-weight="600">OR</text>
</g>
<g transform="translate(600,0)">
<path d="M55 30 Q95 30 137 62.5 Q95 95 55 95 Q75 62.5 55 30 Z"/><path d="M41 30 Q61 62.5 41 95"/><path d="M137.0 62.5 H172"/><path d="M28 46 H63"/><path d="M28 79 H63"/>
<text fill="currentColor" stroke="none" font-family="system-ui,sans-serif" x="100" y="126" text-anchor="middle" font-size="17" font-weight="600">XOR</text>
</g>
<g transform="translate(0,140)">
<path d="M60 30 H105 A32.5 32.5 0 0 1 105 95 H60 Z"/><circle cx="143.5" cy="62.5" r="6"/><path d="M149.5 62.5 H172"/><path d="M28 46 H60"/><path d="M28 79 H60"/>
<text fill="currentColor" stroke="none" font-family="system-ui,sans-serif" x="100" y="126" text-anchor="middle" font-size="17" font-weight="600">NAND</text>
</g>
<g transform="translate(200,140)">
<path d="M55 30 Q95 30 137 62.5 Q95 95 55 95 Q75 62.5 55 30 Z"/><circle cx="143.0" cy="62.5" r="6"/><path d="M149.0 62.5 H172"/><path d="M28 46 H63"/><path d="M28 79 H63"/>
<text fill="currentColor" stroke="none" font-family="system-ui,sans-serif" x="100" y="126" text-anchor="middle" font-size="17" font-weight="600">NOR</text>
</g>
<g transform="translate(400,140)">
<path d="M55 30 Q95 30 137 62.5 Q95 95 55 95 Q75 62.5 55 30 Z"/><path d="M41 30 Q61 62.5 41 95"/><circle cx="143.0" cy="62.5" r="6"/><path d="M149.0 62.5 H172"/><path d="M28 46 H63"/><path d="M28 79 H63"/>
<text fill="currentColor" stroke="none" font-family="system-ui,sans-serif" x="100" y="126" text-anchor="middle" font-size="17" font-weight="600">XNOR</text>
</g>
<g transform="translate(600,140)">
<circle cx="60" cy="55" r="6"/><path d="M28 55 H54"/><path d="M66 55 H100"/>
<text fill="currentColor" stroke="none" font-family="system-ui,sans-serif" x="100" y="90" text-anchor="middle" font-size="13">a small circle</text>
<text fill="currentColor" stroke="none" font-family="system-ui,sans-serif" x="100" y="108" text-anchor="middle" font-size="13">means "then invert"</text>
</g>
</svg>

The seven symbols are made from only four body shapes and one mark, so once you know those you
don't need to memorise the symbols one by one.

| You see | It means |
|---|---|
| **Triangle** | pass it through; the body does nothing on its own |
| **Flat back, round nose** (a capital D) | **AND**: "all of them" |
| **Curved back, pointed nose** (a shield) | **OR**: "at least one of them" |
| **Shield with a second curve behind it** | **XOR**: "exactly one of them" |
| **Small circle on a pin** | invert, right there at that pin |

The circle is a note on a wire rather than a gate in its own right. NAND is the AND body with a
circle, NOR is the OR body with one, XNOR is the XOR body with one, and NOT is a triangle with one,
which is how seven symbols come down to four shapes.

> **The circle can sit on an input too**, and you'll see gates drawn that way in DD102 and DD103. An
> OR gate with circles on both inputs is a NAND drawn a different way. That's
> [De Morgan's law](../guide/one-gate-is-enough.md) in picture form: when you push a circle through a
> gate, the body flips between the D-shape and the shield.

## Truth table for all seven

Rows are in the order used everywhere in this track: `a b` counting up in binary, `00`, `01`, `10`,
`11`.

| a | b | NOT a | AND | OR | XOR | NAND | NOR | XNOR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | **1** | 0 | 0 | 0 | **1** | **1** | **1** |
| 0 | 1 | **1** | 0 | **1** | **1** | **1** | 0 | 0 |
| 1 | 0 | 0 | 0 | **1** | **1** | **1** | 0 | 0 |
| 1 | 1 | 0 | **1** | **1** | 0 | 0 | 0 | **1** |

`NOT a` ignores `b`, which is why its column repeats in pairs.

Three of the columns are the exact opposites of three others: `NAND` is `AND` upside down, `NOR` is
`OR` upside down, and `XNOR` is `XOR` upside down. Every gate with a circle is the inverse of the same gate
without one, so if you memorise AND, OR and XOR you can always reconstruct the other four.

### Each gate in one sentence

| Gate | Output is 1 when… | A sentence to remember it by |
|---|---|---|
| **NOT** | the input is 0 | "the other one" |
| **AND** | **both** inputs are 1 | "all of them" |
| **OR** | **at least one** input is 1 | "any of them", including both |
| **XOR** | **exactly one** input is 1 | "they **differ**" |
| **NAND** | **not both** are 1 | "at least one of them is off" |
| **NOR** | **neither** is 1 | "all quiet" |
| **XNOR** | both are 0 or both are 1 | "they **match**" |

XOR is a difference detector, and XNOR is an equality detector. In
[Lab 03](../labs/lab-03-half-adder-overview.md) you use XOR to add two bits, and whenever you check a
result against what it should have been, XOR answers "are these different?" on a single wire.

## Building each gate from NAND

[Lab 02](../labs/lab-02-gates-from-one-gate-overview.md) has you wire five of these (NAND, NOT,
AND, OR and XOR), and nandgame's first group of levels covers the same five.

Read the block below as a wiring list. Each line is one NAND gate; `NAND(x, y)` means a NAND whose
two inputs are `x` and `y`. Wiring the same signal into both inputs is legal, and it's how you make an inverter.

```
NOT     n1 = NAND(a, a)                            1 gate
        y  = n1

NAND    y  = NAND(a, b)                            1 gate

AND     n1 = NAND(a, b)                            2 gates
        y  = NAND(n1, n1)

OR      n1 = NAND(a, a)                            3 gates
        n2 = NAND(b, b)
        y  = NAND(n1, n2)

NOR     n1 = NAND(a, a)                            4 gates
        n2 = NAND(b, b)
        n3 = NAND(n1, n2)
        y  = NAND(n3, n3)

XOR     n1 = NAND(a, b)                            4 gates
        n2 = NAND(a, n1)
        n3 = NAND(b, n1)
        y  = NAND(n2, n3)

XNOR    n1 = NAND(a, b)                            5 gates
        n2 = NAND(a, n1)
        n3 = NAND(b, n1)
        n4 = NAND(n2, n3)
        y  = NAND(n4, n4)
```

Three of those follow the same pattern: you build the opposite gate, then add one more NAND with
both of its inputs tied to that gate's output, which inverts it. So AND is a NAND plus one gate, NOR
is an OR plus one, and XNOR is an XOR plus one.

XOR is the least obvious of the seven, so here it is row by row. Both middle gates read `n1`, the
output of the first NAND, and sharing that one wire between them is what lets XOR fit in four gates.

| a | b | n1 = NAND(a,b) | n2 = NAND(a,n1) | n3 = NAND(b,n1) | y = NAND(n2,n3) |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 1 | 1 | 1 | **0** |
| 0 | 1 | 1 | 1 | 0 | **1** |
| 1 | 0 | 1 | 0 | 1 | **1** |
| 1 | 1 | 0 | 1 | 1 | **0** |

The last column is `0 1 1 0`, which is XOR. With two inputs there are only four cases, so checking
all four is a proof.

## NAND count and silicon area

Two of the columns below count NAND gates in a drawing (the fewest possible, and how many the
synthesis tool Yosys uses), and the other three are about real silicon. The two kinds of column rank
the seven gates differently.

| Gate | Fewest NANDs possible | What Yosys builds it from | The SKY130 cell it becomes | Transistors | Area |
|---|:-:|:-:|---|:-:|:-:|
| **NOT** | **1** | 1 | `sky130_fd_sc_hd__clkinv_1` | 3 | **3.7536 µm²** |
| **NAND** | **1** | 1 | `sky130_fd_sc_hd__nand2_1` | 4 | **3.7536 µm²** |
| **AND** | **2** | 2 | `sky130_fd_sc_hd__and2_0` | 6 | **6.2560 µm²** |
| **OR** | **3** | 3 | `sky130_fd_sc_hd__lpflow_inputiso1p_1` | 6 | **6.2560 µm²** |
| **NOR** | **4** | 4 | `sky130_fd_sc_hd__nor2_1` | 4 | **3.7536 µm²** |
| **XOR** | **4** | 5 | `sky130_fd_sc_hd__xor2_1` | 10 | **8.7584 µm²** |
| **XNOR** | **5** | 5 | `sky130_fd_sc_hd__xnor2_1` | 10 | **8.7584 µm²** |

> **Reading the Yosys column.** When it's restricted to a NAND-only kit, Yosys reports two cell types,
> `$_NAND_` and `$_NOT_`. For XOR it says `3 $_NAND_` and `2 $_NOT_`. Those inverters are NANDs
> with their inputs tied together, so the total is **5**, and that's the number in the column.

Two entries in the cell column look like typos, but both are correct.

**`lpflow_inputiso1p_1` for a plain OR.** That's a power-management isolation cell, whose usual job
is holding a wire steady while part of a chip sleeps. Its logic function happens to be OR, and it
takes the same 6.2560 µm² as the cell actually named `or2_1`. A synthesis tool chooses cells by
function and price rather than by name, so as far as the tool was concerned the two were
interchangeable, and it picked this one. [Building every gate from NAND](../guide/one-gate-is-enough.md) has
the full story.

**`clkinv_1` for a plain NOT**, for the same reason. The library also has `inv_1`, the plain
two-transistor inverter from [Inside a CMOS gate](../guide/a-gate-is-four-transistors.md). `clkinv_1` is
the clock-tree version: it spends a third device on a doubled pull-up so it can drive a heavy load
faster. It still fits in exactly the same 3.7536 µm² rectangle, because these cells are drawn on a
fixed grid and both are three grid steps wide. With the same function and the same price, the tool
had no reason to prefer either one, and it took this one.

### Ranking the gates two ways

Try ranking the seven gates from cheapest to most expensive twice: once by the NAND column, once by
the area column.

By NAND count: NOT and NAND tie at 1, then AND, then OR, then NOR and XOR tie at 4, then XNOR at 5.

By silicon area: NOT, NAND and NOR tie at 3.7536 µm², then AND and OR at 6.2560, then XOR and XNOR
at 8.7584.

NOR moves the furthest between the two lists. In your drawing it's tied for second-most-expensive,
at four times the price of a NAND, but in silicon it's tied for cheapest, level with the NAND itself.
The difference is an exact factor of four:

- NOR built from NANDs: $4 \times 3.7536 = \mathbf{15.0144}$ µm²
- `sky130_fd_sc_hd__nor2_1`: $\mathbf{3.7536}$ µm²
- Ratio: exactly $\mathbf{4.000}$

[Inside a CMOS gate](../guide/a-gate-is-four-transistors.md) explains why: a NOR is natively four
transistors, the same four as a NAND with the series and parallel networks swapped. When you build a
NOR from NANDs, you're using four copies of one four-transistor gate to make another gate that needs
only four transistors on its own.

"How many NAND gates?" is a question about your drawing, and "how much silicon?" is a question about
the cell library. Both are fair questions, and they give different answers, so when someone says a
design is cheaper because it uses fewer gates, ask which list they're reading.

## Three common mistakes

**1. OR and XOR disagree on only one row, the last one.** OR gives `0 1 1 1` and XOR gives
`0 1 1 0`. Most of the truth-table mistakes in this course come down to that one cell, so when a
circuit "mostly works", check the row where both inputs are 1 first.

**2. NAND is not "AND, then invert" in hardware.** Reading the name that way works for the truth
table, but it's backwards for the hardware: `nand2_1` is 4 transistors, and `and2_1` is 6, a NAND
with two more transistors added to undo its inversion. In CMOS, inverting is free, and it's *not*
inverting that costs you.

**3. A circle on an input is not a drawing mistake.** It means the signal on that pin is inverted
before the body sees it. An OR body with two input circles is a NAND. If you think "I've never seen that gate", count
the circles and push them through.

## Summary

- **Four bodies and a circle.** Triangle passes through, D-shape is AND, shield is OR,
  shield-with-a-back-curve is XOR, and a circle means invert, so the seven symbols come down to four
  shapes.
- **XOR means "they differ", and XNOR means "they match".** You use XOR to add two bits in Lab 03,
  and either of them as a detector whenever you compare a result with what it should have been.
- **NAND(a, a) is an inverter.** Every construction on this card is built from that move plus the
  gate itself.
- **1, 1, 2, 3, 4, 4, 5**: the fewest NANDs for NOT, NAND, AND, OR, NOR, XOR, XNOR, found by an
  exhaustive search over every NAND circuit up to six gates.
- **The two rankings disagree.** NOR costs 4 NANDs on paper but only 3.7536 µm² in silicon, the same
  as one NAND, so building it from NANDs takes exactly 4.000 times the area.
- **Yosys is one gate over on XOR** (5 rather than 4) and uses the fewest possible on the other six.
  That comes from its price list rather than from a bug; see [Building every gate from NAND](../guide/one-gate-is-enough.md).

## How this card was checked

We ran two independent checks before writing this page.

First, we simulated each wiring list on all four input combinations and compared the result with the
gate it claims to be. Second, we worked out the gate counts again from scratch by exhaustive search:
there are only 16 possible functions of two bits, so a program tried every NAND circuit of up to
six gates to find the cheapest way to reach each one.

The checker ships with the course, at
[`scripts/check-gate-card.py`](https://github.com/uoftasic/dd101/blob/main/scripts/check-gate-card.py).
You don't need it, because DD101 installs nothing and nothing on this card depends on you running
anything. But if you'd rather not take the page's word for it, it's 175 lines of plain Python that
use only the standard library, and you run it from the repo root:

```bash
python3 scripts/check-gate-card.py
```

It prints fourteen `ok` lines, one per gate per check, and then:

```
PASS  all 7 constructions correct, all 7 gate counts minimal
```

To see what a failure looks like, run it with `--break`:

```bash
python3 scripts/check-gate-card.py --break
```

That moves one wire in the XOR construction: `n3` takes `b` twice instead of `b` and `n1`, which is
the mistake people make when copying the four-gate XOR off this card. The run comes back with
thirteen `ok` lines, one `MISMATCH`, and `FAIL` instead of `PASS`:

```
   XOR   [0, 1, 1, 1]   want [0, 1, 1, 0]   MISMATCH
```

The broken circuit computes `0 1 1 1`, which is OR. Moving one wire turned the difference detector
into an "any of them" gate that is still correct on three rows out of four, which is mistake 1
above. Bugs in real hardware usually look like this: nothing crashes, and you simply get the right
answer to a question you didn't ask.

We got the SKY130 numbers from the team workbench image `hpretl/iic-osic-tools:2026.11`: the areas
are read from `sky130_fd_sc_hd__tt_025C_1v80.lib`, the transistor counts come from the PDK's own
SPICE netlists, and the cell choices come from Yosys 0.71 mapping each gate to the library. All of
that is DD103 material, and you aren't expected to run any of it here.

## Related pages

- [Building every gate from NAND](../guide/one-gate-is-enough.md): why one gate is enough for
  everything, and where the price lists come from
- [Inside a CMOS gate](../guide/a-gate-is-four-transistors.md): why NAND and NOR are both four
  transistors and AND is six
- [Truth tables](../guide/the-table-is-the-design.md): turning any truth table into gates
- [Binary and hex](../reference/binary-and-hex.md): the other card, for when the wires carry numbers
- [Lab 02: Every gate from NAND in CircuitVerse](../labs/lab-02-gates-from-one-gate-overview.md):
  build all of these yourself, with a checker
