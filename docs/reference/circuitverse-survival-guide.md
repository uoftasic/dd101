# When CircuitVerse misbehaves

**Question this page answers:** *Something just happened that I do not think is my fault. Is it?*

Usually not. CircuitVerse is a good tool and it is free, and it also has a handful of behaviours
that look exactly like bugs in your circuit and are not. This page is the list, so that you can
check it in thirty seconds instead of rebuilding a working half adder at midnight.

Nothing here needs an account, an install, or a command line — DD101 never does. Everything below
was checked against **<https://circuitverse.org/simulator>** on 2026-08-25.

**Read the symptom, not the page.** Skip to the row that matches your screen.

| What you are seeing | Section |
|---|---|
| A sentence about landscape mode instead of a canvas | [It refuses to open](#it-refuses-to-open-in-portrait) |
| My circuit is gone | [Your work disappeared](#your-work-disappeared) |
| **Attach Test** does nothing at all | [Nothing happens when I click](#nothing-happens-when-i-click) |
| Outputs are red, or say `x` | [Red wires and x](#red-wires-and-x) |
| My subcircuit did not update | [The subcircuit is stale](#the-subcircuit-is-stale) |
| An empty box where my circuit should be embedded | [The embed shows nothing](#the-embed-shows-nothing) |
| I want to export Verilog for DD102 | [Do not](#the-menu-item-you-must-not-use) |

---

## It refuses to open in portrait

**Symptom.** Instead of the canvas you get one sentence:

```
Please switch to the landscape mode and refresh to access the simulator
```

**This is the tool working correctly.** CircuitVerse checks the window's shape and declines to
run when it is taller than it is wide. It is not a crash, there is no error to report, and
refreshing in the same orientation will produce the same sentence forever.

**Fix.** Use a laptop, or turn the tablet sideways and reload. On a desktop, widen the window.

nandgame has no such restriction and is fine on a phone — so Lab 01 works anywhere, and
[Labs 02–04](labs/lab-02-gates-from-one-gate-overview.md) need a real screen.

## Your work disappeared

This is the one that actually costs people work, and it has two separate causes that look
identical.

**Cause 1: you used *Save Offline*, and something cleared it.** *Project → Save Offline* writes
into **this browser's local storage on this machine**. There is no cloud copy and no account
holding it. It is gone if you cleared site data, used a private window, switched browsers,
switched laptops, or came back to a shared lab machine that is not the one you used last time.

**Cause 2: you never saved at all**, and the tab reloaded.

**There is no recovery for either.** Nobody can get it back for you, including us.

> ### The two-second habit
>
> End every session with **Project → Export as file**. You get a dialog with a **File Name** box
> and a **Save** button, and a real `.cv` file lands in your Downloads folder. That file is
> yours — it survives cleared caches, other browsers and other machines. Reopen it with
> **Project → Import file**.
>
> **Rename the project first.** Otherwise you finish the course with five files all called
> `untitled.cv` and no idea which is the full adder.

`Save Offline` is *convenience*. `Export as file` is *a backup*. Do both; only one of them is
real.

> Signing in and saving online works too, and is the only thing in DD101 that wants an account.
> You never need it. Exporting is enough.

## Nothing happens when I click

**Symptom.** You click **Attach Test**, or a button that should open a dialog, and absolutely
nothing happens. No error, no flicker, no message.

**Cause: your browser blocked a pop-up.** CircuitVerse's test creator opens in a pop-up window.
When the browser silently blocks it, CircuitVerse is not told, so it cannot tell you.

**Fix.** Allow pop-ups for `circuitverse.org` and click again. Most browsers put a small blocked
icon at the right-hand end of the address bar after it happens.

**This same shape of failure will follow you all the way through the track.** In DD102, EDA
Playground's waveform viewer opens in a pop-up too, and a blocked pop-up there also produces
silence rather than a message. **Reflex: when a button does nothing at all — not an error,
nothing — suspect the pop-up blocker before you suspect your work.**

## Red wires and x

**Symptom.** A wire turns red, or an output reads `x` instead of `0` or `1`.

**These mean two different things and both are informative.**

**Red usually means a width mismatch or a contention** — two outputs driving the same wire, or a
1-bit output wired to a multi-bit input. Follow the red back to where it starts, and look at
what is driving it.

**`x` means nobody drove this wire at all.** Not "wrong answer" — *unanswered*. An input pin you
never placed, a gate whose input you forgot to connect, a subcircuit port left dangling.

> **The reflex, and it is worth keeping for the whole track:** `x` is a **missing connection**,
> not a wrong one. Go looking for something you did not wire, not for something you wired badly.
> You will meet the same `x` in DD102, printed by a simulator, meaning exactly the same thing.

## The subcircuit is stale

**Symptom.** You edited your `half_adder`, went back to the circuit that uses it, and the
behaviour has not changed — or the box changed shape and the wires are now attached to the wrong
pins.

**Cause.** Sub-circuits are inserted as copies with a fixed pin layout. Editing the sub-circuit's
*layout* — moving its input and output nodes around — changes where the pins sit on every box
already placed.

**Fix.** Decide the sub-circuit's pin layout **before** you drop it into a parent, and then leave
the layout alone. Change what is inside all you like; do not move the pins.

If the wires are already wrong, it is faster to delete the box and place a fresh one than to
untangle it.

> This is not a trivial annoyance — it is the same operation that triggers the export bug two
> sections down. **Layout edits after wiring are where CircuitVerse is weakest.**

## The embed shows nothing

**Symptom.** You put your circuit in a page — a lab report, a club wiki — and get an empty
rectangle.

**Cause: you used the wrong URL.** There are two addresses for the same circuit and only one of
them can be framed.

The address you see while editing is served with a header that forbids framing. Checked on
2026-08-25:

```
$ curl -sS -D - -o /dev/null https://circuitverse.org/simulator
HTTP/2 103
HTTP/2 200
x-frame-options: SAMEORIGIN
```

(The `103` is an *early hints* line the CDN sends ahead of the real response. It comes and
goes depending on the route you take to the site; the line that matters is the `200` and the
header under it.)

`SAMEORIGIN` means *this page may only be displayed inside a frame on circuitverse.org itself*,
so anybody else's page gets an empty box. The browser explains itself in the developer console,
as a *refused to display … in a frame* message, which is not where anybody looks first.

The embed address carries no such header:

```
$ curl -sS -D - -o /dev/null https://circuitverse.org/simulator/embed/1
HTTP/2 103
HTTP/2 200
```

**Fix.** Open your project's page on CircuitVerse and use its **Embed Your Circuit** dialog,
which hands you the right URL — the one with `/embed/` in it:

```html
<iframe width="800" height="500"
        src="https://circuitverse.org/simulator/embed/your-project-slug"
        style="border: 2px solid #333"></iframe>
```

Same circuit, two addresses, one of them frameable. Use the one the dialog gives you.

## The menu item you must not use

**Tools → Export Verilog.**

It looks like the bridge to DD102: draw the circuit here, export the code, hand it over, done.
**Do not use it, and do not plan around it.** Two independent reasons, and either alone is
enough.

**1. It is known to be wrong on the circuits this course builds.** CircuitVerse issue
[#5328](https://github.com/CircuitVerse/CircuitVerse/issues/5328) — *"Verilog Embed and Export
Errors: Incorrect Logic and Contention Issues"* — was filed **2025-01-17**, is **still open**, and
is labelled *pending product review*. It mis-exports hierarchical subcircuits, and the reporter's
own example is a half adder whose export contains:

```verilog
assign xor_0_out = B ^ B;
```

`B ^ B` is `0`. Always, for every input. That is not a crash and not an error message — it is a
file that looks like Verilog, compiles like Verilog, and computes the wrong thing in silence.

The bug is triggered by **editing a subcircuit's layout after wiring it into a parent**, which is
precisely the [Lab 03](labs/lab-03-half-adder-overview.md) → [Lab 04](labs/lab-04-full-adder-overview.md) workflow.
A first-year should never be the first person to meet a silently wrong netlist, because the first
thing you will do is blame yourself.

**2. The transcription is DD102.** Typing your own diagram out, port by port, is the lesson that
course is built around. A button that skips it is not a bridge; it is a bypass.

> **This is a shape you will meet again.** A tool that sits right there, looks official, is
> plainly documented, and is wrong for your case — with no warning label on it. DD102 and DD103
> each have one. Noticing them is a real part of the job.

**What crosses into DD102 instead:** your hand-drawn diagram and your filled-in eight-row truth
table, on paper.
[Your drawing is a specification](guide/your-drawing-is-a-specification.md) explains why that is
the right design rather than a workaround.

## What CircuitVerse is genuinely good at

So this page does not read as a list of grievances:

- **Drawing.** Place, wire, name, and see the result immediately.
- **Sub-circuits.** Build a half adder, name it, and drop it into a bigger circuit as one box —
  which is the single most important idea in [Lab 04](labs/lab-04-full-adder-overview.md), and the same
  idea DD102 calls *instantiation*.
- **Combinational Analysis.** Type a truth table, get a circuit. Watching a machine do the
  translation you just did by hand is the point of
  [The table is the design](guide/the-table-is-the-design.md).
- **Tools → Download Image** (`Ctrl + D`) — PNG, JPEG, SVG, BMP, GIF or TIFF, *Full Circuit View*
  or *Current View*, at 1×, 2× or 4×. **This is the one DD102 wants**, alongside the paper.

## Still stuck?

Ask in the [team Discord](https://discord.gg/hrJnP5UsGz), and quote the **exact words on the
screen**. `Please switch to the landscape mode and refresh to access the simulator` gets answered
in one message; "the simulator won't load" takes ten.

And the standing rule for every page in this course: **if a page says you will see something and
you see something else, that is a bug in the course, not in you.** Sites redesign menus and rename
buttons. Telling us is a contribution.

Related: [The gates, on one card](reference/the-gates.md) ·
[Getting started](guide/getting-started.md) ·
[Where to go deeper](reference/where-to-go-deeper.md)
