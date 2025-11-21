import unittest


class Cases(unittest.TestCase):

    def test_order(self):
        from traceio import samples
        self.assertEqual(list(samples(["ms,ai0,ai1","12,-1,2"])),[(12,-1,2)])
        with self.assertRaisesRegex(ValueError, "expected"):
            list(samples(["ms,ai1,ai0","12,-1,2"]))
