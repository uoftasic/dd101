# Where the carry goes

**Question this page answers:** *What happens when the sum doesn't fit in one bit?*

Your half adder can do one column of a sum. Real numbers have more than one column. This page
builds the thing that can do the second column, and the third, and the thirtieth — and then
shows you what it costs.

This is the destination of the course. Everything before now was equipment.

## Add something on paper

Do this by hand before you read on. Add these two 4-bit numbers the way you were taught to add
in school, right column first:

```
    0 1 1 1
  + 0 0 0 1
  ---------
```

Right column: $1 + 1 = 10$. Write `0`, carry `1`.
Next column: $1 + 0$, **plus the carry** $= 10$. Write `0`, carry `1`.
Next column: $1 + 0$, **plus the carry** $= 10$. Write `0`, carry `1`.
Left column: $0 + 0$, **plus the carry** $= 1$. Write `1`.

Answer: `1000`. Seven plus one is eight.

Now count the inputs to each of those steps. The rightmost column added **two** things. Every
other column added **three** — and the third one did not come from either of your numbers. It
came from the column to its right.

**Your half adder has two inputs. Every column except the first needs three.** That is the gap,
and closing it is the whole page.

## The eight-row table

Three inputs: `a`, `b`, and the carry arriving from the right, which everyone calls `cin`.
Three inputs means $2^3 = 8$ rows. Two outputs, as always: the sum bit `sum` and the carry going
out to the left, `cout`.

Fill it in yourself before you look. Each row is just "how many of these three are 1?", written
in binary.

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

Check the bottom row: three ones is 3, which is `11` in binary, so both outputs are 1. Check
row four: two ones is 2, which is `10`, so `cout` is 1 and `sum` is 0. Every row is that same
sentence.

This is a **full adder**. Eight rows. That is the complete specification, and you have just
written it.

## Split it by column, like last time

Cover `cout` and look only at the `sum` column: `0 1 1 0 1 0 0 1`.

Read across each row and count the ones. `sum` is 1 exactly when **an odd number of the three
inputs is 1**. That is XOR again, but with three inputs instead of two.

Now cover `sum` and look at `cout`: `0 0 0 1 0 1 1 1`.

`cout` is 1 exactly when **at least two of the three inputs are 1**. Not "any", not "all" — at
least two. That has a name: it is the **majority** function. Whichever value most of the inputs
have, wins.

**Learn those two words now — *three-input XOR* and *majority* — because they are going to come
back as physical objects.** In DD103 you send this exact design to a real chip factory's cell
library, and the two things that come out are called `sky130_fd_sc_hd__xor3_1` and
`sky130_fd_sc_hd__maj3_1`. Somebody at a foundry looked at the same table you just filled in
and decided to manufacture the two functions in it. Your table named them.

## Two half adders and one OR gate

You could build it from scratch. Do not. You already own a device that adds two bits, so use
two of them:

1. The first half adder adds `a + b`. It gives a partial sum and a carry — call them `s1` and
   `c1`.
2. The second half adder adds that partial sum to the incoming carry: `s1 + cin`. Its sum
   output **is** your final `sum`. Its carry is `c2`.
3. `cout` is `c1 OR c2`.

Five gates in total: XOR, AND, XOR, AND, OR.

### Why an OR is enough there

That last step deserves a sentence, because it looks like a cheat. Surely two carries could
arrive at once and you would need to add them?

They cannot. Work it through: `c1` is only 1 when `a` and `b` are both 1 — and if both are 1,
then `s1` is 0, and `c2 = s1 AND cin` is 0 too. So `c1` and `c2` are **never both 1**, and an
OR gate is not an approximation. It is exact.

That is the sort of argument you can actually finish in digital logic. There were only eight
cases and you have now accounted for all of them.

### The two versions agree

Someone else might skip the half adders entirely and write the whole thing as two equations:

$$\text{sum} = a \oplus b \oplus c_{in} \qquad\qquad c_{out} = (a \wedge b) \vee (c_{in} \wedge (a \oplus b))$$

Different picture, different gate count, different everything. Run both through a simulator
over all eight input combinations and they produce **the same eight rows** — the table above,
identically, with no row differing.

Same table. Both correct. That is the rule from
[The table is the design](guide/the-table-is-the-design.md), holding up under pressure.

## Building it in CircuitVerse without drawing it twice

You are about to need the half adder twice. Do not draw it twice — CircuitVerse lets you build
it once, name it, and drop it in as a single block.

1. **You already have this circuit.** [Lab 03](labs/lab-03-half-adder-overview.md) had you build it in
   its own tab, named `half_adder`, with its pins labelled `a`, `b`, `carry` and `sum`. Open
   that project. (If you are reading ahead: **Circuit → New Circuit +**, name it `half_adder`,
   build the half adder from [Adding one bit](guide/adding-one-bit.md) in it, and label the
   Inputs `a` and `b` and the Outputs `carry` and `sum`.)
