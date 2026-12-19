"""Blinded mapping inputs for the 4 fresh papers: Stage 2 first run (s2), identical repeat (s2r), new severity rules (s2n)."""
import json, random, os, sys
A = "/tmp/claude-0/s/800968566322/scratchpad/ab"
G = f"{A}/rgrade"
PAPERS = {"2612.07065v1": "2612070651", "2611.34812v1": "2611348121", "2611.21593v1": "2611215931", "2611.10083v1": "2611100831"}
def claims(folder):
    d = json.load(open(f"{folder}/claims.json"))
    rows = d["claims"] if isinstance(d, dict) else d
    keep = ("id", "text", "location", "tier", "headline", "verdict", "severity", "summary")
    return [{k: r.get(k) for k in keep} for r in rows]
key = json.load(open(f"{G}/key.json")) if os.path.exists(f"{G}/key.json") else {}
for v, dg in PAPERS.items():
    if v in key:
        continue
    arms = {a: f"{A}/{a}/out/opr-review-p{dg}" for a in ("s2", "s2r", "s2n")}
    if not all(os.path.exists(f"{f}/claims.json") and os.path.exists(f"{f}/07_verification.md") for f in arms.values()):
        print("not ready", v); continue
    labels = ["X", "Y", "Z"]; random.Random("rgrade" + v).shuffle(labels)
    key[v] = dict(zip(arms, labels))
    os.makedirs(f"{G}/{v}/work", exist_ok=True)
    json.dump({"paper": v, "reviews": {key[v][a]: claims(f) for a, f in arms.items()}}, open(f"{G}/{v}/reviews.json", "w"), indent=1)
    src = json.load(open(f"{A}/fgrade/{v}/issues.json"))["issues"]
    json.dump({"paper": v, "issues": [{"issue_id": x["issue_id"], "issue": x["issue"]} for x in src]}, open(f"{G}/{v}/issues.json", "w"), indent=1)
    brief = open(f"{G}/map_brief.md").read().replace("{D}", f"{G}/{v}").replace("{PAPER_TXT}", f"{A}/s2/papers/{v}/paper.txt")
    open(f"{G}/{v}/brief.md", "w").write(brief)
    print("built", v, key[v])
json.dump(key, open(f"{G}/key.json", "w"), indent=1)
