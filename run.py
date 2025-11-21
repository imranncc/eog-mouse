"""Read a local synthetic trace and write JSON to stdout."""
import io
from pathlib import Path
from traceio import samples


def load(path):
    with Path(path).open("rb") as stream:
        data = stream.read(524289)
    if len(data) > 524288:
        raise ValueError("trace exceeds 512 KiB")
    return list(samples(io.StringIO(data.decode("utf8"), newline="")))


