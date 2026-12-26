"""Score Stage 2 vs Stage 1 vs v0.1 reviews of the five worst papers against the Fable issue verdicts.

usage: python3 -I score.py  -> prints per-arm metrics and writes scores.json
Fable 'real' = valid, valid_overstated or partly_valid. Severity ranks: none/Cosmetic 0, Minor 1, Major 2, Critical 3.
"""
import json, os
from collections import defaultdict

C = "/home/user/OpenPaperReviewer/opr-reviews/comparison"
G = "/tmp/claude-0/s/800968566322/scratchpad/ab/v2grade"
PAPERS = ["2612.16445", "2610.36482", "2609.13568", "2611.28395", "2612.07675"]
REAL = {"valid", "valid_overstated", "partly_valid"}
RANK = {None: 0, "none": 0, "None": 0, "Cosmetic": 0, "Minor": 1, "Major": 2, "Critical": 3}
key = json.load(open(f"{G}/key.json"))
old_key = json.load(open(f"{C}/judge4/keymap.json"))

m = defaultdict(lambda: defaultdict(int))
calib = defaultdict(int)
per_paper = {}
for p in PAPERS:
    mp = f"{G}/{p}/map.json"
    if not os.path.exists(mp):
        continue
    fable = {x["issue_id"]: x for x in json.load(open(f"{C}/fable_eval/out/eval_{p}.json"))["issues"]}
    rows = json.load(open(mp))["issues"]
    unlisted = json.load(open(mp)).get("unlisted", [])
    old_map = {r["issue_id"]: r for r in json.load(open(f"{C}/fable_eval/in/review_map_{p}.json"))["reviews"][old_key[p]["nc_high"]]}
    per_paper[p] = {}
    for arm, lab in key[p].items():
        a = m[arm]
        found = 0
        for r in rows:
            e, mine = fable[r["issue_id"]], r[lab]
            fsev = RANK[e["severity"]] if e["assessment"] in REAL else 0
            asev = RANK.get(mine.get("severity"), 0)
            st = mine["status"]
            if fsev >= 2:
                a["fable_mc"] += 1
                a["found_mc"] += st == "raised"
                a["covered_mc"] += st != "absent"
                found += st == "raised"
            if st == "raised":
                a["raised"] += 1
                a["raised_not_real"] += e["assessment"] not in REAL
                a["raised_fable_minor_or_less"] += fsev <= 1
            if st != "absent":
                a["covered"] += 1
                a["sev_exact"] += asev == fsev
                a["over"] += asev > fsev
                a["under"] += asev < fsev
                a["sev_diff_sum"] += asev - fsev
                a["abs_diff_sum"] += abs(asev - fsev)
            if asev == 3 and st != "absent":
                a["crit"] += 1
                a["crit_fable_crit"] += fsev == 3
                a["crit_fable_major_plus"] += fsev >= 2
            if arm == "v01_high":
                o = old_map[r["issue_id"]]["status"]
                calib["n"] += 1
                calib["same_status"] += o == st
                calib["same_raised"] += (o == "raised") == (st == "raised")
        a["unlisted"] += sum(1 for u in unlisted if u.get(lab))
        per_paper[p][arm] = found
out = {}
for arm, a in m.items():
    out[arm] = dict(a)
    out[arm]["recall_mc"] = round(a["found_mc"] / a["fable_mc"], 3)
    out[arm]["coverage_mc"] = round(a["covered_mc"] / a["fable_mc"], 3)
    out[arm]["precision_raised"] = round(1 - a["raised_fable_minor_or_less"] / max(a["raised"], 1), 3)
    out[arm]["sev_exact_rate"] = round(a["sev_exact"] / max(a["covered"], 1), 3)
    out[arm]["mean_sev_diff"] = round(a["sev_diff_sum"] / max(a["covered"], 1), 3)
    out[arm]["crit_precision"] = round(a["crit_fable_crit"] / max(a["crit"], 1), 3)
out["calibration_v01_vs_previous_map"] = dict(calib)
out["per_paper_found_mc"] = per_paper
json.dump(out, open(f"{G}/scores.json", "w"), indent=1)
for arm in ("s2", "s1", "v01_high"):
    if arm in out:
        o = out[arm]
        print(f"{arm:9s} recall {o['recall_mc']:.2f} cover {o['coverage_mc']:.2f} raised {o['raised']} prec {o['precision_raised']:.2f} "
              f"exact {o['sev_exact_rate']:.2f} over {o['over']} under {o['under']} diff {o['mean_sev_diff']:+.2f} "
              f"crit {o['crit']} critP {o['crit_precision']:.2f} notreal {o['raised_not_real']} unlisted {o['unlisted']}")
print("calibration", dict(calib), "papers", list(per_paper))
