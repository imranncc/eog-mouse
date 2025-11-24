# Give the context exclusive control of the iterator

Review decision · 2026-12-23 · synthetic inputs

A V1 fake delivered a second pair at 2 ms after close. The new replay stops at one read. A failing output also leaves the resource closed.

## Alternative and cost

Leaving iterator lifetime to callers made it possible to resume after close. The session now invalidates escaped iterators. A blocked driver still needs to honor its own deadline.

## Revisit when

A real transport can demonstrate bounded cancellation and explicit acknowledgement.
