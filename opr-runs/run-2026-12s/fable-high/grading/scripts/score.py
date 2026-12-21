"""Unblind grade.json files and score every arm against Fable high.

Usage: score.py <grades_dir> <key.json> [-v]
  grades_dir holds <arxiv_id>.json (or <arxiv_id>/grade.json).

Definitions (same as the earlier gradings in this run):
  raised      the arm rated the issue Major or Critical
  holds up    assessment is valid, valid_overstated or partly_valid
  real issue  holds up AND the grader's own severity is Major or Critical
  precision   share of an arm's raised issues that hold up
  recall      share of real issues the arm raised at Major or Critical
  covered     share of real issues the arm raised at any severity

A comparison of a set of arms uses only the issues that at least one arm of the set raised,
so that a paper graded with three or four reviews counts the same way as one graded with two.
"""
import json, os, sys
from collections import Counter
from math import comb

GD, KEY = sys.argv[1], sys.argv[2]
HOLD = {"valid", "valid_overstated", "partly_valid"}
REF = "fable-high"
key = json.load(open(KEY))


def load(a):
    for f in (f"{GD}/{a}.json", f"{GD}/{a}/grade.json"):
        if os.path.exists(f):
            return json.load(open(f))


def binom2(k, n):
    """Exact two-sided binomial test against p = 0.5."""
    if n == 0:
        return 1.0
    lo = min(k, n - k)
    return min(1.0, 2 * sum(comb(n, i) for i in range(lo + 1)) / 2 ** n)


def rank_pos(g, label):
    for pos, grp in enumerate(g["compare"]["ranking"]):
        if label in grp:
            return pos


def compare(arms, papers, ref=REF):
    """Score `arms` over `papers` (arxiv ids where every arm exists), on the issues any of them raised.
    Pairwise figures compare `ref` with each other arm."""
    tot = {v: Counter() for v in arms}
    assess = {v: Counter() for v in arms}
    per = []
    for a in papers:
        g, lab = grades[a], key[a]["labels"]
        row = {"paper": a, "row": key[a]["row"]}
        issues = [i for i in g["issues"] if any(i[lab[v]]["status"] == "raised" for v in arms)]
        for v in arms:
            L, c = lab[v], Counter()
            for i in issues:
                s = i[L]["status"]
                real = i["assessment"] in HOLD and i["true_severity"] in ("Major", "Critical")
                if s == "raised":
                    c["raised"] += 1
                    assess[v][i["assessment"]] += 1
                    c["hold"] += i["assessment"] in HOLD
                    c["valid_strict"] += i["assessment"] == "valid"
                    c["not_valid"] += i["assessment"] == "not_valid"
                    c["over_sev"] += i["true_severity"] in ("Minor", "None")
                    c["crit_raised"] += i[L]["severity"] == "Critical"
                    c["crit_true"] += i[L]["severity"] == "Critical" and i["true_severity"] == "Critical"
                if real:
                    c["real"] += 1
                    c["real_raised"] += s == "raised"
                    c["real_covered"] += s in ("raised", "raised_lower")
                    c["real_critical"] += i["true_severity"] == "Critical"
                    c["real_critical_raised"] += i["true_severity"] == "Critical" and s == "raised"
            tot[v].update(c)
            row[v] = dict(c)
            row[v]["rank"] = rank_pos(g, L)
        per.append(row)
    out = {"arms": arms, "n_papers": len(papers), "totals": {v: dict(tot[v]) for v in arms},
           "assess": {v: dict(assess[v]) for v in arms}, "papers": per, "pairs": {}, "ref": ref}
    for v in arms:
        if v == ref:
            continue
        w = Counter()
        only_ref = only_v = both = neither = 0
        for a in papers:
            g, lab = grades[a], key[a]["labels"]
            pr, pv = rank_pos(g, lab[ref]), rank_pos(g, lab[v])
            w["ref_better" if pr < pv else "other_better" if pv < pr else "tie"] += 1
            for i in g["issues"]:
                if not (i["assessment"] in HOLD and i["true_severity"] in ("Major", "Critical")):
                    continue
                r, o = i[lab[ref]]["status"] == "raised", i[lab[v]]["status"] == "raised"
                both += r and o
                only_ref += r and not o
                only_v += o and not r
                neither += not r and not o
        out["pairs"][v] = {"preference": dict(w), "preference_p": binom2(w["ref_better"], w["ref_better"] + w["other_better"]),
                           "real_both": both, "real_only_ref": only_ref, "real_only_other": only_v,
                           "real_neither_of_pair": neither, "mcnemar_p": binom2(only_ref, only_ref + only_v)}
    return out


