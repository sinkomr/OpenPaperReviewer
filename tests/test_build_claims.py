"""Tests for build_claims.py. Run with: python3 -m unittest discover -s tests"""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "good-review"
SCRIPT = ROOT / "plugin" / "skills" / "open-paper-reviewer" / "scripts" / "build_claims.py"

_spec = importlib.util.spec_from_file_location("build_claims", SCRIPT)
builder = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(builder)


class BuildClaimsCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.folder = self.tmp / "review"
        shutil.copytree(FIXTURE, self.folder)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_script(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), str(self.folder), *args],
                              capture_output=True, text=True)

    def edit_text(self, name, old, new):
        path = self.folder / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def first_block(self):
        """The id and file of a headline claim judged Unsupported or Contradicted."""
        claims = json.loads((FIXTURE / "claims.json").read_text(encoding="utf-8"))["claims"]
        claim = next(c for c in claims if c["headline"] and c["verdict"] in ("Unsupported", "Contradicted"))
        for path in (self.folder / "03_scrutiny").glob("*.md"):
            if f"### {claim['id']}" in path.read_text(encoding="utf-8"):
                return claim, "03_scrutiny/" + path.name
        self.fail("no block for a failed headline claim in the fixture")

    def test_fixture_has_no_problems(self):
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("0 problem(s)", result.stdout)

    def test_write_reproduces_the_fixture_claims(self):
        result = self.run_script("--write")
        self.assertEqual(result.returncode, 0, result.stdout)
        built = json.loads((self.folder / "claims.json").read_text(encoding="utf-8"))["claims"]
        expected = json.loads((FIXTURE / "claims.json").read_text(encoding="utf-8"))["claims"]
        keys = ("id", "tier", "headline", "verdict", "severity", "confidence", "summary")
        self.assertEqual([{k: c[k] for k in keys} for c in built], [{k: c[k] for k in keys} for c in expected])

    def test_headline_rule_is_reported(self):
        claim, block_file = self.first_block()
        text = (self.folder / block_file).read_text(encoding="utf-8")
        block = text[text.index(f"### {claim['id']}"):]
        old = block[block.index("- **Severity:**"):].split("\n", 1)[0]
        self.edit_text(block_file, old, "- **Severity:** Minor")
        result = self.run_script()
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"{claim['id']}", result.stdout)
        self.assertIn("must be Critical", result.stdout)

    def test_missing_block_is_reported(self):
        claim, block_file = self.first_block()
        self.edit_text(block_file, f"### {claim['id']}", "### Z-99")
        result = self.run_script()
        self.assertIn(f"{claim['id']}: in the registry but has no verdict block", result.stdout)
        self.assertIn("Z-99: has a verdict block", result.stdout)

    def test_difference_from_claims_json_is_reported(self):
        def change(data):
            data["claims"][0]["confidence"] = "Low" if data["claims"][0]["confidence"] != "Low" else "High"
        path = self.folder / "claims.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(json.dumps(data), encoding="utf-8")
        result = self.run_script()
        self.assertEqual(result.returncode, 1)
        self.assertIn("confidence is", result.stdout)


    def test_written_claims_pass_the_validator(self):
        self.edit_text("03_scrutiny/group_B.md", "- **Basis:** paper: Table 1", "- **Basis:** paper: Table 1; Sec. 2")
        self.assertEqual(self.run_script("--write").returncode, 0)
        validator = SCRIPT.with_name("validate_review.py")
        result = subprocess.run([sys.executable, str(validator), str(self.folder)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_basis_entries(self):
        self.assertEqual(builder.basis_entries("paper: Fig. 2; Sec. IV p. 5; C-003"),
                         ["paper: Fig. 2", "paper: Sec. IV p. 5", "C-003"])
        self.assertEqual(builder.basis_entries("paper: Fig. 1, C-002, C-004"), ["paper: Fig. 1", "C-002", "C-004"])


class QuoteMatchCase(unittest.TestCase):
    def check(self, quote, paper):
        claims = [{"id": "A-01", "text": quote}]
        only_words, missing = builder.check_quotes(claims, paper)
        return "missing" if missing else "words" if only_words else "exact"

    def test_line_breaks_ligatures_and_hyphenation(self):
        paper = "The ﬁlms were grown by sput-\ntering at 300 °C and show\na sharp transition."
        self.assertEqual(self.check("films were grown by sputtering at 300 °C and show a sharp transition", paper), "exact")

    def test_citation_numbers_match_as_words_only(self):
        paper = "demonstrated to enhance film texture in NbN and TiN,4,18 and thus was chosen"
        self.assertEqual(self.check("demonstrated to enhance film texture in NbN and TiN, and thus was chosen", paper), "words")

    def test_ellipses_and_several_passages(self):
        paper = "First we see an effect clearly. Much later text. Then a second claim appears here."
        quote = '"First we see an effect … clearly" / "a second claim appears here"'
        self.assertEqual(self.check(quote, paper), "exact")

    def test_paraphrase_is_missing(self):
        self.assertEqual(self.check("the results are entirely different from this", "The data agree with the model."), "missing")


if __name__ == "__main__":
    unittest.main()
