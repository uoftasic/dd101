# Why only two values?

A wire can carry any voltage at all, so why does a computer use exactly two?

Nothing in physics says two. You could build a computer that used ten voltages per wire, or a
hundred, and people have tried. The two-value machines won, and the reason is not that two is
simpler. Two values let a signal be substantially **wrong** and still be read correctly. This page
is about what that choice costs and what it buys. It takes about twenty minutes.

## Video: why two values

This video is 64.8 seconds long, silent and captioned. The captions are the narration, so read
rather than listen.

<video controls loop muted playsinline preload="none"
       poster="assets/img/why-two-values.poster.png"
       style="width:100%;max-width:820px;border-radius:8px">
  <source src="assets/img/why-two-values.web.mp4" type="video/mp4">
</video>

Near the end, the animation asks *"so is digital just free?"* Decide what you think, in one
sentence, before you press play, and check yourself against the final third.

In the final beat the animation breaks its own circuit on purpose: the trace turns amber and grows
pulses that were never sent. That is part of the point, not a rendering glitch.

## Voltages on a real wire

Put a probe on a wire inside a chip and you don't measure a 0 or a 1. You measure a voltage, and it
is never exactly anything. It sags when the wire is long. It rings when the wire turns a corner. It
picks up whatever the wire next to it is doing. It drifts when the chip warms up.

That's true whether the chip is a 1970s calculator or the processor in your laptop. Nobody has
built a wire that carries an exact number.

So the engineering problem is this: you need to send a value from one end of a chip to the other,
a billion times a second, through material that damages every value it carries.

## The two-value rule

The answer is to throw almost all of the information away. You pick a supply voltage (SKY130, the open-source process this whole track uses, runs its logic
at **1.8 V**) and you announce a rule:

> Anything near 0 V, I will call **0**.
> Anything near 1.8 V, I will call **1**.
> Anything in the middle is **not allowed**, and if I see it I will still pick one.

That rule is what "digital" means. It isn't a discovery about electricity; it's an agreement, and
every gate on the chip is a machine built to enforce it.

You gave something up. A wire that could have carried any of infinitely many voltages now carries
one of two symbols. In return, a signal can now be substantially wrong and still be read correctly.
The next sections measure how wrong.

## How far can a 0 drift?

A wire is supposed to be sitting at 0 V, and noise pushes it up. How high can it go before the
next gate mistakes it for a 1?

Write down a guess before you read on. Most people say either "a tiny bit, a few millivolts" or
"half of 1.8, so 0.9 V". One of those is very wrong and the other is close.

## Measuring a SKY130 inverter

Here is the answer from a real SKY130 inverter: the transistor netlist SkyWater ships in its
process design kit, simulated in `ngspice`. This is the complete deck:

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

It sweeps the input from 0 V to 1.8 V in 1 mV steps, 1,801 points, and measures three things. The
first, `vm`, is the input voltage where the inverter's output equals its input. That's the tipping
point: below it the gate is still saying "1", above it it has switched to "0". The other two are
how high and how low the output ever goes.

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

Two lines in that output are not results. The doubled `Reference value :` line is `ngspice`
reporting on its own solver; it changes from run to run, and a real `ngspice` failure says
`Error`. And `vol` is reported at an input of **1.787 V** rather than 1.8 V because the last few
millivolts of the sweep move the output by less than a nanovolt, so the minimum lands wherever the
arithmetic happens to bottom out. It is 2.7 nanovolts either way.

The tipping point, `vm`, is **0.790872 V**. So a wire that is supposed to be at 0 V can be wrong by **0.79 volts**, **43.94 % of the entire
supply**, and the gate reading it still gets the right answer. Going the other way, a wire that is
supposed to be at 1.8 V can sag by $1.8 - 0.790872 = 1.009128$ V, or **56.06 %**, and still reads
as a 1.

You gave up every value between the two, and in exchange you got roughly half the supply voltage
of slack on every wire.

> **The strict version.** Engineers don't usually quote the tipping point. They quote $V_{IL}$ and
> $V_{IH}$, the input voltages where the transfer curve's slope reaches $-1$. On this same sweep
> those land at **0.688 V** and **0.872 V**, giving noise margins of **0.641 V** low and
> **0.884 V** high. Stricter, and still large. The analog track draws that curve properly.

