from dataclasses import dataclass
from mapping import Axis


@dataclass(frozen=True)
class Display:
    width: int = 320
    height: int = 180

    def __post_init__(self):
        if any(type(n) is not int or not 1 <= n <= 16384 for n in (self.width, self.height)):
            raise ValueError("invalid display size")

    def move(self, point, pair, axes=(Axis(), Axis()), *, legacy=False):
        if len(point) != 2 or any(type(v) is not int or not 0 <= v < n
                                  for v, n in zip(point, (self.width, self.height))):
            raise ValueError("point outside display")
        dx, dy = [axis.step(v, legacy=legacy) for axis, v in zip(axes, pair, strict=True)]
        x, y = point
        return max(0, min(self.width - 1, x + dx)), max(0, min(self.height - 1, y + dy))
