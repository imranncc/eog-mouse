import unittest


class Cases(unittest.TestCase):

    def test_even_neutral(self):
        from neutral import calibrate
        self.assertEqual([a.center for a in calibrate([(0,1),(.1,1),(.1,1.2),(.2,1.2)])], [.1,1.1])
        with self.assertRaises(ValueError):
            calibrate([(0,1)]*51)
