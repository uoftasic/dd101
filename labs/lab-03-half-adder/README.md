# Lab 03 — The half adder

Writeup: [`docs/labs/lab-03-half-adder-overview.md`](../../docs/labs/lab-03-half-adder-overview.md)

Browser work, in [CircuitVerse](https://circuitverse.org/simulator).

## What's here

| File | What it is |
|---|---|
| [`check.html`](check.html) | **The grader.** Double-click it. Two tables — your Xor subcircuit, and the half adder. |
| [`worksheet-half-adder.md`](worksheet-half-adder.md) | Printable version of both tables. |

## How to run it

```
1. Circuit -> New Circuit +   ->  name it  xor4   ->  draw your four-Nand-Gate Xor in it
2. Circuit -> Insert SubCircuit  ->  xor4   ->  it becomes one block with pins a, b, out
3. New circuit  half_adder :  xor4 for sum, an And for carry
4. Toggle all four input combinations, write both outputs down
5. Double-click check.html and type them in
```

## The verdict

```
Tables finished: 2 of 2.
```

A wrong row comes back with the arithmetic attached:

```
FAIL — 1 row disagrees, 0 still blank.
  * row 4 (a=1 b=1): you wrote sum=1; the reference says sum=0.  1 + 1 = 2, which is 10 in binary: carry=1, sum=0.
```

## Reference numbers

```
a  b   carry sum    read "carry sum" as binary
0  0     0    0     00 = 0
0  1     0    1     01 = 1
1  0     0    1     01 = 1
1  1     1    0     10 = 2
```

Half adder cost: **5** Nand Gates, not 6. Xor (4) plus And (2) is 6, but the Nand at the front
of the And is the same gate as the Nand at the front of the Xor — you were paying for
$\overline{a \cdot b}$ twice. The writeup works it through.

## A message you will probably see

```
Looks like there are no other circuits which doesn't have this circuit as a dependency. Create a new one!
```

CircuitVerse's own sentence, in the **Insert SubCircuit** dialog. It means there is nothing
eligible to insert — usually because you drew the Xor in the same circuit you are trying to
insert it into. A circuit cannot contain itself.

## What you carry forward

A saved `half_adder` subcircuit with pins labelled `a`, `b`, `carry`, `sum`. Lab 04 inserts two
copies of it. Export it to a `.cv` file, not just to browser storage.

## Regenerating `check.html`

```bash
python3 scripts/build-truth-table-checkers.py
```
