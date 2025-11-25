from mapping import Axis


def inspect_frames(frames, axes=(Axis(), Axis())):
    report = dict(gaps=[], clipped=[[], []], different=0)
    for row in frames:
        if row.elapsed > 250:
            report["gaps"].append(row.ms)
        for i, (raw, axis) in enumerate(zip(row.raw, axes, strict=True)):
            if abs(raw - axis.center) > axis.limit:
                report["clipped"][i].append(row.ms)
        report["different"] += row.point != row.legacy
    return report


def blocked(frames, start, axes=(Axis(), Axis())):
    """Yield the axes where the screen consumed a requested pixel step."""
    previous = start
    for f in frames:
        lost = tuple(previous[i] + axis.step(f.raw[i]) - f.point[i]
                     for i, axis in enumerate(axes))
        if any(lost):
            yield f.ms, lost
        previous = f.point


def separation(frames):
    first = None
    peak = [0, 0]
    for f in frames:
        if f.point != f.legacy and first is None:
            first = f.ms
        peak = [max(p, abs(a-b)) for p, a, b in zip(peak, f.point, f.legacy)]
    return {"first_ms": first, "peak_pixels": peak}
