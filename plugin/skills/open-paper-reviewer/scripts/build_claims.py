#!/usr/bin/env python3
"""Do the bookkeeping of a review: check its verdict blocks and build claims.json.

Usage:
    build_claims.py <review folder> [--paper <paper text file>] [--write]

Reads 02_claims_registry.md and the verdict blocks in 03_scrutiny/, and reports:

- claims in the registry with no verdict block, and blocks for claims that are not in it;
- verdict, severity and confidence values outside the rubric;
- a severity on a Supported claim, or none on any other;
- a headline claim whose severity breaks the rubric's headline rule;
- a blocked claim judged Supported;
- with --paper, claim texts that cannot be found in the paper's text;
- if claims.json exists, every claim whose values there differ from its block;
- the count of claims by verdict and by severity.

Run it after each Phase 3 group, to catch a problem while the claim is still in
view, and in Phase 7. With --write it also writes claims.json from the registry and
the blocks, keeping any summary already in an existing claims.json when a block has
no Summary line. Exit status 1 means problems were found.

The paper text can come from any extraction, such as `pdftotext paper.pdf` (not
-layout, which interleaves the lines of two-column pages).
Extraction mangles some symbols and line breaks, so a claim text that is not found
is a warning to check by hand, not proof that the quote is wrong.

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

RUBRIC = Path(__file__).resolve().parents[1] / "references" / "rubric.json"
ID = r"[A-Z]+-\d+[a-z]?"
HEADLINE_SEVERITY = {"Unsupported": "Critical", "Contradicted": "Critical", "Partially Supported": "Major"}
NO_SEVERITY = ("", "none", "—", "-", "n/a")


def values(rubric, key):
    return [entry["value"] for entry in rubric[key]]


def entries(text, level="###"):
    """Split markdown into {id: body} at headings like '### A-01' or '### A-01: title'."""
    found = {}
    duplicates = []
    parts = re.split(rf"^{level} ({ID})\b[^\n]*\n", text, flags=re.MULTILINE)
    for claim_id, body in zip(parts[1::2], parts[2::2]):
        body = re.split(r"^#{1,3} ", body, maxsplit=1, flags=re.MULTILINE)[0]
        if claim_id in found:
            duplicates.append(claim_id)
        found[claim_id] = body
    return found, duplicates


def field(body, label):
    match = re.search(rf"^\s*[-*]\s*\*\*{re.escape(label)}[:.]?\*\*:?\s*(.*)$", body, re.MULTILINE)
    return match.group(1).strip() if match else None


def unquote(text):
    text = text.strip()
    if len(text) >= 2 and text[0] in "\"“'‘" and text[-1] in "\"”'’":
        return text[1:-1].strip()
    return text


def ids_in(text):
    return re.findall(ID, text or "")


def normalise(text):
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("­", "")
    text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", text)
    for chars, plain in (("‘’′`", "'"), ("“”″", '"'), ("–—−‐‑", "-"), ("×", "x")):
        text = re.sub(f"[{chars}]", plain, text)
    text = re.sub(r"[^\w%.,;:+=<>/()'\"-]+", " ", text)
    return re.sub(r"\s+", " ", text).strip().casefold()


def words(text):
    """Letters only: what survives citation numbers, symbols and broken lines."""
    return re.sub(r"[^a-z]+", " ", normalise(text)).strip()


ELLIPSIS = r"\s*(?:…|\.\.\.|\[\.\.\.\]|\[…\])\s*"


def pieces(quote):
    """The stretches of paper text a claim quotes: each quoted passage, split at ellipses.

    A claim text is usually one passage; some join several, each in quotation marks; text outside them
    that is long enough is checked too.
    """
    plain = re.sub(r"[“”″]", '"', quote)
    passages = [part for part in plain.split('"') if len(part.strip(" /;,.")) >= 12] or [plain]
    return [part for passage in passages for part in re.split(ELLIPSIS, passage) if part.strip(' "')]


def found(parts, paper):
    return all(part and part in paper for part in parts)


def check_quotes(claims, paper_text):
    """Return (ids found only as words, ids not found at all)."""
    exact, loose = normalise(paper_text), words(paper_text)
    only_words, missing = [], []
    for claim in claims:
        if not claim["text"]:
            continue
        parts = pieces(claim["text"])
        if found([normalise(part).strip(' "') for part in parts], exact):
            continue
        if found([words(part) for part in parts], loose):
            only_words.append(claim["id"])
        else:
            missing.append(claim["id"])
    return only_words, missing


def basis_entries(text):
    """Split a Basis line into claims.json entries: "paper: <location>" or a citation id.

    A line such as "paper: Fig. 2; Sec. IV; C-003" lists two paper locations, so every
    part that is not a citation id is a paper location, written with the prefix.
    """
    entries = []
    for part in (part.strip() for part in text.split(";")):
        if not part:
            continue
        if part.casefold().startswith("paper:"):
            part = part[6:].strip()
        for item in re.split(r",\s*(?=C-\d{3}\b)", part):
            item = item.strip()
            entries.append(item if re.fullmatch(r"C-\d{3,}", item) else f"paper: {item}")
    return entries


def build(folder, rubric):
    problems, warnings = [], []
    registry_text = (folder / "02_claims_registry.md").read_text(encoding="utf-8")
    registry, dup_registry = entries(registry_text)
    problems += [f"{claim_id}: two registry entries" for claim_id in dup_registry]

    blocks, dup_blocks = {}, []
    for path in sorted((folder / "03_scrutiny").glob("*.md")):
        found, duplicates = entries(path.read_text(encoding="utf-8"))
        dup_blocks += duplicates + [claim_id for claim_id in found if claim_id in blocks]
        blocks.update({claim_id: (path.name, body) for claim_id, body in found.items()})
    problems += [f"{claim_id}: two verdict blocks" for claim_id in sorted(set(dup_blocks))]

    verdicts, severities, confidences = values(rubric, "verdict"), values(rubric, "severity"), values(rubric, "confidence")
    claims = []
    for claim_id, entry in registry.items():
        if claim_id not in blocks:
            problems.append(f"{claim_id}: in the registry but has no verdict block in 03_scrutiny/")
            continue
        file_name, block = blocks[claim_id]
        where = f"{claim_id} ({file_name})"
        tier_text = field(entry, "Tier") or ""
        tier = int(tier_text[0]) if tier_text[:1].isdigit() else None
        headline_text = (field(entry, "Headline") or "").casefold()
        headline = headline_text.startswith("yes")
        block_headline = (field(block, "Headline") or "").casefold()
        if block_headline and block_headline.startswith("yes") != headline:
            problems.append(f"{where}: Headline is {block_headline!r} in the block but {headline_text!r} in the registry")

        verdict = field(block, "Verdict")
        severity = field(block, "Severity") or ""
        confidence = field(block, "Confidence")
        if verdict not in verdicts:
            problems.append(f"{where}: verdict {verdict!r} is not in the rubric")
        if confidence not in confidences:
            problems.append(f"{where}: confidence {confidence!r} is not in the rubric")
        severity = None if severity.casefold().split(" (")[0] in NO_SEVERITY else severity
        if verdict == "Supported" and severity:
            problems.append(f"{where}: a Supported claim has no severity, found {severity!r}")
        if verdict in verdicts and verdict != "Supported":
            if severity not in severities:
                problems.append(f"{where}: a {verdict} claim needs a severity from the rubric, found {severity!r}")
            elif headline and HEADLINE_SEVERITY.get(verdict) not in (None, severity):
                problems.append(
                    f"{where}: headline claim judged {verdict} must be {HEADLINE_SEVERITY[verdict]}, not {severity}. "
                    "Either the severity follows the rule, or the claim is not headline: settle which now, in the registry and the block"
                )
        blocked_by = [other for other in ids_in(field(block, "Blocked by")) if other != claim_id]
        if blocked_by and verdict == "Supported":
            problems.append(f"{where}: blocked by {', '.join(blocked_by)} but judged Supported")
        basis = basis_entries(field(block, "Basis") or "")
        claims.append({
            "id": claim_id,
            "group": re.match(r"[A-Z]+", claim_id).group(0),
            "text": unquote(field(entry, "Text (verbatim)") or ""),
            "location": field(entry, "Location") or "",
            "type": (field(entry, "Type") or "").split()[0].strip(",;") if field(entry, "Type") else "",
            "tier": tier,
            "headline": headline,
            "verdict": verdict,
            "severity": severity,
            "confidence": confidence,
            "blocked_by": blocked_by,
            "depends_on": [other for other in ids_in(field(entry, "Depends on")) if other != claim_id],
            "basis": basis,
            "summary": field(block, "Summary") or "",
        })
    problems += [f"{claim_id}: has a verdict block in {blocks[claim_id][0]} but no registry entry"
                 for claim_id in blocks if claim_id not in registry]
    return claims, problems, warnings


def compare(claims, existing):
    old = {claim.get("id"): claim for claim in existing.get("claims", []) if isinstance(claim, dict)}
    differences = []
    for claim in claims:
        before = old.get(claim["id"])
        if before is None:
            differences.append(f"{claim['id']}: not in claims.json")
            continue
        for key in ("verdict", "severity", "confidence", "headline", "tier"):
            if before.get(key) != claim[key]:
                differences.append(f"{claim['id']}: {key} is {before.get(key)!r} in claims.json but {claim[key]!r} in its block or the registry")
    differences += [f"{claim_id}: in claims.json but not in the registry" for claim_id in old if claim_id not in {c["id"] for c in claims}]
    return differences


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--paper", type=Path, help="the paper's text, from any extraction")
    parser.add_argument("--write", action="store_true", help="write claims.json")
    args = parser.parse_args()

    rubric = json.loads(RUBRIC.read_text(encoding="utf-8"))
    claims, problems, warnings = build(args.folder, rubric)

    if args.paper:
        only_words, missing = check_quotes(claims, args.paper.read_text(encoding="utf-8", errors="replace"))
        warnings += [f"{claim_id}: claim text matches the paper only when numbers and symbols are ignored; check its numbers by hand"
                     for claim_id in only_words]
        warnings += [f"{claim_id}: claim text not found in the paper text; check it by hand" for claim_id in missing]
        quoted = sum(1 for claim in claims if claim["text"])
        print(f"claim texts in the paper text: {quoted - len(only_words) - len(missing)} exact, "
              f"{len(only_words)} as words only, {len(missing)} not found, of {quoted}")

    claims_path = args.folder / "claims.json"
    existing = json.loads(claims_path.read_text(encoding="utf-8")) if claims_path.is_file() else None
    if existing and not args.write:
        problems += compare(claims, existing)
    if args.write:
        summaries = {c.get("id"): c.get("summary", "") for c in (existing or {}).get("claims", []) if isinstance(c, dict)}
        for claim in claims:
            claim["summary"] = claim["summary"] or summaries.get(claim["id"], "")
        missing_summary = [claim["id"] for claim in claims if not claim["summary"]]
        warnings += [f"{claim_id}: no summary yet; add one line to claims.json" for claim_id in missing_summary]
        claims_path.write_text(json.dumps({"schema_version": "0.1", "claims": claims}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {claims_path} with {len(claims)} claims")

    print("verdicts: " + ", ".join(f"{n} {v}" for v, n in Counter(c["verdict"] for c in claims).most_common()))
    print("severities: " + ", ".join(f"{n} {s}" for s, n in Counter(c["severity"] or "none" for c in claims).most_common()))
    print(f"headline claims: {sum(c['headline'] for c in claims)}")
    for line in problems:
        print(f"problem: {line}")
    for line in warnings:
        print(f"warning: {line}")
    print(f"{len(problems)} problem(s), {len(warnings)} warning(s)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
