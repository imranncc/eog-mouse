import unittest


class Cases(unittest.TestCase):

    def test_drive(self):
        from session import drive
        from unittest.mock import Mock
        d=Mock()
        d.read.side_effect=[(.8,-.8),(1,2)]
        frames=[]
        start=Mock(return_value=(20,20))
        count=drive(lambda _:d, iter([0,1,4,5]).__next__,
                    [set(), {"space"}, set(), {"e"}, set()], start, frames.append)
        self.assertEqual((count, [f.point for f in frames]), (2,[(16,24),(11,14)]))
        self.assertEqual(frames[0].legacy,(20,20))
        start.assert_called_once()
        d.close.assert_called_once()
