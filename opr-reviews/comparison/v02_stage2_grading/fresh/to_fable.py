"""Turn a match file into the grader's inputs: issues (no labels, no severities) and a review map.

usage: python3 -I to_fable.py <paper_version>
"""
import json, sys

G = "/tmp/claude-0/s/800968566322/scratchpad/ab/fgrade"
v = sys.argv[1]
match = json.load(open(f"{G}/{v}/match.json"))
bundle = json.load(open(f"{G}/{v}/bundle.json"))["reviews"]
by_id = {lab: {c["id"]: c for c in claims} for lab, claims in bundle.items()}
issues, rmap = [], {lab: [] for lab in bundle}
for n, item in enumerate(match["issues"], start=1):
    iid = f"X{n}"
    arguments = []
    for lab in sorted(bundle):
        entry = item.get(lab) or {}
        for cid in entry.get("claims", [])[:2]:
            c = by_id[lab].get(cid)
            if c:
                arguments.append({"paper_quote": c.get("text"), "location": c.get("location"),
                                  "reviewer_reasoning": c.get("summary")})
        rmap[lab].append({"issue_id": iid, "status": entry.get("status", "absent"), "severity": entry.get("severity"),
                          "verdict": entry.get("verdict"), "claims": entry.get("claims", [])})
    issues.append({"issue_id": iid, "issue": item["issue"], "kind": item.get("kind"), "reviewer_arguments": arguments})
json.dump({"paper": v, "issues": issues}, open(f"{G}/{v}/issues.json", "w"), indent=1)
json.dump({"paper": v, "reviews": rmap}, open(f"{G}/{v}/review_map.json", "w"), indent=1)
json.dump({"paper": v, "reviews": bundle}, open(f"{G}/{v}/reviews.json", "w"), indent=1)
print(v, len(issues), "issues")
