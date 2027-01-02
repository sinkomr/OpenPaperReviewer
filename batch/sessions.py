#!/usr/bin/env python3
"""Batch runs where every paper is reviewed in its own top-level session.

Each session gets a sparse checkout holding only the skill, at the pinned commit,
runs the skill as a person would (sub-agents included), and pushes its review folder
to a branch of its own. This script keeps the manifest and brings finished reviews
back from those branches.

    draw     build the manifest: new papers from a run's candidates, and redos of earlier reviews
    brief    print the prompt for one row
    next     list rows to start, keeping at most --max running
    mark     set a row's status, session and branch
    collect  fetch a row's branch, validate the review against the pinned method, and export it
    status   counts, and cost so far

State lives in opr-runs/<run>/: run.json, manifest.tsv, reviews/, skipped.tsv.
"""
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
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FIELDS = ["run_id", "stratum", "arxiv_id", "version", "title", "status", "attempts", "session_id",
          "branch", "cost_usd", "finished", "folder", "note", "model"]
STATUSES = ["queued", "running", "done", "skipped", "failed"]
SKILL_PATH = "plugin/skills/open-paper-reviewer"


def run_dir(run):
    return REPO / "opr-runs" / run


def read_tsv(path):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path, rows, fields=FIELDS):
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    os.replace(tmp, path)


def git(*args, **kw):
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, capture_output=True, **kw)


def pinned_skill(commit):
    """A copy of the skill at the pinned commit, for the validator."""
    dest = Path(tempfile.gettempdir()) / f"opr-skill-{commit}"
    if not dest.exists():
        archive = git("archive", commit, SKILL_PATH).stdout
        dest.mkdir(parents=True)
        subprocess.run(["tar", "-x", "--strip-components=3", "-C", str(dest)], input=archive, check=True)
    return dest


# ---------------------------------------------------------------- draw

