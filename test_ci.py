import unittest


class Cases(unittest.TestCase):

    def test_workflow(self):
        from pathlib import Path
        file = Path(".github/workflows/check.yml").read_text()
        for term in ["contents: read","persist-credentials: false","exercise.py","unittest discover","--diagnose"]:
            self.assertIn(term,file)
        self.assertNotIn("secrets.",file)