def show(title, r):
    print(f"\n== {title}: {r['n_papers']} papers ==")
    for v in r["arms"]:
        t = Counter(r["totals"][v])
        d = max(t["raised"], 1)
        print(f"{v:>20}: raised {t['raised']:3d}, hold up {t['hold']:3d} ({t['hold']/d:.0%}), fully valid {t['valid_strict']} ({t['valid_strict']/d:.0%}), "
              f"not valid {t['not_valid']}, over-rated {t['over_sev']} ({t['over_sev']/d:.0%}); recall {t['real_raised']}/{t['real']} ({t['real_raised']/max(t['real'],1):.0%}), "
              f"covered {t['real_covered']}/{t['real']} ({t['real_covered']/max(t['real'],1):.0%}); Critical given {t['crit_raised']}, confirmed {t['crit_true']}; "
              f"true Critical caught {t['real_critical_raised']}/{t['real_critical']}")
    for v, p in r["pairs"].items():
        w = Counter(p["preference"])
        ref = r["ref"]
        print(f"   {ref} vs {v}: preferred {w['ref_better']} / {w['other_better']} / tied {w['tie']} (sign test p = {p['preference_p']:.2g}); "
              f"real issues raised by both {p['real_both']}, only {ref} {p['real_only_ref']}, only {v} {p['real_only_other']} (McNemar p = {p['mcnemar_p']:.2g})")


grades = {a: g for a in key if (g := load(a))}
print("papers graded:", len(grades), "of", len(key))
res = {}
sets = [("Fable high vs Sonnet high", [REF, "sonnet-high"], REF),
        ("Three arms on the five worst", [REF, "sonnet-high", "sonnet-medium"], REF),
        ("Four arms on S0083", [REF, "sonnet-high", "sonnet-medium", "fable-medium"], REF),
        ("With the v0.1 review on S0110", [REF, "sonnet-high", "opus-medium-v0.1.0"], REF),
        ("Sonnet high vs Sonnet medium (repeat of the earlier grading)", ["sonnet-high", "sonnet-medium"], "sonnet-high")]
for title, arms, ref in sets:
    papers = [a for a in grades if all(v in key[a]["labels"] for v in arms)]
    if papers:
        res[title] = compare(arms, papers, ref)
        show(title, res[title])
first = Counter()
for a, g in grades.items():
    top = g["compare"]["ranking"][0]
    first["tie" if len(top) > 1 else top[0]] += 1
print("\ntop-ranked label (position check):", dict(first))
res["top_label"] = dict(first)
json.dump(res, open(os.path.join(GD, "..", "scores.json"), "w"), indent=1)
if "-v" in sys.argv:
    r = res["Fable high vs Sonnet high"]
    for p in r["papers"]:
        f, s = p[REF], p["sonnet-high"]
        print(p["row"], p["paper"], "rank", f["rank"], s["rank"],
              f"| fable raised {f.get('raised',0)} hold {f.get('hold',0)} recall {f.get('real_raised',0)}/{f.get('real',0)}",
              f"| sonnet raised {s.get('raised',0)} hold {s.get('hold',0)} recall {s.get('real_raised',0)}/{s.get('real',0)}")
