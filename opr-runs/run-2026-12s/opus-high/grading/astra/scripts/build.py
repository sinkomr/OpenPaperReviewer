"""Blinded bundles for an outside (Astra 6.3) grader: every review of each of the 20 Fable-high papers,
then the 10 below-the-cut papers of fable-high/marginal/ (numbered 21-30).

Usage: build.py <bundle_dir> <key_dir> [--allow-missing ARM ...] [--pdf]

For each paper writes <bundle_dir>/<NN>_<arxiv_id>/ with
  bundle.json     claim-level fields only, reviews in label order
  prompt.md       grader_brief.md filled in for this paper
  check_grade.py  the output checker
  paper.pdf       (with --pdf) downloaded from arxiv.org; never committed
and <key_dir>/key.json (label -> arm). Keep key_dir out of anything sent to the grader.

Arms are named from each review's own run.json (model family, effort, and method version if not 0.2.3).
Every one of the 20 must have opus-high, fable-high, sonnet-high, sonnet56-medium and opus56-medium, and every marginal paper fable-high and
sonnet-high, unless an arm is listed in --allow-missing (for a dry run before an arm is complete).
"""
import csv, glob, json, os, random, shutil, string, subprocess, sys

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(H, "../../../../../.."))
RUN = f"{R}/opr-runs/run-2026-12s"
KEEP = ("id", "text", "location", "tier", "headline", "verdict", "severity", "summary")
SEED = "astra-grade-01"
REQUIRED = ("opus-high", "fable-high", "sonnet-high", "sonnet56-medium", "opus56-medium")
BASE = {"sonnet": "55", "opus": "55", "fable": "52"}
REQUIRED_MARGINAL = ("fable-high", "sonnet-high")
WORDS = {2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven"}

args = sys.argv[1:]
G, K = args[0], args[1]
allow = set()
if "--allow-missing" in args:
    i = args.index("--allow-missing") + 1
    while i < len(args) and not args[i].startswith("--"):
        allow.add(args[i])
        i += 1
want_pdf = "--pdf" in args


def claims(folder):
    d = json.load(open(f"{folder}/claims.json"))
    return [{k: r.get(k) for k in KEEP} for r in (d["claims"] if isinstance(d, dict) else d)]


def arm_of(folder):
    r = json.load(open(f"{folder}/run.json"))
    main = [m for m in r["models"] if "0" in m["phases"]]
    assert len(main) == 1, (folder, r["models"])
    parts = main[0]["id"].split("-")
    fam, mver = parts[1], "".join(parts[2:4])
    assert all(fam in m["id"] for m in r["models"]), (folder, r["models"])
    # The model generation of the earlier arms (Sonnet 5.5, Opus 5.5, Fable 5.2) is left out of the name; any other is kept.
    name = f"{fam}{'' if mver == BASE.get(fam) else mver}-{main[0]['effort']}"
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

rows = [dict(x, set="worst-20") for x in csv.DictReader(open(f"{RUN}/fable-high/tracker.tsv"), delimiter="\t")
        if x["status"] == "done"]
assert len(rows) == 20, len(rows)
marg = [dict(x, set="marginal") for x in csv.DictReader(open(f"{RUN}/fable-high/marginal/tracker.tsv"), delimiter="\t")
        if x["status"] == "done"]
assert len(marg) == 10, len(marg)
rows += marg
brief = open(f"{H}/../grader_brief.md").read()
key, missing = {}, []
for n, t in enumerate(rows, 1):
    rid = t["rid"]
    x = man[rid]
    a, v = x["arxiv_id"], x["version"]
    fh = f"{RUN}/fable-high/{rid}" if t["set"] == "worst-20" else f"{RUN}/fable-high/marginal/{rid}"
    cands = [f"{RUN}/opus-high/{rid}", fh, f"{R}/{x['folder']}", f"{RUN}/sonnet56-medium/{rid}", f"{RUN}/opus56-medium/{rid}",
             f"{RUN}/medium-effort/{rid}", f"{RUN}/fable-medium/{rid}"]
    folders = [f for f in cands if os.path.exists(f"{f}/claims.json")]
    for f, ov in old.get(a, []):
        assert ov == v, (a, ov, v)
        folders.append(f)
    arms = {}
    for f in folders:
        name = arm_of(f)
        assert name not in arms, (a, name, f, arms.get(name))
        arms[name] = f
    gone = [r for r in (REQUIRED if t["set"] == "worst-20" else REQUIRED_MARGINAL) if r not in arms]
    assert not set(gone) - allow, (rid, a, "missing", gone)
    missing += [(rid, g) for g in gone]
    labels = list(string.ascii_uppercase[: len(arms)])
    random.Random(a + SEED).shuffle(labels)
    lab = dict(zip(arms, labels))
    inv = {L: arm for arm, L in lab.items()}
    L = sorted(inv)
    d = f"{G}/{n:02d}_{a}"
    os.makedirs(d, exist_ok=True)
    json.dump({"paper": f"arXiv:{a}{v}", "title": x["title"],
               "reviews": {l: claims(arms[inv[l]]) for l in L}}, open(f"{d}/bundle.json", "w"), indent=1)
    names = ", ".join(L[:-1]) + " and " + L[-1]
    p = (brief.replace("{N}", WORDS[len(L)]).replace("{LABELS}", names)
         .replace("{PAPER}", f"{a}{v}").replace("{TITLE}", x["title"])
         .replace("{ISSUE_LABEL_KEYS}", ", ".join(f'"{l}": {{"claims": [], "severity": "...", "status": "...", "note": null}}' for l in L))
         .replace("{COMPARE_LABEL_KEYS}", ", ".join(f'"{l}": "..."' for l in L))
         .replace("{BEST_ENUM}", "|".join(L + ["tie"])))
    assert "{N}" not in p and "{LABELS}" not in p and "{PAPER}" not in p
    open(f"{d}/prompt.md", "w").write(p)
    shutil.copy(f"{H}/check_grade.py", f"{d}/check_grade.py")
    if want_pdf and not os.path.exists(f"{d}/paper.pdf"):
        subprocess.run(["curl", "-sSfL", "-o", f"{d}/paper.pdf", f"https://arxiv.org/pdf/{a}{v}"], check=True)
    key[a] = {"n": n, "row": rid, "set": t["set"], "version": v, "labels": lab,
              "folders": {k: f.replace(R + "/", "") for k, f in arms.items()}}
    print(f"{n:02d} {rid} {a}{v}: {len(L)} reviews {lab}")
os.makedirs(K, exist_ok=True)
json.dump(key, open(f"{K}/key.json", "w"), indent=1)
if missing:
    print("DRY RUN, missing arms:", missing)
