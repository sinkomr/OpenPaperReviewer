"""Tests for scripts/release_notes.py, which the release workflow runs."""
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("release_notes", ROOT / "scripts" / "release_notes.py")
notes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(notes)

CHANGELOG = """# Changelog

Intro.

## 0.10.0 (2027-02-01)

Ten.

## 0.9.1 (2027-01-02)

Nine one.

## 0.9.0 (deprecated)

Nine.
"""


class ReleaseNotes(unittest.TestCase):
    def test_includes_versions_that_were_never_released(self):
        text = notes.release_notes(CHANGELOG, "0.10.0", "v0.9.0")
        self.assertIn("Ten.", text)
        self.assertIn("Nine one.", text)
        self.assertNotIn("Nine.\n", text)
        self.assertNotIn("Intro.", text)
        self.assertIn("open-paper-reviewer-plugin-0.10.0.zip", text)

    def test_without_since_only_the_current_version(self):
        text = notes.release_notes(CHANGELOG, "0.9.1")
        self.assertIn("Nine one.", text)
        self.assertNotIn("Ten.", text)

    def test_refuses_an_old_or_undocumented_version(self):
        for version, since in (("0.9.1", "v0.9.1"), ("0.9.1", "v0.10.0"), ("0.11.0", "v0.10.0")):
            with self.subTest(version=version, since=since), self.assertRaises(ValueError):
                notes.release_notes(CHANGELOG, version, since)

    def test_the_repository_changelog_covers_the_current_version(self):
        version = json.loads((ROOT / "plugin/.claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"]
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn(f"## {version}", notes.release_notes(changelog, version))


if __name__ == "__main__":
    unittest.main()
