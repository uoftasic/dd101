# Why only two values?

**Question this page answers:** *A wire can carry any voltage at all. So why does a computer
insist on exactly two?*

Nothing in physics says two. You could build a computer that used ten voltages per wire, or a
hundred, and people have tried. Every one of those machines lost to the two-value machine, and
the reason is not that two is simpler. It is that two is the only choice that lets you be
**wrong** and get away with it.

This page is about what that choice costs and what it buys. There is nothing to install and
nothing to run — you need a browser and about twenty minutes.

## Watch this first

**64.8 seconds**, silent, captioned. The captions are the narration, so read rather than
listen.

<video controls loop muted playsinline preload="none"
       poster="assets/img/why-two-values.poster.png"
       style="width:100%;max-width:820px;border-radius:8px">
  <source src="assets/img/why-two-values.web.mp4" type="video/mp4">
</video>

**Before you press play, commit to an answer.** The animation asks, near the end, *"so is
digital just free?"* Decide now what you think, in one sentence, and check yourself against
the final third.

**One thing to expect so it does not read as a rendering bug:** the animation deliberately
**breaks its own circuit** in the final beat. The trace turns amber and grows pulses that were
never sent. That is the point being made, not a glitch.

## A wire does not have a value

Put a probe on a wire inside a chip and you do not measure a 0 or a 1. You measure a voltage,
and it is never exactly anything. It sags when the wire is long. It rings when the wire turns
a corner. It picks up whatever the wire next to it is doing. It drifts when the chip warms up.

That is the honest picture, and it is the same picture whether the chip is a 1970s calculator
or the processor in your laptop. Nobody has ever built a wire that carries an exact number.

So here is the problem, stated the way an engineer would state it. **You need to send a value
from one end of a chip to the other, a billion times a second, through material that damages
every value it carries.** What do you do?

## The choice

You throw almost all of the information away.

You pick a supply voltage — SKY130, the open-source process this whole track uses, runs its
logic at **1.8 V** — and then you announce a rule:

> Anything near 0 V, I will call **0**.
> Anything near 1.8 V, I will call **1**.
> Anything in the middle is **not allowed**, and if I see it I will still pick one.

That rule is the whole of "digital". It is not a discovery about electricity. It is an
agreement, and every gate on the chip is a machine built to enforce it.

Notice what you gave up. A wire that could have carried any of infinitely many voltages now
carries one of two symbols. You have deliberately destroyed almost everything the wire was
capable of saying.

And notice what you got. **A signal can now be substantially wrong and still be read
correctly.** How wrong is the next section, and it is a much bigger number than you are about to
guess.

## How wrong, exactly? Write a number down

This is the number that makes the whole argument work, so do not skip past it.

A wire is supposed to be sitting at **0 V**. Noise pushes it up. **How high can it go before
the next gate mistakes it for a 1?**

Write down a guess before you read on. Most people say either "a tiny bit — a few
millivolts" or "half of 1.8, so 0.9 V". One of those is very wrong and the other is close.

## The measurement

We asked a real SKY130 inverter. Not a model of one — the actual transistor netlist that
SkyWater ships in its process design kit, simulated in `ngspice`. Here is the complete deck:

```spice
* Where does a sky130 inverter change its mind?
.lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt
.include /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice

Vdd VPWR 0 1.8
Vin A    0 0
Xinv A 0 0 VPWR VPWR Y sky130_fd_sc_hd__inv_1

.control
dc Vin 0 1.8 0.001
meas dc vm  find v(A) when v(Y)=v(A)
meas dc voh max v(Y)
meas dc vol min v(Y)
.endc
.end
```

It sweeps the input from 0 V to 1.8 V in 1 mV steps — 1,801 points — and asks three questions:
the input voltage where the inverter's output equals its input (that is the tipping point:
below it the gate is still saying "1", above it it has switched to "0"), and how high and how
low the output ever goes.

```
Circuit: * where does a sky130 inverter change its mind?

Doing analysis at TEMP = 27.000000 and TNOM = 27.000000

Using SPARSE 1.3 as Direct Linear Solver
 Reference value :  0.00000e+00 Reference value :  1.22800e+00
No. of Data Rows : 1801
vm                  =  7.90872e-01
voh                 =  1.80000e+00 at=  0.00000e+00
vol                 =  2.69966e-09 at=  1.78700e+00
```

> Two bits of scenery in that output, named before they can worry you. The doubled
> `Reference value :` line is `ngspice` narrating its own solver, it changes from run to run,
> and it is not a result — a real `ngspice` failure says `Error`. And `vol` is reported at
> **1.787 V**, not at 1.8 V, because the last few millivolts of the sweep move the output by
> less than a nanovolt and the minimum lands wherever the arithmetic happens to bottom out. It
> is 2.7 nanovolts either way.

**0.790872 V.**

A wire that is supposed to be at 0 V can be wrong by **0.79 volts** — **43.94 % of the entire
supply** — and the gate reading it still gets the right answer. Going the other way, a wire
that is supposed to be at 1.8 V can sag by $1.8 - 0.790872 = 1.009128$ V, or **56.06 %**, and
still reads as a 1.

