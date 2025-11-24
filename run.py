"""Read a local synthetic trace and write JSON to stdout."""
import argparse
import csv
import io
import json
from pathlib import Path
from traceio import samples
from replay import replay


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
    args = cli.parse_args()
    try:
        frames = list(replay(load(args.trace)))
    except (OSError, ValueError, csv.Error) as error:
        cli.error(str(error))
    print(json.dumps([f._asdict() for f in frames] if args.frames else summary(frames)))
