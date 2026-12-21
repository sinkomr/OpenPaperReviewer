"""Blinded bundles for grading the 20 Fable high-effort reviews against every earlier review of the same paper.

Usage: build.py <scratch_dir> <key_dir>
Writes <scratch_dir>/<arxiv_id>/bundle.json (claim-level fields only, reviews in label order)
and <key_dir>/key.json, a folder outside <scratch_dir> that graders are never pointed at.
"""
import csv, glob, json, os, random, string, sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../.."))
RUN = f"{R}/opr-runs/run-2026-12s"
G, K = sys.argv[1], sys.argv[2]
KEEP = ("id", "text", "location", "tier", "headline", "verdict", "severity", "summary")
SEED = "fh-grade-01"


def claims(folder):
    d = json.load(open(f"{folder}/claims.json"))
    return [{k: r.get(k) for k in KEEP} for r in (d["claims"] if isinstance(d, dict) else d)]


def arm_of(folder):
    """Arm name read from the review's own run.json, so the key records what actually ran."""
    r = json.load(open(f"{folder}/run.json"))
    # The entry that ran the extraction names the arm; a Phase 7 sub-agent may report no effort level.
    main = [m for m in r["models"] if "0" in m["phases"]]
    assert len(main) == 1, (folder, r["models"])
    fam = main[0]["id"].split("-")[1]
    assert all(fam in m["id"] for m in r["models"]), (folder, r["models"])
    mid, eff = main[0]["id"], main[0]["effort"]
    name = mid.replace("claude-", "").rsplit("-", 2)[0] + "-" + eff
    ver = r["method"]["version"]
    return name if ver == "0.2.3" else f"{name}-v{ver}"


man = {x["run_id"]: x for x in csv.DictReader(open(f"{RUN}/manifest.tsv"), delimiter="\t")}
old = {}
for f in glob.glob(f"{R}/opr-reviews/opr-review-*/run.json"):
    try:
        p = json.load(open(f))["paper"]
    except Exception:
        continue
    old.setdefault(p["identifier"].replace("arXiv:", ""), []).append((os.path.dirname(f), p.get("version")))

rows = [x["rid"] for x in csv.DictReader(open(f"{RUN}/fable-high/tracker.tsv"), delimiter="\t") if x["status"] == "done"]
key = {}
for rid in rows:
    x = man[rid]
    a = x["arxiv_id"]
    folders = [f"{RUN}/fable-high/{rid}", f"{R}/{x['folder']}"]
    folders += [f for f in (f"{RUN}/medium-effort/{rid}", f"{RUN}/fable-medium/{rid}") if os.path.exists(f"{f}/claims.json")]
    for f, v in old.get(a, []):
        assert v == x["version"], (a, v, x["version"])
        folders.append(f)
    arms = {}
    for f in folders:
        name = arm_of(f)
        assert name not in arms, (a, name)
        arms[name] = f
    labels = list(string.ascii_uppercase[: len(arms)])
    random.Random(a + SEED).shuffle(labels)
    lab = dict(zip(arms, labels))
    inv = {L: v for v, L in lab.items()}
    key[a] = {"row": rid, "version": x["version"], "labels": lab,
              "folders": {k: v.replace(R + "/", "") for k, v in arms.items()}}
    os.makedirs(f"{G}/{a}/work", exist_ok=True)
    os.makedirs(f"{G}/{a}/paper", exist_ok=True)
    json.dump({"paper": f"arXiv:{a}{x['version']}", "title": x["title"],
               "reviews": {L: claims(arms[inv[L]]) for L in sorted(inv)}},
              open(f"{G}/{a}/bundle.json", "w"), indent=1)
json.dump(key, open(f"{K}/key.json", "w"), indent=1)
for a, k in key.items():
    print(a, k["row"], k["version"], k["labels"])
