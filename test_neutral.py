import unittest


class Cases(unittest.TestCase):

    def test_even_neutral(self):
        from neutral import calibrate
        self.assertEqual([a.center for a in calibrate([(0,1),(.1,1),(.1,1.2),(.2,1.2)])], [.1,1.1])
        with self.assertRaises(ValueError):
            calibrate([(0,1)]*51)

    def test_window_edges(self):
        from neutral import calibrate
        self.assertEqual(calibrate([(4,0),(4,.25),(4,0)])[0].center,4)
        for pair in [(4,.2501),(4.001,0)]:
            with self.assertRaises(ValueError):
                calibrate([(4,0),(4,0),pair])
