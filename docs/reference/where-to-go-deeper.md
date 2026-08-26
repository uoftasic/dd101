# Where to go deeper

**Question this page answers:** *I liked this. What now?*

Two honest answers, and you should hear the first one before the second.

**The first answer is: go to [DD102](https://uoftasic.com/dd102/).** Everything on this page is
optional and none of it is a prerequisite for anything. The track was built in order for a
reason — your drawing and your truth table are the input to the next course, and they are most
useful while they are still fresh.

**The second answer is this page**, for the evening when you want more and DD102 has not started
yet. Every link here was loaded on 2026-08-25 and answered.

> **Nothing on this page is required, marked, or checked.** If you skip all of it you have missed
> nothing. DD101's actual deliverable is a piece of paper, and you already have it.

## If you want more of the same feeling

### Keep playing nandgame — but know where you are

[Getting started](guide/getting-started.md#where-to-stop-in-nandgame) told you to stop after
chapter 3, and that advice was about *pacing DD101*, not about the game. Chapter 4 is the
Arithmetic Logic Unit, and past it the game builds memory, a processor, an assembler and a
compiler — an entire working computer, from the NAND you made out of two relays.

It is genuinely excellent and it is free and it is in the tab you already have open.

**Two things to know before you disappear into it for a week.** First, that material *is* a
course here — it is **DD202 — Computer Architecture**, and it will still exist. Second, nandgame
keeps your progress in this browser's local storage with no login, so the further you get, the
more you have riding on one browser profile. Finish chapters in single sittings.

The two short side chapters — **Transistor level** and **Functional completeness** — are DD101
material rather than DD202 material, and [Lab 02](labs/lab-02-gates-from-one-gate-overview.md) already
sends you to them.

### nand2tetris

**<https://nand2tetris.github.io/web-ide/chip/>** — free, in the browser, no account, no install.

*The Elements of Computing Systems* is the book that nandgame is an homage to, and its web IDE
runs the whole hardware half in a tab. You describe a chip in a small HDL, and a test script
drives it and diffs your output against a golden table — so a failure tells you *which row* is
wrong rather than just "wrong".

**What it is not:** its HDL is not Verilog, and nothing you write there transfers into DD102 as
text. What transfers is the habit, which is the valuable part anyway.

If you only do one thing on this page, do this one. It is the closest thing to a sequel to DD101
that exists.

### Sebastian Lague's playlist

You already watched
[*Exploring How Computers Work*](https://www.youtube.com/watch?v=QZwneRb-zqA) in
[Getting started](guide/getting-started.md). The rest of that channel builds the same machine
over several videos, at the same pace and with the same visual style.

## If you want to look further inside a gate

### Falstad CircuitJS

**<https://www.falstad.com/circuit/circuitjs.html>**

You opened one circuit in it —
[the CMOS NAND](guide/a-gate-is-four-transistors.md), four transistors with animated charge. The
full simulator has a **Circuits** menu with hundreds more, and the **Logic Families** and **CMOS**
sections are the direct continuation of that page: NOR, XOR, transmission gates, flip-flops, all
at the transistor level, all clickable.

This is also the on-ramp to the **analog track** (AD101 onward), where the wire stops being a 0 or
a 1 and goes back to being a voltage — the thing
[Why only two values?](guide/why-two-values.md) said was the honest picture all along.

## If you want to write hardware early

### HDLBits

**<https://hdlbits.01xz.net/wiki/Main_Page>** — free, no account needed to solve problems.

Small problems; you write a module and the site checks it by simulating your circuit against a
reference solution. It is the drill deck DD102 points at, and its first sections — *Getting
Started*, *Verilog Language*, *Combinational Logic* — are exactly the material you have just
done by drawing, said in text.

Two reasons DD102 is willing to point at it. It counts **problems finished** and shows no score
and no percentage anywhere. And it was made by **Henry Wong**, who in his own words *"spent 7
years as a teaching assistant in digital logic and computer organization (ECE243, ECE253, and
ECE241) during his Ph.D. studies at the University of Toronto"* — courses many of you are walking
into.

**Going here before DD102 is allowed and slightly backwards.** DD102's whole point is that you
transcribe *your own drawing* rather than answer somebody's exercises. If you do both, do your
drawing first.

## The ones we looked at and did not pick

Documented so nobody has to re-litigate them, and because knowing *why* a good tool was not chosen
is worth more than the tool.

**Sebastian Lague's Digital Logic Sim.** Beautiful, and the closest thing in spirit to what DD101
is about — NAND is the only primitive, and every gate is one you built. It is not on the critical
path because it is a **26 MB desktop download** with no browser build that has ever existed, which
excludes anybody on a locked-down laptop from the one module whose entire point is having no
barrier. And its author says on his own store page that *"there's no particular goal to the
game"* — which is fine with an instructor in the room and gives a self-paced student no signal at
all that they succeeded.

**If you have a laptop you control and you enjoyed this course, get it anyway.** It is lovely.
Just never as a substitute for a lab.

**Turing Complete.** A paid game (CDN$23.99 on Steam, no demo) covering similar ground over 18–33
hours. Not chosen: it costs money, and its Verilog export is only half implemented with export
bugs open since 2024, so nothing you build there travels. Fine as a game. Not a course.

**hneemann/Digital and Logisim-Evolution.** Both are better *drawing* tools than CircuitVerse, and
Digital will even generate a testbench from test cases you drew. Both were rejected for the same
two reasons: they are desktop Java installs, and — the more important one — **Digital automates
the diagram → RTL transcription**, which is the entire lesson of DD102. It is the best possible
tool for a job we should not do for you.

## What actually comes next

| Course | What it is |
|---|---|
| **[DD102](https://uoftasic.com/dd102/)** | Your drawing, transcribed into SystemVerilog, proven on all 512 inputs of a 4-bit adder, and landed on a real FPGA |
| **DD103** | The same file, taken to actual silicon: standard cells, area in µm², and a GDSII |
| **DD104** | Pre-silicon verification — finding bugs in somebody else's design |
| **DD202** | Computer architecture, which is where nandgame chapters 4 and up belong |

And if the *voltage* half of [Why only two values?](guide/why-two-values.md) was the part that
caught you rather than the logic, the analog track starts at **AD101** and never throws the
voltage away.

---

**Bring the paper.** Whatever you do this week, the hand-drawn full adder and the eight rows in
your handwriting are what [DD102](https://uoftasic.com/dd102/) opens with — see
[Your drawing is a specification](guide/your-drawing-is-a-specification.md).

Questions about any of this, or a recommendation of your own? The
[team Discord](https://discord.gg/hrJnP5UsGz).

Related: [The gates, on one card](reference/the-gates.md) ·
[Binary and hex without tears](reference/binary-and-hex.md) ·
[When CircuitVerse misbehaves](reference/circuitverse-survival-guide.md)
