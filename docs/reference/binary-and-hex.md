# Binary and hex

Everyone in hardware writes numbers like `0xC8`, `4'b1010` and `[7:0]`, and this page covers what
you need to understand about them before DD102. Very little of it is maths: there's counting, one
idea about **width**, and one trick for negative numbers, which exists so that a chip can subtract
without needing a separate subtracter. Read the page once now, then come back the first time a
number in DD102 does something you didn't expect. It doesn't need any tools, and the one
example in the middle that needed a machine has already been run for you.

## Counting in binary

A car odometer counts with a row of wheels. When a wheel runs out of digits, it rolls back to 0 and
moves the wheel to its left forward by one.

Decimal wheels have ten positions, so each wheel is worth **ten times** the one to its right:
$247 = 2\times100 + 4\times10 + 7\times1$. Binary works the same way, and the only difference is
that its wheels have **two** positions, so each wheel is worth **twice** the one to its right.

| wheel | … | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| power | | $2^7$ | $2^6$ | $2^5$ | $2^4$ | $2^3$ | $2^2$ | $2^1$ | $2^0$ |

To read a binary number, add up the wheels that show a 1. `11001000` has 1s in the 128, 64 and 8
columns, and $128 + 64 + 8 = \mathbf{200}$. To write one, go the other way: take the biggest wheel
that fits, subtract it, and repeat with what's left.

Here are the numbers from zero to fifteen. You don't need to memorise the table, because there's a
pattern underneath it that lets you rebuild it whenever you need it.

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

If you read the rightmost column downwards it goes `0 1 0 1 0 1…`, the next one over goes
`0 0 1 1 0 0 1 1`, and the one after that goes four zeros, then four ones. **Each column changes at
half the speed of the one to its right.** That pattern is how you fill in a truth table without
mistakes, and it's why the truth tables in this course are always written in that order.

## Width

This part has no equivalent in school maths, and it's the part that catches people out.

On paper, a number has as many digits as it needs. In hardware, **a number is a bundle of wires, and
you decide how many wires there are before you know what will travel on them.** Eight wires carry
eight bits, eight bits make 256 different patterns, and those 256 are the only numbers that bundle
can ever hold.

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

**Nothing checks this for you.** There's no gate whose job is to notice that your answer didn't fit,
so the extra digit is simply lost: the wires you built are the only wires you have.

### Example: 200 + 100 in eight bits

Suppose you add 200 and 100 in an eight-bit adder. Say what you think the answer is before you read
on.

You probably said 300, but the machine says **44**.

Here is the calculation in a complete, runnable file. You won't run it yourself, because DD101
doesn't install anything, but we ran it on the team workbench (Icarus Verilog 14.0) so that this
page could show you real output:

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

The file has six `$display` lines, and running it printed these six lines, copied here exactly:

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

The true answer is 300, but this odometer has no ninth wheel, so the count rolled over and started
again from zero. Exactly 256, which is one full lap of an eight-bit number, went missing.

In binary, 300 is `1 0010 1100`, which needs nine bits. There's no wire for the leftmost one, so it's
chopped off, and you're left with `00101100`. That's what the machine printed, and it adds up to
$32 + 8 + 4 = \mathbf{44}$.

Line 2 is the same thing on a smaller scale. A nibble holds 0 through 15, so when you add one to 15
the result isn't 16 but **0**, because $16 - 16 = 0$. Every counter in every chip does this, and
usually it's the behaviour you want.

> Before you trust any sum, **ask how many wires the answer has**. What matters is how wide the
> *result* is, not how big the inputs are. In DD102 you build a 4-bit adder whose four-bit answer
> needs a **fifth wire**, and that wire, the **carry out**, is the fix for this problem.

## Hex

Line 3 prints the same eight wires three ways: `200`, `11001000` and `0xc8`.

Binary is correct, but it's hard to read: nobody can look at `11010011` and hold it in their head,
and two people reading it aloud to each other will get it wrong. Decimal is readable, but it hides
the wires, because `211` doesn't show you which bits are on.

Hex is the compromise between the two. **One hex digit is exactly four binary digits**, so hex is
really a shorthand for binary rather than a third way of counting.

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

Hardware people write hex because a byte is exactly two hex digits and a 16-bit word is exactly
four, so the digit boundaries land where the groups of wires do. Octal groups bits in threes, and
almost nothing in hardware comes in threes, so you'll rarely see it. Don't convert via decimal,
which is slow and error-prone: you never need to know that `0xD3` is 211 to know which bits are on.

> Hex uses `A`–`F` because it needs sixteen digits and we only have ten, so `A` is ten and `F` is
> fifteen. Case doesn't matter: Icarus printed `0xc8` above and this page writes `0xC8`, and both
> mean the same eight wires.

## Negative numbers: two's complement

Eight wires give you 256 patterns, and you can't invent more, so to make some of them mean negative
numbers you have to **reassign some of the ones you have**. Two's complement is the reassignment
everyone agreed on: **keep counting up past the halfway mark, and call the top half negative.**

Here's a four-bit example, which is small enough to print in full. The `bits` and `as unsigned`
columns are the same sixteen patterns as before, and only the **as signed** column is new.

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

1. **`1111` is −1.** All ones is minus one at every width, and you'll see it constantly.
2. **The top bit is the sign.** Every negative number starts with a 1 and every non-negative one
   with a 0, so answering "is this negative?" takes no calculation; you just **read one wire**.
   That's why nandgame's *Less than Zero* level needs no logic.
