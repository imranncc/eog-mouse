import unittest


class Cases(unittest.TestCase):

    def test_cancel_race(self):
        from reader import acquire
        from unittest.mock import Mock
        for cancel, calls in [([True],0),([False,True],1)]:
            d = Mock()
            d.read.return_value=(1,2)
            with acquire(lambda _:d, lambda:1, [{"s"}], cancelled=iter(cancel).__next__) as rows:
                self.assertEqual(list(rows), [])
            self.assertEqual(d.read.call_count, calls)
            d.close.assert_called_once()
