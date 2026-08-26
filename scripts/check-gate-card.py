#!/usr/bin/env python3
"""Check every claim printed on docs/reference/the-gates.md.

Two independent checks, no dependencies beyond the Python standard library:

  1. Each NAND construction printed on the card is simulated on all four
     input combinations and compared against the gate it claims to be.
  2. The minimum NAND-gate count for each of the seven gates is re-derived
     by exhaustive search over every NAND circuit up to six gates.

Run it with:  python3 scripts/check-gate-card.py

Add --break to mis-wire one gate on purpose and read the FAIL it produces:

              python3 scripts/check-gate-card.py --break
"""

import sys
from itertools import product

ROWS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def nd(x, y):
    """One NAND gate."""
    return 1 - (x & y)


# --- the constructions exactly as the card prints them ----------------------

def c_not(a, b):
    n1 = nd(a, a)
    return n1


def c_nand(a, b):
    return nd(a, b)


def c_and(a, b):
    n1 = nd(a, b)
    return nd(n1, n1)


def c_or(a, b):
    n1 = nd(a, a)
    n2 = nd(b, b)
    return nd(n1, n2)


def c_nor(a, b):
    n1 = nd(a, a)
    n2 = nd(b, b)
    n3 = nd(n1, n2)
    return nd(n3, n3)


def c_xor(a, b):
    n1 = nd(a, b)
    n2 = nd(a, n1)
    n3 = nd(b, n1)
    return nd(n2, n3)


def c_xnor(a, b):
    n1 = nd(a, b)
    n2 = nd(a, n1)
    n3 = nd(b, n1)
    n4 = nd(n2, n3)
    return nd(n4, n4)


# name, construction, what it should be, gate count printed on the card
CARD = [
    ("NOT",  c_not,  lambda a, b: 1 - a,         1),
    ("NAND", c_nand, lambda a, b: 1 - (a & b),   1),
    ("AND",  c_and,  lambda a, b: a & b,         2),
    ("OR",   c_or,   lambda a, b: a | b,         3),
    ("NOR",  c_nor,  lambda a, b: 1 - (a | b),   4),
    ("XOR",  c_xor,  lambda a, b: a ^ b,         4),
    ("XNOR", c_xnor, lambda a, b: 1 - (a ^ b),   5),
]


def c_xor_miswired(a, b):
    """XOR with one wire moved: n3 takes b twice instead of b and n1.

    This is the mistake people actually make when copying the four-gate XOR
    off the card, and it goes wrong on exactly one row.
    """
    n1 = nd(a, b)
    n2 = nd(a, n1)
    n3 = nd(b, b)
    return nd(n2, n3)


def truth_table(fn):
    """A function of two bits as a 4-bit integer, one bit per row of ROWS."""
    v = 0
    for i, (a, b) in enumerate(ROWS):
        if fn(a, b):
            v |= 1 << i
    return v


def minimum_nand_counts():
    """Exhaustive search: fewest NAND gates that reach each function of a, b."""
    A = truth_table(lambda a, b: a)
    B = truth_table(lambda a, b: b)
    best = {A: 0, B: 0}
    frontier = [frozenset([A, B])]
    seen = set(frontier)
    for depth in range(1, 7):
        nxt = []
        for sig in frontier:
            for x, y in product(sig, repeat=2):
                n = (~(x & y)) & 0xF
                if n in sig:
                    continue
                best.setdefault(n, depth)
                new = frozenset(sig | {n})
                if new not in seen:
                    seen.add(new)
                    nxt.append(new)
        frontier = nxt
        if len(best) == 16:
            break
    return best


def main():
    failures = 0
    card = list(CARD)

    if "--break" in sys.argv[1:]:
        card = [(n, c_xor_miswired if n == "XOR" else f, w, g)
                for (n, f, w, g) in card]
        print("--break: the XOR construction has been mis-wired on purpose.")
        print()

    print("1. every construction on the card, on all four rows")
    for name, built, want, _ in card:
        got = [built(a, b) for a, b in ROWS]
        exp = [want(a, b) for a, b in ROWS]
        ok = got == exp
        failures += 0 if ok else 1
        print("   {:5s} {}   want {}   {}".format(
            name, got, exp, "ok" if ok else "MISMATCH"))

    print()
    print("2. fewest NAND gates possible, by exhaustive search")
    best = minimum_nand_counts()
    for name, _, want, claimed in card:
        found = best[truth_table(want)]
        ok = found == claimed
        failures += 0 if ok else 1
        print("   {:5s} card says {}, search says {}   {}".format(
            name, claimed, found, "ok" if ok else "MISMATCH"))

    print()
    if failures == 0:
        print("PASS  all 7 constructions correct, all 7 gate counts minimal")
        return 0
    print("FAIL  {} claim(s) on the card do not hold".format(failures))
    print()
    print("Read the row that disagrees, not the word FAIL. The four rows are")
    print("(a,b) = 0,0 / 0,1 / 1,0 / 1,1 in that order, so a single wrong")
    print("value in the last position means the circuit only differs from")
    print("the one you wanted when BOTH inputs are 1 -- which is the one row")
    print("that tells XOR apart from OR.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
