"""Virtual output only. The supplied endpoint receives Frame objects."""
from reader import acquire
from replay import replay
from pointer import Display
from mapping import Axis


def drive(factory, clock, keys, position, emit, *, display=Display(),
          axes=(Axis(), Axis()), cancelled=lambda: False, timeout_ms=100):
    count = 0
    with acquire(factory, clock, keys, cancelled=cancelled, timeout_ms=timeout_ms) as rows:
        start = position()
        for frame in replay(rows, axes, display, start=start):
            if cancelled():
                break
            emit(frame)
            count += 1
    return count
