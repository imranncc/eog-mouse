from contextlib import closing, contextmanager
from controls import capture
from traceio import Sample
from mapping import Axis

CHANNELS = ("Dev1/ai0", "Dev1/ai1")


@contextmanager
def acquire(open_pair, clock_ms, keys, *, cancelled=lambda: False):
    def read(device):
        previous = -1
        while True:
            if cancelled():
                return
            pair = device.read()
            if cancelled():
                return
            x, y = pair
            now = clock_ms()
            if type(now) is not int or now <= previous:
                raise ValueError("clock must advance")
            Axis().condition(x)
            Axis().condition(y)
            yield Sample(now, x, y)
            previous = now
    with closing(open_pair(CHANNELS)) as device:
        with closing(capture(read(device), keys)) as session:
            yield session
