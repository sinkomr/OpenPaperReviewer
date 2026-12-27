"""Build a Fable judging bundle for the unlisted Major/Critical issues of one paper.
Usage: python3 -I mk_unlisted.py <vid>"""
import json, sys
AB = "/tmp/claude-0/s/800968566322/scratchpad/ab"
v = sys.argv[1]
G = f"{AB}/rgrade/{v}"
m = json.load(open(f"{G}/map.json"))
rv = json.load(open(f"{G}/reviews.json"))["reviews"]
claims = {lab: {c["id"]: c for c in cl} for lab, cl in rv.items()}
out = []
for i, u in enumerate(m["unlisted"], 1):
    args = []
    for lab in sorted(claims):
        e = u.get(lab)
        if not e:
            continue
        for cid in e.get("claims") or []:
            c = claims[lab].get(cid)
            if c:
                args.append({"paper_quote": c.get("text", ""), "location": c.get("location", ""),
                             "reviewer_reasoning": c.get("summary") or c.get("rationale") or ""})
    out.append({"issue_id": f"U{i}", "issue": u["problem"], "kind": "unlisted", "reviewer_arguments": args})
json.dump({"paper": v, "issues": out}, open(f"{G}/unlisted_issues.json", "w"), indent=1)
t = open(f"{AB}/fgrade/{v}/fable1.md").read()
t = t.replace(f"{AB}/fgrade/{v}/issues.json", f"{G}/unlisted_issues.json")
t = t.replace(f"{AB}/fgrade/{v}/work/", f"{G}/work/")
t = t.replace(f"{AB}/fgrade/{v}/eval.json", f"{G}/eval_unlisted.json")
assert f"{AB}/fgrade/" not in t, "unreplaced fgrade path"
open(f"{G}/fable_unlisted.md", "w").write(t)
print(v, len(out), "issues;", sum(len(o["reviewer_arguments"]) for o in out), "arguments")
