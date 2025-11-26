# Recover a replay

1. Use fictional inputs only. Stop if a file contains real recordings or identifying metadata. Do not attach it to a report.
2. For an input error, check stderr and the numbered record. Fix a copy. Keep the original order. A malformed or oversized file exits with status 2 without a partial JSON result.
3. If the cursor holds still, inspect raw and conditioned pairs with --frames. Check the dead zone, center and screen edge. Use --diagnose to locate saturation and missing intervals.
4. For an unstable neutral file, discard the proposed calibration. Re-run the built-in rest example before trying a new synthetic window.
5. On an injected read error, leave the context, discard any partial output and start a new run. Never retry a live device automatically.
6. If the demo is stale, restore the shipped fictional CSV, run python3 -B render.py and repeat the tests. Never substitute a real trace in the page.

7. After a read timeout or rejected sink write, discard the session. Re-open the fixture with python3 -B exercise.py. Expect 24 frames, 24 reads and closed True. Do not reuse the old iterator. Check both exceptions when read and cleanup fail together.
8. If browser playback pauses on navigation, return to the tab and start it again. No key outside the page is captured.