That is the deal. You gave up every value between the two, and in exchange you were handed
roughly *half the supply voltage* of slop on every single wire, for free, forever.

> **The strict version, for later.** Engineers do not usually quote the tipping point; they
> quote $V_{IL}$ and $V_{IH}$ — the input voltages where the transfer curve's slope reaches
> $-1$. On this same sweep those land at **0.688 V** and **0.872 V**, giving noise margins of
> **0.641 V** low and **0.884 V** high. Stricter, still enormous. The analog track is where that
> curve gets drawn properly.

## Where you were wrong, and by how much

If you guessed 0.9 V — half of 1.8 — you were close, and the gap is worth a sentence.

The tipping point is **below** half. That tells you the transistor pulling the output *down*
wins the tug-of-war against the transistor pulling it *up*, so it takes slightly less input
voltage than you would expect to flip the gate. That is not an accident and it is not a defect;
it is a consequence of how wide somebody chose to draw those two transistors, and you will read
their exact widths off the netlist on
[the next page](guide/a-gate-is-four-transistors.md).

If you guessed "a few millivolts", the thing to overwrite is this: **you were imagining the
wire has to be right. It does not. It only has to be right enough to be rounded correctly.**

## The trick is that every gate re-decides

Half the supply of slop on one wire would be a nice property. It is not yet a computer.

The reason it becomes a computer is that a logic gate does not pass its input along. It
**reads** the input, decides which side of the tipping point it is on, and then drives its
output all the way to a fresh, full-strength 0 V or 1.8 V using its own connection to the
power supply.

The damage does not accumulate. It is thrown away, at every gate, over and over, all the way
across the chip. The signal arriving at the far end is not a worn-down copy of the one that
left — it is the ten-thousandth freshly redrawn one.

That is what the other two measurements in the run above were for. Across the whole 1.8 V
sweep the inverter's output never goes higher than **1.80000 V** and never goes lower than
**2.69966e-09 V** — 2.7 **nanovolts**.

The gate does not produce "roughly 0". It produces 0.

**That is the answer to "why two".** Two values is the smallest number of values you can have
and still leave a gap between them — and the gap is the entire product. Ten voltage levels on
a 1.8 V supply would leave you 0.2 V per level and no margin at all, and every one of those
machines would spend its life being wrong.

## What it costs

Now the honest half, which is the part the animation ends on.

Analog things degrade **gracefully**. A scratched record still plays; it just hisses. A weak
radio station is still recognisable through the noise. You can hear the system dying, and you
can hear how close to dead it is.

Digital does not do that. Take that same 0.79 V of margin and suppose something eats 0.5 V of
it — a long wire, a noisy neighbour, a sagging supply. The chip works **perfectly**. Bit for
bit, indistinguishable from new. Now let the same something grow until it eats 0.8 V. The chip
does not get quieter or fuzzier. It starts producing bits that were never sent, with total
confidence, and nothing downstream can tell the difference between an invented bit and a real
one. There is no hiss to listen for.

That is what the amber trace at the end of the animation is showing you: the gate re-deciding
just as hard as before, and re-deciding **wrong**.

> **The reflex to keep:** when a digital system starts misbehaving, the question is almost never
> *"which value is wrong?"* It is *"what ate the margin?"* — a longer wire, a faster clock, a
> lower supply, a hotter die, a neighbour switching at the wrong moment. Margin is the thing
> that is actually being spent, and you never see it in the logic.

You will meet this again with a number attached. In DD103 you will find out how fast your own
adder is allowed to run, in nanoseconds, and the reason there is a limit at all is that the
gate needs *time* to redraw the signal cleanly. Run it faster than that and you are asking a
gate to answer before it has finished deciding.

## The part that trips people up

The prior you probably arrived with is that 0 and 1 are what electricity **is** — that a wire
is somehow digital, the way a light switch is up or down.

It is the reverse. The wire is analog, always, with no exceptions, at every point in every
chip ever made. The 0 and the 1 live in the **reading**, not in the wire. "Digital" is the name
for a discipline that a few billion transistors are agreeing to follow, and it holds only as
long as every one of them keeps winning against the noise.

Which is a strange thing to learn about the most reliable machines humans build: they are
reliable **because** they are allowed to be wrong, by about 44 % of everything, on every wire,
all the time.

## What to remember

- A wire carries a **voltage**, never a value. Digital is a **rule for reading it**, not a
  property of the wire.
- SKY130 logic runs at **1.8 V**. A real `sky130_fd_sc_hd__inv_1` changes its mind at
  **0.790872 V** — so a wire meant to be 0 V can be wrong by **43.94 %** of the supply and
  still be read correctly.
- Two values is the fewest that leaves a **gap**, and the gap is the whole point. That is why
  two and not ten.
- Every gate **re-decides and redraws** at full strength, so damage never accumulates. Over the
  whole sweep that inverter's output stayed between **2.69966e-09 V** and **1.80000 V**.
- The price: digital fails **all at once**. Perfect, perfect, perfect, inventing bits. Ask what
  ate the margin.

Next: [A gate is four transistors](guide/a-gate-is-four-transistors.md), where you open one up
in a simulator and watch the four switches that actually enforce all of this.