def cmd_draw(args):
    folder = run_dir(args.run)
    if (folder / "manifest.tsv").exists() and not args.force:
        sys.exit(f"{folder / 'manifest.tsv'} exists; pass --force to redraw")
    folder.mkdir(parents=True, exist_ok=True)
    rng = random.Random(args.seed)

    exclude = set()
    for path in args.exclude or []:
        exclude |= set(re.findall(r"\d{4}\.\d{4,5}", Path(path).read_text()))
    candidates = [r for r in read_tsv(Path(args.candidates)) if not r["dropped"] and r["arxiv_id"] not in exclude]
    rng.shuffle(candidates)

    redo = []
    for path in sorted(glob.glob(str(REPO / args.redo_glob))):
        run = json.loads(Path(path).read_text(encoding="utf-8"))
        if not str(run.get("method", {}).get("version", "")).startswith(args.redo_version):
            continue
        paper = run.get("paper", {})
        m = re.search(r"\d{4}\.\d{4,5}", str(paper.get("identifier", "")))
        if m:
            redo.append({"arxiv_id": m.group(0), "version": str(paper.get("version") or "v1"),
                         "title": " ".join(str(paper.get("title", "")).split()),
                         "note": "redo of " + str(Path(path).parent.relative_to(REPO))})
    rng.shuffle(redo)
    redo_ids = {r["arxiv_id"] for r in redo}
    new = [{"arxiv_id": r["arxiv_id"], "version": r["version"], "title": r["title"], "note": r["primary"]}
           for r in candidates if r["arxiv_id"] not in redo_ids]

    # Interleave so both strata progress together: redo rows spread evenly through the new rows.
    rows, ratio, j = [], len(new) / max(1, len(redo)), 0
    for i, r in enumerate(redo):
        while j < len(new) and j < (i + 1) * ratio:
            rows.append(("new", new[j]))
            j += 1
        rows.append(("redo", r))
    rows += [("new", r) for r in new[j:]]
    manifest = [{"run_id": f"S{n:04d}", "stratum": s, "arxiv_id": r["arxiv_id"], "version": r["version"],
                 "title": r["title"], "status": "queued", "attempts": "0", "note": r["note"]}
                for n, (s, r) in enumerate(rows, 1)]
    write_tsv(folder / "manifest.tsv", manifest)

    config = {"run": args.run, "method_version": args.method_version, "commit": args.commit,
              "commit_full": git("rev-parse", args.commit, text=True).stdout.strip(),
              "reviewer": args.reviewer, "model": args.model, "effort": args.effort,
              "mode": "one top-level session per paper, sparse checkout of the skill only, sub-agents as SKILL.md allows",
              "targets": {"new": args.new_target, "redo": len(redo)},
              "draw": {"seed": args.seed, "candidates": args.candidates, "exclude": args.exclude,
                       "available_new": len(new), "redo_glob": args.redo_glob, "redo_version": args.redo_version,
                       "drawn_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}}
    (folder / "run.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    print(f"{len(manifest)} rows: {len(redo)} redo, {len(new)} new available (target {args.new_target})")


# ---------------------------------------------------------------- brief / next / mark

def branch_for(config, row):
    # The method version is in the name so that a row rerun under a new pin gets a fresh branch.
    return f"opr-run/{config['run']}/{config['method_version']}/{row['run_id']}"


def cmd_brief(args):
    config = json.loads((run_dir(args.run) / "run.json").read_text())
    row = next(r for r in read_tsv(run_dir(args.run) / "manifest.tsv") if r["run_id"] == args.run_id)
    text = (REPO / "batch" / "brief_session.md").read_text(encoding="utf-8")
    scope = (REPO / "batch" / "brief_session_scope.md").read_text(encoding="utf-8") if row["stratum"] == "new" else ""
    values = {"run": config["run"], "run_id": row["run_id"], "arxiv_id": row["arxiv_id"], "version": row["version"],
              "title": row["title"], "commit": config["commit"], "method_version": config["method_version"],
              "reviewer": config["reviewer"], "branch": branch_for(config, row), "parent": args.parent,
              "skill": SKILL_PATH}
    # From 0.2.6 the skill has its own downloader, which spares arXiv.
    script = f"{SKILL_PATH}/scripts/open_copies.py"
    paper = row["arxiv_id"] + row["version"]
    if git("ls-tree", "--name-only", config["commit_full"], script, text=True).stdout.strip():
        values["download"] = (f"Download the paper into it with `python3 -I {script} pdf {paper} "
                              f"$HOME/opr-work/{row['run_id']}/`, and run `pdftotext` on it")
    else:
        values["download"] = f"Download the paper from https://arxiv.org/pdf/{paper} into it, with `pdftotext` beside it"
    values["scope"] = scope.format(**values)
    print(text.format(**values))


def cmd_next(args):
    folder = run_dir(args.run)
    config = json.loads((folder / "run.json").read_text())
    rows = read_tsv(folder / "manifest.tsv")
    running = sum(r["status"] == "running" for r in rows)
    new_used = sum(r["stratum"] == "new" and r["status"] in ("running", "done") for r in rows)
    done = sum(r["status"] == "done" for r in rows)
    out = []
    for r in rows:
        if running + len(out) >= args.max:
            break
        if args.stop_at and done + running + len(out) >= args.stop_at:
            break
        if r["status"] != "queued":
            continue
        if r["stratum"] == "new":
            if new_used >= config["targets"]["new"]:
                continue
            new_used += 1
        out.append(r)
    for r in out:
        print(r["run_id"], r["stratum"], r["arxiv_id"] + r["version"], branch_for(config, r))


def cmd_mark(args):
    folder = run_dir(args.run)
    config = json.loads((folder / "run.json").read_text())
    rows = read_tsv(folder / "manifest.tsv")
    for r in rows:
        if r["run_id"] == args.run_id:
            if args.status == "running":
                r["attempts"] = str(int(r["attempts"] or 0) + 1)
                r["branch"] = branch_for(config, r)
                r["model"] = f"{config['model']} {config['effort']}"
            r["status"] = args.status
            if args.session:
                r["session_id"] = " ".join(filter(None, [r["session_id"], args.session])) \
                    if args.session not in r["session_id"].split() else r["session_id"]
            if args.cost is not None:
                r["cost_usd"] = f"{float(args.cost):.2f}"
            if args.note:
                r["note"] = "; ".join(filter(None, [r["note"], args.note]))
            write_tsv(folder / "manifest.tsv", rows)
            print(r["run_id"], r["status"], "attempts", r["attempts"])
            return
    sys.exit(f"no row {args.run_id}")


# ---------------------------------------------------------------- collect

def cmd_collect(args):
    folder = run_dir(args.run)
    config = json.loads((folder / "run.json").read_text())
    rows = read_tsv(folder / "manifest.tsv")
    row = next((r for r in rows if r["run_id"] == args.run_id), None)
    if row is None:
        sys.exit(f"no row {args.run_id}")
    branch = branch_for(config, row)
    git("fetch", "-q", "origin", branch)
    src = f"opr-runs/{config['run']}/out/{row['run_id']}"
    tmp = Path(tempfile.mkdtemp(prefix="opr-collect-"))
    archive = subprocess.run(["git", "-C", str(REPO), "archive", "FETCH_HEAD", src], capture_output=True)
    if archive.returncode != 0:
        sys.exit(f"{row['run_id']}: {src} not on {branch}")
    subprocess.run(["tar", "-x", "-C", str(tmp)], input=archive.stdout, check=True)
    out = tmp / src
    if args.cost is not None:
        row["cost_usd"] = f"{float(args.cost):.2f}"

    if (out / "SKIP.txt").exists():
        reason = " ".join((out / "SKIP.txt").read_text(encoding="utf-8").split())[:300]
        row["status"], row["note"] = "skipped", "; ".join(filter(None, [row["note"], "skip: " + reason]))
        write_tsv(folder / "manifest.tsv", rows)
        print(f"{row['run_id']}: skipped: {reason}")
        return

    if (out / "FAILED.txt").exists():
        reason = " ".join((out / "FAILED.txt").read_text(encoding="utf-8").split())[:300]
        row["status"], row["note"] = "failed", "; ".join(filter(None, [row["note"], "failed: " + reason]))
        write_tsv(folder / "manifest.tsv", rows)
        print(f"{row['run_id']}: failed: {reason}")
        return

    skill = pinned_skill(config["commit"])
    problems = []
    result = subprocess.run([sys.executable, "-I", str(skill / "scripts" / "validate_review.py"), str(out)],
                            capture_output=True, text=True)
    if result.returncode != 0:
        lines = result.stdout.strip().splitlines()
        problems.append("validator: " + (lines[-1] if lines else "failed"))
    try:
        run = json.loads((out / "run.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        run = {}
        problems.append(f"run.json unreadable: {exc}")
    method, review, paper = run.get("method", {}), run.get("review", {}), run.get("paper", {})
    if method.get("version") != config["method_version"]:
        problems.append(f"method.version is {method.get('version')!r}")
    if not config["commit_full"].startswith(str(method.get("commit", "-"))):
        problems.append(f"method.commit is {method.get('commit')!r}")
    if review.get("verification_context") != "separate":
        problems.append(f"review.verification_context is {review.get('verification_context')!r}")
    want = (row.get("model") or "").split()
    ids = [str(m.get("id", "")) for m in run.get("models", [])]
    if want and (not ids or want[0] not in ids[0]):
        problems.append(f"models are {ids}, expected {want[0]}")
    if row["arxiv_id"] not in str(paper.get("identifier", "")):
        problems.append(f"paper.identifier {paper.get('identifier')!r}")
    # A helper on another model (a web-fetch sub-agent, say) may have no effort setting to report.
    efforts = {str(m.get("effort", "")) for i, m in enumerate(run.get("models", []))
               if i == 0 or want[0] in ids[i] or m.get("effort") != "none exposed"}
    if want[1:] and efforts != {want[1]}:
        problems.append(f"efforts are {sorted(efforts)}, expected {want[1]}")
    if any(p.suffix.lower() == ".pdf" for p in out.rglob("*")):
        problems.append("output holds PDF files")
    if problems:
        row["note"] = "; ".join(filter(None, [row["note"], "collect: " + " | ".join(problems)]))
        write_tsv(folder / "manifest.tsv", rows)
        print(f"{row['run_id']}: NOT exported")
        for p in problems:
            print("  -", p)
        sys.exit(1)

    slug = lambda s: re.sub(r"[^a-z0-9.]+", "-", s.lower()).strip("-")
    finished = str(review.get("finished", ""))
    dest = (folder / "reviews" / slug(str(paper.get("identifier", ""))) / slug(str(paper.get("version", "")))
            / f"{run.get('reviewer')}-{finished}")
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(out, dest)
    check_path = subprocess.run([sys.executable, "-I", str(skill / "scripts" / "validate_review.py"), str(dest),
                                 "--check-path"], capture_output=True, text=True)
    if check_path.returncode != 0:
        row["note"] = "; ".join(filter(None, [row["note"], "check-path: " + check_path.stdout.strip().splitlines()[-1]]))
    row["status"], row["folder"], row["finished"] = "done", str(dest.relative_to(REPO)), finished
    write_tsv(folder / "manifest.tsv", rows)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"{row['run_id']}: done, exported to {row['folder']}")


# ---------------------------------------------------------------- status

def cmd_status(args):
    folder = run_dir(args.run)
    config = json.loads((folder / "run.json").read_text())
    rows = read_tsv(folder / "manifest.tsv")
    for stratum in ("new", "redo"):
        rs = [r for r in rows if r["stratum"] == stratum]
        counts = {s: sum(r["status"] == s for r in rs) for s in STATUSES}
        target = config["targets"][stratum]
        print(f"{stratum}: {counts['done']} done of {target}; " + ", ".join(f"{k} {v}" for k, v in counts.items() if k != "done"))
    costs = [float(r["cost_usd"]) for r in rows if r["cost_usd"] and r["status"] == "done"]
    if costs:
        print(f"cost: ${sum(costs):.2f} over {len(costs)} finished reviews, mean ${sum(costs) / len(costs):.2f}")
    attempted = [r for r in rows if r["status"] in ("done", "failed", "skipped")]
    if attempted:
        failed = sum(r["status"] == "failed" for r in attempted)
        print(f"failed {failed} of {len(attempted)} ({100 * failed / len(attempted):.0f}%)")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--run", required=True)
    sub = p.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("draw")
    d.add_argument("--candidates", required=True, help="candidates.tsv of an earlier sample")
    d.add_argument("--exclude", nargs="*", help="files whose arXiv ids are left out of the new papers")
    d.add_argument("--redo-glob", default="opr-reviews/opr-review-*/run.json")
    d.add_argument("--redo-version", default="0.1")
    d.add_argument("--new-target", type=int, required=True, help="finished new reviews wanted")
    d.add_argument("--seed", type=int, required=True)
    d.add_argument("--commit", required=True)
    d.add_argument("--method-version", required=True)
    d.add_argument("--reviewer", required=True)
    d.add_argument("--model", default="sonnet")
    d.add_argument("--effort", default="high")
    d.add_argument("--force", action="store_true")
    b = sub.add_parser("brief")
    b.add_argument("run_id")
    b.add_argument("--parent", required=True, help="session to notify when done")
    n = sub.add_parser("next")
    n.add_argument("--max", type=int, default=10)
    n.add_argument("--stop-at", type=int, default=0,
                   help="start nothing once done + running reviews reach this number (0: no cap)")
    m = sub.add_parser("mark")
    m.add_argument("run_id")
    m.add_argument("status", choices=STATUSES)
    m.add_argument("--session")
    m.add_argument("--cost", type=float)
    m.add_argument("--note")
    c = sub.add_parser("collect")
    c.add_argument("run_id")
    c.add_argument("--cost", type=float)
    sub.add_parser("status")
    args = p.parse_args()
    {"draw": cmd_draw, "brief": cmd_brief, "next": cmd_next, "mark": cmd_mark, "collect": cmd_collect,
     "status": cmd_status}[args.cmd](args)


if __name__ == "__main__":
    main()
