# DD101 Lab 03: half adder worksheet

Fill this in from your own circuit by toggling its inputs, then type the tables into
[`check.html`](check.html). The lab writeup is
[`docs/labs/lab-03-half-adder-overview.md`](../../docs/labs/lab-03-half-adder-overview.md).

Name: ______________________  Date: ____________

## 1. Your Xor subcircuit

Check it still works before you build anything on top of it.

| a | b | out |
|---|---|-----|
| 0 | 0 | |
| 0 | 1 | |
| 1 | 0 | |
| 1 | 1 | |

Pins labelled: ☐ `a`  ☐ `b`  ☐ `out`

## 2. Predict the gate count

```
Your Xor cost                        ____ Nand Gates   (Lab 02 target 4)
Your And cost                        ____ Nand Gates   (Lab 02 target 2)

Prediction for the half adder:       ____ Nand Gates
Lab 01's target for Half Adder:         5 Nand Gates

The gap:                             ____ gate(s)
```

Where does the gap come from? (One sentence, with the words "already" and "twice" in it.)

______________________________________________________________________

## 3. The half adder

| a | b | carry | sum | read `carry sum` as binary | which is |
|---|---|-------|-----|----------------------------|----------|
| 0 | 0 | | | | |
| 0 | 1 | | | | |
| 1 | 0 | | | | |
| 1 | 1 | | | | |

Write out what the last row means:

`1 + 1 = ____`, which in binary is `____`, so carry is `____` and sum is `____`.

## Tally

```
Tables finished in check.html:   ____ of 2
CircuitVerse Tests Passed:       ____ of 4
```

## Saved

- ☐ Circuit named `xor4`, pins `a` `b` `out`
- ☐ Circuit named `half_adder`, pins `a` `b` `carry` `sum`
- ☐ **Project → Export as file** → a `.cv` on my own disk

## Four questions

1. Which output is Xor, which is And, and why?

   ______________________________________________________________________

2. What does the `1` in the carry column mean? (Use the word "two".)

   ______________________________________________________________________

3. Why is the half adder 5 Nand Gates and not 6?

   ______________________________________________________________________

4. What has to be true about two circuits before one can be a subcircuit of the other?

   ______________________________________________________________________
