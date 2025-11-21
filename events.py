from collections import deque


class Detector:
    """Input is conditioned horizontal voltage. Output is a diagnostic flag."""
    def __init__(self):
        self.window = deque(maxlen=15)
        self.last = None

    def feed(self, ms, value):
        w = self.window
        w.append(value)
        returned = abs(w[-1] - w[0]) < .1
        return len(w) >= 3 and max(w) - min(w) > .5 and returned
