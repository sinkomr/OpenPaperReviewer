"""Schema and coverage check for a grade.json. Usage: check_grade.py <bundle_dir>. Reads only bundle.json and grade.json."""
import json, sys

D = sys.argv[1]
b = json.load(open(f"{D}/bundle.json"))
g = json.load(open(f"{D}/grade.json"))
L = sorted(b["reviews"])
err = []
ST = {"raised", "raised_lower", "absent"}
SEV = {"Critical", "Major", "Minor", "Cosmetic", "none"}
AS = {"valid", "valid_overstated", "partly_valid", "not_valid", "cannot_determine"}
TS = {"Critical", "Major", "Minor", "None"}
ids = {l: {c["id"]: c["severity"] for c in b["reviews"][l]} for l in L}
seen = {l: {} for l in L}
for i in g.get("issues", []):
    n = i.get("issue_id")
    if i.get("assessment") not in AS:
        err.append(f"{n}: assessment {i.get('assessment')!r}")
    if i.get("true_severity") not in TS:
        err.append(f"{n}: true_severity {i.get('true_severity')!r}")
    for k in ("issue", "reason", "evidence"):
        if not i.get(k):
            err.append(f"{n}: missing {k}")
    for l in L:
        e = i.get(l)
        if not isinstance(e, dict):
            err.append(f"{n}: no entry for review {l}")
            continue
        if e.get("status") not in ST:
            err.append(f"{n}.{l}: status {e.get('status')!r}")
        if e.get("severity") not in SEV:
            err.append(f"{n}.{l}: severity {e.get('severity')!r}")
        cl = e.get("claims") or []
        for c in cl:
            if c not in ids[l]:
                err.append(f"{n}.{l}: claim id {c!r} is not in review {l}")
            elif ids[l][c] in ("Major", "Critical"):
                if c in seen[l]:
                    err.append(f"{l}:{c} (Major/Critical) appears under both {seen[l][c]} and {n}")
                seen[l][c] = n
        top = {ids[l].get(c) for c in cl}
        if e.get("status") == "raised" and not top & {"Major", "Critical"}:
            err.append(f"{n}.{l}: status raised but no listed claim is Major or Critical")
        if e.get("status") != "raised" and top & {"Major", "Critical"}:
            err.append(f"{n}.{l}: lists a Major/Critical claim but status is {e.get('status')}")
        if e.get("status") == "absent" and cl:
            err.append(f"{n}.{l}: status absent but claims listed")
    if not any(isinstance(i.get(l), dict) and i[l].get("status") == "raised" for l in L):
        err.append(f"{n}: no review raises it at Major or Critical")
for l in L:
    miss = [c for c, s in ids[l].items() if s in ("Major", "Critical") and c not in seen[l]]
    if miss:
        err.append(f"review {l}: Major/Critical claims not placed under any issue: {miss}")
c = g.get("compare", {})
for l in L:
    if not c.get(l):
        err.append(f"compare: no text for {l}")
r = c.get("ranking")
flat = [x for grp in r for x in grp] if isinstance(r, list) and all(isinstance(x, list) for x in r) else None
if flat is None or sorted(flat) != L:
    err.append(f"compare.ranking must be a list of groups covering {L} once each")
else:
    want = r[0][0] if len(r[0]) == 1 else "tie"
    if c.get("best") != want:
        err.append(f"compare.best is {c.get('best')!r} but the ranking implies {want!r}")
print("\n".join(err) if err else f"OK: {len(g['issues'])} issues, reviews {L}")
sys.exit(1 if err else 0)
