import unittest


class Cases(unittest.TestCase):

    def test_embedded_frames(self):
            import json
            from render import render
            page = render()
            frames, _ = json.JSONDecoder().raw_decode(page.split("const rows=")[1])
            self.assertEqual(frames[2]["point"], [156,94])
            self.assertEqual(frames[2]["legacy"], [160,90])
            self.assertIn("default-src 'none'", page)
            self.assertNotIn("https:", page)

    def test_playback_data(self):
        from render import render
        from run import load,replay
        frames=list(replay(load("examples/loop.csv")))
        self.assertEqual(sum(f.elapsed for f in frames),1500)
        self.assertIn("clearTimeout(timer)",render())

    def test_scoped_keys(self):
        from render import render
        page=render()
        self.assertIn("event.repeat",page)
        self.assertIn("event.target.tagName",page)
        self.assertIn("key==='escape'",page)

    def test_lifecycle(self):
        from render import render
        page=render()
        self.assertIn("if(document.hidden)pause()",page)
        self.assertIn("'pagehide',pause",page)

    def test_prefix_metrics(self):
        from run import replay,load
        from render import render
        frames=list(replay(load("examples/loop.csv")))
        self.assertEqual([sum(x.event for x in frames[:i]) for i in (24,11,3)], [3,2,0])
        self.assertIn('id="delta"',render())

    def test_substitution(self):
        from render import render
        from unittest.mock import patch
        from pathlib import Path
        text = Path("examples/loop.csv").read_text()
        with patch.object(Path, "read_text", return_value=text.replace("0.8,-0.8", "0.9,-0.8")):
            with self.assertRaisesRegex(ValueError,"synthetic"):
                render()

    def test_bundled_view(self):
            from pathlib import Path
            from render import render
            self.assertEqual(Path("examples/replay.html").read_text(encoding="utf8"), render())

    def test_readme(self):
        from pathlib import Path
        import re
        from run import load, summary, replay
        text = Path("README.md").read_text(encoding="utf8")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            self.assertTrue(Path(link).is_file(), link)
        result = summary(list(replay(load("examples/loop.csv"))))
        self.assertEqual(result["final"], (204,110))
        self.assertEqual(result["legacy"], (215,100))
        self.assertIn(str(result["final"]), text)
