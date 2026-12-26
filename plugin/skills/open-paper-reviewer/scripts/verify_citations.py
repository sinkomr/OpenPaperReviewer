#!/usr/bin/env python3
"""Look up the records behind citations and report the ones that do not match.

Usage:
    verify_citations.py <citations.json> [--json] [--strict] [--timeout 20]
    verify_citations.py --identifier doi:10.xxxx/yyyy [--reference "Authors, Title, Venue (year)"]

For each entry with a DOI or an arXiv identifier, this fetches the public
record (Crossref for DOIs, the arXiv API for arXiv ids) and compares the first
author, year and title with the reference text given for the entry.

It checks records only. Whether a source supports the statement it is cited
for still has to be judged by reading the source.

Standard library only. Contacts api.crossref.org and export.arxiv.org, and
sends nothing but the identifiers themselves.

Records are asked for in batches, because both registries limit how often a
client may ask. An identifier that a batch does not return is looked up on its
own before it is reported as not found, and a lookup that failed is tried once
more after all the others.

When many reviews run at once, set OPR_RECORD_CACHE to a shared directory.
Records found are then cached there, and the pause between requests to each
registry is kept across all processes that use the same directory (POSIX only).
"""
from __future__ import annotations

import argparse
import hashlib
import http.client
import json
import os
import random
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

USER_AGENT = "OpenPaperReviewer-verify-citations/0.1 (https://github.com/sinkomr/OpenPaperReviewer)"
DOI = re.compile(r"10\.\d{4,9}/[^\s\"<>]+", re.IGNORECASE)
ARXIV_NEW = re.compile(r"\b(\d{4}\.\d{4,5})(v\d+)?\b")
ARXIV_OLD = re.compile(r"\b([a-z-]+(?:\.[A-Z]{2})?/\d{7})(v\d+)?\b")
ATOM = {"atom": "http://www.w3.org/2005/Atom"}
ARXIV_PAUSE = 3.0
CROSSREF_PAUSE = 0.2  # one record per request: 5 a second for anonymous users
CROSSREF_LIST_PAUSE = 1.1  # several records per request: 1 a second
CROSSREF_FIELDS = "DOI,title,author,published-print,issued,published-online,published,container-title,updated-by"
BATCH_SIZE = 50
BATCH_TIMEOUT = 60.0  # at least this long for a batch: Crossref can take 10 seconds over 50 records
RETRY_PAUSE = 20.0  # before the second try of the lookups that failed
MAX_RETRY_AFTER = 60.0
LOOKUP_ERRORS = (urllib.error.URLError, http.client.HTTPException, OSError, ET.ParseError, ValueError)


def fold(text):
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", " ", text.casefold()).strip()


def parse_identifier(*candidates):
    """Return ("doi", value), ("arxiv", value) or (None, None) from identifier and URL strings."""
    for raw in candidates:
        if not isinstance(raw, str) or not raw.strip():
            continue
        text = raw.strip()
        lowered = text.casefold()
        if "arxiv" in lowered:
            match = ARXIV_NEW.search(text) or ARXIV_OLD.search(text)
            if match:
                return "arxiv", match.group(1)
        match = DOI.search(text)
        if match:
            return "doi", match.group(0).rstrip(".,;)")
    return None, None


def _retry_delay(exc, attempt):
    """Seconds to wait after a 429 or 503: what the registry asks for, or a growing pause.

    The random part keeps parallel sessions that were refused together from
    coming back together.
    """
    try:
        asked = float((exc.headers or {}).get("Retry-After") or 0)
    except ValueError:  # an HTTP date
        asked = 0.0
    return min(max(asked, 5.0 * (attempt + 1)), MAX_RETRY_AFTER) + random.uniform(0, 5)


def fetch(url, timeout, retries=2):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json, application/atom+xml"})
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.read()
        except urllib.error.HTTPError as exc:
            # The registries ask clients to slow down with 429 or 503; wait and try again.
            if exc.code not in (429, 503) or attempt == retries:
                raise
            time.sleep(_retry_delay(exc, attempt))


