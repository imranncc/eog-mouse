# Replay API

Use Python 3.11 or newer. Run from the repository root. The input is UTF-8 CSV with the literal header `ms,ai0,ai1`. Supply 1–10,000 ordered samples within 512 KiB. Milliseconds are strictly increasing integers from 0 to 86,400,000. Each voltage must be finite and within ±1,000,000 before conditioning. X maps to ai0 and Y to ai1. Voltage limits in the model describe synthetic data only.

Use replay.replay(rows, axes, display) with time, X and Y triples. Each frame contains ms, elapsed, raw, volts, point, legacy and event. The first elapsed value is zero. Points use pixels with origin at top left. The default center is (160, 90) on a 320 × 180 surface. Per axis, subtract center, zero absolute values ≤0.5 V and clamp at ±4 V. Multiply by −5 px/V and truncate toward zero. The legacy path truncates before gain. The axes can have distinct centers, gains, polarity and limits.

The optional neutral file provides 3–50 pairs within ±4 V. Each channel must span at most 0.25 V. Its median becomes the center. These are fixture rules, without physiological validation.

An excursion needs at least three samples, a peak-to-peak span over 0.5 V and a return within strictly less than 0.1 V of the oldest retained value. Accept the first candidate, then require more than 300 ms. A gap over 250 ms clears the window.

reader.acquire(factory, clock_ms, keys) opens a closable object whose read method returns an ordered pair. The injected clock supplies strictly increasing nonnegative integer milliseconds. Use a context manager. Keys are sets of lowercase names per tick. Space or S starts, Esc or E ends even before start. Keys cannot interrupt a blocked read. A real adapter would need bounded reads, independent cancellation and separate review.

## Configuration and output
Each of --x and --y takes SIGN GAIN LIMIT DEAD in that order. The default is -1 5 4 0.5. Set --display WIDTH HEIGHT and --start X Y to choose integer screen coordinates. Use --neutral to change centers only. Diagnostic first_ms is the first separation, peak_pixels gives the largest absolute differences by axis, and blocked lists time and signed unspent travel in pixels.

session.drive takes a factory, millisecond clock, key sets, position callback and frame sink. The position is captured once per run. Each accepted pair emits one Frame. The adapter must support read(timeout_ms=100) by default. A late pair fails before delivery. Cancellation is cooperative, checked around a read and before emission. A read already blocked in the driver cannot be forcibly stopped. Passing timeout_ms=None to acquire or drive selects the plain read() protocol. An exception group preserves a read and a cleanup error together.
