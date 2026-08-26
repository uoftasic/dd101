# Binary and hex without tears

**Question this page answers:** *Everyone writes things like `0xC8` and `4'b1010` and
`[7:0]`. What do I actually need to understand before DD102 — and how much of it is maths?*

Almost none of it is maths. It is counting, one idea about **width**, and one trick for negative
numbers that exists purely so that a chip can subtract without owning a subtracter.

This is a reference. Read it once now, then come back to it the first time a number in DD102
does something you did not expect — which will happen, and this page names the exact moment
before it does.

Nothing here needs a tool. There is one machine-run demonstration in the middle, and it was run
for you.

## Counting is an odometer

You already know how a car odometer works. Each wheel counts up, and when it runs out of digits
it rolls back to 0 and nudges the wheel to its left.

Decimal wheels have ten positions, so each wheel is worth **ten times** the one to its right:
$247 = 2\times100 + 4\times10 + 7\times1$.

Binary wheels have **two** positions. So each wheel is worth **twice** the one to its right, and
that is the entire difference.

| wheel | … | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| power | | $2^7$ | $2^6$ | $2^5$ | $2^4$ | $2^3$ | $2^2$ | $2^1$ | $2^0$ |

To read a binary number, add up the wheels that show a 1. `11001000` has 1s in the 128, 64 and
8 columns, and $128 + 64 + 8 = \mathbf{200}$.

To write one, go the other way: take the biggest wheel that fits, subtract, repeat.

Here is the whole of counting, zero to fifteen. Do not sit down to memorise it — the pattern
underneath it does that for you, and it is worth thirty seconds of your attention.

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

Look at the rightmost column as you go down: `0 1 0 1 0 1…`. The next one over: `0 0 1 1 0 0 1 1`.
The next: four zeros, four ones. **Every column is the one to its right, at half the speed.**
That pattern is not a curiosity — it is exactly how you fill in a truth table without making
mistakes, and it is why truth tables in this course are always written in that order.

## The one genuinely new idea: width

This is the part that has no equivalent in school maths, and it is the part that will bite you.

On paper, a number has as many digits as it needs. In hardware, **a number is a bundle of
wires, and you decide how many wires there are before you know what will travel on them.**
Eight wires is eight bits, and eight bits is 256 patterns, and that is *all* the numbers that
bundle will ever be able to hold.

| Wires | Patterns | Holds (counting from zero) |
|:-:|:-:|---|
| 1 | 2 | 0 … 1 |
| 2 | 4 | 0 … 3 |
| 3 | 8 | 0 … 7 |
| **4** | **16** | 0 … 15 — a **nibble** |
| **8** | **256** | 0 … 255 — a **byte** |
| 16 | 65,536 | 0 … 65,535 |
| 32 | 4,294,967,296 | 0 … 4,294,967,295 |

$n$ wires give $2^n$ patterns, holding 0 through $2^n - 1$. That "minus one" is where the
off-by-one errors live.

**Nothing checks this for you.** There is no gate whose job is to notice that your answer did
not fit. The wires you built are the wires you have, and the extra digit falls on the floor.

### Predict, then watch

Two eight-bit numbers, 200 and 100. Add them in an eight-bit adder.

**Say the answer out loud before you read on.**

You said 300. The machine says **44**.

Here is the machine saying it. This is a complete, runnable file — nothing else is needed —
though **you are not going to run it in DD101**, because DD101 installs nothing. It was run on
the team workbench (Icarus Verilog 14.0) so that this page could print real output rather than
claim a result:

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

The rest of this page is those six lines, one at a time. You will not need another example.

### Line 1 — the arithmetic closes exactly

$$300 - 256 = \mathbf{44}$$

Not "approximately", not "some garbage value". The true answer was 300; the ninth wheel of the
odometer did not exist, so it rolled over and the count started again from zero. Exactly 256 —
one full lap of an eight-bit number — went missing.

Check it in binary: 300 is `1 0010 1100`. Nine bits. Chop the leftmost one off, because there is
no wire for it, and you are left with `00101100` — which is what the machine printed, and which
adds up to $32 + 8 + 4 = \mathbf{44}$.