def _crossref_fields(message):
    authors = message.get("author") or []
    # Online-first and print years often differ; a reference may use either.
    years = []
    for key in ("published-print", "issued", "published-online", "published"):
        parts = (message.get(key) or {}).get("date-parts") or []
        if parts and parts[0] and parts[0][0] and int(parts[0][0]) not in years:
            years.append(int(parts[0][0]))
    notices = []
    for update in message.get("updated-by") or []:
        kind = update.get("type") or "update"
        target = update.get("DOI")
        notices.append(f"{kind} (doi:{target})" if target else kind)
    return {
        "title": " ".join(message.get("title") or []),
        "first_author": (authors[0].get("family") or authors[0].get("name") or "") if authors else "",
        "author_count": len(authors),
        "years": years,
        "venue": " ".join(message.get("container-title") or []),
        "notices": notices,
    }


def crossref_record(doi, timeout):
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/")
    return _crossref_fields(json.loads(fetch(url, timeout)).get("message", {}))


def crossref_records(dois, timeout):
    """Records for several DOIs in one request, as {lower-case DOI: record}; a DOI with no record is left out."""
    query = {"filter": ",".join("doi:" + doi for doi in dois), "rows": len(dois), "select": CROSSREF_FIELDS}
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(query)
    items = json.loads(fetch(url, timeout)).get("message", {}).get("items") or []
    return {item["DOI"].lower(): _crossref_fields(item) for item in items if item.get("DOI")}


def _arxiv_fields(entry):
    names = [node.findtext("atom:name", default="", namespaces=ATOM) for node in entry.findall("atom:author", ATOM)]
    first = names[0].split()[-1] if names and names[0].split() else ""
    return {
        "title": " ".join((entry.findtext("atom:title", default="", namespaces=ATOM)).split()),
        "first_author": first,
        "author_count": len(names),
        "years": [int(entry.findtext("atom:published", default="0000", namespaces=ATOM)[:4])],
        "venue": "arXiv",
        "notices": [],
    }


