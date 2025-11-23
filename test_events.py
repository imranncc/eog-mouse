import unittest


class Cases(unittest.TestCase):

    def test_return_and_window(self):
        from events import Detector
        for trace, expect in [([0, .5, 0], False), ([0, 1, .1], False), ([0, 1, .09], True), ([0, 1, 1], False), ([0, 1]+[0]*16, False)]:
            d = Detector()
            self.assertEqual([d.feed(i, v) for i, v in enumerate(trace)][-1], expect)
            self.assertLessEqual(len(d.window), 15)

    def test_detector_atomic(self):
        from events import Detector
        d = Detector()
        d.feed(10,0)
        d.feed(20,1)
        for args in [(5,0),(20,0),(21,float("nan"))]:
            with self.assertRaises(ValueError):
                d.feed(*args)
        self.assertTrue(d.feed(21,0))

    def test_consume(self):
        from events import Detector
        d = Detector()
        self.assertEqual([d.feed(i,v) for i,v in [(0,0),(50,1),(100,0),(401,0)]],[False,False,True,False])

    def test_cooldown(self):
            from events import Detector
            for interval in (299, 300, 301):
                d = Detector()
                flags = [d.feed(t, v) for t, v in [(0,0),(1,1),(2,0),(4,-1),(2+interval,0),(900,0)]]
                self.assertEqual(flags, [False, False, True, False, interval > 300, False])

    def test_one_peak_can_linger(self):
        from compare import compare, load
        self.assertEqual(compare(load("examples/echo.csv")), ([100,401],[100]))
        self.assertEqual(compare([(0,0,0),(1,0,2),(2,0,0)]), ([],[]))
