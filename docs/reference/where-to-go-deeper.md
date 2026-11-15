# Where to go deeper

If you enjoyed DD101 and want to know what to do next, this page has some suggestions.

**The first thing to do is go on to [DD102](https://uoftasic.com/dd102/).** Everything on this page
is optional, and none of it is a prerequisite for anything. The track runs in order because your
drawing and your truth table are the input to the next course, and they're most useful while
they're still fresh.

The rest of this page is for an evening when you want more and DD102 hasn't started yet. We loaded
every link here on 2026-08-25, and they all worked.

> **Nothing on this page is required, marked or checked.** If you skip all of it, you haven't missed
> anything, because DD101's deliverable is a piece of paper and you already have it.

## More of the same

### The rest of nandgame

[Lab 01](../labs/lab-01-nand-is-enough-overview.md#part-3-open-nandgame-and-build-the-nand) told you to
stop after group 3, but that was only to pace DD101, not a comment on the rest of the game. Group 4
is the Arithmetic Logic Unit, and after it the game has you build memory, a processor, an assembler
and a compiler, which together make a whole working computer, starting from the NAND you made out
of two relays. It's excellent and free, and it's already open in your browser.

There are two things to know before you disappear into it for a week. The first is that this
material is a course of its own here, **DD202, Computer Architecture**, and it will still be there
when you get to it. The second is that nandgame keeps your progress in this browser's local
storage, with no login, so the further you get, the more of your work depends on one browser
profile. Finish each group in a single sitting.

The two short side groups, **Transistor level** and **Functional completeness**, cover DD101
material rather than DD202 material.

nandgame has no way to export a design; the string `verilog` doesn't appear anywhere in its
program. Third-party converters exist, and we tested one against the team toolchain. The design it
produced optimises away to zero cells, because the clock it generates is a simulation-only
oscillator with no connection to the outside world. So nothing you build in nandgame carries into
DD102 as a file.

### nand2tetris

**<https://nand2tetris.github.io/web-ide/chip/>**: it's free and runs in the browser, with no
account and nothing to install.

*The Elements of Computing Systems* is the book nandgame pays homage to, and the nand2tetris web IDE
runs the whole hardware half of the book in a browser tab. You describe a chip in a small HDL, and
a test script drives it and diffs your output against a golden table, so a failure tells you *which row* is wrong rather than
just "wrong".

Its HDL isn't Verilog, so nothing you write there carries into DD102 as text, but the habit of
testing against a table does carry over.

If you only do one thing on this page, do this one, because it's the closest thing DD101 has to a
sequel.

### Sebastian Lague's videos

You watched
[*Exploring How Computers Work*](https://www.youtube.com/watch?v=QZwneRb-zqA) in
[Getting started](../guide/getting-started.md). The rest of that channel builds the same machine over
several videos, at the same pace and in the same visual style.

## Further inside a gate

### Falstad CircuitJS

**<https://www.falstad.com/circuit/circuitjs.html>**

You opened several of its examples in Labs 01 and 02, starting with
[the CMOS NAND](../guide/a-gate-is-four-transistors.md), which shows four transistors with their
voltages and currents animated. The **Circuits** menu has hundreds more, and its
**Logic Families** and **CMOS** sections pick up where that page left off: besides the NAND and
NOR you've seen, they have XOR, transmission gates and flip-flops, all at the transistor level and
all clickable.

CircuitJS is also a way into the **analog track** (AD101 onward), where the wire stops being a 0 or a 1 and
goes back to being a voltage, which [Why only two values?](../guide/why-two-values.md) said it always
was.

## Writing hardware early

### HDLBits

**<https://hdlbits.01xz.net/wiki/Main_Page>**: it's free, and you don't need an account to solve
problems.

HDLBits is a collection of small problems. For each one you write a module, and the site checks it
by simulating your circuit against a reference solution. DD102 points you to it for practice, and
its first sections, *Getting Started*, *Verilog Language* and *Combinational Logic*, are the
same material you've just done by drawing, written as text instead.

DD102 is happy to recommend it for two reasons. The first is that it counts the problems you've
finished and shows no score or percentage. The second is that it was made by Henry Wong, who in his
own words *"spent 7 years as a teaching assistant in digital logic and computer organization
(ECE243, ECE253, and ECE241) during his Ph.D. studies at the University of Toronto"*, and those are
courses many of you are about to take.

You can start HDLBits before DD102, but it's slightly backwards, because the point of DD102 is that
you transcribe *your own drawing* rather than answer somebody else's exercises. If you do both, do
your drawing first.

## Tools we considered and didn't choose

We've written these down so that nobody has to argue about them again, and because the reasons are
useful in their own right.

**Sebastian Lague's Digital Logic Sim.** It's beautiful, and it's the closest of these to DD101 in
spirit: NAND is the only primitive, and every gate is one you built. It isn't in the labs because
it's a 26 MB desktop download with no browser version, which would shut anyone on a locked-down
laptop out of the one course whose point is having no setup. Its author also says on the game's own
store page that *"there's no particular goal to the game"*. That's fine when there's an instructor
in the room, but it leaves a self-paced student with no signal that they've succeeded. If you have
a laptop you control and you enjoyed this course, get it anyway, just not as a substitute for a
lab.

**Turing Complete.** It's a paid game (CDN$23.99 on Steam, with no demo) that covers similar ground
over 18–33 hours. We didn't choose it because it costs money, and because its Verilog export is only
half implemented, with export bugs open since 2024, so you can't take anything you build there
with you. It's fine as a game, but it isn't a course.

**hneemann/Digital and Logisim-Evolution.** Both are better *drawing* tools than CircuitVerse, and
Digital will even generate a testbench from test cases you drew. We rejected both for two reasons.
They're desktop Java installs, and, more importantly, Digital automates the transcription from
diagram to RTL, which is the lesson of DD102. It's the best tool for a job that we shouldn't be
doing for you.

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