**Line 2 is the same thing in miniature.** A nibble holds 0 through 15. Add one to 15 and it
does not become 16; it becomes **0**, because $16 - 16 = 0$. Every counter in every chip you
will ever build does this, and most of the time it is the behaviour you wanted.

> **The reflex to keep, and it is the single most useful line on this page:** before you trust
> any sum, **ask how many wires the answer has.** Not how big the inputs are — how wide the
> *result* is. In DD102 you will build a 4-bit adder whose four-bit answer needs a **fifth
> wire**, and that wire has a name: the **carry out**. It is the fix for this whole problem, and
> now you know what it is for.

## Hex is grouping, not a new number system

Line 3 of the run prints the same eight wires three ways — `200`, `11001000`, `0xc8` — and
here is why anyone bothers with the third one.

Binary is correct and unreadable. Nobody can look at `11010011` and hold it in their head, and
two people reading it aloud to each other will get it wrong. Decimal is readable and tells you
nothing about the wires — `211` does not show you which bits are on.

Hex is the compromise, and it is not a third way of counting. **One hex digit is exactly four
binary digits.** That is the entire idea.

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

Converting is not arithmetic. It is **chopping the binary into fours from the right and looking
each group up**:

```
1101 0011   ->   D    3    ->   0xD3
1100 1000   ->   C    8    ->   0xC8
```

That is why hardware people write hex: a byte is exactly two hex digits, a 16-bit word is
exactly four, and the boundaries land where the wires do. Octal groups in threes, and nothing in
hardware comes in threes, which is why you will hardly ever meet it. Going via decimal is the
slow way and it is where mistakes come from — you never need to know that `0xD3` is 211 in order
to know which bits are on.

> Hex uses `A`–`F` because it needs sixteen digits and we only invented ten. `A` is ten, `F` is
> fifteen. That is all there is to it. Case does not matter: Icarus printed `0xc8` above and
> this page writes `0xC8`; they are the same eight wires.

## Negative numbers: the odometer, run backwards

Now the part everyone braces for, which turns out to be one sentence.

You have eight wires. They hold 256 patterns. If you want some of them to mean negative numbers,
you cannot invent more patterns — you have to **reassign some of the ones you have**. Two's
complement is the reassignment everybody agreed on, and here is the whole of it:

**Keep counting up past the halfway mark, and call the top half negative.**

A four-bit example, small enough to print in full. The `bits` and `as unsigned` columns are the
same sixteen patterns you counted through earlier. Only **as signed** is new.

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

Three things fall out of that table, and they are the three things you need:

1. **`1111` is −1.** All ones is minus one, at every width. It is worth memorising because you
   will see it constantly.
2. **The top bit is the sign.** Every negative number starts with a 1; every non-negative one
   starts with a 0. Asking "is this negative?" is not a calculation — it is **reading one wire**.
   That is the nandgame mission called *Less than Zero*, and now you know why it is easy.
3. **To negate a number: invert every bit, then add one.** `0101` is 5; invert to `1010`; add one
   to get `1011`, which the table says is −5.

## Why anyone put up with this

Because of what it buys, which is enormous.

**The adder does not change.** A simple machine needs no separate subtracter at all. To
compute $12 - 5$, you find the pattern that means −5 and you add it — with the same adder, made
of the same gates, that you build in [Lab 04](labs/lab-04-full-adder-overview.md).

In eight bits, −5 is `11111011`, which read as an unsigned number is 251. So line 5 of the run:

```
12 + 251 in eight bits   = 7       (251 is what -5 looks like)
```

$12 + 251 = 263$, and $263 - 256 = \mathbf{7}$. **The overflow you were warned about earlier on
this page is not a bug here — it is the mechanism.** The lap that the odometer loses is exactly the lap
that turns "add 251" into "subtract 5". Two's complement works *because* the wires wrap.

That is the whole reason this representation won, over several more obvious ones that people
tried first. It makes subtraction free.

## The trap: the bits do not know what they mean

Line 4 is the one to remember:

```
the bits 11010011 read 211 unsigned, -45 signed
```

