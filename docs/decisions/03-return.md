# Consume a return instead of repeatedly scoring its peak

Review decision · 2026-12-23 · synthetic inputs

The single excursion in echo.csv yields flags at 100 and 401 ms under the rolling rule. Consuming it leaves only 100 ms. This models the predicate with a working clock.

## Alternative and cost

A rolling window resembles the exercise but can repeatedly flag the same movement. Clearing on return may lose overlapping events.

## Revisit when

Labeled evaluation can distinguish overlapping pulses from repeated detections.
