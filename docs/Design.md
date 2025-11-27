# Signal path

CSV or injected reader → timestamped pair → neutral subtraction → inclusive dead zone → clamp → two motion rules → bounded screen points. The event detector only sees conditioned X. The report also receives raw values so it can distinguish exact limits from clipping.

## Keep the two rounding orders
At +0.8 V with gain 5 and negative polarity, truncating voltage gives 0 px. Truncating the scaled displacement gives −4 px. The latter keeps small deflections visible. It still discards fractional pixels, and a custom low gain can produce zero. The comparison path runs on the same virtual display with the same calibration. It isolates the arithmetic and does not emulate an operating system.

## Count updates, not seconds
The exercise uses pixels per update. A time-normalized integrator could make speed independent of input rate but needs a validated reference rate. Replay never invents samples to bridge a pause. Treat different sample rates as different experiments.

## Separate an event from a click
A horizontal return can follow ordinary movement. The detector consumes one completed excursion, even when cooldown suppresses it. It retains only 15 samples. Only the event window resets after a gap. An event is a diagnostic annotation. No click sink or system cursor driver ships here.

## Ownership
The caller owns CSV streams. The acquisition context closes its injected device even on early exit. The replay generator owns one run's state. The CLI buffers bounded inputs before emitting output. The viewer embeds only the fictional example.

## Review decisions
- [Two rounding orders](decisions/01-rounding.md)
- [Sample cadence](decisions/02-cadence.md)
- [Pulse consumption](decisions/03-return.md)
- [Resource lifetime](decisions/04-close.md)

The source exercise drew conditioned voltages and a separate screen path. This edition exposes the raw traces, conditioned values and pixel positions together. The additional independently timed panels use invented data and are a separate plotting exercise.

- [Independent panel clocks and polarity](decisions/05-panels.md)
