import unittest


class Cases(unittest.TestCase):

    def test_drive(self):
        from session import drive
        from unittest.mock import Mock
        d=Mock()
        d.read.side_effect=[(.8,-.8),(1,2)]
        frames=[]
        start=Mock(return_value=(20,20))
        count=drive(lambda _:d, iter([0,1,4,5]).__next__,
                    [set(), {"space"}, set(), {"e"}, set()], start, frames.append)
        self.assertEqual((count, [f.point for f in frames]), (2,[(16,24),(11,14)]))
        self.assertEqual(frames[0].legacy,(20,20))
        start.assert_called_once()
        d.close.assert_called_once()

    def test_restart(self):
        from unittest.mock import Mock
        from session import drive
        devs=[Mock(),Mock()]
        for d in devs:
            d.read.return_value=(1,0)
        start=lambda:(20,20)
        with self.assertRaises(OSError):
            drive(lambda _:devs[0], iter([0,1]).__next__, [{"s"},set()],start,Mock(side_effect=OSError()))
        out=[]
        drive(lambda _:devs[1],iter([0,1]).__next__,[{"s"}],start,out.append)
        self.assertEqual([(f.point,f.elapsed) for f in out],[((15,20),0)])
        for d in devs:
            d.read.assert_called_once()
            d.close.assert_called_once()

    def test_fixture_path(self):
        from exercise import exercise,load
        from replay import replay
        rows = load("examples/loop.csv")
        frames,count,d=exercise(rows)
        self.assertEqual(frames,list(replay(rows)))
        self.assertEqual((count,d.reads,d.closed),(24,24,True))
