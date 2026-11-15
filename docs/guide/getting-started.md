# Getting started

DD101 runs entirely in browser tabs. There is no Docker image to pull, no program to download, no
account to make, no terminal and no code. If you finished [IC101](https://uoftasic.com/ic101/),
you already have far more than this course needs, and you'll use all of it again in
[DD102](https://uoftasic.com/dd102/).

This page describes the tools, where your work is stored and how to get help. You won't open any
of the tools here; you'll open them yourself when the labs ask you to.

## Watch this video first

[Sebastian Lague, *Exploring How Computers Work*](https://www.youtube.com/watch?v=QZwneRb-zqA),
18 minutes 12 seconds.

Watch it before you read another page, because it is the whole course in fast-forward: a switch,
then a gate, then arithmetic, then something that looks a lot like a computer. You don't need to
follow every step. What you should come away with is one question, *is that really all there
is?*, since the rest of DD101 has you answering it yourself. The video plays on anything,
including a phone.

## The tools

You use three websites and a sheet of paper.

**[nandgame](https://nandgame.com/)** is a puzzle game. Each level asks you to build a component
out of the ones you built before, starting from two **relays** (electrically operated switches).
It checks every solution by running its own test vectors against your diagram, and won't unlock
the next level until they pass. You play it in
[Lab 01](../labs/lab-01-nand-is-enough-overview.md), and it works on a phone.

When you solve a level, nandgame scores you under the diagram: it counts your components and, on
the logic levels, totals your whole circuit back down to NAND gates. Sometimes a working circuit
gets a remark like this:

> (But it is possible to solve using fewer components.)

The remark doesn't mean you failed: the level still gets its ✓ and the next one still unlocks.
It's a comment on elegance, and you're allowed to ignore it, because the green tick is what tells
you that you passed.

**[CircuitVerse](https://circuitverse.org/simulator)** is a drawing and simulation tool for logic
circuits. You don't need an account to draw with it, and you'll use it in Labs 02 to 04. It
refuses to run when the window is taller than it is wide, so you need a laptop, or a tablet held
sideways.

**[Falstad CircuitJS](https://www.falstad.com/circuit/circuitjs.html)** is an analog circuit
simulator. Its built-in examples include a NAND gate with the lid off: four transistors, with the
voltage on every wire shown in colour and any current shown as dots moving along the wires. You
open it in Lab 01.

**Paper** means a notebook, a pencil and your phone's camera. DD101's deliverable is on paper
rather than in a file: a hand-drawn full-adder diagram and a filled-in eight-row truth table,
which you carry into DD102 and type out by hand. The labs also ask you to write down what you
expect before you click, because a prediction you didn't write down first isn't a prediction; you
just end up agreeing with whatever the simulator showed you, after the fact.

## Where your work is stored

nandgame keeps your progress in this browser's local storage, under keys starting with
`NandGame:`. There's no login, so there's no way to move your progress onto another machine, and
a private window, a cleared cache, a different browser or a shared lab computer will all start
you again at level one. Finish a group of levels in one sitting, on your own laptop.

CircuitVerse's Project → Save Offline has the same weakness, because it also writes to this
browser's local storage. Project → Export as file writes a real `.cv` file to your Downloads
folder instead, and that file survives anything the browser does, so you'll export at the end of
every CircuitVerse session.

## CircuitVerse's Export Verilog button

CircuitVerse has Tools → Export Verilog. It looks like exactly what you want, since you could draw
the circuit here, export the code and hand it to DD102. Don't use it, and don't plan around it,
for two reasons, either of which would be enough on its own:

1. It is known to be wrong on the circuits this course builds. CircuitVerse issue
   [#5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328), filed 2025-01-17 and still
   open, is a hierarchy bug: a sub-circuit can come out un-instantiated, with expressions like
   `B ^ B` where `A ^ B` belongs. The bug triggers when you edit a sub-circuit's layout after
   wiring it into a parent, and that's the position you're in from Lab 04 on, once your Lab 03
   half adder is wired into the full adder. You'd get a wrong netlist with no warning, and you'd
   probably blame yourself for it.
2. Transcribing the diagram is what DD102 is for. That course is built around typing your own
   diagram out, port by port, so a button that does it for you skips the lesson.

You'll meet the same situation again in DD102 and DD103, where a tool sits right there and looks
official but is wrong for your case, and there's no warning label on it.

## Checking your work

There are no exams, no grades and nobody marking anything. Instead, two things check your work:

- nandgame's own verifier, which runs test vectors against the diagram you drew and won't unlock
  the next level until every one passes. That is a testbench, and in Lab 03 you'll attach one of
  your own to a CircuitVerse circuit.
- Your truth table. In the CircuitVerse labs you toggle every input combination, write down what
  the circuit does in each row, and then type your rows into a checker page that compares them
  with the right answers. When row 6 disagrees, the bug is in one of two places, your circuit or
  your row, and working out which is the skill you're learning.

## Getting help

The course is self-paced, but you aren't on your own: ask in the
[team Discord](https://discord.gg/hrJnP5UsGz) (<https://discord.gg/hrJnP5UsGz>). It's the same
server for every course in the track, so DD102, DD103 and DD104 questions go there too, and it's
worth joining now even if today goes perfectly.

Four things are worth knowing before you ask:

- No question is too basic. You're days into a field that took the rest of us years, and most of
  what looks like your own mistake is really a tool being unhelpful. Nobody on that server got
  where they are without asking.
- Quote the exact words on the screen, and paste the text rather than a summary of it.
  `Please switch to the landscape mode and refresh to access the simulator` gets answered in one
  message, while "the simulator won't load" takes ten. If the message is a picture rather than
  text, post a screenshot.
- Say what you clicked and what you expected to happen instead, and name the page and the level
  or lab number. We can answer "nandgame says my adder is 12 nand gates but the page said 9", but
  we can't answer "It doesn't work".
- When a tool prints several messages, read the first one, because everything below it is usually
  fallout from it, and quote from the top as well. In DD102 and DD103 one mistake can produce a
  screen and a half of red, so the habit matters even more later on.

Most important of all: **if a page here says you'll see something and you see something else,
that is a bug in the course, not in you**, and we'd like you to report it. Every number and every
quoted message on these pages came from someone running it, so a mismatch means something has
drifted (a site redesigned a menu, a tool renamed a button), and we want to know. Reporting it in
the Discord also helps everyone who comes after you.

[The gates on one card](../reference/the-gates.md) and [Binary and hex](../reference/binary-and-hex.md)
answer a lot of common questions.

Next: [Why only two values?](../guide/why-two-values.md), which asks how a machine that can only tell
two things apart manages to do anything at all, and answers it in volts from a real SKY130
inverter.