2. Switch to your main tab. Use **Circuit → Insert SubCircuit** and pick `half_adder`.
   It arrives as one rectangle with `a`, `b`, `carry` and `sum` on its edges.

   > **Use those four names exactly.** [Lab 04](labs/lab-04-full-adder-overview.md) asks for a
   > `half_adder` block with pins `a`, `b`, `carry`, `sum`, and CircuitVerse identifies a
   > subcircuit's pins by their labels — so does the full adder's own `a`, `b`, `cin`,
   > `cout`, `sum`. The only short names on this page are `s1`, `c1` and `c2`, which are
   > wires *inside* your circuit that nothing outside it ever has to find by name.
3. Insert it a second time. Add an **Or Gate**. Wire it up as in the three steps above.

> **⚠ Finish the inside before you wire the outside.** This one will cost you an evening if you
> ignore it. [CircuitVerse's own
> documentation](https://docs.circuitverse.org/chapter5/chapter5-usingsubcircuits) says: *"any
> changes to the circuit layout must be done before inserting a circuit and making the wire
> connections. If the node positions within the circuit layout are edited after making the
> wiring connections, then some of the wiring connections across different nodes or ports in
> the integrated circuit schematic may be lost."*
>
> In plain terms: if you go back into the `half_adder` tab and move a pin after you have wired
> the block into your full adder, wires in the full adder can silently come undone. Not with an
> error — they just stop being connected. Get the half adder's pins right first, then insert
> it.

Attach an eight-row testbench the same way you did on the last page, and get **8 of 8** before
you go on. That number is your deliverable for the rest of this course.

## Now chain four of them

One full adder handles one column. A 4-bit adder is four of them in a row, and the wiring is
the thing you did on paper without thinking about it:

- Bit 0's `cout` becomes bit 1's `cin`.
- Bit 1's `cout` becomes bit 2's `cin`.
- Bit 2's `cout` becomes bit 3's `cin`.
- Bit 3's `cout` is the answer's fifth bit.

That is a **ripple-carry adder**, and it is called that because the carry ripples along the
chain from right to left. Sixteen bits? Sixteen of them. Sixty-four? Sixty-four. The design
does not get cleverer, it just gets longer — which is either wonderful or a problem, and it is
about to be both.

### Predict this before you read the next paragraph

You are going to build a 4-bit adder. How long does it take to produce an answer, compared to
one full adder on its own? Commit to something: the same? A bit longer? Four times?

Here is the thing that decides it. **Bit 1 cannot start until bit 0 has finished**, because bit
1 is waiting on bit 0's carry. Bit 2 waits on bit 1. Bit 3 waits on bit 2. It is a queue of
four, and no amount of cleverness removes the wait, because the question "what is the carry
into bit 3?" genuinely depends on `a[0]` and `b[0]`.

Add `1111 + 0001` and watch: a carry born in the rightmost column has to travel through every
single column to reach the far end.

When this design is built out of real chip cells, the majority gate is the part the carry
travels through. Send the 4-bit version to sky130 in the DD103 workbench and the longest path
in it runs through **four majority gates, one after another**. Send the 8-bit version and it
runs through **eight**. One hop per bit, exactly as you drew it — and the tool finds that chain
on its own, without being told where to look.

**The reflex to keep:**

> Any time a result waits on the answer to its right, you have built a queue — and the length of
> that queue, not the number of gates, is your speed limit.

There is a way out. It is called carry-lookahead: compute all the carries straight from the
inputs in parallel instead of passing them down the line. It costs a lot more gates and it is
DD103's problem, not yours. What matters here is that you can already see *why* someone would
pay for it.

## The bit that did not fit

One last thing about that chain. Add `1111 + 0001` on a 4-bit adder: the four sum outputs read
`0000`, and `cout` is 1.

The answer is `10000` — sixteen — and your four sum bits cannot hold it. `cout` is not a
leftover. **It is the most significant bit of the answer**, and if you throw it away you have
just computed $15 + 1 = 0$, silently, with every gate working perfectly.

That is called **overflow**, and hardware that ignores it is a bug you cannot see on a
waveform. Every real adder brings `cout` out to a pin for exactly this reason.

## The part that trips people up

**"The carry is a small detail."** The carry is the entire design. Look at what crosses from
one column to the next: `a[2]` and `b[2]` never touch column 1, and `s[2]` never leaves column
2. **The carry is the only wire that goes sideways** — and it is the single reason four little
circuits are one long chain instead of four independent ones.

**"More bits is just more copies, so it must be just as fast."** More copies is more *waiting*.
The parts stayed the same size; the queue got longer.

**"Two carries might collide."** They cannot, and you proved it yourself back under *Why an OR
is enough there* — from eight cases, all of them checked. Digital logic lets you actually
finish an argument like that. Take the win.

---

You now have a full adder that passes 8 of 8, built from a table you wrote yourself. Next:
[Your drawing is a specification](guide/your-drawing-is-a-specification.md) — what that piece of
paper is actually worth, and what happens to it in the next two courses.
