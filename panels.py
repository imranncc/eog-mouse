"""Render a local diagnostic from two independent, invented voltage series."""
from mapping import Axis


def series(rows, polarity):
    if type(polarity) is not int or polarity not in (-1, 1):
        raise ValueError("expected a sign")
    result = []
    last = -1
    for ms, v in rows:
        if type(ms) is not int or not last < ms <= 86400000 or len(result) >= 10000:
            raise ValueError("invalid time or length")
        Axis().condition(v)
        if abs(v) > 4:
            raise ValueError("outside the displayed range")
        if not result:
            origin = ms
        result.append(((ms - origin) / 1000, v * polarity))
        last = ms
    if len(result) < 2:
        raise ValueError("need two samples")
    return result


