"""Blinded bundles for the four fresh papers: Stage 1 (s1f), Stage 2 orchestrated (s2), real cloud session (real)."""
import json, random, os, sys
A = "/tmp/claude-0/s/800968566322/scratchpad/ab"
REAL = "/tmp/claude-0/s/800968566322/scratchpad/real/real-runs"
G = f"{A}/fgrade"
PAPERS = {"2612.07065v1": "2612070651", "2611.34812v1": "2611348121", "2611.21593v1": "2611215931", "2611.10083v1": "2611100831"}
keep = ("id", "text", "location", "tier", "headline", "verdict", "severity", "summary")
def claims(folder):
    d = json.load(open(f"{folder}/claims.json"))
    return [{k: r.get(k) for k in keep} for r in (d["claims"] if isinstance(d, dict) else d)]
rng = random.Random(1217)
key = {}
for v, dg in PAPERS.items():
    arms = {"s1": f"{A}/s1f/out/opr-review-p{dg}", "s2": f"{A}/s2/out/opr-review-p{dg}", "real": f"{REAL}/opr-review-p{dg}"}
    def finished(f):
        return os.path.exists(f"{f}/claims.json") and json.load(open(f"{f}/run.json"))["review"].get("finished")
    if v in json.load(open(f"{G}/key.json")) if os.path.exists(f"{G}/key.json") else False:
        continue
    if not all(finished(f) for f in arms.values()):
        print("not ready", v); continue
    labels = ["A", "B", "C"]; random.Random(v).shuffle(labels)
    key[v] = dict(zip(arms, labels))
    os.makedirs(f"{G}/{v}/work", exist_ok=True)
    json.dump({"paper": v, "reviews": {key[v][a]: claims(f) for a, f in arms.items()}}, open(f"{G}/{v}/bundle.json", "w"), indent=1)
old = json.load(open(f"{G}/key.json")) if os.path.exists(f"{G}/key.json") else {}
old.update(key); json.dump(old, open(f"{G}/key.json", "w"), indent=1)
print(key)
