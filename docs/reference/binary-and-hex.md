# Binary and hex

Everyone writes things like `0xC8`, `4'b1010` and `[7:0]`. What do you need to understand before
DD102, and how much of it is maths?

Very little of it is maths. It's counting, one idea about **width**, and one trick for negative
numbers that exists so a chip can subtract without a separate subtracter. Read this page once now,
then come back the first time a number in DD102 does something you didn't expect. Nothing here
needs a tool; the one machine-run example in the middle was run for you.

## Counting in binary

A car odometer has wheels that count up. When a wheel runs out of digits it rolls back to 0 and
nudges the wheel to its left.

Decimal wheels have ten positions, so each wheel is worth **ten times** the one to its right:
$247 = 2\times100 + 4\times10 + 7\times1$. Binary wheels have **two** positions, so each wheel is
worth **twice** the one to its right. That's the whole difference.

| wheel | … | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| power | | $2^7$ | $2^6$ | $2^5$ | $2^4$ | $2^3$ | $2^2$ | $2^1$ | $2^0$ |

To read a binary number, add up the wheels that show a 1. `11001000` has 1s in the 128, 64 and 8
columns, and $128 + 64 + 8 = \mathbf{200}$. To write one, go the other way: take the biggest wheel
that fits, subtract, repeat.

Here is counting from zero to fifteen. You don't need to memorise it; the pattern underneath does
that for you.

| decimal | binary | | decimal | binary |
|:-:|:-:|---|:-:|:-:|
| 0 | `0000` | | 8 | `1000` |
| 1 | `0001` | | 9 | `1001` |
| 2 | `0010` | | 10 | `1010` |
| 3 | `0011` | | 11 | `1011` |
| 4 | `0100` | | 12 | `1100` |
| 5 | `0101` | | 13 | `1101` |
| 6 | `0110` | | 14 | `1110` |
| 7 | `0111` | | 15 | `1111` |

Read the rightmost column downwards: `0 1 0 1 0 1…`. The next one over: `0 0 1 1 0 0 1 1`. The next:
four zeros, four ones. **Every column is the one to its right at half the speed.** That's how you
fill in a truth table without mistakes, and it's why truth tables in this course are always written
in that order.

## Width

This part has no equivalent in school maths, and it's the part that catches people.

On paper, a number has as many digits as it needs. In hardware, **a number is a bundle of wires, and
you decide how many wires there are before you know what will travel on them.** Eight wires is eight
bits, eight bits is 256 patterns, and that's all the numbers that bundle can ever hold.

| Wires | Patterns | Holds (counting from zero) |
|:-:|:-:|---|
| 1 | 2 | 0 … 1 |
| 2 | 4 | 0 … 3 |
| 3 | 8 | 0 … 7 |
| **4** | **16** | 0 … 15, a **nibble** |
| **8** | **256** | 0 … 255, a **byte** |
| 16 | 65,536 | 0 … 65,535 |
| 32 | 4,294,967,296 | 0 … 4,294,967,295 |

$n$ wires give $2^n$ patterns, holding 0 through $2^n - 1$. That "minus one" is where off-by-one
errors come from.

**Nothing checks this for you.** No gate's job is to notice that your answer didn't fit. The wires
you built are the wires you have, and the extra digit is lost.

### Example: 200 + 100 in eight bits

Add 200 and 100 in an eight-bit adder. Say the answer before you read on.

You probably said 300. The machine says **44**.

Here it is in a complete, runnable file. You won't run it in DD101, because DD101 installs nothing.
It was run on the team workbench (Icarus Verilog 14.0) so this page could print real output:

```systemverilog
// tb_binary.sv — the whole file. Nothing else is needed to run it.
module tb_binary;
    logic [7:0] a, b, sum;
    logic [3:0] nib;

    initial begin
        a = 8'd200;  b = 8'd100;  sum = a + b;
        $display("200 + 100 in eight bits  = %0d      (%b)", sum, sum);

        nib = 4'd15;  nib = nib + 4'd1;
        $display("15 + 1 in four bits      = %0d      (%b)", nib, nib);

        a = 8'd200;
        $display("200                      = %b = 0x%h", a, a);

        a = 8'b1101_0011;
        $display("the bits %b read %0d unsigned, %0d signed", a, a, $signed(a));

        a = 8'd12;  b = 8'd251;  sum = a + b;
        $display("12 + 251 in eight bits   = %0d       (251 is what -5 looks like)", sum);

        a = 8'b1000_0000;
        $display("%b is %0d signed; invert-and-add-one gives %b", a, $signed(a), (~a) + 8'd1);
    end
endmodule
```

Six lines in, six lines out, verbatim:

