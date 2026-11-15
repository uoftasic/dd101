# CircuitVerse troubleshooting

If something just happened in CircuitVerse that you don't think is your fault, you're usually
right. CircuitVerse is a good, free tool, but it has a handful of behaviours that look like bugs in
your circuit even though your circuit is fine. This page lists them, so that you can check in thirty
seconds instead of rebuilding a working half adder at midnight. We checked everything below against
**<https://circuitverse.org/simulator>** on 2026-08-25, and none of it needs an account, an install
or a command line.

Find the row that matches your screen:

| What you are seeing | Section |
|---|---|
| A sentence about landscape mode instead of a canvas | [It refuses to open in portrait](../reference/circuitverse-survival-guide.md#it-refuses-to-open-in-portrait) |
| My circuit is gone | [Your work disappeared](../reference/circuitverse-survival-guide.md#your-work-disappeared) |
| **Attach Test** does nothing at all | [Nothing happens when I click](../reference/circuitverse-survival-guide.md#nothing-happens-when-i-click) |
| Outputs are red, or say `x` | [Red wires and x](../reference/circuitverse-survival-guide.md#red-wires-and-x) |
| My subcircuit did not update | [The subcircuit is stale](../reference/circuitverse-survival-guide.md#the-subcircuit-is-stale) |
| **Tools → Combinational Analysis** shows an alert | [Combinational Analysis messages](../reference/circuitverse-survival-guide.md#combinational-analysis-messages) |
| An empty box where my circuit should be embedded | [The embed shows nothing](../reference/circuitverse-survival-guide.md#the-embed-shows-nothing) |
| I want to export Verilog for DD102 | [Export Verilog](../reference/circuitverse-survival-guide.md#export-verilog) |

---

## It refuses to open in portrait

**Symptom.** Instead of the canvas you get one sentence:

```
Please switch to the landscape mode and refresh to access the simulator
```

**Cause.** CircuitVerse checks the window's shape and won't run when the window is taller than it
is wide. Nothing has crashed, and there's no error to report. Refreshing in the same orientation
gives you the same sentence every time.

**Fix.** Use a laptop, or turn the tablet sideways and reload. On a desktop, widen the window.

nandgame has no such restriction and works on a phone, but
[Labs 02–04](../labs/lab-02-gates-from-one-gate-overview.md) need a bigger screen, and Lab 01 asks
for one too.

## Your work disappeared

Of all the problems on this page, this is the one that actually costs people work. It has two
causes, and from your side they look identical.

**Cause 1: you used *Save Offline*, and something cleared it.** *Project → Save Offline* writes into
**this browser's local storage on this machine**, with no cloud copy and no account holding it. So
the work is gone if you cleared site data, used a private window, switched browsers or laptops, or
came back to a shared lab machine that isn't the one you used last time.

**Cause 2: you never saved at all**, and the tab reloaded.

**There is no way to recover from either.** Nobody can get the work back for you, including us.

> **Prevention.** End every session with **Project → Export as file**. You get a dialog with a
> **File Name** box and a **Save** button, and a real `.cv` file lands in your Downloads folder.
> That file survives cleared caches, other browsers and other machines. Reopen it with
> **Project → Import file**.
>
> Give the file a name you'll recognise in the **File Name** box. Otherwise you'll finish the course
> with five files all called `untitled.cv` and no idea which one is the full adder.

Save Offline is a convenience, and Export as file is a backup, so do both.

> Signing in and saving online also works. It's the only thing in DD101 that wants an account, and
> you never need it, because exporting is enough.

## Nothing happens when I click

**Symptom.** You click **Attach Test**, or another button that should open a dialog, and nothing
happens: no error, no flicker, no message.

**Cause: your browser blocked a pop-up.** CircuitVerse's test creator opens in a pop-up window. When
the browser blocks it, nothing tells CircuitVerse that it happened, so CircuitVerse has nothing to
tell you either.

**Fix.** Allow pop-ups for `circuitverse.org` and click again. After a pop-up is blocked, most
browsers show a small "blocked" icon at the right-hand end of the address bar.

You'll meet the same failure later in the track. In DD102, EDA Playground's waveform viewer also
opens in a pop-up, and if it's blocked you again get silence instead of a message. So when a button
does nothing at all, suspect the pop-up blocker before you suspect your work.

## Red wires and x

**Symptom.** A wire turns red, or an output reads `x` instead of `0` or `1`. The two mean different
things.

**Red usually means a width mismatch or a contention**, such as two outputs driving the same wire,
or a 1-bit output wired to a multi-bit input. Follow the red back to where it starts and look at
what is driving it.

**`x` means nothing drove this wire at all**, so there's no value on it to be right or wrong. Look
for an input pin you never placed, a gate input you forgot to connect, or a subcircuit port left
dangling.

> `x` is a **missing connection**, so look for something you didn't wire rather than something you
> wired badly. You'll see the same `x` in DD102, printed by a simulator, and it means the same
> thing there.

## The subcircuit is stale

**Symptom.** You edited your `half_adder`, went back to the circuit that uses it, and the behaviour
hasn't changed. Or the box changed shape and the wires are now attached to the wrong pins.

**Cause.** Subcircuits are inserted as copies with a fixed pin layout. If you edit the subcircuit's
*layout* (move its input and output nodes around), you change where the pins sit on every box
you've already placed.

**Fix.** Decide the subcircuit's pin layout **before** you drop it into a parent, and then leave the
layout alone. You can change what's inside as much as you like, as long as you don't move the pins.
If the wires are already wrong, it's faster to delete the box and place a fresh one than to
untangle it.

> This is the same operation that triggers the export bug described in
> [Export Verilog](../reference/circuitverse-survival-guide.md#export-verilog). Editing a layout after
> you've wired it is where CircuitVerse is weakest.

## Combinational Analysis messages

The **Tools → Combinational Analysis** dialog (`Shift + A`) takes either input and output names or
a Boolean expression, but never both. [Lab 03, Part 2](../labs/lab-03-half-adder-overview.md#part-2-type-a-boolean-expression)
covers the notation it uses. The table lists the alerts it can show and what you did to get each
one.

| What you see | What you did |
|---|---|
| `One of the characters is not allowed.` | Your expression used a character the box doesn't accept, such as `^` or `*`. It accepts letters, `0`, `1`, `+`, `'`, brackets and spaces, and nothing else. |
| `Use Either Combinational Analysis Or Boolean Function To Generate Circuit!` | You filled in the input/output names **and** the Boolean Function box. Pick one and clear the other. |
| `Enter Input / Output Variable(s) OR Boolean Function!` | You filled in neither, or only one of the two name boxes. |
| `You can only have 8 variables at a time.` | Your expression used more than eight different letters. Eight inputs make a 256-row table, and that's as big as the dialog goes. |

## The embed shows nothing

**Symptom.** You put your circuit in a page, such as a lab report or a club wiki, and get an empty
rectangle.

**Cause: you used the wrong URL.** There are two addresses for the same circuit, and only one of
them can be shown inside a frame on another page.

The address you see while editing, such as `https://circuitverse.org/simulator/1234567`, is served
with a header that forbids framing. We checked it on 2026-08-25:

```
$ curl -sS -D - -o /dev/null https://circuitverse.org/simulator
HTTP/2 103
HTTP/2 200
x-frame-options: SAMEORIGIN
```

(The `103` is an *early hints* line the CDN sends ahead of the real response. It comes and goes
depending on the route you take to the site; the line that matters is the `200` and the header under
it.)

`SAMEORIGIN` means *this page may only be displayed inside a frame on circuitverse.org itself*, so
anyone else's page gets an empty box. The browser explains this only in the developer console, as a
*refused to display … in a frame* message, and that's not where anybody looks first.

The embed address doesn't send that header:

```
$ curl -sS -D - -o /dev/null https://circuitverse.org/simulator/embed/1
HTTP/2 103
HTTP/2 200
```

**Fix.** Open your project's page on CircuitVerse and use its **Embed Your Circuit** dialog. It
offers Height and Width (both default to 500) and gives you the right URL, the one with `/embed/` in
it:

```html
<iframe width="800" height="500"
        src="https://circuitverse.org/simulator/embed/your-project-slug"
        style="border: 2px solid #333"></iframe>
```

## Export Verilog

**Tools → Export Verilog** looks like the bridge to DD102: you draw the circuit here, export the
code and hand it over. Don't use it, and don't plan around it, for two independent reasons, either
of which would be enough on its own.

**1. It is known to be wrong on the circuits this course builds.** CircuitVerse issue
[#5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328), *"Verilog Embed and Export
Errors: Incorrect Logic and Contention Issues"*, was filed on **2025-01-17**, is **still open**, and
is labelled *pending product review*. The reporter's half adder was written in Verilog inside
CircuitVerse, had its layout edited and was then used as a subcircuit, and its export contains:

```verilog
assign xor_0_out = B ^ B;
```

`B ^ B` is `0` for every input. There's no crash and no error message; you get a file that looks
like Verilog and compiles like Verilog, but computes the wrong thing.

Your half adder is drawn rather than written in Verilog, so we checked a drawn one too, on the live
simulator in November 2026. A full adder made of two drawn half-adder subcircuits and an Or Gate
exports correctly, and Icarus Verilog gets all eight rows right, as long as nobody touches the half
adder's layout. Then we moved the half adder's `carry` pin in its layout editor after the full
adder had been wired. The two carry wires came undone, which is the loss Lab 04, Part 1 warns
about, and once we redrew them the full adder gave all eight rows correctly in CircuitVerse. The
exported Verilog still compiled, but it had swapped the half adder's `sum` and `carry`, and four
of its eight rows were wrong.

So the bug is triggered by **editing a subcircuit's layout after wiring it into a parent**, and
that's the position you're in once your [Lab 03](../labs/lab-03-half-adder-overview.md) half adder
is wired into [Lab 04](../labs/lab-04-full-adder-overview.md)'s full adder. Lab 04, Part 1 has you
fix the half adder's pins before that point, because the same edit can also disconnect wires.
In your first year you shouldn't be the first person
to meet a netlist that is wrong without saying so, because the first thing you'll do is blame
yourself.

**2. Doing the transcription yourself is what DD102 teaches.** DD102 opens by having you type your
own diagram into SystemVerilog, port by port, and a button that wrote the file for you would skip
that lesson.

You'll meet this kind of thing again: a tool that sits right there, looks official, is documented,
and is wrong for your case, with no warning label. DD102 has one and DD103 has two, and learning
to notice them is part of the job.

What crosses into DD102 instead is your hand-drawn diagram and your filled-in eight-row truth table,
on paper. [Your drawing as a specification](../guide/your-drawing-is-a-specification.md) explains why.

## What CircuitVerse is good at

- **Drawing.** You place parts, wire them, name them, and see the result immediately.
- **Subcircuits.** You can build a half adder, name it, and drop it into a bigger circuit as one box.
  That's the most important idea in [Lab 04](../labs/lab-04-full-adder-overview.md), and DD102 calls
  the same idea *instantiation*.
- **Combinational Analysis.** You type a truth table, CircuitVerse builds a circuit from it, and you
  compare that with the one you drew ([Truth tables](../guide/the-table-is-the-design.md) explains
  why they differ).
- **Tools → Download Image** (`Ctrl + D`) saves PNG, JPEG, SVG, BMP, GIF or TIFF, of either the
  *Full Circuit View* or the *Current View*, at 1×, 2× or 4×. It's useful when you want a picture of
  your circuit to keep alongside the paper.

## Still stuck?

Ask in the [team Discord](https://discord.gg/hrJnP5UsGz), and paste the **exact words on the
screen** rather than a summary of them.
[Getting help](../guide/getting-started.md#getting-help) has the rest of what makes a question
quick to answer.

If a page says you'll see something and you see something else, that's a bug in the course rather
than a mistake of yours, and we'd like you to tell us. Sites redesign their menus and rename their
buttons, and a mismatch usually means something like that has changed since we wrote the page.

Related: [The gates on one card](../reference/the-gates.md) ·
[Getting started](../guide/getting-started.md) ·
[Where to go deeper](../reference/where-to-go-deeper.md)
