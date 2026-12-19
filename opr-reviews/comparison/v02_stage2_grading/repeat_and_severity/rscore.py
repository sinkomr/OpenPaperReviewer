"""Score the three Stage 2 arms (s2 first run, s2r repeat, s2n new severity rules) on the fresh papers.

Fable verdicts: fgrade/<v>/eval.json for listed issues, rgrade/<v>/eval_unlisted.json for issues
only these runs raised. Mapping: rgrade/<v>/map.json. Writes rgrade/scores.json.
"""
import json, os, random
from collections import defaultdict

AB = "/tmp/claude-0/s/800968566322/scratchpad/ab"
G = f"{AB}/rgrade"
REAL = {"valid", "valid_overstated", "partly_valid"}
RANK = {None: 0, "none": 0, "None": 0, "Cosmetic": 0, "Minor": 1, "Major": 2, "Critical": 3}
ARMS = ["s2", "s2r", "s2n"]
key = json.load(open(f"{G}/key.json"))

rows = []  # one row per (paper, issue): fable sev, real, and per-arm severity (None = absent)
for v, lab in key.items():
    if not os.path.exists(f"{G}/{v}/map.json"):
        continue
    ev = {x["issue_id"]: x for x in json.load(open(f"{AB}/fgrade/{v}/eval.json"))["issues"]}
    m = json.load(open(f"{G}/{v}/map.json"))
    for it in m["issues"]:
        e = ev[it["issue_id"]]
        real = e["assessment"] in REAL
        r = {"paper": v, "id": it["issue_id"], "listed": True, "real": real,
             "fsev": RANK[e["severity"]] if real else 0}
        for a in ARMS:
            x = it.get(lab[a])
            r[a] = None if (not x or x.get("status") == "absent") else RANK.get(x.get("severity"), 0)
        rows.append(r)
    eu = f"{G}/{v}/eval_unlisted.json"
    if m.get("unlisted"):
        assert os.path.exists(eu), f"missing {eu}"
        evu = {x["issue_id"]: x for x in json.load(open(eu))["issues"]}
        for n, u in enumerate(m["unlisted"], 1):
            e = evu[f"U{n}"]
            real = e["assessment"] in REAL
            r = {"paper": v, "id": f"U{n}", "listed": False, "real": real,
                 "fsev": RANK[e["severity"]] if real else 0}
            for a in ARMS:
                x = u.get(lab[a])
                r[a] = None if not x else RANK.get(x.get("severity"), 0)
            rows.append(r)

def score(rs, a):
    fm = [r for r in rs if r["fsev"] >= 2]
    cov = [r for r in rs if r[a] is not None]
    hi = [r for r in cov if r[a] >= 2]
    return {
        "fable_major": len(fm),
        "found_at_major": sum(r[a] is not None and r[a] >= 2 for r in fm),
        "found_any": sum(r[a] is not None for r in fm),
        "recall_major": round(sum(r[a] is not None and r[a] >= 2 for r in fm) / len(fm), 3) if fm else None,
        "raised_major": len(hi),
        "raised_major_fable_major": sum(r["fsev"] >= 2 for r in hi),
        "raised_major_not_real": sum(not r["real"] for r in hi),
        "precision_major": round(sum(r["fsev"] >= 2 for r in hi) / len(hi), 3) if hi else None,
        "covered": len(cov),
        "over": sum(r[a] > r["fsev"] for r in cov),
        "under": sum(r[a] < r["fsev"] for r in cov),
        "offset": round(sum(r[a] - r["fsev"] for r in cov) / len(cov), 3) if cov else None,
        "critical": sum(r[a] == 3 for r in cov),
    }

out = {"total": {a: score(rows, a) for a in ARMS}, "per_paper": {}}
for v in sorted({r["paper"] for r in rows}):
    out["per_paper"][v] = {a: score([r for r in rows if r["paper"] == v], a) for a in ARMS}

# paired bootstrap over issues, resampled within papers, for recall and precision differences
rng = random.Random(7)
byp = defaultdict(list)
for r in rows:
    byp[r["paper"]].append(r)
def stat(rs, a, kind):
    s = score(rs, a)
    return s["recall_major"] if kind == "recall" else s["precision_major"]
boot = {}
for kind in ("recall", "precision"):
    for x, y in (("s2r", "s2"), ("s2n", "s2"), ("s2n", "s2r")):
        d = []
        for _ in range(4000):
            rs = [rng.choice(p) for p in byp.values() for _ in p]
            sx, sy = stat(rs, x, kind), stat(rs, y, kind)
            if sx is not None and sy is not None:
                d.append(sx - sy)
        d.sort()
        boot[f"{kind}:{x}-{y}"] = [round(d[int(0.025 * len(d))], 3), round(d[int(0.975 * len(d))], 3)]
out["bootstrap_95"] = boot
# agreement between arms on "raised at Major or above" over all issues
def agree(x, y):
    f = lambda r, a: r[a] is not None and r[a] >= 2
    return round(sum(f(r, x) == f(r, y) for r in rows) / len(rows), 3)
out["agreement_major"] = {f"{x}~{y}": agree(x, y) for x, y in (("s2", "s2r"), ("s2", "s2n"), ("s2r", "s2n"))}
out["n_issues"] = len(rows)
json.dump(out, open(f"{G}/scores.json", "w"), indent=1)
print(json.dumps(out["total"], indent=0))
print(json.dumps(out["bootstrap_95"]), json.dumps(out["agreement_major"]), out["n_issues"])
