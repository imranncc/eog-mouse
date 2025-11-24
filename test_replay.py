import unittest


class Cases(unittest.TestCase):

    def test_virtual_run(self):
        from replay import replay
        data = [(5,0,0),(15,.8,-1.7),(30,0,0)]
        first, mid, last = replay(data)
        self.assertEqual((first.elapsed, mid.elapsed, last.elapsed), (0,10,15))
        self.assertEqual((mid.point, mid.legacy), ((156,98),(160,95)))
        self.assertTrue(last.event)
        self.assertEqual(list(replay(data)), [first, mid, last])
        for bad in [(5,0,0), (6,0,float("nan"))]:
            it = replay([data[0], bad])
            next(it)
            with self.assertRaises(ValueError):
                next(it)

    def test_y_only(self):
        from replay import replay
        self.assertFalse(any(f.event for f in replay([(0,0,0),(5,0,4),(10,0,0)])))

    def test_gap(self):
        from replay import replay
        for gap in (250,251):
            f = list(replay([(0,0,0),(10,2,0),(10+gap,0,0)]))[-1]
            self.assertEqual(f.event,gap==250)
            self.assertEqual(f.point,(150,90))

    def test_gap_inside_cooldown(self):
        from replay import replay
        rows = [(0,0,0),(1,1,0),(2,0,0),(253,0,0),(254,1,0),(255,0,0)]
        self.assertEqual([f.ms for f in replay(rows) if f.event], [2])

    def test_initial_position(self):
        from replay import replay
        from pointer import Display
        f=next(replay([(1,-1,1)],display=Display(100,40),start=(98,1)))
        self.assertEqual((f.point,f.legacy),((99,0),(99,0)))
        with self.assertRaises(ValueError):
            next(replay([(1,0,0)],start=(-1,0)))
