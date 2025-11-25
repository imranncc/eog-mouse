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
