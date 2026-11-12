# Where the carry goes

What happens when the sum doesn't fit in one bit? Your half adder can do one column of a sum, and
real numbers have more than one column. This page builds the circuit that can do the second column,
and the third, and the thirtieth, and then shows what that costs. It is where the course has been
heading.

## Adding on paper

Do this by hand before you read on. Add these two 4-bit numbers the way you learned in school,
right column first:

```
    0 1 1 1
  + 0 0 0 1
  ---------
```

Right column: $1 + 1 = 10$. Write `0`, carry `1`.
Next column: $1 + 0$, **plus the carry**, $= 10$. Write `0`, carry `1`.
Next column: $1 + 0$, **plus the carry**, $= 10$. Write `0`, carry `1`.
Left column: $0 + 0$, **plus the carry**, $= 1$. Write `1`.

Answer: `1000`. Seven plus one is eight.

Now count the inputs to each step. The rightmost column added **two** things. Every other column
added **three**, and the third one didn't come from either of your numbers. It came from the column
to its right.

Your half adder has two inputs. Every column except the first needs three.

## The eight-row table

The three inputs are `a`, `b`, and the carry arriving from the right, which everyone calls `cin`.
Three inputs means $2^3 = 8$ rows. There are two outputs, as before: the sum bit `sum` and the carry
going out to the left, `cout`.

Fill it in yourself before you look. Each row is "how many of these three are 1?", written in
binary.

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

This is a **full adder**. Those eight rows are its complete specification.

## Splitting the columns

Cover `cout` and look only at the `sum` column: `0 1 1 0 1 0 0 1`. Count the ones across each row.
`sum` is 1 exactly when **an odd number of the three inputs is 1**. That's XOR again, with three
inputs instead of two.

Now cover `sum` and look at `cout`: `0 0 0 1 0 1 1 1`. `cout` is 1 exactly when **at least two of
the three inputs are 1**. Not any, not all, but at least two. That's the **majority** function:
whichever value most of the inputs have wins.

Remember those two names, *three-input XOR* and *majority*, because they come back as physical
objects. In DD103 you send this design to a real chip process's cell library, and the two cells that
come out are called `sky130_fd_sc_hd__xor3_1` and `sky130_fd_sc_hd__maj3_1`. A foundry looked at the
same table and decided to manufacture both functions in it.

## Two half adders and an OR gate

You could build the full adder from scratch. You don't need to: you already have a block that adds
two bits, so use two of them.

1. The first half adder adds `a + b`. It gives a partial sum and a carry; call them `s1` and `c1`.
2. The second half adder adds that partial sum to the incoming carry, `s1 + cin`. Its sum output is
   your final `sum`. Its carry is `c2`.
3. `cout` is `c1 OR c2`.

That's five gates in total: XOR, AND, XOR, AND, OR. In
[Lab 04](labs/lab-04-full-adder-overview.md) you draw it in CircuitVerse by inserting your
`half_adder` block from Lab 03 twice and adding an Or Gate.

### Why an OR is enough

The last step can look like a cheat. Couldn't two carries arrive at once, so that you'd need to add
them?

They can't. `c1` is 1 only when `a` and `b` are both 1, and if both are 1, then `s1` is 0, so
`c2 = s1 AND cin` is 0 too. `c1` and `c2` are never both 1, so an OR gate gives the exact answer.

You can finish this kind of argument in digital logic. There were only eight cases, and you've
accounted for all of them.

### A second version that agrees

Someone else might skip the half adders and write the whole thing as two equations:

$$\text{sum} = a \oplus b \oplus c_{in} \qquad\qquad c_{out} = (a \wedge b) \vee (c_{in} \wedge (a \oplus b))$$

It's a different picture with a different gate count. Run both through a simulator over all eight
input combinations and they produce the same eight rows: the table above, with no row differing.
Same table, both correct, as [Truth tables](guide/the-table-is-the-design.md) said.

## Chaining four of them

One full adder handles one column. A 4-bit adder is four of them in a row, wired the way you added
on paper:

- Bit 0's `cout` becomes bit 1's `cin`.
- Bit 1's `cout` becomes bit 2's `cin`.
- Bit 2's `cout` becomes bit 3's `cin`.
- Bit 3's `cout` is the answer's fifth bit.

That's a **ripple-carry adder**, named because the carry ripples along the chain from right to left.
Sixteen bits takes sixteen of them; sixty-four takes sixty-four. The design doesn't get cleverer, it
just gets longer, and that has a cost.

### How long does it take?

Before you read on, guess: how long does a 4-bit adder take to produce an answer, compared with one
full adder on its own? The same, a bit longer, or four times as long?

**Bit 1 can't start until bit 0 has finished**, because bit 1 is waiting on bit 0's carry. Bit 2
waits on bit 1, and bit 3 waits on bit 2. It's a queue of four, and no cleverness in the wiring
removes the wait, because the carry into bit 3 genuinely depends on `a[0]` and `b[0]`.

Add `1111 + 0001` and follow it: a carry born in the rightmost column has to travel through every
column to reach the far end.

When this design is built from real chip cells, the majority gate is the part the carry travels
through. Send the 4-bit version to sky130 in the DD103 workbench and the longest path in it runs
through **four majority gates, one after another**. The 8-bit version runs through **eight**. That's
one hop per bit, as you drew it, and the tool finds that chain on its own.

Any time a result waits on the answer to its right, you've built a queue, and the length of that
queue, not the number of gates, sets your speed limit.

There is a way out, called carry-lookahead: compute all the carries straight from the inputs in
parallel instead of passing them down the line. It costs many more gates and it's DD103's problem.
For now, you can see why someone would pay for it.

## Overflow

Add `1111 + 0001` on a 4-bit adder: the four sum outputs read `0000`, and `cout` is 1.

The answer is `10000`, sixteen, and four sum bits can't hold it. `cout` is the **most significant
bit of the answer**. Throw it away and you've computed $15 + 1 = 0$, silently, with every gate
working perfectly.

That is **overflow**. Hardware that ignores it has a bug you can't see on a waveform, which is why
every real adder brings `cout` out to a pin.

## Common mistakes

**"The carry is a small detail."** The carry is the design. Look at what crosses from one column to
the next: `a[2]` and `b[2]` never touch column 1, and `s[2]` never leaves column 2. The carry is the
only wire that goes sideways, and it's the reason four small circuits form one long chain instead of
four independent ones.

**"More bits is just more copies, so it must be just as fast."** More copies means more waiting. The
parts stay the same size; the queue gets longer.

**"Two carries might collide."** They can't. You proved it in *Why an OR is enough*, from all eight
cases.

Next: [Lab 04](labs/lab-04-full-adder-overview.md), where you build this full adder, check all eight
rows and put it on paper.
