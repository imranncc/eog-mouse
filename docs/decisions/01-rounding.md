# Keep both rounding orders

Review decision · 2025-11-20 · synthetic inputs

The isolated input (+0.8, −0.8) V produced (0, 0) px. Scaling first produces (−4, +4) px. The comparison remains accessible.

## Alternative and cost

Integer-first matches the original but erases small deflections. Scale-first still discards subpixel travel.

## Revisit when

A measured need for fractional accumulation justifies changing the step model.
