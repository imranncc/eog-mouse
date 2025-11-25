import unittest


class Cases(unittest.TestCase):

    def test_series(self):
        from panels import series
        self.assertEqual(series([(500,1),(2000,2)],-1), [(0,-1),(1.5,-2)])
        for bad in [True,0,2]:
            with self.assertRaises(ValueError):
                series([(0,0),(1,1)],bad)

    def test_independent_time_and_sign(self):
            from panels import series, panels
            import xml.etree.ElementTree as ET
            x, y = [(50,1),(150,2)], [(200,1),(450,2)]
            self.assertEqual(series(x,-1), [(0,-1),(.1,-2)])
            self.assertEqual(series(y,1), [(0,1),(.25,2)])
            root = ET.fromstring(panels(x,y))
            lines = root.findall(".//{*}polyline")
            self.assertEqual([line.get("points").split()[0] for line in lines], ["74.00,129.00","74.00,304.00"])
            for bad in [[], [(2,0),(2,1)], [(1,0),(3,5)]]:
                with self.assertRaises(ValueError):
                    series(bad,1)
