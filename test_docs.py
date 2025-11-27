import unittest


class Cases(unittest.TestCase):

    def test_decisions(self):
        from pathlib import Path
        import re
        page=Path("docs/Design.md")
        links=re.findall(r"\]\(([^)]+)\)",page.read_text())
        self.assertEqual(len(links),5)
        for f in links:
            self.assertIn("Revisit when",(page.parent/f).read_text())

    def test_recovery_example(self):
        import subprocess,sys
        self.assertEqual(subprocess.check_output([sys.executable,"-B","exercise.py"]).strip(),b"24 frames 24 reads closed True")

    def test_report_boundaries(self):
        from pathlib import Path
        for path in [".github/ISSUE_TEMPLATE/replay.md", ".github/pull_request_template.md"]:
            text=Path(path).read_text().lower()
            self.assertTrue("recordings" in text or "measurements" in text)
        credit = Path("CONTRIBUTING.md").read_text()
        self.assertIn("Imran Chowdhury", credit)
        self.assertIn("earlier eye-movement cursor exercise", credit)
        self.assertIn("No handout or supplied script is distributed", credit)
        self.assertIn("No license is granted", credit)
        self.assertIn("privately",Path("SECURITY.md").read_text())
