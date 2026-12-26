#!/usr/bin/env python3
"""Find open copies of cited works, and download papers from arXiv, in few requests.

Usage:
    open_copies.py find <references.json> [--json] [--timeout 30]
    open_copies.py pdf <arXiv id, with or without a version> <folder> [--timeout 60]

find: takes the same JSON list as verify_citations.py, [{"id": "12",
"reference": "Authors, Title, Venue (year)", "identifier": "doi:..."}], and
lists open copies of each work. It asks OpenAlex for all DOIs together, then
searches arXiv by title words and first author, several works per request, for
those with no arXiv copy listed. A copy found by the title search is a
candidate: confirm that it is the same work before using it.

pdf: saves <id>v<n>.pdf from the public copy of arXiv on Google Cloud Storage
(bucket arxiv-dataset), and from arxiv.org only when the copy lacks it.
Without a version it takes the newest one the copy holds, which can be behind
arxiv.org by a few days; give the version when it matters.

Standard library only. Contacts api.openalex.org, export.arxiv.org,
storage.googleapis.com and arxiv.org, and sends identifiers, title words and
first authors of the cited works, nothing else.
"""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import sys
import urllib.error
import urllib.parse
from pathlib import Path

# Loaded by path, so that it also works under `python3 -I`, which leaves the script's folder out of sys.path.
_spec = importlib.util.spec_from_file_location("verify_citations", Path(__file__).resolve().with_name("verify_citations.py"))
verify = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(verify)

ARXIV_ID = re.compile(r"(?:arxiv:)?((?:\d{4}\.\d{4,5})|(?:[a-z-]+(?:\.[a-z]{2})?/\d{7}))(v[1-9]\d*)?", re.IGNORECASE)
BUCKET = "arxiv-dataset"
OPENALEX_PAUSE = 0.2
OPENALEX_BATCH = 50
TITLE_BATCH = 8  # title searches per arXiv request
TITLE_WORDS = 3


# ---------------------------------------------------------------- find

def openalex_works(dois, timeout):
    """{lower-case DOI: {"title", "first_author", "copies"}} for the DOIs OpenAlex knows."""
    query = {"filter": "doi:" + "|".join(dois), "per-page": len(dois), "select": "doi,title,authorships,locations"}
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(query)
    works = {}
    for work in json.loads(verify.fetch(url, timeout)).get("results") or []:
        doi = (work.get("doi") or "").lower().partition("doi.org/")[2]
        authors = work.get("authorships") or []
        copies = []
        for place in work.get("locations") or []:
            address = place.get("pdf_url") or place.get("landing_page_url")
            if place.get("is_oa") and address:
                copies.append({"source": (place.get("source") or {}).get("display_name") or "unnamed source",
                               "version": place.get("version") or "version not stated", "url": address})
        name = ((authors[0].get("author") or {}).get("display_name") or "") if authors else ""
        works[doi] = {"title": plain(work.get("title")), "first_author": name.split()[-1] if name.split() else "",
                      "copies": copies}
    return works


def plain(title):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", title or "")).split())


def title_words(title):
    return {word for word in verify.fold(title).split() if len(word) > 2}


def title_query(title, author):
    """An arXiv query on the longest title words and the first author, or None if too little is known."""
    words = [word for word in dict.fromkeys(verify.fold(title).split()) if len(word) > 3 and word.isalpha()]
    words = sorted(words, key=len, reverse=True)[:TITLE_WORDS]
    names = verify.fold(author).split()
    if len(words) < 2 or not names:
        return None
    return "(" + " AND ".join([f"ti:{word}" for word in words] + [f"au:{names[-1]}"]) + ")"


def same_title(one, other):
    first, second = title_words(one), title_words(other)
    return bool(first and second) and len(first & second) / max(len(first), len(second)) >= 0.6


def on_arxiv(copy):
    return "arxiv.org" in copy["url"].lower() or "10.48550/arxiv" in copy["url"].lower()


