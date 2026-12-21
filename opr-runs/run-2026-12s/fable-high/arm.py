#!/usr/bin/env python3
"""Fable 5.2 high-effort arm of run-2026-12s: the worst-scoring posted reviews, reviewed again blind.

    rank     write ranking.tsv and tracker.tsv from the posted reviews (3 x Critical + Major, Sonnet high)
    brief    print the prompt for one row
    mark     set a row's status, session and cost
    collect  fetch a row's branch, validate the review against the pinned skill and copy it here
    status   counts and cost so far

Each row runs in its own cloud session with a sparse checkout of the skill only, at the pinned commit.
"""
import argparse
import csv
import glob
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN_DIR = HERE.parent
REPO = RUN_DIR.parent.parent
RUN = RUN_DIR.name
ARM = "fable-high"
TRACKER = "tracker.tsv"  # main() may point this at another row list in this folder
SKILL_PATH = "plugin/skills/open-paper-reviewer"
FIELDS = ["rank", "rid", "arxiv", "score_sonnet_high", "critical_sonnet_high", "major_sonnet_high", "status",
          "session", "cost_fable_high", "cost_sonnet_high", "critical", "major", "minor", "claims", "note"]


def config():
    return json.loads((RUN_DIR / "run.json").read_text())


def read(path=None):
    with open(path or HERE / TRACKER, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write(rows, path=None, fields=FIELDS):
    with open(path or HERE / TRACKER, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, capture_output=True)


def counts(folder):
    claims = json.loads((Path(folder) / "claims.json").read_text(encoding="utf-8"))["claims"]
    sev = lambda s: sum(c.get("severity") == s for c in claims)
    return sev("Critical"), sev("Major"), sev("Minor"), len(claims)


def branch_for(rid):
    return f"opr-run/{RUN}/{config()['method_version']}-{ARM}/{rid}"


def out_for(rid):
    return f"opr-runs/{RUN}/out-{ARM}/{rid}"


def cmd_rank(args):
    """Rank the reviews posted on the reviews branch (checked out at --reviews)."""
    manifest = {r["arxiv_id"]: r for r in read(RUN_DIR / "manifest.tsv")}
    rows = []
    for path in sorted(glob.glob(str(Path(args.reviews) / "arxiv-*" / "*" / "*" / "claims.json"))):
        folder = Path(path).parent
        arxiv_id, version = folder.parts[-3].replace("arxiv-", ""), folder.parts[-2]
        crit, major, minor, n = counts(folder)
        m = manifest[arxiv_id]
        rows.append({"rid": m["run_id"], "arxiv": arxiv_id + version, "title": m["title"], "score": 3 * crit + major,
                     "critical": crit, "major": major, "minor": minor, "claims": n, "cost_sonnet_high": m["cost_usd"]})
    rows.sort(key=lambda r: (-r["score"], -r["critical"], r["arxiv"]))
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    write(rows, HERE / "ranking.tsv", ["rank", "rid", "arxiv", "score", "critical", "major", "minor", "claims",
                                       "cost_sonnet_high", "title"])
    tracker = [{"rank": r["rank"], "rid": r["rid"], "arxiv": r["arxiv"], "score_sonnet_high": r["score"],
                "critical_sonnet_high": r["critical"], "major_sonnet_high": r["major"], "status": "queued",
                "cost_sonnet_high": r["cost_sonnet_high"]} for r in rows if r["score"] >= args.min_score]
    if (HERE / "tracker.tsv").exists():
        sys.exit("tracker.tsv exists; ranking.tsv rewritten, tracker left alone")
    write(tracker)
    print(f"{len(rows)} ranked, {len(tracker)} in the tracker")


def cmd_brief(args):
    cfg = config()
    row = next(r for r in read() if r["rid"] == args.rid)
    m = next(r for r in read(RUN_DIR / "manifest.tsv") if r["run_id"] == args.rid)
    text = (HERE / "brief_template.md").read_text(encoding="utf-8")
    print(text.format(arxiv=row["arxiv"], title=m["title"], rid=args.rid, run=RUN, skill=SKILL_PATH,
                      method_version=cfg["method_version"], commit=cfg["commit"], reviewer=cfg["reviewer"],
                      out=out_for(args.rid), branch=branch_for(args.rid), parent=args.parent), end="")


def cmd_mark(args):
    rows = read()
    row = next(r for r in rows if r["rid"] == args.rid)
    row["status"] = args.status
    if args.session:
        row["session"] = args.session
    if args.cost is not None:
        row["cost_fable_high"] = f"{args.cost:.2f}"
    if args.note:
        row["note"] = "; ".join(filter(None, [row["note"], args.note]))
    write(rows)
    print(row["rid"], row["status"])


def cmd_collect(args):
    cfg = config()
    rows = read()
    row = next(r for r in rows if r["rid"] == args.rid)
    git("fetch", "-q", "origin", branch_for(args.rid))
    src = out_for(args.rid)
    tmp = Path(tempfile.mkdtemp(prefix="opr-collect-"))
    archive = subprocess.run(["git", "-C", str(REPO), "archive", "FETCH_HEAD", src], capture_output=True)
    if archive.returncode != 0:
        sys.exit(f"{args.rid}: {src} not on {branch_for(args.rid)}")
    subprocess.run(["tar", "-x", "-C", str(tmp)], input=archive.stdout, check=True)
    out = tmp / src
    if args.cost is not None:
        row["cost_fable_high"] = f"{args.cost:.2f}"
    if (out / "FAILED.txt").exists():
        row["status"] = "failed"
        row["note"] = "failed: " + " ".join((out / "FAILED.txt").read_text(encoding="utf-8").split())[:300]
        write(rows)
        sys.exit(f"{args.rid}: {row['note']}")

    skill = Path(tempfile.gettempdir()) / f"opr-skill-{cfg['commit']}"
    if not skill.exists():
        skill.mkdir(parents=True)
        subprocess.run(["tar", "-x", "--strip-components=3", "-C", str(skill)],
                       input=git("archive", cfg["commit_full"], SKILL_PATH).stdout, check=True)
    problems = []
    result = subprocess.run([sys.executable, "-I", str(skill / "scripts" / "validate_review.py"), str(out)],
                            capture_output=True, text=True)
    if result.returncode != 0:
        problems.append("validator: " + (result.stdout.strip().splitlines() or ["failed"])[-1])
    run = json.loads((out / "run.json").read_text(encoding="utf-8"))
    method, review, paper = run.get("method", {}), run.get("review", {}), run.get("paper", {})
    models = run.get("models", [])
    if method.get("version") != cfg["method_version"] or not cfg["commit_full"].startswith(str(method.get("commit", "-"))):
        problems.append(f"method is {method.get('version')!r} at {method.get('commit')!r}")
    if method.get("modified") is not False:
        problems.append("method.modified is not false")
    if review.get("verification_context") != "separate":
        problems.append(f"review.verification_context is {review.get('verification_context')!r}")
    if row["arxiv"] != str(paper.get("identifier", "")).replace("arXiv:", "") + str(paper.get("version", "")):
        problems.append(f"paper is {paper.get('identifier')!r} {paper.get('version')!r}")
    if not models or any(m.get("id") != "claude-fable-5-2" or m.get("effort") != "high" for m in models):
        problems.append("models: " + "; ".join(f"{m.get('id')}/{m.get('effort')}" for m in models))
    if any(p.suffix.lower() in (".pdf", ".png", ".jpg") for p in out.rglob("*")):
        problems.append("output holds PDF or image files")
    if problems:
        row["note"] = "; ".join(filter(None, [row["note"], "collect: " + " | ".join(problems)]))
        write(rows)
        print(f"{args.rid}: NOT collected")
        for p in problems:
            print("  -", p)
        sys.exit(1)

    dest = (HERE / TRACKER).parent / args.rid  # reviews land beside their row list
    subprocess.run(["rm", "-rf", str(dest)], check=True)
    subprocess.run(["cp", "-r", str(out), str(dest)], check=True)
    row["critical"], row["major"], row["minor"], row["claims"] = counts(dest)
    row["status"] = "done"
    write(rows)
    print(f"{args.rid}: done, Critical {row['critical']} Major {row['major']} Minor {row['minor']} of {row['claims']} claims")


def cmd_status(args):
    rows = read()
    for status in ("done", "running", "queued", "failed"):
        rs = [r for r in rows if r["status"] == status]
        print(f"{status}: {len(rs)}", " ".join(r["rid"] for r in rs) if status != "queued" else "")
    costs = [float(r["cost_fable_high"]) for r in rows if r["status"] == "done" and r["cost_fable_high"]]
    if costs:
        print(f"cost: ${sum(costs):.2f} over {len(costs)} reviews, mean ${sum(costs) / len(costs):.2f}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tracker", default="tracker.tsv", help="row list, relative to this folder (default tracker.tsv); collected reviews go beside it")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rank")
    r.add_argument("--reviews", required=True, help="a checkout of the reviews branch")
    r.add_argument("--min-score", type=int, default=10)
    b = sub.add_parser("brief")
    b.add_argument("rid")
    b.add_argument("--parent", required=True)
    m = sub.add_parser("mark")
    m.add_argument("rid")
    m.add_argument("status", choices=["queued", "running", "done", "failed"])
    m.add_argument("--session")
    m.add_argument("--cost", type=float)
    m.add_argument("--note")
    c = sub.add_parser("collect")
    c.add_argument("rid")
    c.add_argument("--cost", type=float)
    sub.add_parser("status")
    args = p.parse_args()
    globals()["TRACKER"] = args.tracker
    {"rank": cmd_rank, "brief": cmd_brief, "mark": cmd_mark, "collect": cmd_collect, "status": cmd_status}[args.cmd](args)


if __name__ == "__main__":
    main()