## Checking your guess

If you guessed 0.9 V, half of 1.8, you were close. The tipping point is a little **below** half.
That tells you the transistor pulling the output down beats the transistor pulling it up, so it
takes slightly less input voltage than you'd expect to flip the gate. That isn't a defect. It
follows from how wide someone chose to draw those two transistors, and you'll read their widths
off the netlist on [the next page](guide/a-gate-is-four-transistors.md).

If you guessed a few millivolts, you were imagining that the wire has to be right. It only has to
be right enough to be rounded correctly.

## Every gate redraws the signal

Half the supply of slack on one wire is a nice property. It isn't yet a computer.

What makes it work is that a logic gate doesn't pass its input along. It **reads** the input,
decides which side of the tipping point it is on, and then drives its output all the way to a
fresh, full-strength 0 V or 1.8 V using its own connection to the power supply.

So the damage doesn't accumulate. It's thrown away at every gate, all the way across the chip. The
signal arriving at the far end isn't a worn-down copy of the one that left; it's been redrawn at
every gate along the way.

That's what the other two measurements in the run show. Across the whole 1.8 V sweep the
inverter's output never goes higher than **1.80000 V** and never lower than **2.69966e-09 V**,
which is 2.7 nanovolts. The gate doesn't produce "roughly 0". It produces 0.

This answers "why two". Two is the smallest number of values that still leaves a gap between them,
and the gap is what you're paying for. Ten voltage levels on a 1.8 V supply would leave 0.2 V per
level and no margin at all, and such a machine would be wrong all the time.

## How digital fails

Analog things degrade gracefully. A scratched record still plays; it just hisses. A weak radio
station is still recognisable through the noise. You can hear the system failing, and you can hear
how close it is to failing completely.

Digital doesn't do that. Take that same 0.79 V of margin and suppose something eats 0.5 V of it: a
long wire, a noisy neighbour, a sagging supply. The chip works perfectly, bit for bit, as if new.
Now let the same something grow until it eats 0.8 V. The chip doesn't get quieter or fuzzier. It
starts producing bits that were never sent, with full confidence, and nothing downstream can tell
an invented bit from a real one. There is no hiss to listen for.

That's what the amber trace at the end of the animation shows: the gate redeciding just as firmly
as before, and getting it wrong.

When a digital system starts misbehaving, ask what ate the margin rather than which value is
wrong: a longer wire, a faster clock, a lower supply, a hotter die, a neighbour
switching at the wrong moment. Margin is what is being spent, and you never see it in the logic.

You'll meet this again with a number attached. In DD103 you find out how fast your own adder is
allowed to run, in nanoseconds. There's a limit because the gate needs *time* to redraw the signal
cleanly. Run it faster than that and you're asking a gate to answer before it has finished
deciding.

## A common misconception

You probably arrived thinking that 0 and 1 are what electricity *is*, that a wire is somehow
digital the way a light switch is up or down.

It's the other way round. The wire is always analog, at every point in every chip. The 0 and the 1
live in the **reading**, not in the wire. "Digital" is a discipline that billions of transistors
agree to follow, and it holds only as long as every one of them keeps winning against the noise.
The most reliable machines people build are reliable because every wire is allowed to be wrong by
about 44 % of the supply, all the time.

## Summary

- A wire carries a **voltage**, never a value. Digital is a **rule for reading it**, not a property
  of the wire.
- SKY130 logic runs at **1.8 V**. A real `sky130_fd_sc_hd__inv_1` changes its mind at
  **0.790872 V**, so a wire meant to be 0 V can be wrong by **43.94 %** of the supply and still be
  read correctly.
- Two values is the fewest that leaves a **gap**, and the gap is what you're paying for. That's
  why two and not ten.
- Every gate **re-decides and redraws** at full strength, so damage never accumulates. Over the
  whole sweep that inverter's output stayed between **2.69966e-09 V** and **1.80000 V**.
- The price: digital fails **all at once**, perfect until it starts inventing bits. Ask what ate
  the margin.

Next: [Inside a CMOS gate](guide/a-gate-is-four-transistors.md), which looks at the four
transistors that enforce all of this.
