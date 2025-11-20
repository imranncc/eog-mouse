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
        result.append(Axis(center=median(values)))
    return tuple(result)
