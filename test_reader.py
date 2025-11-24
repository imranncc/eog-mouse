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

    def test_deadline(self):
        from unittest.mock import Mock
        from reader import acquire
        for end in (19,20,21):
            d=Mock()
            d.read.return_value=(1,2)
            with acquire(lambda _:d, iter([0,end]).__next__, [{"s"}], timeout_ms=20) as rows:
                if end>20:
                    with self.assertRaises(TimeoutError):
                        next(rows)
                else:
                    self.assertEqual(next(rows), (end,1,2))
            d.read.assert_called_once_with(timeout_ms=20)
            d.close.assert_called_once()

    def test_dual_failure(self):
        from reader import acquire
        from unittest.mock import Mock
        d=Mock()
        d.read.side_effect=TimeoutError("timeout")
        d.close.side_effect=OSError("close")
        with self.assertRaises(ExceptionGroup) as pair:
            with acquire(lambda _:d, lambda:0, [{"s"}]) as rows:
                next(rows)
        self.assertEqual([str(e) for e in pair.exception.exceptions], ["timeout","close"])
        d.close.assert_called_once()