3. **To negate a number, invert every bit and add one.** For example, `0101` is 5; inverting it
   gives `1010`, and adding one gives `1011`, which the table says is −5.

### Subtraction with an adder

Two's complement won because it lets a simple machine subtract without a separate subtracter. To
compute $12 - 5$, you find the pattern that means −5 and add it, using the same adder, made of the
same gates, that you build in [Lab 04](../labs/lab-04-full-adder-overview.md).

In eight bits, −5 is `11111011`, which is 251 if you read it as an unsigned number. That's the sum
on line 5 of the run:

```
12 + 251 in eight bits   = 7       (251 is what -5 looks like)
```

$12 + 251 = 263$, and $263 - 256 = \mathbf{7}$. The overflow from line 1 is what makes this work,
because the lap the odometer loses is exactly the lap that turns "add 251" into "subtract 5". Two's
complement depends on the wires wrapping around, and that's why it won over several more obvious
representations that people tried first: it makes subtraction free.

## Signed or unsigned

Line 4:

```
the bits 11010011 read 211 unsigned, -45 signed
```

That's one pattern of wires read as two different numbers. Nothing in the silicon tells the two
apart; there's no flag, tag or extra wire recording which one you meant. `11010011` is just eight
voltages, and whether it's 211 or −45 depends entirely on what the circuit reading it was built to
assume.

In DD102 that decision is a keyword, `logic [7:0]` versus `logic signed [7:0]`, and the tools won't
warn you if two parts of your design disagree. In this course it's a note you write next to your
drawing, such as *these four wires are unsigned*.

You can check both readings of `11010011` yourself:

- **Unsigned:** $128 + 64 + 16 + 2 + 1 = \mathbf{211}$
- **Signed:** the top bit is 1, so it's negative. Inverting gives `00101100`, and adding one gives
  `00101101`, which is 45, so the number is $\mathbf{-45}$. Notice that $211 + 45 = 256$, which is
  the lap again.

## Negating −128

Line 6:

```
10000000 is -128 signed; invert-and-add-one gives 10000000
```

To see why, count the four-bit table again. Eight patterns are negative (−8 to −1) and eight are
non-negative (0 to 7), but one of those eight non-negative patterns is zero, so there's one more
negative number than there are positive ones. In eight bits the range is therefore
**−128 to +127**, not −128 to +128.

That leaves −128 with no positive twin, so negating it (invert, add one) gives **−128 again**.
Nothing is broken; there simply isn't an eight-bit pattern for +128. You don't need to memorise
this, but you should recognise it when a number refuses to change sign.

## Notation you'll meet in DD102

You won't use any of this notation in DD101; you type your first line of it in
[DD102](https://uoftasic.com/dd102/). It's here so that it looks familiar when you get there.

| You will see | It means |
|---|---|
| `[7:0]` | a bundle of **8 wires**, numbered 7 down to 0; bit 0 is the rightmost one, the 1s column |
| `[3:0]` | 4 wires, which is the width of the two inputs and of the sum in DD102's ripple adder |
| `4'b1010` | a **4-bit** value written in **b**inary: ten |
| `8'd200` | an **8-bit** value written in **d**ecimal: 200 |
| `8'hC8` | an **8-bit** value written in **h**ex: also 200 |
| `8'b1101_0011` | underscores are spacing for humans; the tool ignores them |
| `%b` `%d` `%h` | in a `$display`, print this value as binary / decimal / hex |

Read the tick as "wide": `8'd200` is "eight wide, decimal two hundred". The width comes first
because in hardware it's the more important half, and the six lines above show what happens when you
forget it.

## Summary

- **Each binary column is worth twice the one to its right**, so to read a number you add up the
  columns that show a 1.
- **Width is a decision you make before the numbers arrive.** $n$ wires hold $0$ through $2^n - 1$,
  and anything bigger silently loses a lap, so 4 wires hold 0–15 and 8 wires hold 0–255.
- **`200 + 100` in eight bits is `44`,** because $300 - 256 = 44$, and nothing gives an error or
  warns you.
- **Before trusting a sum, ask how wide the answer is.** The extra wire that fixes it is the carry
  out, and you build one in Lab 04.
- **One hex digit is exactly four bits.** To convert, chop the bits into fours from the right and
  look each group up in the table, without going via decimal: `1101 0011` is `0xD3`.
- **In two's complement, the top half of the patterns is negative.** All ones is −1, the top bit is
  the sign and you can read it from one wire, and you negate a number by inverting it and adding one.
- **Two's complement exists so that subtraction can be done by addition**: in eight bits,
  `12 + 251 = 7` is $12 - 5$.
- **The same bits are 211 or −45**, depending only on what the circuit reading them assumes, so
  write down which one you meant.

## Related pages

- [The gates on one card](../reference/the-gates.md): the other card, for when the wires carry logic
  rather than numbers
- [Adding one bit](../guide/adding-one-bit.md): where the columns of a binary addition become a circuit
- [Where the carry goes](../guide/where-the-carry-goes.md): the extra wire, and why it has to travel
- [Lab 04: The full adder](../labs/lab-04-full-adder-overview.md): you build the adder this page keeps
  pointing at
- [DD102](https://uoftasic.com/dd102/): where `[3:0]` and `4'b1010` become wires you type