def arxiv_entries(query, timeout):
    """(identifier without its version, record) for each paper an arXiv API query returns."""
    root = ET.fromstring(fetch("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(query), timeout))
    found = []
    for entry in root.findall("atom:entry", ATOM):
        if entry.find("atom:published", ATOM) is None:
            continue
        identifier = entry.findtext("atom:id", default="", namespaces=ATOM).partition("/abs/")[2]
        found.append((re.sub(r"v\d+$", "", identifier), _arxiv_fields(entry)))
    return found


def arxiv_record(arxiv_id, timeout):
    found = arxiv_entries({"id_list": arxiv_id, "max_results": 1}, timeout)
    return found[0][1] if found else None


def arxiv_records(arxiv_ids, timeout):
    """Records for several arXiv identifiers in one request, as {lower-case identifier: record}."""
    found = arxiv_entries({"id_list": ",".join(arxiv_ids), "max_results": len(arxiv_ids)}, timeout)
    return {identifier.lower(): record for identifier, record in found}


def title_in_reference(title, reference):
    """True if the record's title appears in the reference text; None if it cannot be told.

    Many citation styles omit titles, so a title that is not found is never
    counted as a mismatch.
    """
    folded_title, folded_reference = fold(title), fold(reference)
    if not folded_title:
        return None
    if folded_title in folded_reference:
        return True
    title_words = [word for word in folded_title.split() if len(word) > 2]
    if len(title_words) < 3:
        return None
    reference_words = set(folded_reference.split())
    shared = sum(1 for word in title_words if word in reference_words)
    return True if shared / len(title_words) >= 0.7 else None


def compare(record, reference):
    folded = fold(reference)
    author = fold(record["first_author"])
    checks = {
        "first_author": (author in folded) if author else None,
        "year": any(str(year) in reference for year in record["years"]) if record["years"] else None,
        "title": title_in_reference(record["title"], reference),
    }
    mismatched = [name for name in ("first_author", "year") if checks[name] is False]
    return checks, mismatched


def _cache_dir():
    path = os.environ.get("OPR_RECORD_CACHE")
    if not path:
        return None
    os.makedirs(path, exist_ok=True)
    return path


_last_request = {}


def paced(kind, pause, call):
    """Run call() once `pause` seconds have passed since the last request to the same registry.

    With a shared cache directory the pause counts across every process using it.
    """
    cache = _cache_dir()
    try:
        import fcntl
    except ImportError:
        cache = None
    if cache is None:
        wait = _last_request.get(kind, float("-inf")) + pause - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        try:
            return call()
        finally:
            _last_request[kind] = time.monotonic()
    with open(os.path.join(cache, f"{kind}.lock"), "a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            stamp = os.path.join(cache, f"{kind}.last")
            try:
                last = float(open(stamp).read() or 0)
            except (OSError, ValueError):
                last = 0.0
            wait = last + pause - time.time()
            if wait > 0:
                time.sleep(wait)
            try:
                return call()
            finally:
                with open(stamp, "w") as handle:
                    handle.write(str(time.time()))
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)


def _cache_path(kind, value):
    cache = _cache_dir()
    return cache and os.path.join(cache, hashlib.sha256(f"{kind}:{value.lower()}".encode()).hexdigest()[:24] + ".json")


def _cached(kind, value):
    path = _cache_path(kind, value)
    if path and os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as handle:
                return json.load(handle)
        except (OSError, ValueError):
            pass
    return None


def _store(kind, value, record):
    path = _cache_path(kind, value)
    if path and record is not None:
        tmp = path + f".{os.getpid()}.tmp"
        with open(tmp, "w", encoding="utf-8") as handle:
            json.dump(record, handle)
        os.replace(tmp, path)


def lookup(kind, value, timeout):
    """The registry record for one identifier, or None if the registry holds none."""
    record = _cached(kind, value)
    if record is None:
        try:
            if kind == "doi":
                record = paced(kind, CROSSREF_PAUSE, lambda: crossref_record(value, timeout))
            else:
                record = paced(kind, ARXIV_PAUSE, lambda: arxiv_record(value, timeout))
        except urllib.error.HTTPError as exc:
            if exc.code != 404:
                raise
        _store(kind, value, record)
    return record


def _batch(kind, values, timeout):
    """{lower-case identifier: record} for the values a batch request returns."""
    timeout = max(timeout, BATCH_TIMEOUT)
    try:
        if kind == "doi":
            return paced(kind, CROSSREF_LIST_PAUSE, lambda: crossref_records(values, timeout))
        return paced(kind, ARXIV_PAUSE, lambda: arxiv_records(values, timeout))
    except urllib.error.HTTPError as exc:
        # One malformed identifier makes the registry refuse the whole request, so close in on it.
        if exc.code != 400:
            raise
        if len(values) == 1:
            return {}
        half = len(values) // 2
        return {**_batch(kind, values[:half], timeout), **_batch(kind, values[half:], timeout)}


def _resolve_once(kind, values, timeout):
    outcomes, waiting = {}, []
    for value in values:
        record = _cached(kind, value)
        if record is not None:
            outcomes[value] = record
        else:
            waiting.append(value)
    # A comma separates filters in a Crossref list request, so such a DOI is looked up alone.
    batchable = [value for value in waiting if "," not in value]
    alone = [value for value in waiting if "," in value]
    if len(batchable) == 1:
        alone, batchable = waiting, []
    for start in range(0, len(batchable), BATCH_SIZE):
        chunk = batchable[start:start + BATCH_SIZE]
        try:
            found = _batch(kind, chunk, timeout)
        except LOOKUP_ERRORS as exc:
            outcomes.update((value, exc) for value in chunk)
            continue
        for value in chunk:
            record = found.get(value.lower())
            if record is None:
                alone.append(value)  # an alias, an odd spelling, or no such record: the single lookup tells
            else:
                _store(kind, value, record)
                outcomes[value] = record
    for value in alone:
        try:
            outcomes[value] = lookup(kind, value, timeout)
        except LOOKUP_ERRORS as exc:
            outcomes[value] = exc
    return outcomes


def _worth_retrying(outcome):
    """True for a failure that may pass: a timeout, a dropped connection, a busy registry; not a refusal such as 400."""
    if isinstance(outcome, urllib.error.HTTPError):
        return outcome.code in (408, 429) or outcome.code >= 500
    return isinstance(outcome, Exception)


def resolve(wanted, timeout):
    """Look up (kind, value) pairs in as few requests as the registries allow.

    Returns {(kind, value): record, None when the registry has no record, or the
    exception that stopped the lookup}.
    """
    outcomes = {}
    for attempt in range(2):
        for kind in ("arxiv", "doi"):
            values = [value for value in dict.fromkeys(v for k, v in wanted if k == kind)
                      if attempt == 0 or _worth_retrying(outcomes[kind, value])]
            for value, outcome in _resolve_once(kind, values, timeout).items():
                outcomes[kind, value] = outcome
        if attempt == 0:
            if not any(map(_worth_retrying, outcomes.values())):
                break
            time.sleep(RETRY_PAUSE + random.uniform(0, RETRY_PAUSE / 2))
    return outcomes


def report(entry_id, reference, kind, value, outcome):
    """The result for one entry, given what resolve() returned for its identifier."""
    result = {"id": entry_id, "identifier": f"{kind}:{value}" if kind else None, "reference": reference}
    if not kind:
        result.update(result="no identifier", detail="no DOI or arXiv identifier to look up")
        return result
    if isinstance(outcome, Exception):
        detail = f"HTTP {outcome.code}" if isinstance(outcome, urllib.error.HTTPError) else str(outcome)
        if _worth_retrying(outcome):
            detail += "; tried again after the other lookups"
        result.update(result="lookup failed", detail=detail)
        return result
    if outcome is None:
        result.update(result="not found", detail="the registry has no record for this identifier")
        return result
    record = result["record"] = outcome
    if not (reference or "").strip():
        result.update(result="found", detail="no reference text was given to compare with")
        return result
    checks, mismatched = compare(record, reference)
    result["checks"] = checks
    if mismatched:
        result.update(result="mismatch", detail="does not match the reference text: " + ", ".join(mismatched))
    else:
        notes = [
            "first author agrees" if checks["first_author"] else "the record lists no authors",
            "year agrees" if checks["year"] else "the record gives no year",
            "title agrees" if checks["title"] else "title not found in the reference text (compare by hand if the reference gives one)",
        ]
        result.update(result="matches", detail="; ".join(notes))
    if record["notices"]:
        result["detail"] += "; notices on the record: " + "; ".join(record["notices"])
    return result


def run(entries, timeout):
    outcomes = resolve([(kind, value) for _, _, kind, value in entries if kind], timeout)
    return [report(entry_id, reference, kind, value, outcomes.get((kind, value)))
            for entry_id, reference, kind, value in entries]


def check_one(entry_id, reference, kind, value, timeout):
    return run([(entry_id, reference, kind, value)], timeout)[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("citations", nargs="?", help="path to citations.json")
    parser.add_argument("--identifier", help="check a single DOI or arXiv identifier")
    parser.add_argument("--reference", default="", help="reference text to compare a single identifier with")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true", help="exit 1 if any record is a mismatch or is not found")
    parser.add_argument("--timeout", type=float, default=20.0)
    args = parser.parse_args()

    if args.identifier:
        kind, value = parse_identifier(args.identifier)
        entries = [("-", args.reference, kind, value)]
    elif args.citations:
        try:
            with open(args.citations, encoding="utf-8") as handle:
                data = json.load(handle)
        except (OSError, json.JSONDecodeError) as exc:
            sys.exit(f"cannot read {args.citations}: {exc}")
        items = data.get("citations") if isinstance(data, dict) else data
        if not isinstance(items, list):
            sys.exit('expected an object with a "citations" list')
        entries = []
        for item in items:
            if not isinstance(item, dict) or item.get("status") == "removed":
                continue
            kind, value = parse_identifier(item.get("identifier"), item.get("url"))
            entries.append((item.get("id", "?"), item.get("reference", ""), kind, value))
    else:
        parser.error("give a citations.json file or --identifier")

    results = run(entries, args.timeout)
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for item in results:
            print(f"{item['id']:<7} {item['result']:<14} {item.get('identifier') or '-'}")
            print(f"        {item['detail']}")
            record = item.get("record")
            if record:
                others = f" and {record['author_count'] - 1} more" if record["author_count"] > 1 else ""
                years = "/".join(str(year) for year in record["years"]) or "no year"
                print(f"        record: {record['first_author'] or 'no author listed'}{others}; {years}; {record['venue']}; {record['title'][:90]}")
        counts = {}
        for item in results:
            counts[item["result"]] = counts.get(item["result"], 0) + 1
        print("summary: " + ", ".join(f"{count} {name}" for name, count in sorted(counts.items())))
    if args.strict and any(item["result"] in ("mismatch", "not found") for item in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
