import unittest


class Cases(unittest.TestCase):

    def test_input_bytes(self):
        from run import load
        from pathlib import Path
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as d:
            f = Path(d)/"limit.csv"
            for content in [b"\xff", b"x"*524289]:
                f.write_bytes(content)
                with self.assertRaises(ValueError):
                    load(f)