```
200 + 100 in eight bits  = 44      (00101100)
15 + 1 in four bits      = 0      (0000)
200                      = 11001000 = 0xc8
the bits 11010011 read 211 unsigned, -45 signed
12 + 251 in eight bits   = 7       (251 is what -5 looks like)
10000000 is -128 signed; invert-and-add-one gives 10000000
```

The rest of this page goes through those six lines one at a time.

### Lines 1 and 2: overflow

$$300 - 256 = \mathbf{44}$$

The true answer was 300. The ninth wheel of the odometer didn't exist, so the count rolled over and
started again from zero. Exactly 256, one full lap of an eight-bit number, went missing.

In binary, 300 is `1 0010 1100`: nine bits. Chop the leftmost one off, because there's no wire for
it, and you're left with `00101100`, which is what the machine printed and adds up to
$32 + 8 + 4 = \mathbf{44}$.

**Line 2 is the same thing, smaller.** A nibble holds 0 through 15. Add one to 15 and it doesn't
become 16; it becomes **0**, because $16 - 16 = 0$. Every counter in every chip does this, and
usually that's the behaviour you want.

> Before you trust any sum, **ask how many wires the answer has**: not how big the inputs are, but
> how wide the *result* is. In DD102 you build a 4-bit adder whose four-bit answer needs a **fifth
> wire**, and that wire is the **carry out**. It's the fix for this problem.

## Hex

Line 3 prints the same eight wires three ways: `200`, `11001000` and `0xc8`.

Binary is correct and hard to read. Nobody can look at `11010011` and hold it in their head, and two
people reading it aloud to each other will get it wrong. Decimal is readable but hides the wires:
`211` doesn't show you which bits are on.

Hex is the compromise. It isn't really a third way of counting: **one hex digit is exactly four
binary digits.**

| binary | dec | hex | | binary | dec | hex |
|:-:|:-:|:-:|---|:-:|:-:|:-:|
| `0000` | 0 | `0` | | `1000` | 8 | `8` |
| `0001` | 1 | `1` | | `1001` | 9 | `9` |
| `0010` | 2 | `2` | | `1010` | 10 | `A` |
| `0011` | 3 | `3` | | `1011` | 11 | `B` |
| `0100` | 4 | `4` | | `1100` | 12 | `C` |
| `0101` | 5 | `5` | | `1101` | 13 | `D` |
| `0110` | 6 | `6` | | `1110` | 14 | `E` |
| `0111` | 7 | `7` | | `1111` | 15 | `F` |

To convert, chop the binary into groups of four from the right and look each group up:

```
1101 0011   ->   D    3    ->   0xD3
1100 1000   ->   C    8    ->   0xC8
```

That's why hardware people write hex: a byte is exactly two hex digits, a 16-bit word is exactly
four, and the boundaries land where the wires do. Octal groups in threes, and almost nothing in
hardware comes in threes, so you'll rarely see it. Going via decimal is slow and error-prone; you
never need to know that `0xD3` is 211 to know which bits are on.

> Hex uses `A`–`F` because it needs sixteen digits and we only have ten. `A` is ten, `F` is fifteen.
> Case doesn't matter: Icarus printed `0xc8` above and this page writes `0xC8`; they're the same
> eight wires.

## Negative numbers: two's complement

You have eight wires and 256 patterns. To make some of them mean negative numbers you can't invent
more patterns; you have to **reassign some of the ones you have**. Two's complement is the
reassignment everyone agreed on:

**Keep counting up past the halfway mark, and call the top half negative.**

Here's a four-bit example, small enough to print in full. The `bits` and `as unsigned` columns are
the same sixteen patterns as before. Only **as signed** is new.

| bits | as unsigned | as signed | | bits | as unsigned | as signed |
|:-:|:-:|:-:|---|:-:|:-:|:-:|
| `0000` | 0 | **0** | | `1000` | 8 | **−8** |
| `0001` | 1 | **1** | | `1001` | 9 | **−7** |
| `0010` | 2 | **2** | | `1010` | 10 | **−6** |
| `0011` | 3 | **3** | | `1011` | 11 | **−5** |
| `0100` | 4 | **4** | | `1100` | 12 | **−4** |
| `0101` | 5 | **5** | | `1101` | 13 | **−3** |
| `0110` | 6 | **6** | | `1110` | 14 | **−2** |
| `0111` | 7 | **7** | | `1111` | 15 | **−1** |

Three things follow from that table, and they're the three you need:

1. **`1111` is −1.** All ones is minus one, at every width. You'll see it constantly.
2. **The top bit is the sign.** Every negative number starts with a 1, every non-negative one with a
   0. Asking "is this negative?" is not a calculation; it's **reading one wire**. That's why
   nandgame's *Less than Zero* level needs no logic.
3. **To negate a number, invert every bit and add one.** `0101` is 5; invert to `1010`; add one to
   get `1011`, which the table says is −5.

### Subtraction with an adder

