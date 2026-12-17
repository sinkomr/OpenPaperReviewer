"""Tests for integrity_screen.py on synthetic PDFs with planted problems.

Skipped where numpy, Pillow, pdfplumber or pdfimages is not installed: the screen is an
optional addendum and the rest of the method does not need them.
"""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "plugin" / "skills" / "open-paper-reviewer" / "scripts" / "integrity_screen.py"
HAVE_DEPENDENCIES = all(importlib.util.find_spec(name) for name in ("numpy", "PIL", "pdfplumber")) and shutil.which("pdfimages")

if HAVE_DEPENDENCIES:
    sys.path.insert(0, str(Path(__file__).parent))
    import integrity_cases as cases


@unittest.skipUnless(HAVE_DEPENDENCIES, "numpy, Pillow, pdfplumber and pdfimages are needed")
class IntegrityScreenCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def screen(self, builder):
        pdf, expected = builder(self.tmp / "case.pdf")
        out = self.tmp / "out"
        result = subprocess.run([sys.executable, str(SCRIPT), str(pdf), "--out", str(out), "--json"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads((out / "integrity_screen.json").read_text(encoding="utf-8"))
        return Counter(flag["check"] for flag in report["flags"]), expected, out

    def test_planted_plotted_data_are_flagged(self):
        found, expected, _ = self.screen(cases.plotted_case)
        for check, count in expected.items():
            self.assertGreaterEqual(found[check], count, (check, found))

    def test_planted_images_are_flagged(self):
        found, expected, out = self.screen(cases.image_case)
        self.assertEqual(found["image appears twice"], 1, found)
        self.assertEqual(found["image region appears twice"], 1, found)
        self.assertTrue(list(out.glob("flag-*-a.png")))

    def test_clean_case_raises_nothing(self):
        found, _, out = self.screen(cases.clean_case)
        self.assertEqual(sum(found.values()), 0, found)
        self.assertIn("No flags.", (out / "integrity_screen.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
