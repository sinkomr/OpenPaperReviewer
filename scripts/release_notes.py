#!/usr/bin/env python3
"""Write the notes for a release from CHANGELOG.md, to standard output.

Usage:
    release_notes.py [--since v0.2.3]

The notes hold the changelog section of the current version. With --since,
they also hold the sections of any versions after that one, so a version that
was never released on its own is not lost.

Exits with an error if the changelog has no section for the current version,
or if the current version is not newer than --since.

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = """## Files

- `open-paper-reviewer-plugin-{0}.zip`: upload as a plugin.
- `open-paper-reviewer-skill-{0}.zip`: upload as a skill.
- `open-paper-reviewer-phase-prompts-{0}.zip`: single-phase prompts for other LLMs.
"""


def parse(version):
    match = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", version)
    if not match:
        raise ValueError(f"not a version number: {version!r}")
    return tuple(int(part) for part in match.groups())


def sections(changelog):
    """Return [(version, section text)] in the order of the changelog."""
    parts = re.split(r"^(?=## )", changelog, flags=re.MULTILINE)[1:]
    return [(re.match(r"## (\S+)", part).group(1), part.strip()) for part in parts]


def release_notes(changelog, version, since=None):
    current = parse(version)
    if since is not None and current <= parse(since):
        raise ValueError(f"version {version} is not newer than the latest release, {since}")
    found = sections(changelog)
    if version not in [name for name, _ in found]:
        raise ValueError(f"CHANGELOG.md has no section for {version}")
    if since is None:
        chosen = [text for name, text in found if name == version]
    else:
        chosen = [text for name, text in found if parse(since) < parse(name) <= current]
    return "\n\n".join(chosen + [FILES.format(version)])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--since", help="the latest version already released, for example v0.2.3")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "plugin" / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    try:
        print(release_notes(changelog, manifest["version"], args.since), end="")
    except ValueError as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
