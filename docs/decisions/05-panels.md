# Keep the voltage panels on separate clocks

Each panel starts at its own first sample. A shared origin would suggest a measured delay between channels. The two traces have no verified common clock, so the plots can show changes within each trace but cannot establish which signal led the other.

Reverse horizontal voltage only. Vertical voltage keeps its measured sign. Applying the pointer mapping here would flip the second trace and confuse screen direction with voltage.

## Check the distinction

Run `python3 -B -m unittest test_panels`. In the synthetic example the horizontal samples arrive at 50 and 150 ms, the vertical pair at 200 and 450 ms. Both first points appear at zero. Their second points must appear at 0.10 and 0.25 seconds respectively. The same positive input starts below zero horizontally and above zero vertically.

## Revisit when

A source provides paired samples with a shared clock and documented channel polarities. Preserve the existing independent view for unpaired inputs.
