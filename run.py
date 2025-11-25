"""Read a local synthetic trace and write JSON to stdout."""
import argparse
import csv
import io
import json
from pathlib import Path
from traceio import samples
from replay import replay
from pointer import Display
from neutral import recenter
from mapping import Axis
from diagnose import inspect_frames, blocked, separation


def load(path):
    with Path(path).open("rb") as stream:
        data = stream.read(524289)
    if len(data) > 524288:
        raise ValueError("trace exceeds 512 KiB")
    return list(samples(io.StringIO(data.decode("utf8"), newline="")))


def summary(frames):
    return dict(samples=len(frames), final=frames[-1].point, legacy=frames[-1].legacy,
                candidates=[f.ms for f in frames if f.event])


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("trace")
    cli.add_argument("--frames", action="store_true")
    cli.add_argument("--neutral", help="CSV with 3 to 50 stable pairs")
    cli.add_argument("--diagnose", action="store_true")
    for name in ("x","y"):
        cli.add_argument("--"+name, nargs=4, type=float, metavar=("SIGN","GAIN","LIMIT","DEAD"),
                         default=(-1,5,4,.5))
    cli.add_argument("--display", nargs=2, type=int, default=(320,180))
    cli.add_argument("--start", nargs=2, type=int)
    args = cli.parse_args()
    if args.frames and args.diagnose:
        cli.error("choose one output format")
    try:
        axes = Axis(*args.x), Axis(*args.y)
        if args.neutral:
            axes = recenter([r[1:] for r in load(args.neutral)], axes)
        display = Display(*args.display)
        start = tuple(args.start) if args.start else (display.width//2, display.height//2)
        frames = list(replay(load(args.trace), axes, display, start=start))
    except (OSError, ValueError, csv.Error) as error:
        cli.error(str(error))
    result = [f._asdict() for f in frames] if args.frames else summary(frames)
    if args.diagnose:
        result["diagnostics"] = inspect_frames(frames, axes)
        result["diagnostics"].update(separation(frames), blocked=list(blocked(frames, start, axes)))
    print(json.dumps(result))
