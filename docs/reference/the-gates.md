# The gates, on one card

**Question this page answers:** *Which gate is which — and when all I have is NAND, what do I
wire to what?*

This is a reference, not a lesson. The ideas are in
[One gate is enough](guide/one-gate-is-enough.md) and the building is in
[Lab 02](labs/lab-02-gates-from-one-gate-overview.md). This page is the thing you print once and keep
next to the keyboard for the rest of the track.

Every number and every wiring list below was checked by running it. [How this card was
checked](reference/the-gates.md#how-this-card-was-checked) at the bottom says exactly how, and
gives you a way to check it yourself in one command.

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

There are only **four body shapes and one mark**, and once you have those you never have to
memorise a symbol again.

| You see | It means |
|---|---|
| **Triangle** | pass it through — the body does nothing on its own |
| **Flat back, round nose** (a capital D) | **AND** — "all of them" |
| **Curved back, pointed nose** (a shield) | **OR** — "at least one of them" |
| **Shield with a second curve behind it** | **XOR** — "exactly one of them" |
| **Small circle on a pin** | invert, right there at that pin |

**The circle is not a gate.** It is a note on a wire. NAND is the AND body wearing one; NOR is
the OR body wearing one; XNOR is the XOR body wearing one; NOT is a triangle wearing one. That
is the entire notation, and it is why seven symbols are really four shapes.

> **The circle can sit on an *input* too**, and you will meet that drawing in DD102 and DD103.
> An OR gate with circles on both inputs is not a strange new part — it is a NAND, redrawn.
> That is [De Morgan's law](guide/one-gate-is-enough.md) in picture form: pushing a circle
> through a gate flips the body between D-shape and shield.

## All seven, one truth table

Rows are in the order you will see everywhere in this track: `a b` counting up in binary,
`00`, `01`, `10`, `11`.

| a | b | NOT a | AND | OR | XOR | NAND | NOR | XNOR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | **1** | 0 | 0 | 0 | **1** | **1** | **1** |
| 0 | 1 | **1** | 0 | **1** | **1** | **1** | 0 | 0 |
| 1 | 0 | 0 | 0 | **1** | **1** | **1** | 0 | 0 |
| 1 | 1 | 0 | **1** | **1** | 0 | 0 | 0 | **1** |

`NOT a` ignores `b` entirely — that is why its column repeats itself in pairs.

Three of those columns are the exact opposite of three others, top to bottom. `NAND` is `AND`
upside down, `NOR` is `OR` upside down, `XNOR` is `XOR` upside down. **Every gate with a circle
is the inverse of the same gate without one.** If you only ever memorise AND, OR and XOR, you
can always reconstruct the other four.

### Say it in one sentence

| Gate | Output is 1 when… | The sentence that makes it stick |
|---|---|---|
| **NOT** | the input is 0 | "the other one" |
| **AND** | **both** inputs are 1 | "all of them" |
| **OR** | **at least one** input is 1 | "any of them" — including both |
| **XOR** | **exactly one** input is 1 | "they **differ**" |
| **NAND** | **not both** are 1 | "at least one of them is off" |
| **NOR** | **neither** is 1 | "all quiet" |
| **XNOR** | both are 0 or both are 1 | "they **match**" |

Those last two rows in bold are worth more than the rest of this table put together.
**XOR is a difference detector. XNOR is an equality detector.** One gate, two jobs: in
[Lab 03](labs/lab-03-half-adder-overview.md) XOR is how you add two bits, and every time you check a
result against what it should have been, XOR is how you ask "are these different?" in one
wire.

## Building each one out of NAND

Nothing here is optional knowledge — [Lab 02](labs/lab-02-gates-from-one-gate-overview.md) has you wire
all of these, and nandgame's first chapter walks the same road.

Read it as a wiring list. Each line is one NAND gate; `NAND(x, y)` means "a NAND whose two
inputs are `x` and `y`". Wiring the same signal into both inputs is legal and is how you make
an inverter.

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

Three of those are one idea repeated: **build the opposite version, then tie the last gate's
inputs together to invert it.** AND is NAND plus one. NOR is OR plus one. XNOR is XOR plus one.

The only one that is not obvious is XOR, so here it is row by row. `n1` is the shared NAND that
both middle gates read — that single shared wire is the trick.

| a | b | n1 = NAND(a,b) | n2 = NAND(a,n1) | n3 = NAND(b,n1) | y = NAND(n2,n3) |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 1 | 1 | 1 | **0** |
| 0 | 1 | 1 | 1 | 0 | **1** |
| 1 | 0 | 1 | 0 | 1 | **1** |
| 1 | 1 | 0 | 1 | 1 | **0** |

Last column: `0 1 1 0`. That is XOR, and you just proved it — there are only four cases and you
checked all four. That is what "proved" means for anything with two inputs.

## The two price lists, and they disagree

Here is the summary table. Two of its columns are about *your drawing* and two are about *real
silicon*, and the whole value of this page is in noticing that they rank the seven gates
differently.

| Gate | Fewest NANDs possible | What Yosys builds it from | The SKY130 cell it really becomes | Transistors | Area |
|---|:-:|:-:|---|:-:|:-:|
| **NOT** | **1** | 1 | `sky130_fd_sc_hd__clkinv_1` | 3 | **3.7536 µm²** |
| **NAND** | **1** | 1 | `sky130_fd_sc_hd__nand2_1` | 4 | **3.7536 µm²** |
| **AND** | **2** | 2 | `sky130_fd_sc_hd__and2_0` | 6 | **6.2560 µm²** |
| **OR** | **3** | 3 | `sky130_fd_sc_hd__lpflow_inputiso1p_1` | 6 | **6.2560 µm²** |
| **NOR** | **4** | 4 | `sky130_fd_sc_hd__nor2_1` | 4 | **3.7536 µm²** |
| **XOR** | **4** | 5 | `sky130_fd_sc_hd__xor2_1` | 10 | **8.7584 µm²** |
| **XNOR** | **5** | 5 | `sky130_fd_sc_hd__xnor2_1` | 10 | **8.7584 µm²** |

> **How to read the Yosys column.** Restricted to a NAND-only kit, Yosys reports two cell types,
> `$_NAND_` and `$_NOT_` — for XOR it says `3 $_NAND_` and `2 $_NOT_`. Those inverters are NANDs
> with their inputs tied together, so the honest total is **5**, and that is the number in the
> column. Do not be surprised by the two-line report; it is counting the same circuit.

Two of those entries look like typos and neither is.

**`lpflow_inputiso1p_1` for a plain OR.** That is a power-management isolation cell, whose day
job is holding a wire steady while part of a chip sleeps. Its logic function happens to be an
OR, it is the same 6.2560 µm² as the cell actually named `or2_1`, and the tool picked it because
**a tool matches on function and price, never on name.**
[One gate is enough](guide/one-gate-is-enough.md) tells that story properly.

**`clkinv_1` for a plain NOT**, for the same reason. The library does contain a cell called
`inv_1`, and it is the plain two-transistor inverter from
[A gate is four transistors](guide/a-gate-is-four-transistors.md). `clkinv_1` is the clock-tree
version: it spends a third device on a doubled pull-up so it can drive a heavy load faster. And
it lands in **the identical 3.7536 µm² rectangle**, because these cells are drawn on a fixed
grid and both are three steps wide. Same function, same price — so the tool had no reason to
prefer either, and took this one.

### Predict before you read on

**Rank the seven gates from cheapest to most expensive — twice.** Once by the NAND column, once
by the area column. Say out loud whether the two rankings agree.

By NAND count: NOT and NAND tie at 1, then AND, then OR, then NOR and XOR tie at 4, then XNOR
at 5.

By silicon: NOT, NAND **and NOR** tie at 3.7536, then AND and OR at 6.2560, then XOR and XNOR at
8.7584.

**NOR moves, and it moves the whole length of the card.** In your drawing it is tied for
second-most-expensive, four times the price of a NAND. In silicon it is tied for *cheapest*,
level with NAND itself. The gap is not a rounding difference — it closes exactly:

- NOR built from NANDs: $4 \times 3.7536 = \mathbf{15.0144}$ µm²
- `sky130_fd_sc_hd__nor2_1`: $\mathbf{3.7536}$ µm²
- Ratio: exactly $\mathbf{4.000}$

The reason is on [A gate is four transistors](guide/a-gate-is-four-transistors.md), and it is
not a coincidence: **NOR is four transistors natively** — the same four as a NAND with the
series and parallel networks swapped. Building a NOR out of NANDs means building the natural
thing out of a shape that is already the natural thing, wired backwards, four times over.

> **The reflex to keep:** *"how many NAND gates" is a question about your drawing. "How much
> silicon" is a question about the library.* They are both real and they are not the same
> number. Never quote one as an answer to the other — and when someone tells you a design is
> cheaper because it uses fewer gates, ask which list they are reading.

## Three traps, named before you hit them

**1. OR and XOR only disagree on one row — the last one.** `0 1 1 1` versus `0 1 1 0`. Nearly
every truth-table mistake in this course is that single cell. When a circuit "mostly works",
check the row where both inputs are 1 first.

**2. NAND is not "AND, then invert" in the order that matters.** Reading the name that way is
fine for the truth table and backwards for the hardware. `nand2_1` is **4 transistors**;
`and2_1` is **6** — a NAND with two more transistors bolted on to undo it. Inverting is free in
CMOS; *not* inverting is what costs.

**3. A circle on an input is not a mistake in the drawing.** It means that pin is inverted
before the body sees it. An OR body with two input circles is a NAND. If you find yourself
thinking "I have never seen that gate", count the circles and push them through.

## What to remember

- **Four bodies and a circle.** Triangle passes through, D-shape is AND, shield is OR,
  shield-with-a-back-curve is XOR, and a circle means invert. Seven symbols, four shapes.
- **XOR means "they differ". XNOR means "they match".** You will use both as detectors long
  before you use them as arithmetic.
- **NAND(a, a) is an inverter.** Every construction on this card is built from that one move
  plus the gate itself.
- **1, 1, 2, 3, 4, 4, 5** — the fewest NANDs for NOT, NAND, AND, OR, NOR, XOR, XNOR. Not
  estimates: an exhaustive search over every NAND circuit up to six gates.
- **The rankings disagree.** NOR costs 4 NANDs on paper and **3.7536 µm²** in silicon — the same
  as one NAND, a factor of exactly 4.000 apart.
- **Yosys is one gate over on XOR** (5, not 4) and exactly optimal on the other six. There is a
  reason and it is a price list, not a bug — see
  [One gate is enough](guide/one-gate-is-enough.md).

## How this card was checked

Two independent checks, both run before this page was written.

**The wiring lists** were simulated on all four input combinations and compared against the gate
each one claims to be. **The gate counts** were re-derived from scratch by exhaustive search:
there are only 16 possible functions of two bits, and a program tried every NAND circuit up to
six gates deep to find the cheapest way to reach each one.

That checker ships with the course, at
[`scripts/check-gate-card.py`](https://github.com/uoftasic/dd101/blob/main/scripts/check-gate-card.py).
**You do not need it** — DD101 installs nothing, and nothing on this card depends on you running
anything. But if you would rather not take a page's word for it, it is 175 lines of plain
Python with no imports beyond the standard library:

```bash
python3 scripts/check-gate-card.py
```

It prints fourteen `ok` lines — one per gate per check — and then the line that matters:

```
PASS  all 7 constructions correct, all 7 gate counts minimal
```

**Now break it on purpose.** Reading a FAIL is a skill, and the best time to practise it is when
you caused it:

```bash
python3 scripts/check-gate-card.py --break
```

That moves one wire in the XOR construction — `n3` takes `b` twice instead of `b` and `n1`,
which is the mistake people actually make when copying the four-gate XOR off this card. The
run comes back with thirteen `ok` lines, one `MISMATCH`, and `FAIL` instead of `PASS`:

```
   XOR   [0, 1, 1, 1]   want [0, 1, 1, 0]   MISMATCH
```

**Look at what the broken circuit computes: `0 1 1 1`.** That is not noise and it is not
nonsense — it is **OR**. One wire in the wrong place and your difference detector quietly became
an "any of them" gate, correct on three rows out of four. That is trap 1 above, in the wild, and
it is exactly what a bug in real hardware looks like: not a crash, just a right answer to a
question you did not ask.

The SKY130 numbers came from the team workbench image `hpretl/iic-osic-tools:2026.08` — areas
read out of `sky130_fd_sc_hd__tt_025C_1v80.lib`, transistor counts out of the PDK's own SPICE
netlists, and the cell choices from Yosys 0.68 mapping each gate to the library. That is DD103's
material; you are not expected to run any of it here.

## Related

- [One gate is enough](guide/one-gate-is-enough.md) — why one gate suffices for everything, and
  where the price lists come from
- [A gate is four transistors](guide/a-gate-is-four-transistors.md) — why NAND and NOR are both
  four transistors and AND is six
- [The table is the design](guide/the-table-is-the-design.md) — turning any truth table you can
  write into gates
- [Binary and hex without tears](reference/binary-and-hex.md) — the other card, for when the
  wires start carrying numbers
- [Lab 02 — Every gate, from one gate](labs/lab-02-gates-from-one-gate-overview.md) — build all of these
  yourself, with a checker
