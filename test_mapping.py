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

    def test_boundaries(self):
            from mapping import Axis
            x = Axis()
            self.assertEqual([x.condition(v) for v in [-9, -.5, .5, 9]], [-4, 0, 0, 4])
            self.assertEqual(x.step(.8), -4)
            self.assertEqual(Axis(polarity=1, gain=3).step(-.8), -2)
            for change in [dict(dead=4), dict(polarity=0), dict(gain=float("nan")), dict(center=True)]:
                with self.assertRaises(ValueError):
                    Axis(**change)
            for value in [None, True, float("inf"), float("nan")]:
                with self.assertRaises(ValueError):
                    x.condition(value)

    def test_edges_and_reversal(self):
        from pointer import Display
        d = Display(10, 7)
        p = d.move((4, 3), (8, -9))
        self.assertEqual(p, (0, 6))
        self.assertEqual(d.move(p, (-1, 1)), (5, 1))
        self.assertEqual(d.move(p, (-.8, .8), legacy=True), p)
        with self.assertRaises(ValueError):
            d.move(p, (1, None))
        self.assertEqual(p, (0, 6))
        with self.assertRaises(ValueError):
            Display(0, 100)

    def test_narrow(self):
        from pointer import Display, Axis
        axes = Axis(polarity=1), Axis(gain=2)
        self.assertEqual(Display(1,9).move((0,5),(1,1),axes), (0,3))
        self.assertEqual(Display(9,1).move((0,0),(1,1),axes), (5,0))
        for p in [(9,0), (False,0), (1,)]:
            with self.assertRaises(ValueError):
                Display(9,1).move(p,(0,0))

    def test_independent_zero(self):
            from neutral import calibrate
            from pointer import Display
            axes = calibrate([(1, -2), (1.1, -2), (1, -2.1)])
            self.assertEqual(Display().move((7, 7), (1, -2), axes), (7, 7))
            for rows in [[], [(0, 0)] * 2 + [(1, 0)], [(0,)] * 3, [(0, 5)] * 3]:
                with self.assertRaises(ValueError):
                    calibrate(rows)
    def test_recenter(self):
        from mapping import Axis
        from neutral import recenter
        x, y = recenter([(1,-1)]*3, (Axis(polarity=1, gain=2), Axis(dead=.25)))
        self.assertEqual((x.step(2),y.step(-.6)), (2,-2))

    def test_cadence(self):
        from cadence import plateau
        self.assertEqual([plateau(n) for n in (10,20,100)],[(110,90),(60,90),(0,90)])
        with self.assertRaises(ValueError):
            plateau(0)
