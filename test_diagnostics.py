import unittest


class Cases(unittest.TestCase):

    def test_diagnostics(self):
            from diagnose import inspect_frames
            from replay import replay
            frames = replay([(0, 4,-4), (250,5,-6), (501,.8,0)])
            self.assertEqual(inspect_frames(frames), dict(gaps=[501], clipped=[[250],[250]], different=1))
