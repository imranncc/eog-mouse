import unittest


class Cases(unittest.TestCase):

    def test_axis_order_and_negative_fraction(self):
            from mapping import legacy_pair
            self.assertEqual(legacy_pair(1.7, -2.9), (-5, 10))
            self.assertEqual(legacy_pair(.8, -.8), (0, 0))
    def test_observed_moves(self):
        from mapping import legacy_pair
        for pair, expected in [((.8,-.8),(0,0)), ((1.9,-2.5),(-5,10)), ((7,-9),(-20,20)), ((.5,-.5),(0,0))]:
            self.assertEqual(legacy_pair(*pair), expected)

    def test_condition_domain(self):
        from mapping import Axis
        self.assertEqual([Axis().condition(v) for v in (-5,-.51,-.5,.5,.51,5)], [-4,-.51,0,0,.51,4])
