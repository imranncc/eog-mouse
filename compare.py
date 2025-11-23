"""Compare detector policies on simulated horizontal data only."""
from collections import deque
from run import load
from replay import replay


def compare(rows):
    window = deque(maxlen=15)
    last = None
    rolling, consumed = [], []
    for frame in replay(rows):
        window.append(frame.volts[0])
        if (max(window) - min(window) > .5
                and abs(window[-1] - window[0]) < .1
                and (last is None or frame.ms - last > 300)):
            last = frame.ms
            rolling.append(last)
        if frame.event:
            consumed.append(frame.ms)
    return rolling, consumed


if __name__ == "__main__":
    print(compare(load("examples/echo.csv")))
