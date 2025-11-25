"""Generate the offline page from the fixed example. Run from the project root."""
import json
from pathlib import Path
from run import load, replay


def render():
    frames = [row._asdict() for row in replay(load("examples/loop.csv"))]
    if len(frames) != 24 or frames[-1]["ms"] != 1500:
        raise ValueError("expected the bundled trace")
    return Path("viewer.html").read_text(encoding="utf8").replace(
        "__ROWS__", json.dumps(frames, allow_nan=False, separators=(",", ":")))


if __name__ == "__main__":
    Path("examples/replay.html").write_text(render(), encoding="utf8", newline="\n")
