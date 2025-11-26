import unittest


class Cases(unittest.TestCase):

    def test_order(self):
        from traceio import samples
        self.assertEqual(list(samples(["ms,ai0,ai1","12,-1,2"])),[(12,-1,2)])
        with self.assertRaisesRegex(ValueError, "expected"):
            list(samples(["ms,ai1,ai0","12,-1,2"]))

    def test_trace_contract(self):
            from io import StringIO
            from traceio import samples
            header = "ms,ai0,ai1\n"
            self.assertEqual(list(samples(StringIO(header + "1,2,-3"))), [(1, 2, -3)])
            for data in ["", "ms,ai1,ai0\n1,0,1", header, header+"9,nan,1", header+"0,0,0\n0,0,0", header+"1,1", header+"-1,0,0"]:
                with self.assertRaises(ValueError):
                    list(samples(StringIO(data)))
            with self.assertRaisesRegex(ValueError, "row 3"):
                list(samples(StringIO(header+"0,0,0\n1,0,inf")))

    def test_stream_limit(self):
            from traceio import samples
            def lines():
                yield "ms,ai0,ai1\n"
                for i in range(10001):
                    yield f"{i},1,1\n"
            it = samples(lines())
            for i in range(10000):
                self.assertEqual(next(it).ms,i)
            with self.assertRaisesRegex(ValueError, "row 10002"):
                next(it)
            self.assertEqual(next(samples(["ms,ai0,ai1","86400000,0,0"])).ms,86400000)
            with self.assertRaises(ValueError):
                next(samples(["ms,ai0,ai1","86400001,0,0"]))

    def test_stops(self):
        from controls import capture
        for stop in ("esc", "e"):
            for start in ("s", "space"):
                it = iter([1, 2])
                self.assertEqual(list(capture(it, [set(), {start}, {stop}, set()])), [1])
                self.assertEqual(next(it), 2)
                self.assertEqual(list(capture(iter([1]), [{start, stop}])), [])
        self.assertEqual(list(capture(iter([]), [{"s"}])), [])

    def test_key_contract(self):
        from controls import capture
        for key in ["S"," ","Space"]:
            self.assertEqual(list(capture(iter([2,3]), [{key},{"ESC","S"}])), [2])
        for bad in ["s",{"q"},{1}]:
            source=iter([1])
            with self.assertRaises(ValueError):
                list(capture(source,[bad]))
            self.assertEqual(next(source),1)

    def test_reader_cleanup(self):
        from unittest.mock import Mock
        from reader import acquire
        for values, error in [([(1,2), OSError()], OSError), ([(1,2),(3,)], ValueError), ([(1,2),(3,4)], ValueError)]:
            dev = Mock()
            dev.read.side_effect = values
            factory = Mock(return_value=dev)
            with self.assertRaises(error):
                with acquire(factory, lambda: 10, [{"s"},set()]) as rows:
                    self.assertEqual(next(rows), (10,1,2))
                    next(rows)
            factory.assert_called_once_with(("Dev1/ai0","Dev1/ai1"))
            dev.close.assert_called_once_with()

    def test_idle_stop(self):
        from unittest.mock import Mock
        from reader import acquire
        dev = Mock()
        with acquire(lambda names: dev, lambda: 1, [set(), {"esc"}]) as rows:
            self.assertEqual(list(rows), [])
        dev.read.assert_not_called()
        dev.close.assert_called_once_with()

    def test_expired(self):
        from reader import acquire
        from unittest.mock import Mock
        d = Mock()
        d.read.return_value = (1,2)
        with acquire(lambda _:d, lambda:0, [{"s"},set()]) as it:
            self.assertEqual(next(it), (0,1,2))
        self.assertEqual(list(it), [])
        d.read.assert_called_once()
        d.close.assert_called_once_with()

    def test_runtime_imports(self):
            import ast, pathlib
            allowed = {"argparse","csv","io","json","dataclasses","math","pathlib","typing","collections","statistics","contextlib","hashlib"}
            paths = [p for p in pathlib.Path(".").glob("*.py") if not p.name.startswith("test_")]
            allowed.update(p.stem for p in paths)
            for path in paths:
                for n in ast.walk(ast.parse(path.read_text(encoding="utf8"))):
                    if isinstance(n, ast.Import):
                        self.assertTrue(all(a.name in allowed for a in n.names), path)
                    elif isinstance(n, ast.ImportFrom):
                        self.assertIn(n.module, allowed)
