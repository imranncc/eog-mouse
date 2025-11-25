import unittest


class Cases(unittest.TestCase):

    def test_screen_path(self):
        from trajectory import draw, replay
        result=draw(replay([(0,0,0),(20,.8,-.8)]))
        self.assertIn('points="160,90 156,94"',result)
        with self.assertRaises(ValueError):
            draw([])
