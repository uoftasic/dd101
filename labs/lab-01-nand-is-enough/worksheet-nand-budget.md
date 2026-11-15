# DD101 Lab 01: NAND budget sheet

Print this, or copy it into a notes file. It goes with the lab writeup,
[`docs/labs/lab-01-nand-is-enough-overview.md`](../../docs/labs/lab-01-nand-is-enough-overview.md).

Fill in a row as you finish each level, before you click `Next level`, because nandgame shows the
numbers for only about two seconds.

Name: ______________________  Started: ____________  Finished: ____________

The two target columns are nandgame's own best results. The last column asks whether you got the
best verdict: `This is optimal!`, or `This is the simplest possible solution!` on the four levels
where nandgame doesn't count NAND gates.

## Group 1: Logic Gates

| # | Level | Your components | Your NAND total | Target components | Target NANDs | Best verdict? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------|
| 1 | Nand | | | 2 relays | — | ☐ |
| 2 | Invert | | | 1 | 1 | ☐ |
| 3 | And | | | 2 | 2 | ☐ |
| 4 | Or | | | 3 | 3 | ☐ |
| 5 | Xor | | | 3 | 4 | ☐ |

## Group 2: Arithmetics

| # | Level | Your components | Your NAND total | Target components | Target NANDs | Best verdict? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------|
| 6 | Half Adder | | | 2 | 5 | ☐ |
| 7 | Full Adder | | | 3 | 9 | ☐ |
| 8 | Multi-bit Adder | | | 2 | 18 | ☐ |
| 9 | Increment | | | 2 | not tracked | ☐ |
| 10 | Subtraction | | | 3 | not tracked | ☐ |
| 11 | Equal to Zero | | | 4 | 10 | ☐ |
| 12 | Less than Zero | | | 0 | not tracked | ☐ |

## Group 3: Switching

| # | Level | Your components | Your NAND total | Target components | Target NANDs | Best verdict? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------|
| 13 | Selector | | | 4 | 4 | ☐ |
| 14 | Switch | | | 3 | 4 | ☐ |

Stop here. Group 4 is the ALU and group 5 is Memory; both belong to later courses.

## Tally

```
Levels finished:                    ____ of 14
Levels with the best verdict:       ____ of 14
```

These are counts for your own record. They are not marked, and there is no score to reach.

## Full adder prediction

Fill this in when you reach level 7.

```
Your Half Adder cost                                ____ NAND gates   (target 5)
Your Or cost                                        ____ NAND gates   (target 3)

Two half adders and an Or:      ____ + ____ + ____ = ____ NAND gates   <- your prediction
What the game actually reported:                    ____ NAND gates
The target:                                            9 NAND gates

The gap:                                            ____ gates
```

## Four questions

Answer each in one sentence, in your own words, from your own numbers.

1. Why can a NAND gate build an inverter when an AND gate cannot?

   ______________________________________________________________________

2. Your Xor cost 4 gates and your Half Adder cost 5. What is the fifth gate doing?

   ______________________________________________________________________

3. "Fewest components" and "fewest NAND gates" disagree on the full adder. Which one would a
   chip factory charge you for?

   ______________________________________________________________________

4. What does `Component did not reach a stable state` tell you that a wrong truth table would
   not?

   ______________________________________________________________________
