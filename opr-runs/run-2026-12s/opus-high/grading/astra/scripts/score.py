"""Unblind the returned grades and score every review arm.

Usage: score.py <bundles_dir> <key.json> <out.json>

Definitions (same as fable-high/grading/scripts/score.py):
  raised      the arm rated the issue Major or Critical
  holds up    assessment is valid, valid_overstated or partly_valid
  real        holds up AND the grader's own severity is Major or Critical
  precision   share of an arm's raised issues that hold up
  recall      share of real issues the arm raised at Major or Critical
  covered     share of real issues the arm raised at any severity
A comparison of a set of arms uses only the issues at least one arm of the set raised.
Tests treat the paper as the unit: exact two-sided sign-flip on per-paper differences.
"""
import glob
import itertools
import json
import sys
from collections import Counter

BUNDLES, KEY, OUT = sys.argv[1:4]
HOLD = {"valid", "valid_overstated", "partly_valid"}
TOP = {"Major", "Critical"}
key = json.load(open(KEY))
grades = {}  # <dir>/NN_<arxiv>/grade.json (grading branch) or <dir>/<arxiv>.json (grades/ here)
for f in glob.glob(f"{BUNDLES}/*/grade.json") + glob.glob(f"{BUNDLES}/*.json"):
    name = f.split("/")[-2].split("_", 1)[1] if f.endswith("/grade.json") else f.split("/")[-1][:-5]
    grades[name] = json.load(open(f))
assert set(grades) == set(key), set(grades) ^ set(key)


def sign_flip(d):
    """Exact two-sided sign-flip p; d is scaled to integers by the caller."""
    dist = Counter({0: 1})
    for x in d:
        new = Counter()
        for s, c in dist.items():
            new[s + x] += c
            new[s - x] += c
        dist = new
    obs = abs(sum(d))
    return sum(c for s, c in dist.items() if abs(s) >= obs) / 2 ** len(d)


def is_real(i):
    return i["assessment"] in HOLD and i["true_severity"] in TOP


def tally(paper, arm, arms):
    lab = key[paper]["labels"]
    c = Counter()
    for i in grades[paper]["issues"]:
        if not any(i[lab[a]]["status"] == "raised" for a in arms):
            continue
        e = i[lab[arm]]
        raised, real = e["status"] == "raised", is_real(i)
        c["real"] += real
        c["true_critical"] += real and i["true_severity"] == "Critical"
        if real:
            c["caught"] += raised
            c["covered"] += e["status"] != "absent"
            if i["true_severity"] == "Critical":
                c["true_critical_caught"] += raised
                c["true_critical_as_critical"] += e["severity"] == "Critical"
        if raised:
            c["raised"] += 1
            c["hold"] += i["assessment"] in HOLD
            c["valid"] += i["assessment"] == "valid"
            c["not_valid"] += i["assessment"] == "not_valid"
            c["raised_not_real"] += not real
            if e["severity"] == "Critical":
                c["critical"] += 1
                c["critical_grader_" + i["true_severity"]] += 1
            elif i["true_severity"] == "Critical":
                c["major_grader_Critical"] += 1
    c["rank_x2"] = rank_x2(paper, arm, arms)
    return c


def rank_x2(paper, arm, arms):
    """Twice the mid-rank of the arm among `arms` in the grader's ranking (1 = best), kept integer."""
    lab = key[paper]["labels"]
    pos = {l: p for p, grp in enumerate(grades[paper]["compare"]["ranking"]) for l in grp}
    me = pos[lab[arm]]
    others = [pos[lab[a]] for a in arms if a != arm]
    return 2 + 2 * sum(o < me for o in others) + sum(o == me for o in others)


def compare(title, arms, papers):
    per = {a: {p: tally(p, a, arms) for p in papers} for a in arms}
    res = {"papers": len(papers), "arms": {}, "pairs": {}}
    print(f"\n== {title}: {len(papers)} papers")
    for a in arms:
        t = sum(per[a].values(), Counter())
        res["arms"][a] = dict(t)
        pc = lambda x, y: f"{t[x]}/{t[y]} ({100 * t[x] / max(t[y], 1):.0f}%)"
        print(f"{a:20s} rank {t['rank_x2'] / 2 / len(papers):.2f} | raised {t['raised']} hold {pc('hold', 'raised')} valid {pc('valid', 'raised')} "
              f"not_valid {t['not_valid']} | recall {pc('caught', 'real')} covered {pc('covered', 'real')} | Critical {t['critical']}: "
              f"grader C {t['critical_grader_Critical']} M {t['critical_grader_Major']} m {t['critical_grader_Minor']} none {t['critical_grader_None']} | "
              f"true C {t['true_critical']}: rated C {t['true_critical_as_critical']}, caught {t['true_critical_caught']}")
    for a, b in itertools.combinations(arms, 2):
        two = {x: {p: tally(p, x, [a, b]) for p in papers} for x in (a, b)}
        d = lambda k: [two[a][p][k] - two[b][p][k] for p in papers]
        pref = Counter("a" if x < 0 else "b" if x > 0 else "tie" for x in d("rank_x2"))
        r = {"preferred": [pref["a"], pref["b"], pref["tie"]],
             "preference_p": sign_flip([(x > 0) - (x < 0) for x in d("rank_x2") if x])}
        for k in ("caught", "raised_not_real", "critical"):
            r[k] = [sum(d(k)), sign_flip(d(k))]
        res["pairs"][f"{a} vs {b}"] = r
        print(f"   {a} vs {b}: preferred {pref['a']}-{pref['b']}-{pref['tie']} p={r['preference_p']:.3g}; real caught {r['caught'][0]:+d} p={r['caught'][1]:.3g}; "
              f"raised but not real {r['raised_not_real'][0]:+d} p={r['raised_not_real'][1]:.3g}; Critical {r['critical'][0]:+d} p={r['critical'][1]:.3g}")
    return res


have = lambda arms, s=None: [p for p in key if all(a in key[p]["labels"] for a in arms) and s in (None, key[p]["set"])]
FIVE = ["fable-high", "opus-high", "opus56-medium", "sonnet56-medium", "sonnet-high"]
SEVEN = FIVE + ["fable-medium", "sonnet-medium"]
out = {}
out["shared-20"] = compare("five arms", FIVE, have(FIVE))
out["worst-5"] = compare("seven arms", SEVEN, have(SEVEN))
two = ["fable-high", "sonnet-high"]
out["marginal"] = compare("marginal papers", two, have(two, "marginal"))
out["top_label"] = dict(Counter("tie" if len(g["compare"]["ranking"][0]) > 1 else g["compare"]["ranking"][0][0] for g in grades.values()))
out["assessments"] = dict(Counter(i["assessment"] for g in grades.values() for i in g["issues"]))
print("\ntop label", out["top_label"], "\nassessments", out["assessments"])
json.dump(out, open(OUT, "w"), indent=1)
