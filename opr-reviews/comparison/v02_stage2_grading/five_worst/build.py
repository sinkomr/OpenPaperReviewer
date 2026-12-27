"""Build blinded mapping inputs for the five worst papers: Stage 2, Stage 1 baseline, v0.1 no-cards high (calibration)."""
import json, random, os
C = "/home/user/OpenPaperReviewer/opr-reviews/comparison"
S2 = "/tmp/claude-0/s/800968566322/scratchpad/ab/s2/out"
G = "/tmp/claude-0/s/800968566322/scratchpad/ab/v2grade"
PAPERS = {"2612.16445": "2612164451", "2610.36482": "2610364822", "2609.13568": "2609135681",
          "2611.28395": "2611283952", "2612.07675": "2612076751"}
def claims(folder):
    d = json.load(open(f"{folder}/claims.json"))
    rows = d["claims"] if isinstance(d, dict) else d
    keep = ("id", "text", "location", "tier", "headline", "verdict", "severity", "summary")
    return [{k: r.get(k) for k in keep} for r in rows]
rng = random.Random(20261217)
key = {}
for p, digits in PAPERS.items():
    arms = {"s2": f"{S2}/opr-review-p{digits}",
            "s1": f"{C}/v02-stage1-sonnet-high/opr-review-p{digits}",
            "v01_high": f"{C}/sonnet-nocards-high/opr-review-p{digits}"}
    labels = ["X", "Y", "Z"]; rng.shuffle(labels)
    key[p] = dict(zip(arms, labels))
    bundle = {"paper": p, "reviews": {key[p][a]: claims(f) for a, f in arms.items()}}
    ev = json.load(open(f"{C}/fable_eval/out/eval_{p}.json"))["issues"]
    src = json.load(open(f"{C}/fable_eval/in/issues_{p}.json"))["issues"]
    stmt = {x["issue_id"]: x["issue"] for x in src}
    issues = [{"issue_id": x["issue_id"], "issue": stmt[x["issue_id"]]} for x in ev]
    os.makedirs(f"{G}/{p}/work", exist_ok=True)
    json.dump(bundle, open(f"{G}/{p}/reviews.json", "w"), indent=1)
    json.dump({"paper": p, "issues": issues}, open(f"{G}/{p}/issues.json", "w"), indent=1)
json.dump(key, open(f"{G}/key.json", "w"), indent=1)
print({p: len(json.load(open(f"{G}/{p}/issues.json"))["issues"]) for p in PAPERS})
