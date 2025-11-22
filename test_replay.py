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
