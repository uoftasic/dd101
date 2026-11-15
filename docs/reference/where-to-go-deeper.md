# Where to go deeper

You liked this. What now?

**First, go to [DD102](https://uoftasic.com/dd102/).** Everything on this page is optional and none
of it is a prerequisite for anything. The track runs in order for a reason: your drawing and your
truth table are the input to the next course, and they're most useful while they're fresh.

The rest of this page is for an evening when you want more and DD102 hasn't started yet. Every link
here was loaded on 2026-08-25 and worked.

> **Nothing on this page is required, marked or checked.** If you skip all of it you've missed
> nothing. DD101's deliverable is a piece of paper, and you already have it.

## More of the same

### The rest of nandgame

[Lab 01](../labs/lab-01-nand-is-enough-overview.md#part-3-open-nandgame-and-build-the-nand) told you to
stop after group 3, and that was about pacing DD101, not about the game. Group 4 is the Arithmetic
Logic Unit, and past it the game builds memory, a processor, an assembler and a compiler: a whole
working computer, from the NAND you made out of two relays. It's excellent, free, and already open
in your browser.

Two things to know before you disappear into it for a week. First, that material is a course here:
**DD202, Computer Architecture**, and it will still be there. Second, nandgame keeps your progress in
this browser's local storage with no login, so the further you get, the more depends on one browser
profile. Finish groups in single sittings.

The two short side groups, **Transistor level** and **Functional completeness**, are DD101 material
rather than DD202 material.

nandgame has no export: the string `verilog` appears nowhere in its program. Third-party converters
exist; one was tested against the team toolchain, and the design it produced optimises away to zero
cells, because the clock it generates is a simulation-only oscillator with no connection to the
outside world. Nothing you build in nandgame carries into DD102 as a file.

### nand2tetris

**<https://nand2tetris.github.io/web-ide/chip/>**: free, in the browser, no account, no install.

*The Elements of Computing Systems* is the book nandgame pays homage to, and its web IDE runs the
whole hardware half in a tab. You describe a chip in a small HDL, and a test script drives it and
diffs your output against a golden table, so a failure tells you *which row* is wrong rather than
just "wrong".

Its HDL is not Verilog, and nothing you write there carries into DD102 as text. What carries over is
the habit of testing against a table.

If you only do one thing on this page, do this one. It's the closest thing to a sequel to DD101.

### Sebastian Lague's videos

You watched
[*Exploring How Computers Work*](https://www.youtube.com/watch?v=QZwneRb-zqA) in
[Getting started](../guide/getting-started.md). The rest of that channel builds the same machine over
several videos, at the same pace and in the same visual style.

## Further inside a gate

### Falstad CircuitJS

**<https://www.falstad.com/circuit/circuitjs.html>**

You opened several of its examples in Labs 01 and 02, starting with
[the CMOS NAND](../guide/a-gate-is-four-transistors.md): four transistors with animated charge. The
**Circuits** menu has hundreds more, and the **Logic Families** and **CMOS** sections continue from
that page: NOR, XOR, transmission gates, flip-flops, all at the transistor level, all clickable.

It's also a way into the **analog track** (AD101 onward), where the wire stops being a 0 or a 1 and
goes back to being a voltage, which [Why only two values?](../guide/why-two-values.md) said it always
was.

## Writing hardware early

### HDLBits

**<https://hdlbits.01xz.net/wiki/Main_Page>**: free, no account needed to solve problems.

Small problems: you write a module and the site checks it by simulating your circuit against a
reference solution. DD102 points at it for practice, and its first sections, *Getting Started*,
*Verilog Language* and *Combinational Logic*, are the material you've just done by drawing, written
as text.

DD102 is happy to recommend it, for two reasons. It counts **problems finished** and shows no score and no
percentage. And it was made by **Henry Wong**, who in his own words *"spent 7 years as a teaching
assistant in digital logic and computer organization (ECE243, ECE253, and ECE241) during his Ph.D.
studies at the University of Toronto"*, courses many of you are about to take.

Starting HDLBits before DD102 is allowed but slightly backwards. DD102's point is that you
transcribe *your own drawing* rather than answer somebody else's exercises. If you do both, do your
drawing first.

## Tools we considered and didn't choose

These are documented so nobody has to argue about them again, and because the reasons are useful in
themselves.

**Sebastian Lague's Digital Logic Sim.** Beautiful, and the closest in spirit to DD101: NAND is the
only primitive, and every gate is one you built. It isn't in the labs because it's a **26 MB desktop
download** with no browser version, which would exclude anyone on a locked-down laptop from the one
course whose point is having no setup. And its author says on his own store page that *"there's no
particular goal to the game"*, which is fine with an instructor in the room and gives a self-paced
student no signal that they've succeeded. If you have a laptop you control and you enjoyed this
course, get it anyway. Just not as a substitute for a lab.

**Turing Complete.** A paid game (CDN$23.99 on Steam, no demo) covering similar ground over 18–33
hours. Not chosen because it costs money, and its Verilog export is only half implemented, with
export bugs open since 2024, so nothing you build there travels. Fine as a game; not a course.

**hneemann/Digital and Logisim-Evolution.** Both are better *drawing* tools than CircuitVerse, and
Digital will even generate a testbench from test cases you drew. Both were rejected for two reasons:
they're desktop Java installs, and, more importantly, **Digital automates the diagram → RTL
transcription**, which is the lesson of DD102. It's the best tool for a job we shouldn't do for you.

## What comes next

| Course | What it is |
|---|---|
| **[DD102](https://uoftasic.com/dd102/)** | Your drawing, transcribed into SystemVerilog, proven on all 512 inputs of a 4-bit adder, and run on a real FPGA |
| **DD103** | The same file taken to silicon: standard cells, area in µm², and a GDSII |
| **DD104** | Pre-silicon verification: finding bugs in somebody else's design |
| **DD202** | Computer architecture, where nandgame's groups 4 and up belong |

If the *voltage* half of [Why only two values?](../guide/why-two-values.md) caught your interest more
than the logic, the analog track starts at **AD101**.

---

Whatever you do this week, bring the paper: the hand-drawn full adder and the eight rows in your
handwriting are what [DD102](https://uoftasic.com/dd102/) opens with. See
[Your drawing as a specification](../guide/your-drawing-is-a-specification.md).

Questions about any of this, or a recommendation of your own? Post in the
[team Discord](https://discord.gg/hrJnP5UsGz).

Related: [The gates on one card](../reference/the-gates.md) ·
[Binary and hex](../reference/binary-and-hex.md) ·
[CircuitVerse troubleshooting](../reference/circuitverse-survival-guide.md)
