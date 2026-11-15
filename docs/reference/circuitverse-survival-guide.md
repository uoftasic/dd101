# CircuitVerse troubleshooting

Something just happened in CircuitVerse that you don't think is your fault. Is it?

Usually not. CircuitVerse is a good, free tool, and it has a handful of behaviours that look like
bugs in your circuit and aren't. This page lists them so you can check in thirty seconds instead of
rebuilding a working half adder at midnight. Everything below was checked against
**<https://circuitverse.org/simulator>** on 2026-08-25. None of it needs an account, an install or a
command line.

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

**Cause.** CircuitVerse checks the window's shape and won't run when it is taller than it is wide.
It hasn't crashed and there's no error to report. Refreshing in the same orientation gives the same
sentence every time.

**Fix.** Use a laptop, or turn the tablet sideways and reload. On a desktop, widen the window.

nandgame has no such restriction and works on a phone, so Lab 01 works anywhere;
[Labs 02–04](../labs/lab-02-gates-from-one-gate-overview.md) need a bigger screen.

## Your work disappeared

This is the one that costs people work. It has two causes that look identical.

**Cause 1: you used *Save Offline*, and something cleared it.** *Project → Save Offline* writes into
**this browser's local storage on this machine**. There is no cloud copy and no account holding it.
It's gone if you cleared site data, used a private window, switched browsers, switched laptops, or
came back to a shared lab machine that isn't the one you used last time.

**Cause 2: you never saved at all**, and the tab reloaded.

**There is no recovery for either.** Nobody can get it back for you, including us.

> **Prevention.** End every session with **Project → Export as file**. You get a dialog with a
> **File Name** box and a **Save** button, and a real `.cv` file lands in your Downloads folder.
> That file survives cleared caches, other browsers and other machines. Reopen it with
> **Project → Import file**.
>
> Give the file a name you'll recognise in the **File Name** box. Otherwise you finish the course
> with five files all called `untitled.cv` and no idea which is the full adder.

Save Offline is a convenience; Export as file is a backup. Do both.

> Signing in and saving online also works. It's the only thing in DD101 that wants an account, and
> you never need it; exporting is enough.

## Nothing happens when I click

**Symptom.** You click **Attach Test**, or another button that should open a dialog, and nothing
happens: no error, no flicker, no message.

**Cause: your browser blocked a pop-up.** CircuitVerse's test creator opens in a pop-up window. When
the browser blocks it, CircuitVerse isn't told, so it can't tell you.

**Fix.** Allow pop-ups for `circuitverse.org` and click again. Most browsers show a small "blocked"
icon at the right-hand end of the address bar after it happens.

You'll meet the same failure later in the track. In DD102, EDA Playground's waveform viewer also
opens in a pop-up, and a blocked pop-up there also gives you silence instead of a message. When a
button does nothing at all, suspect the pop-up blocker before you suspect your work.

## Red wires and x

**Symptom.** A wire turns red, or an output reads `x` instead of `0` or `1`. These mean two different
things.

**Red usually means a width mismatch or a contention**: two outputs driving the same wire, or a
1-bit output wired to a multi-bit input. Follow the red back to where it starts and look at what is
driving it.

**`x` means nothing drove this wire at all.** It's not a wrong answer; it's no answer. Look for an
input pin you never placed, a gate input you forgot to connect, or a subcircuit port left dangling.

> `x` is a **missing connection**, not a wrong one: look for something you didn't wire, not
> something you wired badly. You'll see the same `x` in DD102, printed by a simulator, meaning the
> same thing.

## The subcircuit is stale

**Symptom.** You edited your `half_adder`, went back to the circuit that uses it, and the behaviour
hasn't changed. Or the box changed shape and the wires are now attached to the wrong pins.

**Cause.** Subcircuits are inserted as copies with a fixed pin layout. Editing the subcircuit's
*layout*, moving its input and output nodes around, changes where the pins sit on every box already
placed.

**Fix.** Decide the subcircuit's pin layout **before** you drop it into a parent, then leave the
layout alone. Change what's inside as much as you like; don't move the pins. If the wires are
already wrong, it's faster to delete the box and place a fresh one than to untangle it.

