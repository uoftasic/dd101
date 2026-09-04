# Your drawing is a specification

**Question this page answers:** *Why would any of this matter to a real chip?*

On your screen there is a full adder: two half-adder blocks, an OR gate, five inputs and
outputs with names on them, and a testbench that says 8 of 8. On paper next to it there is an
eight-row table you filled in yourself.

It is tempting to file that under "exercise". It is not an exercise. **That drawing is a
complete, unambiguous, machine-readable description of a piece of hardware**, and this page is
about proving it — by telling you, to four decimal places, how much silicon it becomes.

## What makes it a specification and not a sketch

An architect's sketch needs an architect to interpret it. Yours does not, and there are exactly
two reasons:

1. **The table is total.** Eight rows, no gaps, no `x` left anywhere. There is no situation the
   circuit can be put in that you have not already answered.
2. **The drawing is unambiguous.** Every wire goes from one named place to one named place.
   There is no "roughly here", no "and then it adds them somehow".

Those two properties are the entire reason the chip industry exists in the shape it does. A
tool can read a description like that and build it, without asking you a single question.

You are about to watch one do it.

## Predict the silicon

Your drawing has **five gates**: XOR, AND, XOR, AND, OR.

sky130 is a real, free, manufacturable chip process. Its cell library is a catalogue of
pre-designed logic gates, each one a fixed rectangle of transistors with a measured area in
square micrometres. Your five gates are of three kinds, and here all three are, straight out of
that catalogue:

| cell | what it does | area |
|---|---|---|
| `sky130_fd_sc_hd__xor2_1` | 2-input XOR | 8.7584 µm² |
| `sky130_fd_sc_hd__and2_0` | 2-input AND | 6.2560 µm² |
| `sky130_fd_sc_hd__or2_0` | 2-input OR | 6.2560 µm² |

So your half adder — one XOR and one AND — is **15.0144 µm²**, which is two cells and nothing
else. One cell per column of your four-row table.

**Now commit to a number.** Two half adders and an OR gate. How much area?

$$2 \times 15.0144 + 6.2560 = 36.2848\ \mu\text{m}^2$$

That is not a guess, by the way. Build exactly those five cells and ask the tool to measure it,
and it reports `36.284800`. Your arithmetic is right.

**It is also not what you get.**

## What the tool actually builds

Hand your full adder to a synthesis tool — the DD103 workbench runs Yosys 0.68 against the
sky130 library — and ask it for the same measurement. Here is the answer, as the tool prints
it:

```
=== fa_struct ===

        4   33.782 cells
        2        -   $scopeinfo
        1    10.01   sky130_fd_sc_hd__maj3_1
        1   23.773   sky130_fd_sc_hd__xor3_1

   Area for cell type $scopeinfo is unknown!

   Chip area for module '\fa_struct': 33.782400
```

Ignore the two `$scopeinfo` entries. They are a note-to-self the tool keeps about where your
two half-adder blocks used to be — that is what `Area for cell type $scopeinfo is unknown!`
means, and it is not an error. They are bookkeeping, not hardware, and they occupy nothing.

**So: two cells.** Not five. And there they are by name: the **majority** gate and the
**three-input XOR** — the two functions you read off your own table on the last page, sold as
physical objects.

The `cout` column of your table said *at least two of these three*. A foundry manufactures that
exact function and calls it `maj3_1`, 10.0096 µm². The `sum` column said *an odd number of these
three*. That is `xor3_1`, 23.7728 µm². Your table did not describe the cells. **Your table
named them.**

### Watch the arithmetic close

You predicted 36.2848 and the answer is 33.7824. You were wrong by 2.5024 µm², and that
difference is accountable in full:

- Your two `xor2_1` gates ($2 \times 8.7584 = 17.5168$) became one `xor3_1` (23.7728).
  **That cost 6.2560 µm² more.**
- Your two `and2_0` and one `or2_0` ($2 \times 6.2560 + 6.2560 = 18.7680$) became one `maj3_1`
  (10.0096). **That saved 8.7584 µm².**

$$6.2560 - 8.7584 = -2.5024 \qquad 36.2848 - 2.5024 = 33.7824$$

To the last digit. Your prediction was not bad — it was the correct answer to a slightly
different question, namely *"what if the tool built precisely the five gates I drew?"* It did
not, because it is allowed to build anything whose table matches yours, and the catalogue
contained something better.

> **The last piece of evidence, and it is the point of the whole course.** Take the version
> written as two equations instead of a drawing — the one from the last page, no half adders
> anywhere in it — and synthesize that. It reports `33.782400` and the same two cells.
>
> Your drawing and somebody else's algebra land on **identical silicon**, because they were
> never really different designs. They were two ways of writing the same eight rows.

**The reflex to keep:**

> You do not specify the gates. You specify the table. What gets built is whatever satisfies it
> most cheaply — and it is usually not what you drew.

### One number to be curious about

Four of these in a chain — the 4-bit ripple adder from the last page — ought to be
$4 \times 33.7824 = 135.1296$ µm². The tool reports **110.1056 µm²**, built from four `maj3_1`
and eight `xnor2_1`, and there is not a single `xor3_1` left in it.

Something happened when you put four of them side by side. Working out exactly what, and
watching that gap close to the last digit too, is a page of DD103. It is worth turning up for.

## The handoff is paper, and that is deliberate

Here is how DD102 begins. On one side of the screen: your diagram and your eight-row table. On
the other: an empty file called `full_adder.sv`. You type it out.

