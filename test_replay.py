import unittest


class Cases(unittest.TestCase):

    def test_virtual_run(self):
        from replay import replay
        data = [(5,0,0),(15,.8,-1.7),(30,0,0)]
        first, mid, last = replay(data)
        self.assertEqual((first.elapsed, mid.elapsed, last.elapsed), (0,10,15))
        self.assertEqual((mid.point, mid.legacy), ((156,98),(160,95)))
        self.assertTrue(last.event)
        self.assertEqual(list(replay(data)), [first, mid, last])
        for bad in [(5,0,0), (6,0,float("nan"))]:
            it = replay([data[0], bad])
            next(it)
            with self.assertRaises(ValueError):
                next(it)

    def test_y_only(self):
        from replay import replay
        self.assertFalse(any(f.event for f in replay([(0,0,0),(5,0,4),(10,0,0)])))

    def test_gap(self):
        from replay import replay
        for gap in (250,251):
            f = list(replay([(0,0,0),(10,2,0),(10+gap,0,0)]))[-1]
            self.assertEqual(f.event,gap==250)
            self.assertEqual(f.point,(150,90))

    def test_gap_inside_cooldown(self):
        from replay import replay
        rows = [(0,0,0),(1,1,0),(2,0,0),(253,0,0),(254,1,0),(255,0,0)]
        self.assertEqual([f.ms for f in replay(rows) if f.event], [2])

    def test_initial_position(self):
        from replay import replay
        from pointer import Display
        f=next(replay([(1,-1,1)],display=Display(100,40),start=(98,1)))
        self.assertEqual((f.point,f.legacy),((99,0),(99,0)))
        with self.assertRaises(ValueError):
            next(replay([(1,0,0)],start=(-1,0)))

    def test_example(self):
            from run import load, summary, replay
            rows = list(replay(load("examples/loop.csv")))
            self.assertEqual(summary(rows)["candidates"], [150,500,1000])
            self.assertEqual(rows[2].point, (156,94))
            self.assertEqual(rows[12].volts, (-4,2.3))
            self.assertEqual(rows[-1].elapsed, 400)

    def test_no_partial_output(self):
            import tempfile, subprocess, sys
            from pathlib import Path
            with tempfile.TemporaryDirectory() as folder:
                f = Path(folder)/"bad.csv"
                for data in ["ms,ai0,ai1\n0,0,0\n1,inf,0", "0"*524289]:
                    f.write_text(data)
                    p = subprocess.run([sys.executable,"-B","run.py",str(f)],capture_output=True)
                    self.assertEqual((p.returncode,p.stdout),(2,b""))

    def test_rest(self):
            import subprocess, sys, json
            cmd = [sys.executable,"-B","run.py","examples/rest.csv","--neutral"]
            p = subprocess.run(cmd+["examples/rest.csv"], capture_output=True)
            self.assertEqual(json.loads(p.stdout)["final"], [160,90])
            self.assertEqual(subprocess.run(cmd+["examples/loop.csv"],capture_output=True).returncode,2)
