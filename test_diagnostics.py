import unittest


class Cases(unittest.TestCase):

    def test_diagnostics(self):
            from diagnose import inspect_frames
            from replay import replay
            frames = replay([(0, 4,-4), (250,5,-6), (501,.8,0)])
            self.assertEqual(inspect_frames(frames), dict(gaps=[501], clipped=[[250],[250]], different=1))

    def test_clipping_domains(self):
        from replay import replay
        from diagnose import blocked, inspect_frames
        start=(22,2)
        frames=list(replay([(1,9,0),(2,1,1)],start=start))
        self.assertEqual(inspect_frames(frames)["clipped"],[[1],[]])
        self.assertEqual(list(blocked(frames,start)),[(2,(-3,-3))])