By hand. Yourself. Line by line, off your own drawing.

That will feel like busywork for about four minutes, and then it will stop, because **the
transcription is the lesson.** Learning to write hardware description is learning to say a
diagram in words, and there is no way to acquire that by pressing a button. A tool that did it
for you would not be a bridge, it would be a detour around the only thing DD102 teaches.

Your table gets a second job too: it becomes the list of expected values in the testbench DD102
hands you. **Your own eight rows are what proves your SystemVerilog correct.** If you got the
table right on paper, you will know within seconds of your first simulation.

So before you close the tab, produce two things. **These two are the handoff — nothing digital
crosses from DD101 into DD102:**

1. **A photograph or scan of the hand-drawn diagram** — pins labelled, `a`, `b`, `cin`, `sum`,
   `cout`, and the two half-adder blocks visible as blocks.
2. **The completed eight-row truth table**, in your handwriting.

Keep both somewhere you will still have them next month.

And one thing for yourself, which DD102 never asks for and you will still be glad of: **the
CircuitVerse project file**, exported (see below), so you can reopen the circuit rather than
redraw it.

> ### The button you must not press
>
> CircuitVerse has **Tools → Export Verilog**. It will produce something that looks exactly
> like the file DD102 is about to ask you to write, and using it will cost you the course.
>
> Two reasons, and the second is the real one.
>
> **It is broken for the circuits you just built.** CircuitVerse issue
> [#5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328) — *"Verilog Embed and Export
> Errors: Incorrect Logic and Contention Issues"* — was filed on **17 January 2025** and is
> **still open**, labelled `pending product review`. It mis-exports hierarchical subcircuits:
> among other things it has been reported emitting `B ^ B` where `A ^ B` belongs. Your full
> adder is a hierarchical subcircuit design. You would get a file that is silently, subtly
> wrong, and as a first-year you would assume the mistake was yours.
>
> **And even if it were flawless, it would still be the wrong move here**, for the reason two
> paragraphs up. Use CircuitVerse to draw and to test. Do not use it to write your Verilog.

## Three CircuitVerse behaviours to get ahead of

Two of these lose your work and one of them wastes an hour. None is a bug you can report. Set
aside two minutes and deal with all three now.

**1. "Save Offline" is not a save.** *Project → Save Offline* writes into your browser's local
storage. That evaporates when you clear site data, when you use a private window, when you
switch browsers, and when you come back to a shared lab machine that is not the one you used
last time. Instead use **Project → Export as file**, which prompts you for a *File Name* and
downloads a real file named `<YourProject>.cv`. Do it at the end of every session. Saving
online works too, and needs a free account — nothing else in DD101 does.

**2. It will not open in portrait.** Turn a tablet or a phone upright and the simulator refuses
to load, showing:

```
Please switch to the landscape mode and refresh to access the simulator
```

That is not a crash and there is no fix beyond the one it names. Use a laptop, or hold the
tablet sideways.

**3. Pop-ups are the testbench.** The test creator opens in a pop-up window. Blocked pop-ups
mean **Attach Test** does nothing at all, with no error. Allow pop-ups for `circuitverse.org`.

## Putting your circuit on a page

If you want your adder embedded live in a page — a lab report, a write-up, a club wiki — you
can, and there is exactly one URL that works.

Open your project's page on CircuitVerse and use its **Embed Your Circuit** dialog. It offers
Height and Width (both default to 500) and hands you a URL of this shape:

```html
<iframe width="800" height="500"
        src="https://circuitverse.org/simulator/embed/your-project-slug"
        style="border: 2px solid #333"></iframe>
```

**The trap is the URL.** The ordinary address you see while editing —
`https://circuitverse.org/simulator/1234567` — will not work in an iframe. That page is served
with an `x-frame-options: SAMEORIGIN` header, so the browser refuses to display it inside
anyone else's page. On the page you get an empty box; the explanation is hidden in the
developer console, as a *refused to display … in a frame* message, which is not where anybody
looks first. The `/simulator/embed/…` path is served **without** that header, which is exactly
why it is the one the dialog gives you. Same circuit, two addresses, one of them frameable.

## The part that trips people up

**"A drawing is a rough idea; the real design comes later."** The real design is the table, and
you finished it. Everything after this — SystemVerilog in DD102, standard cells in DD103, a
GDSII layout at the end — is translation. Faithful, checkable translation of eight rows you
wrote down with a pen.

**"33.78 µm² is unimaginably small, so the number is meaningless."** It is the area of a square
5.8 µm on a side, and about **29,600 of your full adders would fit in one square millimetre**.
Smallness is exactly why the number matters: it is the unit chips are budgeted in, and once a
design contains a hundred thousand of these, the gap between 33.7824 and 36.2848 stops being
decorative.

**"I should check whether my drawing matches the answer."** Check whether it matches the
**table**. That is the only agreement anyone is entitled to expect, and it is the one that held
all the way from your pen to two rectangles of silicon.

---

**Stuck, or want to show someone the thing you just built?** The
[team Discord](https://discord.gg/hrJnP5UsGz) is where to ask. Nobody expects you to work this
out alone at 2 a.m.

Next course: **[DD102 — Digital Logic & FPGAs](https://uoftasic.com/dd102/)**. Bring the photo and
bring the table — that is the whole handoff, and it is deliberately paper. The first thing DD102
does is put your diagram next to an empty `full_adder.sv` and ask you to say it in words.
