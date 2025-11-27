# eog-mouse

**What happens to 0.8 volts?** In a two-channel eye-movement exercise, truncating the input before applying gain makes the pointer stay put. Scale first and the same fictional reading moves it four pixels. This offline Python project makes that difference visible without touching your mouse.

[Open the trace viewer](examples/replay.html) · [Signal path](docs/Design.md) · [API and input limits](docs/Contract.md) · [Troubleshooting](runbooks/Recovery.md)

Download the folder and open the HTML file locally. Scrub to 100 ms. The green point lands at (156, 94) and the orange ring stays at (160, 90). Jump to clipping and then the gap. The voltage trace breaks where data is missing.

## Run from the root

Use Python 3.11 or newer. No packages, hardware, network or input permissions are needed.

    python3 -B run.py examples/loop.csv --diagnose
    python3 -B run.py examples/rest.csv --neutral examples/rest.csv
    python3 -B -m unittest discover -v

The 24 samples end at (204, 110) with scaling first and (215, 100) with truncation first. Positions differ on 22 samples. Horizontal readings clip at 600 and 650 ms. The return detector marks 150, 500 and 1000 ms. The last sample follows a 400 ms gap. The rest example holds at (160, 90).

## Smallest experiment

    from replay import replay
    frame = next(replay([(0, .8, -.8)]))
    assert frame.point == (156, 94)
    assert frame.legacy == (160, 90)

Use --frames instead of --diagnose to inspect each pair. Run python3 -B render.py to rebuild the page from the fictional example.

## Explore control and recovery

    python3 -B exercise.py
    python3 -B cadence.py
    python3 -B run.py examples/loop.csv --display 9 9 --start 0 8 --diagnose
    python3 -B run.py examples/loop.csv --x 1 10 4 0.5 --frames

The injected exercise consumes 24 pairs and closes the source. The smaller screen loses four pixels in each dimension at 100 ms. With positive X and twice the gain, the third frame instead lands at (168, 94) on the default display. The cadence example holds a fictional voltage for one second and compares ten and twenty updates.

Inside the local page press S or Space to play, then E or Esc to stop. Buttons keep normal keyboard behavior. Rewind to remove future events from the count. Compare the [screen path](examples/trajectory.svg) with [two independent voltage panels](examples/panels.svg).

## Two more experiments

Run python3 -B compare.py to see why a single synthetic peak can produce two return flags at 100 and 401 ms. Consuming the peak leaves one flag at 100 ms. The rolling comparison models the detection rule with a working clock. It does not assert that the source script ran uninterrupted.

Run python3 -B panels.py > panels.svg in a scratch copy. Open the SVG to compare two independently timed voltage series. Only the horizontal trace is reversed for this plot. The cursor model instead inverts both axes. These panels use separate time origins and cannot establish synchrony. [Check the timing and polarity example](docs/decisions/05-panels.md).

## Scope

I developed eog-mouse to explore how eye movements could steer a pointer. This edition recreates the channel mapping, pointer controls and blink experiment with synthetic inputs. All example readings are invented. A horizontal return is a candidate event and can also reflect ordinary movement. This project neither classifies real blinks nor controls a system pointer. No clinical performance, live device compatibility or accessibility outcome has been established.

[Contributing and attribution](CONTRIBUTING.md) · [Privacy](SECURITY.md)