Two's complement won because a simple machine needs no separate subtracter. To compute $12 - 5$,
you find the pattern that means −5 and add it, with the same adder, made of the same gates, that
you build in [Lab 04](labs/lab-04-full-adder-overview.md).

In eight bits, −5 is `11111011`, which read as an unsigned number is 251. So line 5 of the run:

```
12 + 251 in eight bits   = 7       (251 is what -5 looks like)
```

$12 + 251 = 263$, and $263 - 256 = \mathbf{7}$. The overflow from line 1 is what makes this work:
the lap the odometer loses is exactly the lap that turns "add 251" into "subtract 5". Two's
complement works *because* the wires wrap. That's why it won over several more obvious
representations people tried first: it makes subtraction free.

## The bits don't know what they mean

Line 4:

```
the bits 11010011 read 211 unsigned, -45 signed
```

One pattern of wires, two different numbers. Nothing in the silicon tells them apart: no flag, no
tag, no extra wire recording which you meant. `11010011` is eight voltages, and whether it's 211 or
−45 depends entirely on what the circuit reading it was built to assume.

In DD102 that decision is a keyword, `logic [7:0]` versus `logic signed [7:0]`, and the tools won't
warn you if two parts of your design disagree. In this course it's a note you write next to your
drawing: *these four wires are unsigned*.

Check it both ways on `11010011`:

- **Unsigned:** $128 + 64 + 16 + 2 + 1 = \mathbf{211}$
- **Signed:** the top bit is 1, so it's negative. Invert to get `00101100`, add one to get
  `00101101` = 45. So it's $\mathbf{-45}$. And $211 + 45 = 256$, the lap again.

## −128 has no positive twin

Line 6:

```
10000000 is -128 signed; invert-and-add-one gives 10000000
```

Count the four-bit table again. Eight patterns are negative (−8 to −1) and eight are non-negative
(0 to 7). One of those eight non-negative patterns is zero, so there's one more negative number
than positive one. In eight bits the range is **−128 to +127**, not −128 to +128.

So −128 has no positive twin, and negating it (invert, add one) gives **−128 again**. Nothing is
broken; there is no eight-bit pattern for +128. You don't need to memorise this, just recognise it
when a number refuses to change sign.

## Notation you'll meet in DD102

None of this is DD101 work; you type your first line of it in
[DD102](https://uoftasic.com/dd102/). It's here so that it looks familiar when it arrives.

| You will see | It means |
|---|---|
| `[7:0]` | a bundle of **8 wires**, numbered 7 down to 0. Bit 0 is the rightmost, the 1s column. |
| `[3:0]` | 4 wires. This is the width of the two inputs and the sum in DD102's ripple adder. |
| `4'b1010` | a **4-bit** value written in **b**inary: ten |
| `8'd200` | an **8-bit** value written in **d**ecimal: 200 |
| `8'hC8` | an **8-bit** value written in **h**ex: also 200 |
| `8'b1101_0011` | underscores are spacing for humans; the tool ignores them |
| `%b` `%d` `%h` | in a `$display`, print this value as binary / decimal / hex |

Read the tick as "wide": `8'd200` is "eight wide, decimal two hundred". The width comes first
because in hardware it's the more important half, and the six lines above show what happens when you
forget it.

## Summary

- **Each binary column is worth twice the one to its right.** Add up the columns that show a 1.
- **Width is a decision you make before the numbers arrive.** $n$ wires hold $0$ through $2^n - 1$,
  and anything bigger silently loses a lap. 4 wires: 0–15. 8 wires: 0–255.
- **`200 + 100` in eight bits is `44`,** because $300 - 256 = 44$. Nothing errors and nothing warns
  you.
- **Before trusting a sum, ask how wide the answer is.** The extra wire that fixes it is the carry
  out, and you build one in Lab 04.
- **One hex digit is exactly four bits.** Chop from the right and look up the table; don't go via
  decimal. `1101 0011` is `0xD3`.
- **Two's complement: the top half of the patterns is negative.** All ones is −1. The top bit is the
  sign, readable as one wire. Negate by inverting and adding one.
- **It exists so that subtraction is addition**: `12 + 251 = 7` in eight bits is $12 - 5$.
- **The same bits are 211 or −45** depending only on what the reader assumes. Write down which one
  you meant.

## Related pages

- [The gates on one card](reference/the-gates.md): the other card, for when the wires carry logic
  rather than numbers
- [Adding one bit](guide/adding-one-bit.md): where the columns of a binary addition become a circuit
- [Where the carry goes](guide/where-the-carry-goes.md): the extra wire, and why it has to travel
- [Lab 04: The full adder](labs/lab-04-full-adder-overview.md): you build the adder this page keeps
  pointing at
- [DD102](https://uoftasic.com/dd102/): where `[3:0]` and `4'b1010` become wires you type