def find(items, timeout):
    results, by_doi = [], {}
    for item in items:
        kind, value = verify.parse_identifier(item.get("identifier"), item.get("url"))
        result = {"id": item.get("id", "?"), "identifier": f"{kind}:{value}" if kind else None, "copies": [], "searches": {}}
        results.append(result)
        if kind == "arxiv":
            result["copies"].append({"source": "arXiv", "version": "the cited work itself", "url": f"https://arxiv.org/abs/{value}"})
        elif kind == "doi":
            by_doi.setdefault(value.lower(), []).append(result)
        else:
            result["searches"]["OpenAlex"] = "not searched: no DOI"

    works, to_search = {}, []
    # In an OpenAlex filter a comma separates filters and a bar separates values.
    askable = [doi for doi in by_doi if not re.search(r"[,|]", doi)]
    for start in range(0, len(askable), OPENALEX_BATCH):
        chunk = askable[start:start + OPENALEX_BATCH]
        try:
            works.update(verify.paced("openalex", OPENALEX_PAUSE, lambda: openalex_works(chunk, timeout)))
            failure = None
        except verify.LOOKUP_ERRORS as exc:
            failure = f"failed: {exc}"
        for doi in chunk:
            for result in by_doi[doi]:
                known = works.get(doi)
                result["searches"]["OpenAlex"] = failure or (
                    "not in OpenAlex" if known is None else f"{len(known['copies'])} open copies listed")
                result["copies"] += known["copies"] if known else []
    # Works OpenAlex does not describe: Crossref gives the title and first author to search with.
    unknown = [("doi", doi) for doi in by_doi if doi not in works]
    records = verify.resolve(unknown, timeout) if unknown else {}
    for doi, holders in by_doi.items():
        for result in holders:
            result["searches"].setdefault("OpenAlex", "not searched: the DOI cannot be used in a list request")
        known = works.get(doi) or records.get(("doi", doi))
        if not isinstance(known, dict):
            for result in holders:
                result["searches"]["arXiv title search"] = "not done: no title found for this DOI"
        elif not any(on_arxiv(copy) for copy in holders[0]["copies"]):
            query = title_query(plain(known["title"]), known["first_author"])
            if query:
                to_search.append((query, plain(known["title"]), holders))
            else:
                for result in holders:
                    result["searches"]["arXiv title search"] = "not done: the title or author is too short to search with"

    for start in range(0, len(to_search), TITLE_BATCH):
        chunk = to_search[start:start + TITLE_BATCH]
        query = {"search_query": " OR ".join(entry[0] for entry in chunk), "max_results": 10 * len(chunk)}
        try:
            entries = verify.paced("arxiv", verify.ARXIV_PAUSE, lambda: verify.arxiv_entries(query, timeout))
            failure = None
        except verify.LOOKUP_ERRORS as exc:
            entries, failure = [], f"failed: {exc}"
        for _, title, holders in chunk:
            hits = [(identifier, record) for identifier, record in entries if same_title(title, record["title"])]
            for result in holders:
                result["searches"]["arXiv title search"] = failure or f"{len(hits)} candidates"
                result["copies"] += [{"source": "arXiv", "url": f"https://arxiv.org/abs/{identifier}",
                                      "version": f"candidate, confirm it is the same work: {record['first_author']}, {record['title']}"}
                                     for identifier, record in hits]
    return results


# ---------------------------------------------------------------- pdf

def bucket_path(arxiv_id):
    """Where the bucket keeps a paper, without the version and the extension."""
    if "/" in arxiv_id:
        archive, number = arxiv_id.split("/")
        return f"arxiv/{archive.partition('.')[0]}/pdf/{number[:4]}/{number}"
    return f"arxiv/arxiv/pdf/{arxiv_id[:4]}/{arxiv_id}"


def newest_in_bucket(arxiv_id, timeout):
    query = urllib.parse.urlencode({"prefix": bucket_path(arxiv_id) + "v", "fields": "items(name)"})
    listing = json.loads(verify.fetch(f"https://storage.googleapis.com/storage/v1/b/{BUCKET}/o?{query}", timeout))
    numbers = [int(match.group(1)) for item in listing.get("items") or [] if (match := re.search(r"v(\d+)\.pdf$", item["name"]))]
    return f"v{max(numbers)}" if numbers else None


def get_pdf(identifier, folder, timeout):
    """Save the PDF and return (path, where it came from)."""
    match = ARXIV_ID.fullmatch(identifier.strip())
    if not match:
        raise ValueError(f"not an arXiv identifier: {identifier}")
    arxiv_id, version = match.group(1).lower(), (match.group(2) or "").lower()
    data = None
    try:
        version_there = version or newest_in_bucket(arxiv_id, timeout)
        if version_there:
            data = verify.fetch(f"https://storage.googleapis.com/{BUCKET}/{bucket_path(arxiv_id)}{version_there}.pdf", timeout)
            source, saved_version = "the Google Cloud Storage copy of arXiv", version_there
    except verify.LOOKUP_ERRORS:
        data = None
    if not (data or b"").startswith(b"%PDF"):
        try:
            data = verify.paced("arxiv", verify.ARXIV_PAUSE, lambda: verify.fetch(f"https://arxiv.org/pdf/{arxiv_id}{version}", timeout))
        except urllib.error.HTTPError as exc:
            if exc.code == 404 and version:
                raise ValueError(f"arXiv has no {arxiv_id}{version}; leave the version off to get the newest one") from exc
            raise
        source, saved_version = "arxiv.org", version
        if not data.startswith(b"%PDF"):
            raise ValueError("arxiv.org did not return a PDF")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (arxiv_id.replace("/", "_") + saved_version + ".pdf")
    path.write_bytes(data)
    return path, source


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    finder = commands.add_parser("find", help="list open copies of cited works")
    finder.add_argument("references", help="JSON list of references with their identifiers")
    finder.add_argument("--json", action="store_true")
    finder.add_argument("--timeout", type=float, default=30.0)
    getter = commands.add_parser("pdf", help="download a paper from arXiv")
    getter.add_argument("identifier")
    getter.add_argument("folder", type=Path)
    getter.add_argument("--timeout", type=float, default=60.0)
    args = parser.parse_args()

    if args.command == "pdf":
        try:
            path, source = get_pdf(args.identifier, args.folder, args.timeout)
        except verify.LOOKUP_ERRORS as exc:
            sys.exit(f"could not download {args.identifier}: {exc}")
        print(f"{path} (from {source})")
        return

    try:
        data = json.loads(Path(args.references).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        sys.exit(f"cannot read {args.references}: {exc}")
    items = data.get("citations") if isinstance(data, dict) else data
    if not isinstance(items, list):
        sys.exit("expected a JSON list of references")
    results = find([item for item in items if isinstance(item, dict)], args.timeout)
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return
    for result in results:
        print(f"{result['id']:<7} {result['identifier'] or '-'}")
        for copy in result["copies"]:
            print(f"        {copy['source']} ({copy['version']}): {copy['url']}")
        print("        searched: " + ("; ".join(f"{name}: {found}" for name, found in result["searches"].items()) or "nothing needed"))


if __name__ == "__main__":
    main()
