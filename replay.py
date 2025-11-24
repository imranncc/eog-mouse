from typing import NamedTuple
from pointer import Display
from mapping import Axis
from events import Detector


class Frame(NamedTuple):
    ms: int
    elapsed: int
    raw: tuple
    volts: tuple
    point: tuple
    legacy: tuple
    event: bool


def replay(rows, axes=(Axis(), Axis()), display=Display(), *, start=None):
    x = old = (display.width // 2, display.height // 2) if start is None else start
    previous = None
    detector = Detector()
    for ms, a, b in rows:
        if type(ms) is not int or ms < 0 or previous is not None and ms <= previous:
            raise ValueError("time must increase")
        volts = axes[0].condition(a), axes[1].condition(b)
        x = display.move(x, (a, b), axes)
        old = display.move(old, (a, b), axes, legacy=True)
        if previous is not None and ms - previous > 250:
            detector.interrupt()
        event = detector.feed(ms, volts[0])
        yield Frame(ms, 0 if previous is None else ms - previous, (a, b), volts, x, old, event)
        previous = ms
