import unittest


class Cases(unittest.TestCase):

    def test_frame_cli(self):
        import sys, subprocess, json
        data=json.loads(subprocess.check_output([sys.executable,"-B","run.py","examples/loop.csv","--frames"]))
        self.assertEqual((len(data), data[12]["raw"][0], data[12]["volts"][0]), (24,-7,-4))

    def test_report(self):
        import sys, subprocess, json
        cmd=[sys.executable,"-B","run.py","examples/loop.csv","--diagnose"]
        d=json.loads(subprocess.check_output(cmd))["diagnostics"]
        self.assertEqual((d["first_ms"],d["gaps"],d["blocked"]),(100,[1500],[]))
        self.assertEqual(subprocess.run(cmd+["--frames"],capture_output=True).returncode,2)

    def test_cli_axes(self):
        import sys, subprocess, json
        cmd=[sys.executable,"-B","run.py","examples/loop.csv","--frames","--x"]
        self.assertEqual(json.loads(subprocess.check_output(cmd+["1","10","4",".5"]))[2]["point"], [168,94])
        self.assertEqual(subprocess.run(cmd+["1","nan","4",".1"],capture_output=True).returncode,2)
