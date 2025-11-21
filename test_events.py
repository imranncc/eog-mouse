import unittest


class Cases(unittest.TestCase):

    def test_return_and_window(self):
        from events import Detector
        for trace, expect in [([0, .5, 0], False), ([0, 1, .1], False), ([0, 1, .09], True), ([0, 1, 1], False), ([0, 1]+[0]*16, False)]:
            d = Detector()
            self.assertEqual([d.feed(i, v) for i, v in enumerate(trace)][-1], expect)
            self.assertLessEqual(len(d.window), 15)
