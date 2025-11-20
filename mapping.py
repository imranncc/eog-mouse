"""Two-channel virtual pointer. Screen coordinates increase right and down."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Axis:
    polarity: int = -1
    gain: float = 5
    limit: float = 4
    dead: float = 0.5
    center: float = 0

    def __post_init__(self):
        for value in (self.polarity, self.gain, self.limit, self.dead, self.center):
            if type(value) not in (float, int) or not -10000 <= value <= 10000:
                raise ValueError("invalid axis setting")
        if self.polarity not in (-1, 1) or not 0 <= self.dead < self.limit or self.gain <= 0:
            raise ValueError("check polarity, gain, range and dead zone")

    def condition(self, raw):
        if type(raw) not in (float, int) or not -1e6 <= raw <= 1e6:
            raise ValueError("invalid voltage")
        v = raw - self.center
        return 0 if abs(v) <= self.dead else max(-self.limit, min(self.limit, v))

def legacy_pair(ai0, ai1):
    return tuple(-5 * int(Axis().condition(v)) for v in (ai0, ai1))
