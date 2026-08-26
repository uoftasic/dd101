# Getting started

**Question this page answers:** *What do I have to install before I can start?*

Nothing.

That is not a figure of speech. DD101 runs entirely in browser tabs. There is no Docker image
to pull, no program to download, no account to make, no terminal, and no line of code. If you
finished [IC101](https://uoftasic.com/ic101/) you already have far more than this course needs
— and you will need all of it again in [DD102](https://uoftasic.com/dd102/), so it was not
wasted.

This page opens four tabs, tells you what each one should look like when it is working, and
warns you about the two ways students lose their work.

## 1. Watch the video first

**[Sebastian Lague — *Exploring How Computers Work*](https://www.youtube.com/watch?v=QZwneRb-zqA)**
— 18 minutes and 12 seconds.

Watch it before you read another page. It is the whole course in fast-forward: a switch, then
a gate, then arithmetic, then something that looks alarmingly like a computer. You are not
expected to follow every step. You are expected to come away with one question — *wait, is
that really all there is?* — because the rest of DD101 is you answering it with your own hands.

It plays on anything, including a phone. So does nandgame. The drawing labs, from Lab 02 on,
do not — see step 3.

## 2. Open nandgame

**<https://nandgame.com/>** — no account, no download, ~856 KB of JavaScript.

Click into the first mission, **Nand**. You get a toolbox of components and a blue work area,
and a task that is *not* about logic yet — it is about wiring two **relays**, which are
electrically operated switches, so that the output goes low only when both inputs are high.

Solve it and nandgame scores you under the diagram: it counts your components, and on the
logic missions it also totals your whole circuit back down to nand gates. Two relays is the
minimum here, and it will tell you so, in these words:

> This is the simplest possible solution!

**Name this before it scares you.** On a later mission a perfectly working circuit can instead
be greeted with:

> (But it is possible to solve using fewer components.)

That is **not a failure.** The mission still turns green and the next one still unlocks. What
decides whether you passed is nandgame running its own test vectors against your diagram —
nothing else. That parenthesis is a remark about elegance, and you are allowed to ignore it.
**Reflex check: green tick = passed. Everything else on that panel is commentary.**

### Where your nandgame progress lives

In this browser, under storage keys starting with `NandGame:`. There is **no login**, so there
is no way to pull it back onto another machine. A private window, a cleared cache, a different
browser, or a shared lab computer all start you at mission one.

Finish a chapter in one sitting, on your own laptop, and you will never think about this again.

## 3. Open CircuitVerse

**<https://circuitverse.org/simulator>** — no account needed to draw.

You should get a canvas with a **Circuit Elements** panel on the left and four menus across the
top: **Project**, **Circuit**, **Tools**, **Help**.

If instead you get this —

```
Please switch to the landscape mode and refresh to access the simulator
```

— your window is taller than it is wide. That is CircuitVerse deliberately refusing to run,
not a crash. Turn the tablet sideways, or use a laptop.

### The two-second habit that saves your Lab 04

**Project → Save Offline** writes to this browser's local storage. Same fragility as nandgame,
same three ways to lose it.

**Project → Export as file** writes a real file to your Downloads folder, named after your
project — `untitled.cv` if you never renamed it. **Do that at the end of every session.**
Rename the project first, so you end up with `full-adder.cv` rather than five files all called
`untitled.cv`.

## 4. Open one Falstad circuit

**<https://www.falstad.com/circuit/e-cmosnand.html>**

This is a NAND gate with the lid off — the actual transistors, with animated charge moving
through the wires. Click the two inputs on the left to toggle them.

**Count the transistors.** There are exactly **four**: two of one kind on top, two of the other
kind on the bottom. That number is the point of [A gate is four
transistors](guide/a-gate-is-four-transistors.md), and it is worth sitting with now — every gate you draw
for the rest of this course is somewhere between two and a dozen of these.

## 5. The thing that is not a browser tab

**Paper.** A notebook, a pencil, and your phone's camera.

DD101's deliverable is not a file. It is a hand-drawn full-adder diagram and a filled-in
eight-row truth table, on paper, which you carry into DD102 and type out by hand. Every drawing
lab here starts with you filling in a table *before* you touch the simulator, because a table
you did not write down is not a prediction — it is a thing you agree with after the fact.

## The button that looks like the bridge

CircuitVerse has **Tools → Export Verilog**. It appears to be exactly what you want: draw the
circuit here, export the code, hand it to DD102, done.

**Do not use it, and do not plan around it.** Two separate reasons, and either one is enough:

1. **It is known to be wrong on the circuits this course builds.** CircuitVerse issue
   [#5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328), filed 2025-01-17 and still
   open, is a hierarchy bug: a sub-circuit can come out un-instantiated, with expressions like
   `B ^ B` where `A ^ B` belongs. It triggers when you edit a sub-circuit's layout after wiring
   it into a parent — which is precisely the Lab 03 → Lab 04 workflow. You would be the first
   person to discover a silently wrong netlist, and you would blame yourself.
2. **The transcription is DD102.** Typing your own diagram out, port by port, is the lesson
   that course is built around. A button that skips it is not a bridge, it is a bypass.

This is the general shape of a trap you will meet again in DD103 and DD104: **a tool that sits
right there, looks official, and is wrong for your case.** Nobody puts a warning label on it.
That is why courses like this one exist.

## Where to stop in nandgame

nandgame's first track is called **Computer**, and it keeps going long past this course. Do the
first three chapters:

| Chapter | The missions, in order | How many |
|---|---|---|
| 1 — **Logic Gates** | Nand · Invert · And · Or · Xor | 5 |
| 2 — **Arithmetics** | Half Adder · Full Adder · Multi-bit Adder · Increment · Subtraction · Equal to Zero · Less than Zero | 7 |
| 3 — **Switching** | Selector · Switch | 2 |

**Fourteen missions. Then stop.** Chapter 4 is *Arithmetic Logic Unit*, and from there it runs
through Memory, a Processor, an assembler and a compiler. All of it is good, none of it is
DD101, and motivated students disappear into it for a week. If you want that material it is
**DD202 — Computer Architecture**, and it will still be there.

> There are two short side chapters, **Transistor level** (3 missions) and **Functional
> completeness** (2 missions), sitting outside the main track. Those two *are* DD101 material —
> [Lab 02](labs/lab-02-gates-from-one-gate-overview.md) sends you to them on purpose.

## How you know you succeeded

No exams, no grades, nobody marking anything. Two machines check you instead:

- **nandgame's own verifier.** It runs test vectors against the diagram *you* drew and will not
  unlock the next mission until every one passes. That is a testbench. You will meet the word
  in DD104 and it will already be an old friend.
- **Your truth table.** In the CircuitVerse labs you write the table first, then toggle every
  input combination and check the circuit against your own rows. When row 6 disagrees, the bug
  is in one of two places and finding out which is the actual skill.

## You are ready when

- The video is watched
- nandgame's **Nand** mission is solved and green
- CircuitVerse's simulator canvas is on screen, in landscape, with the **Project / Circuit /
  Tools / Help** menus visible
- You have exported one `.cv` file, even an empty one, just to see where it lands
- There is a pencil next to your laptop

Next: [Why only two values?](guide/why-two-values.md), which asks how a machine that can only
tell two things apart manages to do anything at all — and answers it in volts, off a real
SKY130 inverter.

## Getting help

This course is self-paced. That is not the same as alone.

**Ask in the [team Discord](https://discord.gg/hrJnP5UsGz)** — <https://discord.gg/hrJnP5UsGz>.
It is the same Discord for every course in the track, and it is where DD102, DD103 and DD104
questions go too, so it is worth joining now even if today goes perfectly.

Four things that make an answer arrive faster:

- **There is no question too basic here.** You are days into a field that took the rest of us
  years, and most of what looks like your mistake is a tool being unhelpful. Nobody in that
  server got here without asking.
- **Quote the exact words on the screen.** Not a summary — the text. `Please switch to the
  landscape mode and refresh to access the simulator` is a question somebody answers in one
  message; "the simulator won't load" is a conversation that takes ten. If the message is a
  picture rather than text, post the screenshot.
- **Say what you clicked, and what you expected instead.** "nandgame says my adder is 12 nand
  gates but the page said 9" is answerable. "It doesn't work" is not. Naming the page and the
  mission or lab number does most of the remaining work.
- **When a tool prints several messages, the *first* one is the real one.** Everything below it
  is usually fallout from the first. Read from the top, and quote from the top. This habit is
  worth building now because it is the whole skill in DD102 and DD103, where one genuine mistake
  can produce a screen and a half of red.

And the one that matters most:

> **If a page here says you will see something and you see something else, that is a bug in the
> course, not in you.** Report it. Every number and every quoted message on these pages came from
> someone actually running it, so a mismatch means something drifted — a site redesigned a menu,
> a tool renamed a button — and we want to know. Saying so in the Discord is a contribution, not
> a complaint.

Two pages answer most of the questions people ask here before they ask them:
[The gates, on one card](reference/the-gates.md) and
[Binary and hex without tears](reference/binary-and-hex.md).
