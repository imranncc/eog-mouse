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
