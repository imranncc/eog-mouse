import unittest


class Cases(unittest.TestCase):

    def test_frame_cli(self):
        import sys, subprocess, json
        data=json.loads(subprocess.check_output([sys.executable,"-B","run.py","examples/loop.csv","--frames"]))
        self.assertEqual((len(data), data[12]["raw"][0], data[12]["volts"][0]), (24,-7,-4))
