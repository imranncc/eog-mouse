"""Generate the offline page from the fixed example. Run from the project root."""
import json
from pathlib import Path
from run import load, replay


def render():
    from hashlib import sha256
    example = Path("examples/loop.csv")
    from io import StringIO
    from traceio import samples
    contents = example.read_text(encoding="utf8")
    if sha256(contents.encode()).hexdigest() != "bd32592efdfc43e0860ea0653bdcc2f057f49b4834df48ee2b04b1731dfb9724":
        raise ValueError("restore the bundled synthetic example")
    frames = [row._asdict() for row in replay(samples(StringIO(contents)))]
    if len(frames) != 24 or frames[-1]["ms"] != 1500:
        raise ValueError("expected the bundled trace")
    return Path("viewer.html").read_text(encoding="utf8").replace(
        "__ROWS__", json.dumps(frames, allow_nan=False, separators=(",", ":")))


if __name__ == "__main__":
    Path("examples/replay.html").write_text(render(), encoding="utf8", newline="\n")
