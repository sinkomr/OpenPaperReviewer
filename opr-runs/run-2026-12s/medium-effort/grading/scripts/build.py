"""Blinded A/B bundles: Sonnet high vs Sonnet medium, OPR 0.2.3, five worst papers of run-2026-12s."""
import json, csv, random, os
R = "/home/user/OpenPaperReviewer"
G = "/tmp/claude-0/s/800968566322/scratchpad/cmp02"
keep = ("id", "text", "location", "tier", "headline", "verdict", "severity", "summary")
def claims(folder):
    d = json.load(open(f"{folder}/claims.json"))
    return [{k: r.get(k) for k in keep} for r in (d["claims"] if isinstance(d, dict) else d)]
man = {x["run_id"]: x for x in csv.DictReader(open(f"{R}/opr-runs/run-2026-12s/manifest.tsv"), delimiter="\t")}
key = {}
for rid in ["S0083", "S0145", "S0048", "S0052", "S0102"]:
    x = man[rid]; a = x["arxiv_id"]
    arms = {"high": f"{R}/{x['folder']}", "medium": f"{R}/opr-runs/run-2026-12s/medium-effort/{rid}"}
    labels = ["A", "B"]; random.Random(a + "cmp02").shuffle(labels)
    lab = dict(zip(arms, labels)); inv = {L: v for v, L in lab.items()}
    key[a] = {"row": rid, "version": x["version"], "high": x["folder"],
              "medium": f"opr-runs/run-2026-12s/medium-effort/{rid}", "labels": lab}
    os.makedirs(f"{G}/{a}/work", exist_ok=True); os.makedirs(f"{G}/{a}/paper", exist_ok=True)
    json.dump({"paper": f"arXiv:{a}{x['version']}", "title": x["title"],
               "reviews": {L: claims(arms[inv[L]]) for L in ("A", "B")}},
              open(f"{G}/{a}/bundle.json", "w"), indent=1)
json.dump(key, open(f"{G}/key.json", "w"), indent=1)
for a, k in key.items():
    print(a, k["row"], k["version"], "high=", k["labels"]["high"])
