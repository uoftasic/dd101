# Lab 01 — Nand is enough

Writeup: [`docs/labs/lab-01-nand-is-enough-overview.md`](../../docs/labs/lab-01-nand-is-enough-overview.md)

This lab runs at [nandgame.com](https://nandgame.com/). Nothing here installs and nothing here
executes — DD101 is browser work, so the "package" is a worksheet plus the reference numbers
the game will judge you against.

## What's here

| File | What it is |
|---|---|
| [`worksheet-nand-budget.md`](worksheet-nand-budget.md) | Printable. One row per level, fourteen rows. Fill it in as you go. |

## How to run it

1. Open <https://nandgame.com/>. No account, no download.
2. Click the **Levels** tab to see the *Computer* track's six groups.
3. Solve groups **1 Logic Gates**, **2 Arithmetics** and **3 Switching**, in order. Fourteen
   levels.
4. **Stop after `Switch`.** Group 4 (Arithmetic Logic Unit) and group 5 (Memory) are clocked
   and 16-bit; DD102 and DD103 do them properly. The writeup explains why in full.

## The verdict

nandgame is the grader. Every level runs your diagram against a fixed set of input
combinations and refuses to unlock the next level until all of them pass.

- Wrong: `Level is not correct.` / `The current diagram does not comply with the specification.`
- Right: `Level successfully completed!`, plus a ✓ in the **Levels** list.

The completion dialog also prints `N components used.` and `M nand gates in total.` and then
one of exactly three sentences. `This is optimal!` is the one you want.

## Reference numbers

Taken from nandgame's own level data (bundle served 2026-07-27), not from us.

```
#   group          level              fewest components   fewest NAND gates
1   Logic Gates    Nand                   2 relays        (you are building it)
2                  Invert                        1                 1
3                  And                           2                 2
4                  Or                            3                 3
5                  Xor                           3                 4
6   Arithmetics    Half Adder                    2                 5
7                  Full Adder                    3                 9
8                  Multi-bit Adder               2                18
9                  Increment                     2         not tracked
10                 Subtraction                   3         not tracked
11                 Equal to Zero                 4                10
12                 Less than Zero                0         not tracked
13  Switching      Selector                      4                 4
14                 Switch                        3                 4
```

Two of these are worth knowing before you meet them:

- **Full Adder.** Two half adders and an OR is **3 components and 13 NAND gates** — the fewest
  components, but four gates over the best known. The dialog will tell you so, verbatim:
  `This uses the fewest possible components. (But it is possible to solve with a lower total of nand-gates.)`
  The writeup accounts for all four.
- **Less than Zero** is solved with **zero** components. That is not a bug; the answer is a
  wire.

## Where your progress lives

`localStorage`, in this browser, under keys beginning `NandGame:Levels`. Same browser, same
profile, not a private window. There is no account.

## What you carry forward

Your filled-in budget sheet. Nothing digital leaves nandgame — the string `verilog` does not
appear anywhere in its program. The artifact that reaches DD102 is produced in
[Lab 04](../../docs/labs/lab-04-full-adder-overview.md), on paper, on purpose.
