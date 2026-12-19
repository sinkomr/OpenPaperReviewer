"""Blinded A/B bundles: v0.1 review vs v0.2.3 review of the same paper (24 redo rows of run-2026-12s)."""
import json, glob, csv, random, os
R = "/home/user/OpenPaperReviewer"
G = "/tmp/claude-0/s/800968566322/scratchpad/cmp01"
keep = ("id", "text", "location", "tier", "headline", "verdict", "severity", "summary")
def claims(folder):
    d = json.load(open(f"{folder}/claims.json"))
    return [{k: r.get(k) for k in keep} for r in (d["claims"] if isinstance(d, dict) else d)]
old = {}
for f in glob.glob(f"{R}/opr-reviews/opr-review-*/run.json"):
    try:
        ident = json.load(open(f))["paper"]["identifier"]
    except Exception:
        continue
    old.setdefault(ident.replace("arXiv:", "").split("v")[0], []).append(os.path.dirname(f))
rows = [x for x in csv.DictReader(open(f"{R}/opr-runs/run-2026-12s/manifest.tsv"), delimiter="\t")
        if x["stratum"] == "redo" and x["status"] == "done"]
key = {}
for x in rows:
    a = x["arxiv_id"]; o = old.get(a, [])
    if len(o) != 1:
        print("v0.1 match problem", a, o); continue
    arms = {"v0.1": o[0], "v0.2.3": f"{R}/{x['folder']}"}
    labels = ["A", "B"]; random.Random(a + "cmp01").shuffle(labels)
    key[a] = {"row": x["run_id"], "version": x["version"], "v0.1": o[0].replace(R + "/", ""),
              "v0.2.3": x["folder"], "labels": dict(zip(arms, labels))}
    os.makedirs(f"{G}/{a}/work", exist_ok=True)
    json.dump({"paper": f"arXiv:{a}{x['version']}", "title": x["title"],
               "reviews": {key[a]["labels"][k]: claims(f) for k, f in arms.items()}},
              open(f"{G}/{a}/bundle.json", "w"), indent=1)
json.dump(key, open(f"{G}/key.json", "w"), indent=1)
print(len(key), "bundles")
for a, k in key.items():
    print(a, k["row"], k["version"], k["labels"]["v0.1"], k["v0.1"].split("/")[-1])
