"""Unblind grade.json files and score Sonnet high vs medium (OPR 0.2.3).
real issue = assessment in REAL and true_severity Major/Critical.
precision = share of a version's raised (Major+) issues that hold up (assessment in HOLD).
recall = share of real issues the version raised at Major+ (and covered at any severity)."""
import json, os, sys
from collections import Counter
G = "/tmp/claude-0/s/800968566322/scratchpad/cmp02"
HOLD = {"valid", "valid_overstated", "partly_valid"}
REAL = {"valid", "valid_overstated", "partly_valid"}
key = json.load(open(f"{G}/key.json"))
V = ("high", "medium")
tot = {v: Counter() for v in V}; better = Counter(); per = []
assess = {v: Counter() for v in V}
for a, k in key.items():
    f = f"{G}/{a}/grade.json"
    if not os.path.exists(f):
        continue
    g = json.load(open(f)); lab = k["labels"]; row = {"paper": a, "row": k["row"]}
    for v in V:
        L = lab[v]; c = Counter()
        for i in g["issues"]:
            s = i[L]["status"]; real = i["assessment"] in REAL and i["true_severity"] in ("Major", "Critical")
            if s == "raised":
                c["raised"] += 1; assess[v][i["assessment"]] += 1
                c["hold"] += i["assessment"] in HOLD
                c["valid_strict"] += i["assessment"] == "valid"
                c["over_sev"] += i["true_severity"] in ("Minor", "None")
                c["crit_raised"] += i[L]["severity"] == "Critical"
                c["crit_true"] += i[L]["severity"] == "Critical" and i["true_severity"] == "Critical"
            if real:
                c["real"] += 1; c["real_raised"] += s == "raised"; c["real_covered"] += s in ("raised", "raised_lower")
                c["real_critical"] += i["true_severity"] == "Critical"
                c["real_critical_raised"] += i["true_severity"] == "Critical" and s == "raised"
        tot[v].update(c); row[v] = dict(c)
    b = g["compare"]["better"]; inv = {L: v for v, L in lab.items()}
    w = inv.get(b, "tie"); better[w] += 1; row["better"] = w; row["why"] = g["compare"].get("why", "")
    per.append(row)
print("papers graded:", len(per))
for v in V:
    t = tot[v]
    print(f"{v}: raised {t['raised']}, hold {t['hold']} ({t['hold']/max(t['raised'],1):.0%}), strictly valid {t['valid_strict']} ({t['valid_strict']/max(t['raised'],1):.0%}), "
          f"over-rated {t['over_sev']}, recall {t['real_raised']}/{t['real']} ({t['real_raised']/max(t['real'],1):.0%}) at Major+, "
          f"covered {t['real_covered']}/{t['real']} ({t['real_covered']/max(t['real'],1):.0%}); Critical raised {t['crit_raised']}, confirmed Critical {t['crit_true']}; "
          f"true-Critical caught {t['real_critical_raised']}/{t['real_critical']}")
    print("   assessments of raised:", dict(assess[v]))
print("better:", dict(better))
json.dump({"totals": {v: dict(tot[v]) for v in V}, "assess": {v: dict(assess[v]) for v in V}, "better": dict(better), "papers": per},
          open(f"{G}/scores.json", "w"), indent=1)
if "-v" in sys.argv:
    for r in per:
        print(r["row"], r["paper"], "better", r["better"], {v: (r[v].get("raised", 0), r[v].get("hold", 0), f"{r[v].get('real_raised',0)}/{r[v].get('real',0)}") for v in V})
