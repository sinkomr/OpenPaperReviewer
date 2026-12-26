#!/usr/bin/env python3
"""Run state for a batch of OpenPaperReviewer reviews, kept in files rather than in a chat.

A run lives in a folder in the repository, opr-runs/<run>/, holding:
    run.json        the run's settings (written by `sample`)
    candidates.tsv  every paper the sample was drawn from, with the reason any was dropped
    manifest.tsv    one row per review run: id, paper, stratum, status, agents, folder
    ledger.tsv      cost, turns and times per agent, read from the agent transcripts
    reviews/        finished reviews, at <paper-id>/<paper-version>/<reviewer>-<date>/
    repeats/        the same, for the repeat runs

Large files (PDFs, rendered pages, work folders) live outside the repository, under --root.

Subcommands, in the order a run uses them:
    sample   draw the sample from the arXiv API and write run.json, candidates.tsv, manifest.tsv
    load     build the manifest from a ranked candidate list, in its order, instead of a random sample
    prepare  pin the skill, download the papers and write the briefs under --root
    next     list the rows to start now, keeping at most --max agents running
    mark     record a row's new status and agent id
    check    validate a finished review, check its run.json against the pinned method, and export it
    ledger   rebuild ledger.tsv from the agent transcripts
    stats    per-run measures, pilot gates and stop conditions

Standard library only. `sample` and `prepare` contact export.arxiv.org and arxiv.org.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import glob
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ATOM = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
USER_AGENT = "OpenPaperReviewer-batch/0.2 (https://github.com/sinkomr/OpenPaperReviewer)"
FIELDS = ["run_id", "arxiv_id", "version", "title", "stratum", "pilot", "status", "attempts",
          "p06_agent", "p7_agent", "folder", "note"]
STATUSES = ["queued", "p06_running", "p06_done", "p7_running", "done", "skipped", "failed", "interrupted"]
# Sonnet 5.5 API prices per token, as used in opr-reviews/PROCESS_REVIEW.md.
PRICE = {"input_tokens": 2e-6, "output_tokens": 10e-6, "cache_read_input_tokens": 0.1e-6,
         "cache_creation_input_tokens": 2.5e-6}

# A rough first screen on the abstract; the brief's experimental check makes the final call.
EXPERIMENTAL = re.compile(
    r"\b(we (measure|observe|report|demonstrate|grow|synthesi[sz]e|fabricate)|measured|measurements?|observed|"
    r"grown|synthesi[sz]ed|fabricated|devices?|samples?|single crystals?|thin films?|spectroscopy|ARPES|STM|"
    r"neutron|x-ray|resistivity|magnetization|magnetometry|specific heat|Raman|muon|μSR|NMR|tunnel(l)?ing spectr|"
    r"photoemission|transport measurements?|experimental(ly)?)\b", re.IGNORECASE)
THEORETICAL = re.compile(
    r"\b(we propose|we predict|first[- ]principles|density functional|DFT|ab initio|Monte Carlo|tight[- ]binding|"
    r"we develop a (theory|model|framework)|theoretical(ly)?|numerical simulations?|machine learning|we derive|"
    r"effective (field )?theory|mean[- ]field|renormali[sz]ation group|we review|theory|analytic(al|ally)|anyons?|Hamiltonian|Berry phase|simulations?)\b", re.IGNORECASE)
NOT_RESEARCH = re.compile(r"\b(review|perspective|roadmap|tutorial|overview)\b", re.IGNORECASE)


# ---------------------------------------------------------------- files

def run_dir(args):
    path = REPO / "opr-runs" / args.run
    path.mkdir(parents=True, exist_ok=True)
    return path


def read_tsv(path):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path, rows, fields):
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    os.replace(tmp, path)


def settings(args):
    return json.loads((run_dir(args) / "run.json").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- sample

def fetch(url, pause=3.0, tries=4):
    for attempt in range(tries):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(request, timeout=120) as response:
                data = response.read()
            time.sleep(pause)
            return data
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(10 * (attempt + 1))


def listing(category, start, end):
    """Every paper whose primary category is `category`, first submitted between start and end."""
    query = f"cat:{category} AND submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]"
    found, offset = [], 0
    while True:
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": query, "start": offset, "max_results": 500, "sortBy": "submittedDate", "sortOrder": "ascending"})
        entries = ET.fromstring(fetch(url)).findall("a:entry", ATOM)
        for entry in entries:
            raw = entry.findtext("a:id", "", ATOM).rsplit("/abs/", 1)[-1]
            match = re.match(r"(\d{4}\.\d{4,5})(v\d+)$", raw)
            if not match:
                continue
            primary = entry.find("arxiv:primary_category", ATOM)
            found.append({
                "arxiv_id": match.group(1), "version": match.group(2),
                "title": " ".join(entry.findtext("a:title", "", ATOM).split()),
                "abstract": " ".join(entry.findtext("a:summary", "", ATOM).split()),
                "primary": primary.get("term") if primary is not None else "",
                "published": entry.findtext("a:published", "", ATOM)[:10],
                "journal_ref": " ".join(entry.findtext("arxiv:journal_ref", "", ATOM).split()),
            })
        if len(entries) < 500:
            return found
        offset += 500


def screen(paper, category, start, excluded):
    """Why a paper is dropped from the pool, or '' if it stays in."""
    if paper["primary"] != category:
        return f"primary category is {paper['primary']}"
    if paper["arxiv_id"] in excluded:
        return "already reviewed"
    if not (start.isoformat() <= paper["published"]):
        return "first posted before the window"
    years = [int(y) for y in re.findall(r"\b(19\d\d|20\d\d)\b", paper["journal_ref"])]
    if years and max(years) < start.year - 1:
        return f"published in {max(years)}: an old paper reposted"
    if NOT_RESEARCH.search(paper["title"]):
        return "title says review, perspective or roadmap"
    text = paper["title"] + " " + paper["abstract"]
    experimental = len({m.group(0).lower() for m in EXPERIMENTAL.finditer(text)})
    theoretical = len({m.group(0).lower() for m in THEORETICAL.finditer(text)})
    if experimental < 3 or theoretical > 1:
        return f"abstract screen: {experimental} distinct experimental, {theoretical} theoretical terms"
    return ""


def cmd_sample(args):
    folder = run_dir(args)
    if (folder / "manifest.tsv").exists() and not args.force:
        sys.exit("manifest.tsv exists; pass --force to draw a new sample")
    start, end = dt.date.fromisoformat(args.start), dt.date.fromisoformat(args.end)
    excluded = {line.strip() for line in open(args.exclude) if line.strip()} if args.exclude else set()
    controls = [line.split() for line in open(args.controls) if line.strip()] if args.controls else []
    excluded |= {c[0] for c in controls}
    pool, candidates = {}, []
    for category in args.categories:
        print(f"listing {category} {start}..{end}", file=sys.stderr)
        for paper in listing(category, start, end):
            reason = screen(paper, category, start, excluded)
            candidates.append({**paper, "category": category, "dropped": reason})
            if not reason:
                pool.setdefault(category, []).append(paper)
    rng = random.Random(args.seed)
    per = {c: args.n // len(args.categories) + (i < args.n % len(args.categories)) for i, c in enumerate(args.categories)}
    drawn = []
    for category in args.categories:
        papers = sorted(pool.get(category, []), key=lambda p: p["arxiv_id"])
        rng.shuffle(papers)
        if len(papers) < per[category]:
            sys.exit(f"{category}: only {len(papers)} papers pass the screen, {per[category]} needed")
        drawn += [{**p, "stratum": category} for p in papers[:per[category]]]
    # Interleave categories so that the pilot and any stopping point cover all of them.
    by_cat = {c: [p for p in drawn if p["stratum"] == c] for c in args.categories}
    order = [by_cat[c][i] for i in range(max(per.values())) for c in args.categories if i < len(by_cat[c])]
    rows = [{"arxiv_id": cid, "version": ver, "title": "", "stratum": "control"} for cid, ver in controls] + order
    pilot_random = max(args.pilot - len(controls), 0)
    manifest = []
    for n, paper in enumerate(rows, 1):
        is_pilot = paper["stratum"] == "control" or (n - len(controls)) <= pilot_random
        manifest.append({"run_id": f"R{n:04d}", "arxiv_id": paper["arxiv_id"], "version": paper["version"],
                         "title": paper.get("title", ""), "stratum": paper["stratum"], "pilot": "yes" if is_pilot else "no",
                         "status": "queued", "attempts": "0", "p06_agent": "", "p7_agent": "", "folder": "", "note": ""})
    random_rows = [r for r in manifest if r["stratum"] not in ("control",)]
    for k, base in enumerate(rng.sample(random_rows, min(args.repeats, len(random_rows))), 1):
        manifest.append({**base, "run_id": f"{base['run_id']}-R2", "stratum": "repeat", "pilot": "no",
                         "note": f"repeat of {base['run_id']}"})
    write_tsv(folder / "manifest.tsv", manifest, FIELDS)
    write_tsv(folder / "candidates.tsv", candidates,
              ["arxiv_id", "version", "category", "primary", "published", "journal_ref", "dropped", "title"])
    config = {"run": args.run, "method_version": args.method_version, "commit": args.commit, "reviewer": args.reviewer,
              "model": "sonnet", "effort": "high", "phase7": "separate agent",
              "sample": {"categories": args.categories, "start": args.start, "end": args.end, "seed": args.seed,
                         "n_random": args.n, "controls": [" ".join(c) for c in controls], "repeats": args.repeats,
                         "pilot": args.pilot, "excluded_ids": len(excluded),
                         "pool": {c: len(pool.get(c, [])) for c in args.categories},
                         "listed": len(candidates), "drawn_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}}
    (folder / "run.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    print(f"{len(manifest)} rows ({len(controls)} controls, {len(order)} random, {args.repeats} repeats); "
          f"pool {config['sample']['pool']} from {len(candidates)} listed")


# ---------------------------------------------------------------- prepare

def cmd_load(args):
    """Rows are run in the list's order; reserve rows follow the main ones and start only while target is unmet."""
    folder = run_dir(args)
    if (folder / "manifest.tsv").exists() and not args.force:
        sys.exit(f"{folder / 'manifest.tsv'} exists; pass --force to replace it")
    source = read_tsv(Path(args.list))
    shutil.copyfile(args.list, folder / "candidates.tsv")
    rows = [{"run_id": f"{args.prefix}{n:04d}", "arxiv_id": r["arxiv_id"], "version": r["version"], "title": r["title"],
             "stratum": r["list"], "pilot": "yes" if n <= args.pilot else "", "status": "queued", "attempts": "0",
             "note": r["topic"]} for n, r in enumerate(source, 1)]
    write_tsv(folder / "manifest.tsv", rows, FIELDS)
    config = {"run": args.run, "method_version": args.method_version, "commit": args.commit, "reviewer": args.reviewer,
              "model": args.model, "effort": args.effort, "phase7": "separate agent", "target": args.target,
              "sample": {"list": "candidates.tsv", "order": "newest first by first submission date", "pilot": args.pilot,
                         "loaded_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}}
    (folder / "run.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    print(f"{len(rows)} rows, target {args.target} finished reviews")


def cmd_prepare(args):
    config, folder, root = settings(args), run_dir(args), Path(args.root)
    rows = read_tsv(folder / "manifest.tsv")
    skill = root / "skill"
    if not skill.exists():
        archive = subprocess.run(["git", "-C", str(REPO), "archive", config["commit"], "plugin/skills/open-paper-reviewer"],
                                 check=True, capture_output=True).stdout
        skill.mkdir(parents=True)
        subprocess.run(["tar", "-x", "--strip-components=3", "-C", str(skill)], input=archive, check=True)
        print(f"pinned skill at {config['commit']} in {skill}")
    for sub in ("papers", "work", "out", "briefs", "cache"):
        (root / sub).mkdir(parents=True, exist_ok=True)
    templates = {k: (REPO / "batch" / f"brief_{k}.md").read_text(encoding="utf-8") for k in ("p06", "p7")}
    tool_version = args.tool_version
    failed = []
    for row in rows[args.first - 1:args.last]:
        paper = root / "papers" / f"{row['arxiv_id']}{row['version']}"
        pdf = paper / "paper.pdf"
        if not pdf.exists():
            paper.mkdir(parents=True, exist_ok=True)
            pdf.write_bytes(fetch(f"https://arxiv.org/pdf/{row['arxiv_id']}{row['version']}"))
            if not pdf.read_bytes().startswith(b"%PDF"):
                pdf.unlink()
                failed.append(row["run_id"])
                continue
            subprocess.run(["pdftotext", str(pdf), str(paper / "paper.txt")], check=False)
        if not row["title"]:
            meta = ET.fromstring(fetch("https://export.arxiv.org/api/query?id_list=" + row["arxiv_id"] + row["version"]))
            entry = meta.find("a:entry", ATOM)
            row["title"] = " ".join(entry.findtext("a:title", "", ATOM).split()) if entry is not None else ""
        out = root / "out" / row["run_id"]
        values = {"run_id": row["run_id"], "arxiv_id": row["arxiv_id"], "version": row["version"], "title": row["title"],
                  "root": str(root), "skill": str(skill), "paper_dir": str(paper), "work": str(root / "work" / row["run_id"]),
                  "out": str(out), "commit": config["commit"], "method_version": config["method_version"],
                  "reviewer": config["reviewer"], "tool_version": tool_version, "cache": str(root / "cache")}
        for kind, text in templates.items():
            brief = root / "briefs" / f"{row['run_id']}_{kind}.md"
            brief.write_text(text.format(**values), encoding="utf-8")
    # The manifest is not written here, so that papers can be fetched while a run is marking rows.
    if failed:
        print("no PDF:", " ".join(failed))
    ready = sum((root / "papers" / f"{r['arxiv_id']}{r['version']}" / "paper.pdf").exists() for r in rows)
    print(f"{ready} of {len(rows)} papers ready; briefs in {root / 'briefs'}")


# ---------------------------------------------------------------- next / mark

def cmd_next(args):
    rows = read_tsv(run_dir(args) / "manifest.tsv")
    running = sum(r["status"] in ("p06_running", "p7_running") for r in rows)
    slots = max(args.max - running, 0)
    root = Path(args.root)
    pending = [r for r in rows if r["status"] in ("p06_done", "queued")
               and (not args.pilot or r["pilot"] == "yes")
               and (root / "briefs" / f"{r['run_id']}_p06.md").exists()]
    target = settings(args).get("target")
    if target:
        # Every row in progress may still finish, so new papers start only for the places left.
        committed = sum(r["status"] in ("done", "p06_running", "p06_done", "p7_running", "interrupted") for r in rows)
        fresh = [r for r in pending if r["status"] == "queued"][:max(target - committed, 0)]
        pending = [r for r in pending if r["status"] == "p06_done"] + fresh
    # Finish what is half done before starting new papers.
    pending.sort(key=lambda r: (r["status"] != "p06_done", r["pilot"] != "yes"))
    for row in pending[:slots]:
        kind = "p7" if row["status"] == "p06_done" else "p06"
        print("\t".join([row["run_id"], kind, str(root / "briefs" / f"{row['run_id']}_{kind}.md")]))
    if not pending and not running:
        print("nothing left to run", file=sys.stderr)


def cmd_mark(args):
    folder = run_dir(args)
    rows = read_tsv(folder / "manifest.tsv")
    if args.status not in STATUSES:
        sys.exit(f"status must be one of {STATUSES}")
    for row in rows:
        if row["run_id"] == args.run_id:
            if args.status in ("p06_running", "p7_running") and args.status != row["status"]:
                row["attempts"] = str(int(row["attempts"] or 0) + 1)
            if args.agent:
                phase = args.phase or ("p06" if args.status.startswith("p06") else "p7" if args.status.startswith("p7") else None)
                if phase is None:
                    sys.exit("give --phase p06 or p7 to say which agent this is")
                column = f"{phase}_agent"
                if args.agent not in row[column].split():
                    row[column] = " ".join(filter(None, [row[column], args.agent]))
            row["status"] = args.status
            if args.note:
                row["note"] = "; ".join(filter(None, [row["note"], args.note]))
            write_tsv(folder / "manifest.tsv", rows, FIELDS)
            print(row["run_id"], row["status"], "attempts", row["attempts"])
            return
    sys.exit(f"no row {args.run_id}")


# ---------------------------------------------------------------- check / export

def cmd_check(args):
    config, folder, root = settings(args), run_dir(args), Path(args.root)
    rows = read_tsv(folder / "manifest.tsv")
    row = next((r for r in rows if r["run_id"] == args.run_id), None)
    if row is None:
        sys.exit(f"no row {args.run_id}")
    out = root / "out" / args.run_id
    problems = []
    result = subprocess.run([sys.executable, "-I", str(root / "skill" / "scripts" / "validate_review.py"), str(out)],
                            capture_output=True, text=True)
    if result.returncode != 0:
        problems.append("validator: " + result.stdout.strip().splitlines()[-1] if result.stdout.strip() else "validator failed")
    try:
        run = json.loads((out / "run.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        run = {}
        problems.append(f"run.json unreadable: {exc}")
    method, review, paper = run.get("method", {}), run.get("review", {}), run.get("paper", {})
    if method.get("version") != config["method_version"]:
        problems.append(f"method.version is {method.get('version')!r}, not {config['method_version']!r}")
    if method.get("commit") != config["commit"]:
        problems.append(f"method.commit is {method.get('commit')!r}, not {config['commit']!r}")
    if review.get("verification_context") != "separate":
        problems.append(f"review.verification_context is {review.get('verification_context')!r}")
    if row["arxiv_id"] not in str(paper.get("identifier", "")):
        problems.append(f"paper.identifier {paper.get('identifier')!r} does not name {row['arxiv_id']}")
    if config.get("target"):  # runs made by `load` record an exact model id and effort
        used = {(str(m.get("id")), str(m.get("effort"))) for m in run.get("models", [])}
        if used != {(config["model"], config["effort"])}:
            problems.append(f"models are {sorted(used)}, not {config['model']} {config['effort']}")
    today = dt.datetime.now(dt.timezone.utc).date()
    finished = str(review.get("finished", ""))
    try:
        if abs((dt.date.fromisoformat(finished) - today).days) > 2:
            problems.append(f"review.finished {finished} is not within two days of today ({today})")
    except ValueError:
        problems.append(f"review.finished {finished!r} is not a date")
    if problems:
        print(f"{args.run_id}: NOT exported")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    # Export: <paper-id>/<paper-version>/<reviewer>-<date>/ as validate_review.py --check-path expects.
    slug = lambda s: re.sub(r"[^a-z0-9.]+", "-", s.lower()).strip("-")
    base = folder / ("repeats" if row["stratum"] == "repeat" else "reviews")
    dest = base / slug(str(paper.get("identifier", ""))) / slug(str(paper.get("version", ""))) / f"{run.get('reviewer')}-{finished}"
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(out, dest, ignore=shutil.ignore_patterns("*.pdf", "work", ".*"))
    check_path = subprocess.run([sys.executable, "-I", str(root / "skill" / "scripts" / "validate_review.py"),
                                 str(dest), "--check-path"], capture_output=True, text=True)
    row["status"], row["folder"] = "done", str(dest.relative_to(REPO))
    if check_path.returncode != 0:
        row["note"] = "; ".join(filter(None, [row["note"], "check-path: " + check_path.stdout.strip().splitlines()[-1]]))
    write_tsv(folder / "manifest.tsv", rows, FIELDS)
    print(f"{args.run_id}: done, exported to {row['folder']}")


# ---------------------------------------------------------------- ledger / stats

def transcript(agent):
    hits = glob.glob(os.path.expanduser(f"~/.claude/projects/*/*/subagents/agent-{agent}.jsonl"))
    return hits[0] if hits else None


def agent_cost(agent):
    path = transcript(agent)
    if not path:
        return None
    usage, stamps = {}, []
    for line in open(path, encoding="utf-8"):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("timestamp"):
            stamps.append(event["timestamp"])
        message = event.get("message")
        if isinstance(message, dict) and message.get("role") == "assistant" and message.get("usage"):
            usage[message.get("id") or len(usage)] = message["usage"]
    tokens = {k: sum((u.get(k) or 0) for u in usage.values()) for k in PRICE}
    return {"agent": agent, "cost": round(sum(tokens[k] * PRICE[k] for k in PRICE), 2), "turns": len(usage),
            "output_tokens": tokens["output_tokens"], "start": min(stamps, default=""), "end": max(stamps, default="")}


def cmd_ledger(args):
    folder = run_dir(args)
    ledger = []
    for row in read_tsv(folder / "manifest.tsv"):
        for phase in ("p06", "p7"):
            for agent in row[f"{phase}_agent"].split():
                cost = agent_cost(agent)
                ledger.append({"run_id": row["run_id"], "phase": phase, **(cost or {"agent": agent, "cost": "", "turns": ""})})
    write_tsv(folder / "ledger.tsv", ledger, ["run_id", "phase", "agent", "cost", "turns", "output_tokens", "start", "end"])
    total = sum(float(x["cost"]) for x in ledger if x["cost"] != "")
    print(f"{len(ledger)} agents, ${total:.2f} at API prices")


def cmd_stats(args):
    folder = run_dir(args)
    rows = read_tsv(folder / "manifest.tsv")
    ledger = read_tsv(folder / "ledger.tsv")
    cost = {}
    for x in ledger:
        if x["cost"]:
            cost[x["run_id"]] = cost.get(x["run_id"], 0) + float(x["cost"])
    done = [r for r in rows if r["status"] == "done"]
    measures = []
    for row in done:
        path = REPO / row["folder"]
        claims = json.loads((path / "claims.json").read_text(encoding="utf-8"))["claims"]
        citations = json.loads((path / "citations.json").read_text(encoding="utf-8"))
        sources = citations.get("citations", citations.get("sources", []))
        n = len(claims)
        measures.append({
            "run_id": row["run_id"], "stratum": row["stratum"], "claims": n,
            "headline": sum(bool(c.get("headline")) for c in claims),
            "supported": sum(c.get("verdict") == "Supported" for c in claims) / n if n else 0,
            "cannot_evaluate": sum(c.get("verdict") == "Cannot Evaluate" for c in claims),
            "critical": sum(c.get("severity") == "Critical" for c in claims),
            "major": sum(c.get("severity") == "Major" for c in claims),
            "unverified": sum(s.get("status") == "unverified" for s in sources) / len(sources) if sources else 0,
            "cost": round(cost.get(row["run_id"], 0), 2), "attempts": int(row["attempts"] or 0)})
    counts = {s: sum(r["status"] == s for r in rows) for s in STATUSES}
    print("status:", {k: v for k, v in counts.items() if v})
    if not measures:
        return
    mean = lambda xs: sum(xs) / len(xs) if xs else 0
    all_claims = sum(m["claims"] for m in measures)
    print(f"done {len(measures)}: mean cost ${mean([m['cost'] for m in measures]):.2f}; "
          f"claims/review {mean([m['claims'] for m in measures]):.1f}; headline {mean([m['headline'] for m in measures]):.1f}; "
          f"share Supported {mean([m['supported'] for m in measures]):.2f}; "
          f"Cannot Evaluate {sum(m['cannot_evaluate'] for m in measures) / all_claims:.3f}; "
          f"unverified sources {mean([m['unverified'] for m in measures]):.2f}")
    # Stop conditions from opr-reviews/SCALE_UP_REVIEW.md section 5.
    pilot = [m for m in measures if next(r for r in rows if r["run_id"] == m["run_id"])["pilot"] == "yes"]
    alarms = []
    if len(measures) > len(pilot) >= 5:
        rolling = [m["cost"] for m in measures if m not in pilot][-25:]
        if mean(rolling) > 1.5 * mean([m["cost"] for m in pilot]):
            alarms.append(f"rolling mean cost ${mean(rolling):.2f} is over 1.5x the pilot's ${mean([m['cost'] for m in pilot]):.2f}")
    finished = counts["done"] + counts["failed"]
    if finished and counts["failed"] / finished > 0.10:
        alarms.append(f"{counts['failed']} of {finished} runs failed")
    if all_claims and sum(m["cannot_evaluate"] for m in measures) / all_claims > 0.05:
        alarms.append("Cannot Evaluate is over 5% of claims")
    if mean([m["unverified"] for m in measures]) > 0.5:
        alarms.append("over half the sources are unverified")
    if counts["skipped"] and counts["skipped"] / max(len(rows), 1) > 0.15:
        alarms.append(f"{counts['skipped']} papers skipped as not experimental: tighten the sample screen")
    print("STOP: " + "; ".join(alarms) if alarms else "no stop condition met")
    write_tsv(folder / "stats.tsv", measures, list(measures[0]))


# ---------------------------------------------------------------- main

def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", required=True, help="run name, e.g. run-2026-12")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("sample")
    p.add_argument("--categories", nargs="+", default=["cond-mat.str-el", "cond-mat.supr-con", "cond-mat.mes-hall", "cond-mat.mtrl-sci"])
    p.add_argument("--start", required=True)
    p.add_argument("--end", required=True)
    p.add_argument("--n", type=int, default=91)
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--controls", help="file of '<arxiv id> <version>' lines")
    p.add_argument("--exclude", help="file of arXiv ids already reviewed")
    p.add_argument("--repeats", type=int, default=10)
    p.add_argument("--pilot", type=int, default=20)
    p.add_argument("--commit", required=True)
    p.add_argument("--method-version", default="0.2.1")
    p.add_argument("--reviewer", required=True)
    p.add_argument("--force", action="store_true")
    o = sub.add_parser("load")
    o.add_argument("--list", required=True, help="ranked TSV with arxiv_id, version, title, topic and list (main or reserve)")
    o.add_argument("--prefix", default="R")
    o.add_argument("--target", type=int, required=True, help="finished reviews wanted")
    o.add_argument("--pilot", type=int, default=20)
    o.add_argument("--commit", required=True)
    o.add_argument("--method-version", required=True)
    o.add_argument("--model", required=True, help="exact model id")
    o.add_argument("--effort", required=True)
    o.add_argument("--reviewer", required=True)
    o.add_argument("--force", action="store_true")
    for name in ("prepare", "next", "check", "stats"):
        q = sub.add_parser(name)
        q.add_argument("--root", required=name != "stats", help="folder for PDFs, work and output, outside the repository")
        if name == "prepare":
            q.add_argument("--tool-version", default="unknown")
            q.add_argument("--first", type=int, default=1, help="first manifest row to prepare, counted from 1")
            q.add_argument("--last", type=int, help="last manifest row to prepare")
        if name == "next":
            q.add_argument("--max", type=int, default=5)
            q.add_argument("--pilot", action="store_true", help="only pilot rows")
        if name == "check":
            q.add_argument("run_id")
    m = sub.add_parser("mark")
    m.add_argument("run_id")
    m.add_argument("status")
    m.add_argument("--agent")
    m.add_argument("--phase", choices=["p06", "p7"], help="which agent column, when the status does not say")
    m.add_argument("--note")
    sub.add_parser("ledger")
    args = parser.parse_args()
    {"sample": cmd_sample, "load": cmd_load, "prepare": cmd_prepare, "next": cmd_next, "mark": cmd_mark, "check": cmd_check,
     "ledger": cmd_ledger, "stats": cmd_stats}[args.cmd](args)


if __name__ == "__main__":
    main()
