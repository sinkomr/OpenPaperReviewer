"""Score Stage 1 / Stage 2 orchestrated / real-session reviews of the fresh papers against the Fable verdicts.

usage: python3 -I score.py -> per-arm totals over the papers that have eval.json; writes scores.json
"""
import json, os
from collections import defaultdict

G = "/tmp/claude-0/s/800968566322/scratchpad/ab/fgrade"
REAL = {"valid", "valid_overstated", "partly_valid"}
RANK = {None: 0, "none": 0, "None": 0, "Cosmetic": 0, "Minor": 1, "Major": 2, "Critical": 3}
key = json.load(open(f"{G}/key.json"))
m = defaultdict(lambda: defaultdict(float))
per = {}
for v, labels in key.items():
    if not os.path.exists(f"{G}/{v}/eval.json"):
        continue
    ev = {x["issue_id"]: x for x in json.load(open(f"{G}/{v}/eval.json"))["issues"]}
    rmap = json.load(open(f"{G}/{v}/review_map.json"))["reviews"]
    grade = json.load(open(f"{G}/{v}/grade.json"))["reviews"] if os.path.exists(f"{G}/{v}/grade.json") else None
    per[v] = {}
    for arm, lab in labels.items():
        a = m[arm]
        found = fmc = 0
        for r in rmap[lab]:
            e = ev[r["issue_id"]]
            real = e["assessment"] in REAL
            fsev = RANK[e["severity"]] if real else 0
            asev = RANK.get(r["severity"], 0)
            st = r["status"]
            if fsev >= 2:
                fmc += 1
                found += st == "raised"
            if st == "raised":
                a["raised"] += 1
                a["raised_fable_major"] += fsev >= 2
                a["raised_not_real"] += not real
                a["raised_overstated_issue"] += e["assessment"] == "valid_overstated"
            if st != "absent":
                a["covered"] += 1
                a["sev_exact"] += asev == fsev
                a["over"] += asev > fsev
                a["under"] += asev < fsev
                a["diff"] += asev - fsev
            a["crit"] += asev == 3 and st != "absent"
        a["fable_mc"] += fmc
        a["found_mc"] += found
        per[v][arm] = {"found": found, "of": fmc}
        if grade:
            a["score"] += float(grade[lab]["score"])
            a["graded"] += 1
            per[v][arm]["score"] = grade[lab]["score"]
            per[v][arm]["rank"] = grade[lab]["rank"]
out = {}
for arm, a in m.items():
    o = dict(a)
    o["recall_mc"] = round(a["found_mc"] / max(a["fable_mc"], 1), 3)
    o["precision_raised"] = round(a["raised_fable_major"] / max(a["raised"], 1), 3)
    o["mean_sev_diff"] = round(a["diff"] / max(a["covered"], 1), 3)
    o["mean_score"] = round(a["score"] / a["graded"], 2) if a["graded"] else None
    out[arm] = o
    print(f"{arm:5s} recall {o['recall_mc']:.2f} ({int(a['found_mc'])}/{int(a['fable_mc'])}) raised {int(a['raised'])} "
          f"precision {o['precision_raised']:.2f} over {int(a['over'])} under {int(a['under'])} diff {o['mean_sev_diff']:+.2f} "
          f"crit {int(a['crit'])} score {o['mean_score']}")
out["per_paper"] = per
json.dump(out, open(f"{G}/scores.json", "w"), indent=1)
print(per)
