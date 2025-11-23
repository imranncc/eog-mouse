from collections import deque


class Detector:
    """Input is conditioned horizontal voltage. Output is a diagnostic flag."""
    def __init__(self):
        self.window = deque(maxlen=15)
        self.last = None

    def feed(self, ms, value):
        if type(ms) is not int or ms < 0 or ms <= getattr(self, "time", -1):
            raise ValueError("event time must increase")
        if type(value) not in (int, float) or not -1e6 <= value <= 1e6:
            raise ValueError("invalid detector value")
        self.time = ms
        w = self.window
        w.append(value)
        returned = abs(w[-1] - w[0]) < .1
        if len(w) < 3 or max(w) - min(w) <= .5 or not returned:
            return False
        w.clear()
        w.append(value)
        if self.last is not None and ms - self.last <= 300:
            return False
        self.last = ms
        return True

    def interrupt(self):
        """Forget a partial excursion without forgetting accepted time."""
        self.window.clear()
