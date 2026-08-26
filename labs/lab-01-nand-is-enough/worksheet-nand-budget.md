# DD101 Lab 01 — NAND budget sheet

**Print this, or copy it into a notes file.** Fill a row in as you finish each level, *before*
you click `Next level` — the numbers are on screen for about two seconds and then they are
gone.

Name: ______________________  Started: ____________  Finished: ____________

The two right-hand columns are nandgame's own targets. Yours match, or they do not; that is the
whole verdict, and nobody else has to see it.

## Group 1 — Logic Gates

| # | Level | Your components | Your NAND total | Target components | Target NANDs | `This is optimal!`? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------------|
| 1 | Nand | | | 2 relays | — | ☐ |
| 2 | Invert | | | 1 | 1 | ☐ |
| 3 | And | | | 2 | 2 | ☐ |
| 4 | Or | | | 3 | 3 | ☐ |
| 5 | Xor | | | 3 | 4 | ☐ |

## Group 2 — Arithmetics

| # | Level | Your components | Your NAND total | Target components | Target NANDs | `This is optimal!`? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------------|
| 6 | Half Adder | | | 2 | 5 | ☐ |
| 7 | Full Adder | | | 3 | 9 | ☐ |
| 8 | Multi-bit Adder | | | 2 | 18 | ☐ |
| 9 | Increment | | | 2 | not tracked | ☐ |
| 10 | Subtraction | | | 3 | not tracked | ☐ |
| 11 | Equal to Zero | | | 4 | 10 | ☐ |
| 12 | Less than Zero | | | 0 | not tracked | ☐ |

## Group 3 — Switching

| # | Level | Your components | Your NAND total | Target components | Target NANDs | `This is optimal!`? |
|---|-------|-----------------|-----------------|------------------:|-------------:|---------------------|
| 13 | Selector | | | 4 | 4 | ☐ |
| 14 | Switch | | | 3 | 4 | ☐ |

**Stop here.** Group 4 is the ALU and group 5 is Memory. Both are DD102/DD103 material.

## Tally

```
Levels finished:                                  ____ of 14
Levels where the game said "This is optimal!":    ____ of 14
```

Counts, not scores. There is no mark to reach.

## The full adder, worked out

Fill this in when you get to level 7. It is the point of the lab.

```
Your Half Adder cost                                ____ NAND gates   (target 5)
Your Or cost                                        ____ NAND gates   (target 3)

Two half adders and an Or:      ____ + ____ + ____ = ____ NAND gates   <- your prediction
What the game actually reported:                    ____ NAND gates
The target:                                            9 NAND gates

The gap:                                            ____ gates
```

The gap is two carry inverters (2 gates) plus one Or (3 gates), which together compute
`or(not x, not y)` — and `or(not x, not y)` is one `nand(x, y)`. Five gates become one, so the
saving is four, and $13 - 4 = 9$.

## Four questions

Answer in one sentence each, in your own words, from your own numbers.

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
