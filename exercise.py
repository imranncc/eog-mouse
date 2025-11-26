"""Exercise the controlled input path without desktop or device libraries."""
from reader import CHANNELS
from run import load
from session import drive


class Fixture:
    def __init__(self, rows):
        self.rows = iter(rows)
        self.closed = False
        self.reads = 0

    def open(self, channels):
        if channels != CHANNELS or self.closed:
            raise ValueError("invalid session")
        return self

    def read(self, *, timeout_ms):
        if self.closed:
            raise RuntimeError("closed")
        self.reads += 1
        return next(self.rows)[1:]

    def close(self):
        self.closed = True


def exercise(rows):
    device = Fixture(rows)
    times = iter(ms for row in rows for ms in (row[0],row[0]))
    keys = [set(), {"s"}] + [set()] * (len(rows)-1) + [{"esc"}]
    frames = []
    count = drive(device.open, times.__next__, keys, lambda:(160,90), frames.append)
    return frames, count, device


if __name__ == "__main__":
    frames, count, device = exercise(load("examples/loop.csv"))
    print(count, "frames", device.reads, "reads", "closed", device.closed)
