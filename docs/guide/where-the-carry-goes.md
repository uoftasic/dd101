# Where the carry goes

What happens when the sum doesn't fit in one bit? Your half adder can add one column of a sum, but
real numbers have more than one column. This page builds the circuit that can add the second
column, and the third, and the thirtieth, and then shows what chaining them together costs. It's
the circuit the course has been heading towards.

## Adding on paper

Do this by hand before you read on. Add these two 4-bit numbers the way you learned in school,
right column first:

```
    0 1 1 1
  + 0 0 0 1
  ---------
```

Right column: $1 + 1 = 10$. Write `0`, carry `1`.
Next column: $1 + 0$, plus the carry, $= 10$. Write `0`, carry `1`.
Next column: $1 + 0$, plus the carry, $= 10$. Write `0`, carry `1`.
Left column: $0 + 0$, plus the carry, $= 1$. Write `1`.

The answer is `1000`: seven plus one is eight.

Now count how many things each step added. The rightmost column added two, but every other column
added three, and the third one didn't come from either of your numbers: it was the carry from the
column to its right.

That's where your half adder falls short: it has two inputs, and every column except the first
needs three.

## The eight-row table

The three inputs are `a`, `b`, and the carry arriving from the right, which is usually called `cin`.
With three inputs the table has $2^3 = 8$ rows. There are two outputs, as before: the sum bit
`sum`, and the carry going out to the left, `cout`.

Try filling the table in yourself before you look. Each row answers the question
"how many of these three are 1?", with the answer written in binary.

| a | b | cin | cout | sum |
|---|---|-----|------|-----|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

Check the bottom row: three ones is 3, which is `11` in binary, so both outputs are 1. Check row
four: two ones is 2, which is `10`, so `cout` is 1 and `sum` is 0. Every row works the same way:

$$\text{sum} + 2 \times \text{cout} \;=\; a + b + c_{\text{in}}$$

The largest total is $1+1+1 = 3$, which is `11`, so two output bits are still enough.

This circuit is called a **full adder**, and those eight rows are its complete specification.

## Splitting the columns

Cover `cout` and look only at the `sum` column: `0 1 1 0 1 0 0 1`. Counting the ones in each row
shows that `sum` is 1 exactly when an odd number of the three inputs is 1, which is XOR
again, with three inputs instead of two.

Now cover `sum` and look at `cout`: `0 0 0 1 0 1 1 1`. `cout` is 1 exactly when at least two of
the three inputs are 1 (one isn't enough, and it doesn't take all three). That's the **majority**
function, whose output is whichever value most of its inputs have.

Remember those two names, *three-input XOR* and *majority*, because they come back as physical
objects. In DD103 you send this design to a real chip process's cell library, and the two cells that
come out are called `sky130_fd_sc_hd__xor3_1` and `sky130_fd_sc_hd__maj3_1`. In other words, a
foundry looked at the same table and decided that both of its functions were worth manufacturing
as cells of their own.

## Two half adders and an OR gate

You could build the full adder from scratch, but you don't need to. You already have a block that
adds two bits, and two of them will do the job.

1. The first half adder adds `a + b`. It gives a partial sum and a carry; call them `s1` and `c1`.
2. The second half adder adds that partial sum to the incoming carry, `s1 + cin`. Its sum output is
   your final `sum`. Its carry is `c2`.
3. `cout` is `c1 OR c2`.

That's five gates in total: XOR, AND, XOR, AND, OR. In
[Lab 04](../labs/lab-04-full-adder-overview.md) you draw it in CircuitVerse by inserting your
`half_adder` block from Lab 03 twice and adding an Or Gate.

### Why an OR is enough

The last step can look like a cheat. Couldn't both half adders produce a carry at once, so that
you'd need to add the two carries instead of feeding them to an OR gate?

They can't. `c1` is 1 only when `a` and `b` are both 1, and if both are 1, then `s1` is 0, so
`c2 = s1 AND cin` is 0 too. Because `c1` and `c2` are never both 1, an OR gate gives exactly the
right answer.

In digital logic you can settle an argument like this completely, because there are only eight
cases and you can account for every one of them.

### A second version that agrees

Someone else might skip the half adders and write the whole thing as two equations:

$$\text{sum} = a \oplus b \oplus c_{in} \qquad\qquad c_{out} = (a \wedge b) \vee (c_{in} \wedge (a \oplus b))$$

That's a different picture with a different gate count. If you run both through a simulator over
all eight input combinations, they produce the same eight rows as the table above, with no row
differing. Because they have the same table, both circuits are correct, as
[Truth tables](../guide/the-table-is-the-design.md) said.

## Chaining four of them

One full adder handles one column. A 4-bit adder is four of them in a row, wired the way you added
on paper:

- Bit 0's `cout` becomes bit 1's `cin`.
- Bit 1's `cout` becomes bit 2's `cin`.
- Bit 2's `cout` becomes bit 3's `cin`.
- Bit 3's `cout` is the answer's fifth bit.

This is called a **ripple-carry adder**, because the carry ripples along the chain from right to
left. Sixteen bits take sixteen full adders, and sixty-four bits take sixty-four. As you add bits
the design gets longer without getting any cleverer, and that has a cost.

### How long does it take?

Before you read on, guess: how long does a 4-bit adder take to produce an answer, compared with one
full adder on its own? The same, a bit longer, or four times as long?

Bit 1 can't start until bit 0 has finished, because bit 1 is waiting on bit 0's carry. Bit 2
waits on bit 1, and bit 3 waits on bit 2. The four bits form a queue, and no clever wiring removes
the wait, because the carry into bit 3 really does depend on `a[0]` and `b[0]`.

If you add `1111 + 0001` and follow the carry, you'll see that a carry starting in the rightmost
column has to travel through every column to reach the far end.

When this design is built from real chip cells, the carry travels through the majority gates. If
you send the 4-bit version to sky130 in the DD103 workbench, the longest path in it runs through
four majority gates, one after another, and in the 8-bit version it runs through eight. That's one
hop per bit, just as you drew it, and the tool finds that chain on its own.

Whenever a result has to wait for the answer to its right, you've built a queue, and it's the
length of that queue, rather than the number of gates, that limits your speed.

There is a way around this, called carry-lookahead, which computes all the carries straight from
the inputs in parallel instead of passing them down the line. It costs many more gates, and we
leave it for DD103, but you can already see why someone would pay for it.

## Overflow

Add `1111 + 0001` on a 4-bit adder: the four sum outputs read `0000`, and `cout` is 1.

The true answer is `10000`, which is sixteen, and four sum bits can't hold it, so `cout` holds the
most significant bit of the answer. If you throw `cout` away, you've computed $15 + 1 = 0$, with
no warning and with every gate working perfectly.

This is called **overflow**. Hardware that ignores it has a bug you can't see on a waveform, which
is why every real adder brings `cout` out to a pin.

## Common mistakes

*"The carry is a small detail."* The carry is what holds the whole design together. Look at what
crosses from one column to the next: `a[2]` and `b[2]` never touch column 1, and `s[2]` never
leaves column 2. The carry is the only wire that goes sideways, and it's the reason four small
circuits form one long chain instead of four independent ones.

*"More bits is just more copies, so it must be just as fast."* More copies means more waiting,
because each part stays the same size while the queue gets longer.

*"Two carries might collide."* They can't, as you proved from all eight cases in *Why an OR is
enough*.

Next: [Lab 04](../labs/lab-04-full-adder-overview.md), where you build this full adder, check all eight
rows and put it on paper.
