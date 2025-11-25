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

    def test_small_display(self):
        import sys, subprocess, json
        cmd=[sys.executable,"-B","run.py","examples/loop.csv","--diagnose","--display","9","9","--start"]
        d=json.loads(subprocess.check_output(cmd+["0","8"]))
        self.assertEqual(d["diagnostics"]["blocked"][0], [100,[-4,4]])
        self.assertEqual(subprocess.run(cmd+["9","0"],capture_output=True).returncode,2)
