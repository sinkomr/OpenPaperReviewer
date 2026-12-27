"""Unblind Fable stage-1/2 outputs and aggregate per-arm quality metrics.

usage: python3 -I unblind.py <fable_eval_dir> <judge4_keymap.json> <out.json>
"""
import json, os, sys, statistics as st
from collections import defaultdict

root, keymap_path, out_path = sys.argv[1:4]
keymap = json.load(open(keymap_path))
PAPERS = ["2612.16445", "2610.36482", "2609.13568", "2611.28395", "2612.07675"]
REAL = {"valid", "valid_overstated", "partly_valid"}
RANK = {"none": 0, "None": 0, "Cosmetic": 0, "Minor": 1, "Major": 2, "Critical": 3}

per_arm = defaultdict(lambda: defaultdict(list))
issues_out, papers_done = [], []
for p in PAPERS:
    ev_f = f"{root}/out/eval_{p}.json"
    gr_f = f"{root}/out/grade_{p}.json"
    if not os.path.exists(ev_f):
        continue
    ev = {x["issue_id"]: x for x in json.load(open(ev_f))["issues"]}
    rmap = json.load(open(f"{root}/in/review_map_{p}.json"))["reviews"]
    lab2arm = {lab: arm for arm, lab in keymap[p].items()}
    grade = json.load(open(gr_f))["reviews"] if os.path.exists(gr_f) else None
    papers_done.append({"paper": p, "graded": grade is not None})
    raisers = defaultdict(list)
    for lab, rows in rmap.items():
        arm = lab2arm[lab]
        a = per_arm[arm]
        for r in rows:
            e = ev[r["issue_id"]]
            fsev = RANK.get(e["severity"], 0)
            real = e["assessment"] in REAL
            asev = RANK.get(r["severity"] or "none", 0) if r["status"] != "absent" else -1
            raised = r["status"] == "raised"
            if raised:
                raisers[r["issue_id"]].append(arm)
                a["raised"].append(1)
                a["raised_real"].append(int(real))
                a["raised_fable_major"].append(int(real and fsev >= 2))
                a["raised_fable_minor_or_less"].append(int(fsev <= 1 or not real))
            if real and fsev >= 2:
                a["fmc_total"].append(1)
                a["fmc_found"].append(int(raised))
                a["fmc_absent"].append(int(r["status"] == "absent"))
            if asev == 3:
                a["crit"].append(1)
                a["crit_fable_crit"].append(int(fsev == 3))
            if asev >= 0 and fsev >= 0:
                a["sev_diff"].append(asev - fsev)
            if real and fsev == 3:
                a["fcrit_total"].append(1)
                a["fcrit_found"].append(int(raised))
        if grade:
            g = grade[lab]
            a["score"].append(float(g["score"]))
            a["rank"].append(int(g["rank"]))
            a["calib"].append(g["severity_calibration"].split(":")[0].split(" ")[0].strip().lower())
    for iid, e in ev.items():
        issues_out.append({"paper": p, "issue": iid, "assessment": e["assessment"],
                           "fable_severity": e["severity"], "raisers": raisers.get(iid, []),
                           "n_raisers": len(raisers.get(iid, []))})

summary = {}
for arm, a in per_arm.items():
    n = lambda k: sum(a[k])
    summary[arm] = {
        "raised_major_plus": n("raised"),
        "precision_real": round(n("raised_real") / max(1, n("raised")), 3),
        "precision_fable_major": round(n("raised_fable_major") / max(1, n("raised")), 3),
        "overstated_share": round(n("raised_fable_minor_or_less") / max(1, n("raised")), 3),
        "recall_fable_major_crit": f"{n('fmc_found')}/{n('fmc_total')}",
        "recall_pct": round(100 * n("fmc_found") / max(1, n("fmc_total")), 1),
        "absent_of_fable_major": n("fmc_absent"),
        "critical_ratings": n("crit"),
        "critical_agree_fable": n("crit_fable_crit"),
        "fable_crit_found": f"{n('fcrit_found')}/{n('fcrit_total')}",
        "mean_severity_excess": round(st.mean(a["sev_diff"]), 2) if a["sev_diff"] else None,
        "mean_score": round(st.mean(a["score"]), 2) if a["score"] else None,
        "mean_rank": round(st.mean(a["rank"]), 2) if a["rank"] else None,
        "scores": a["score"], "ranks": a["rank"], "calibration": a["calib"],
    }
by_n = defaultdict(lambda: defaultdict(int))
for i in issues_out:
    b = "1-2" if 1 <= i["n_raisers"] <= 2 else ("0" if i["n_raisers"] == 0 else ("3-5" if i["n_raisers"] <= 5 else "6-8"))
    by_n[b]["n"] += 1
    by_n[b]["real"] += i["assessment"] in REAL
    by_n[b]["fable_major_plus"] += (i["assessment"] in REAL and RANK.get(i["fable_severity"], 0) >= 2)
json.dump({"papers": papers_done, "arms": summary, "by_raiser_count": by_n, "issues": issues_out},
          open(out_path, "w"), indent=1)
for arm in ["opus", "opus_high", "sonnet_full", "nc_medium", "nc_high", "nc_high2", "nc_xhigh", "nc_max"]:
    s = summary.get(arm)
    if s:
        print(f"{arm:12s} raised {s['raised_major_plus']:3d} prec_real {s['precision_real']:.2f} prec_major {s['precision_fable_major']:.2f} "
              f"recall {s['recall_fable_major_crit']:>6s} ({s['recall_pct']}%) crit {s['critical_ratings']:2d} agree {s['critical_agree_fable']} "
              f"fcrit {s['fable_crit_found']} excess {s['mean_severity_excess']} score {s['mean_score']} rank {s['mean_rank']}")
print(json.dumps(by_n))
