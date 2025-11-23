from contextlib import closing, contextmanager
from controls import capture
from traceio import Sample
from mapping import Axis

CHANNELS = ("Dev1/ai0", "Dev1/ai1")


@contextmanager
def acquire(open_pair, clock_ms, keys, *, cancelled=lambda: False, timeout_ms=None):
    if timeout_ms is not None and (type(timeout_ms) is not int or not 1 <= timeout_ms <= 10000):
        raise ValueError("invalid timeout")
    def read(device):
        previous = -1
        while True:
            if cancelled():
                return
            if timeout_ms is None:
                pair = device.read()
            else:
                started = clock_ms()
                if type(started) is not int or started < 0 or started < previous:
                    raise ValueError("invalid start time")
                pair = device.read(timeout_ms=timeout_ms)
            if cancelled():
                return
            x, y = pair
            now = clock_ms()
            if type(now) is not int or now <= previous:
                raise ValueError("clock must advance")
            if timeout_ms is not None:
                if now < started:
                    raise ValueError("clock regressed")
                if now - started > timeout_ms:
                    raise TimeoutError("read missed deadline")
            Axis().condition(x)
            Axis().condition(y)
            yield Sample(now, x, y)
            previous = now
    with closing(open_pair(CHANNELS)) as device:
        with closing(capture(read(device), keys)) as session:
            yield session
