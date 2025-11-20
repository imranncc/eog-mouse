from statistics import median
from mapping import Axis


def calibrate(rows):
    if not 3 <= len(rows) <= 50:
        raise ValueError("provide 3 to 50 neutral pairs")
    xs, ys = zip(*rows, strict=True)
    result = []
    for values in (xs, ys):
        for v in values:
            Axis().condition(v)
        if max(values) - min(values) > .25 or any(abs(v) > 4 for v in values):
            raise ValueError("unstable neutral window")
        result.append(Axis(center=median(values)))
    return tuple(result)


def recenter(rows, axes):
    from dataclasses import replace
    centers = calibrate(rows)
    return tuple(replace(a, center=c.center) for a, c in zip(axes, centers, strict=True))