> This is the same operation that triggers the export bug in
> [Export Verilog](../reference/circuitverse-survival-guide.md#export-verilog). Layout edits after wiring
> are where CircuitVerse is weakest.

## Combinational Analysis messages

The **Tools → Combinational Analysis** dialog (`Shift + A`) takes either input and output names or
a Boolean expression, never both. [Lab 03, Part 2](../labs/lab-03-half-adder-overview.md#part-2-type-a-boolean-expression)
covers its notation.

| What you see | What you did |
|---|---|
| `One of the characters is not allowed.` | Your expression used a character the box doesn't accept, such as `^` or `*`. It accepts letters, `0`, `1`, `+`, `'`, brackets and spaces, and nothing else. |
| `Use Either Combinational Analysis Or Boolean Function To Generate Circuit!` | You filled in the input/output names **and** the Boolean Function box. Pick one and clear the other. |
| `Enter Input / Output Variable(s) OR Boolean Function!` | You filled in neither, or only one of the two name boxes. |
| `You can only have 8 variables at a time.` | Your expression used more than eight different letters. Eight inputs is 256 rows, and that's the limit. |

## The embed shows nothing

**Symptom.** You put your circuit in a page, such as a lab report or a club wiki, and get an empty
rectangle.

**Cause: you used the wrong URL.** There are two addresses for the same circuit and only one of them
can be framed.

The address you see while editing, such as `https://circuitverse.org/simulator/1234567`, is served
with a header that forbids framing. Checked on 2026-08-25:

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
*refused to display … in a frame* message, which is not where anybody looks first.

The embed address has no such header:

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

**Tools → Export Verilog** looks like the bridge to DD102: draw the circuit here, export the code,
hand it over. Don't use it, and don't plan around it. There are two independent reasons, and either
is enough.

**1. It is known to be wrong on the circuits this course builds.** CircuitVerse issue
[#5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328), *"Verilog Embed and Export
Errors: Incorrect Logic and Contention Issues"*, was filed on **2025-01-17**, is **still open**, and
is labelled *pending product review*. It mis-exports hierarchical subcircuits, and the reporter's own
example is a half adder whose export contains:

```verilog
assign xor_0_out = B ^ B;
```

`B ^ B` is `0` for every input. There's no crash and no error message: you get a file that looks like
Verilog, compiles like Verilog, and computes the wrong thing.

The bug is triggered by **editing a subcircuit's layout after wiring it into a parent**, which is
exactly the [Lab 03](../labs/lab-03-half-adder-overview.md) → [Lab 04](../labs/lab-04-full-adder-overview.md)
workflow. A first-year student shouldn't be the first person to meet a silently wrong netlist,
because the first thing you'll do is blame yourself.

**2. The transcription is DD102.** Typing your own diagram out, port by port, is the lesson that
course is built around. A button that skips it skips the lesson.

You'll meet this kind of thing again: a tool that sits right there, looks official, is documented,
and is wrong for your case, with no warning label. DD102 and DD103 each have one. Noticing them is
part of the job.

What crosses into DD102 instead is your hand-drawn diagram and your filled-in eight-row truth table,
on paper. [Your drawing as a specification](../guide/your-drawing-is-a-specification.md) explains why.

## What CircuitVerse is good at

- **Drawing.** Place, wire, name, and see the result immediately.
- **Subcircuits.** Build a half adder, name it, and drop it into a bigger circuit as one box. That's
  the most important idea in [Lab 04](../labs/lab-04-full-adder-overview.md), and DD102 calls the same
  idea *instantiation*.
- **Combinational Analysis.** Type a truth table, get a circuit, and compare it with the one you drew
  ([Truth tables](../guide/the-table-is-the-design.md) explains why they differ).
- **Tools → Download Image** (`Ctrl + D`): PNG, JPEG, SVG, BMP, GIF or TIFF, *Full Circuit View* or
  *Current View*, at 1×, 2× or 4×. Useful for a picture of your circuit to keep alongside the paper.

## Still stuck?

Ask in the [team Discord](https://discord.gg/hrJnP5UsGz), and quote the **exact words on the
screen**. `Please switch to the landscape mode and refresh to access the simulator` gets answered in
one message; "the simulator won't load" takes ten.

If a page says you'll see something and you see something else, that is a bug in the course, not in
you. Sites redesign menus and rename buttons. Tell us.

Related: [The gates on one card](../reference/the-gates.md) ·
[Getting started](../guide/getting-started.md) ·
[Where to go deeper](../reference/where-to-go-deeper.md)
