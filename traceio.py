import csv
from typing import NamedTuple
from mapping import Axis


class Sample(NamedTuple):
    ms: int
    x: float
    y: float


def samples(stream):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != ["ms", "ai0", "ai1"]:
        raise ValueError("expected ms,ai0,ai1")
    last = -1
    for i, row in enumerate(reader, 2):
        try:
            stamp, a, b = row
            if not stamp.isascii() or not stamp.isdecimal():
                raise ValueError("use integer milliseconds")
            ms = int(stamp)
            if not last < ms <= 86400000 or i > 10001:
                raise ValueError("check order, duration and row limit")
            x, y = float(a), float(b)
            Axis().condition(x)
            Axis().condition(y)
        except ValueError as error:
            raise ValueError(f"row {i} - {error}") from error
        yield Sample(ms, x, y)
        last = ms
    if last == -1:
        raise ValueError("empty trace")
