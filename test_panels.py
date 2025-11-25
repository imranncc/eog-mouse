import unittest


class Cases(unittest.TestCase):

    def test_series(self):
        from panels import series
        self.assertEqual(series([(500,1),(2000,2)],-1), [(0,-1),(1.5,-2)])
        for bad in [True,0,2]:
            with self.assertRaises(ValueError):
                series([(0,0),(1,1)],bad)