**One pattern of wires. Two completely different numbers.** Nothing in the silicon distinguishes
them. There is no flag, no tag, no extra wire recording which you meant. `11010011` is eight
voltages; whether it is 211 or −45 is decided entirely by *what the circuit reading it was built
to assume*.

In DD102 that decision is a keyword — `logic [7:0]` versus `logic signed [7:0]` — and the tools
will not warn you if two parts of your design disagree. In this course, it is a line you write
next to your drawing: *these four wires are unsigned*. Write it down.

Check it yourself, both ways, on `11010011`:

- **Unsigned:** $128 + 64 + 16 + 2 + 1 = \mathbf{211}$
- **Signed:** the top bit is 1, so it is negative. Invert to get `00101100`, add one to get
  `00101101` = 45. So it is $\mathbf{-45}$. And $211 + 45 = 256$, which is the lap again.

## One last oddity, so it does not surprise you

Line 6:

```
10000000 is -128 signed; invert-and-add-one gives 10000000
```

Look at the four-bit table again and count. Eight patterns are negative (−8 to −1) and eight are
non-negative (0 to 7). **One of the sixteen is zero**, which means there is one more negative
number than positive one. In eight bits the range is **−128 to +127**, not −128 to +128.

So −128 has no positive twin, and negating it — invert, add one — hands back **−128 again**. The
machine is not confused and nothing is broken; there is simply no eight-bit pattern that means
+128, so the odometer does the only thing it can.

Do not memorise this. Just recognise it when a number refuses to change sign, so you spend two
seconds on it instead of an evening.

## The notation you will meet in DD102

None of this is DD101 work — you will type your first line of it in
[DD102](https://uoftasic.com/dd102/). It is here so that it looks familiar rather than alarming
when it arrives.

| You will see | It means |
|---|---|
| `[7:0]` | a bundle of **8 wires**, numbered 7 down to 0. Bit 0 is the rightmost, the 1s column. |
| `[3:0]` | 4 wires. This is the width of the two inputs and the sum in DD102's ripple adder. |
| `4'b1010` | a **4-bit** value written in **b**inary: ten |
| `8'd200` | an **8-bit** value written in **d**ecimal: 200 |
| `8'hC8` | an **8-bit** value written in **h**ex: also 200 |
| `8'b1101_0011` | underscores are spacing for humans; the tool ignores them entirely |
| `%b` `%d` `%h` | in a `$display`, print this value as binary / decimal / hex |

Read the tick as "wide". `8'd200` is "eight wide, decimal two hundred". The width comes first
because in hardware **the width is the more important half** — and the six lines above are what
happens when you forget it.

## What to remember

- **Each binary column is worth twice the one to its right.** Add up the columns that show a 1.
- **Width is a decision you make before the numbers arrive.** $n$ wires hold $0$ through
  $2^n - 1$, and anything bigger silently loses a lap. 4 wires: 0–15. 8 wires: 0–255.
- **`200 + 100` in eight bits is `44`,** because $300 - 256 = 44$. Nothing errors. Nothing warns
  you.
- **Before trusting a sum, ask how wide the *answer* is.** The extra wire that fixes it is called
  the carry out, and you build one in Lab 04.
- **One hex digit is exactly four bits.** Chop from the right, look up the table, never go via
  decimal. `1101 0011` is `0xD3`.
- **Two's complement: the top half of the patterns is negative.** All ones is −1. The top bit is
  the sign, readable as one wire. Negate by inverting and adding one.
- **It exists so that subtraction is addition** — `12 + 251 = 7` in eight bits *is* $12 - 5$.
- **The same bits are 211 or −45** depending only on what the reader assumes. Write down which
  one you meant.

## Related

- [The gates, on one card](reference/the-gates.md) — the other card, for when the wires are
  carrying logic rather than numbers
- [Adding one bit](guide/adding-one-bit.md) — where the columns of a binary addition become a
  circuit
- [Where the carry goes](guide/where-the-carry-goes.md) — the extra wire, and why it has to
  travel
- [Lab 04 — The full adder](labs/lab-04-full-adder-overview.md) — you build the thing this page keeps
  pointing at
- [DD102](https://uoftasic.com/dd102/) — where `[3:0]` and `4'b1010` stop being notation and
  start being wires you typed
