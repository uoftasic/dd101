# Getting started

DD101 runs entirely in browser tabs. There is no Docker image to pull, no program to download, no
account to make, no terminal and no code. If you finished [IC101](https://uoftasic.com/ic101/),
you already have far more than this course needs, and you'll use all of it again in
[DD102](https://uoftasic.com/dd102/).

This page describes the tools, where your work is stored, and how to get help. You open the tools
yourself in the labs.

## Watch this video first

[Sebastian Lague, *Exploring How Computers Work*](https://www.youtube.com/watch?v=QZwneRb-zqA),
18 minutes 12 seconds.

Watch it before you read another page. It is the whole course in fast-forward: a switch, then a
gate, then arithmetic, then something that looks a lot like a computer. You don't need to follow
every step. Come away with one question, *is that really all there is?*, because the rest of DD101
is you answering it yourself. It plays on anything, including a phone.

## The tools

You use three websites and a sheet of paper.

**[nandgame](https://nandgame.com/)** is a puzzle game. Each level asks you to build a component
out of the ones you built before, starting from two **relays** (electrically operated switches).
It checks every solution by running its own test vectors against your diagram, and won't unlock
the next level until they pass. You play it in
[Lab 01](labs/lab-01-nand-is-enough-overview.md). It works on a phone.

When you solve a level, nandgame scores you under the diagram: it counts your components and, on
the logic levels, totals your whole circuit back down to NAND gates. Sometimes a working circuit
gets a remark like this:

> (But it is possible to solve using fewer components.)

That is not a failure. The level still gets its ✓ and the next one still unlocks. The remark is
about elegance, and you're allowed to ignore it. A green tick means you passed.

**[CircuitVerse](https://circuitverse.org/simulator)** is a drawing and simulation tool for logic
circuits. You need no account to draw. You use it in Labs 02 to 04. It refuses to run when the
window is taller than it is wide, so it needs a laptop or a tablet held sideways.

**[Falstad CircuitJS](https://www.falstad.com/circuit/circuitjs.html)** is an analog circuit
simulator. Its built-in examples include a NAND gate with the lid off: four transistors, with
animated charge moving through the wires. You open it in Lab 01.

**Paper.** A notebook, a pencil and your phone's camera. DD101's deliverable is not a file. It is
a hand-drawn full-adder diagram and a filled-in eight-row truth table, on paper, which you carry
into DD102 and type out by hand. Every drawing lab starts with you writing a table down before you
touch the simulator. A table you didn't write down first isn't a prediction; you just agree with
it after the fact.

## Where your work is stored

nandgame keeps your progress in this browser's local storage, under keys starting with
`NandGame:`. There is no login, so there's no way to pull it onto another machine. A private
window, a cleared cache, a different browser or a shared lab computer all start you at level one.
Finish a group of levels in one sitting, on your own laptop.

CircuitVerse's **Project → Save Offline** has the same weakness: it writes to this browser's local
storage. **Project → Export as file** writes a real `.cv` file to your Downloads folder, and that
file survives anything the browser does. You'll export at the end of every CircuitVerse session.

## CircuitVerse's Export Verilog button

CircuitVerse has **Tools → Export Verilog**. It looks like exactly what you want: draw the circuit
here, export the code, hand it to DD102. Don't use it, and don't plan around it. There are two
reasons, and either one is enough:

1. **It is known to be wrong on the circuits this course builds.** CircuitVerse issue
   [#5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328), filed 2025-01-17 and still
   open, is a hierarchy bug: a sub-circuit can come out un-instantiated, with expressions like
   `B ^ B` where `A ^ B` belongs. It triggers when you edit a sub-circuit's layout after wiring it
   into a parent, which is the Lab 03 → Lab 04 workflow. You'd get a silently wrong netlist and
   probably blame yourself.
2. **The transcription is DD102.** Typing your own diagram out, port by port, is the lesson that
   course is built around. A button that skips it skips the lesson.

You'll meet this situation again in DD103 and DD104: a tool that sits right there, looks
official, and is wrong for your case, with no warning label on it.

## Checking your work

There are no exams, no grades and nobody marking anything. Two things check you instead:

- **nandgame's own verifier.** It runs test vectors against the diagram you drew and won't unlock
  the next level until every one passes. That is a testbench; DD104 will give it its name.
- **Your truth table.** In the CircuitVerse labs you write the table first, then toggle every
  input combination and check the circuit against your own rows. When row 6 disagrees, the bug is
  in one of two places, and finding out which is the skill.

The CircuitVerse labs also give you a checker page that compares your rows with the right
answers.

## Getting help

The course is self-paced, but you aren't on your own. Ask in the
[team Discord](https://discord.gg/hrJnP5UsGz) (<https://discord.gg/hrJnP5UsGz>). It's the same
server for every course in the track, and DD102, DD103 and DD104 questions go there too, so join
now even if today goes perfectly.

Four things make an answer arrive faster:

- **No question is too basic.** You are days into a field that took the rest of us years, and
  most of what looks like your mistake is a tool being unhelpful. Nobody on that server got there
  without asking.
- **Quote the exact words on the screen.** Paste the text, not a summary.
  `Please switch to the landscape mode and refresh to access the simulator` gets answered in one
  message; "the simulator won't load" takes ten. If the message is a picture rather than text,
  post a screenshot.
- **Say what you clicked, and what you expected instead.** "nandgame says my adder is 12 nand
  gates but the page said 9" is answerable. "It doesn't work" is not. Name the page and the level
  or lab number.
- **When a tool prints several messages, the first one is the one to read.** Everything below it
  is usually fallout from the first. Read from the top and quote from the top. In DD102 and DD103
  one mistake can produce a screen and a half of red, so this habit matters more later.

Most important: **if a page here says you'll see something and you see something else, that is a
bug in the course, not in you.** Report it. Every number and every quoted message on these pages
came from someone running it, so a mismatch means something drifted (a site redesigned a menu, a
tool renamed a button) and we want to know. Saying so in the Discord helps everyone after you.

[The gates on one card](reference/the-gates.md) and [Binary and hex](reference/binary-and-hex.md)
answer a lot of common questions.

Next: [Why only two values?](guide/why-two-values.md), which asks how a machine that can only tell
two things apart manages to do anything at all, and answers it in volts from a real SKY130
inverter.
