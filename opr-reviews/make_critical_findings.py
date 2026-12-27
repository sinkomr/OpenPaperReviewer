"""Write opr-reviews/CRITICAL_FINDINGS.md from the finished reviews' claims.json files."""
import glob
import json
import os
import sys
from collections import Counter
from datetime import date

root = sys.argv[1]
papers = []
for d in sorted(glob.glob(os.path.join(root, "opr-review-*/"))):
    if not (os.path.exists(d + "07_verification.md") and os.path.exists(d + "claims.json")):
        continue
    run = json.load(open(d + "run.json"))
    claims = json.load(open(d + "claims.json"))["claims"]
    v = Counter(c["verdict"] for c in claims)
    s = Counter(c.get("severity") for c in claims)
    bad = [c for c in claims
           if c.get("severity") == "Critical"
           or (c["verdict"] == "Contradicted" and c.get("severity") == "Major")]
    papers.append({
        "id": run["paper"].get("identifier", "?"),
        "title": run["paper"].get("title", "?"),
        "folder": os.path.basename(d.rstrip("/")),
        "n": len(claims), "v": v, "crit": s["Critical"], "major": s["Major"],
        "score": 3 * s["Critical"] + 2 * v["Contradicted"] + v["Unsupported"],
        "bad": bad,
    })
papers.sort(key=lambda p: -p["score"])

tot = Counter()
for p in papers:
    tot.update(p["v"])
out = []
w = out.append
w("# Critical findings across the batch reviews\n")
w(f"Generated {date.today().isoformat()} from the `claims.json` of {len(papers)} finished reviews "
  f"({sum(p['n'] for p in papers)} claims; {sum(p['crit'] for p in papers)} Critical, "
  f"{sum(p['major'] for p in papers)} Major; "
  f"{tot['Contradicted']} Contradicted, {tot['Unsupported']} Unsupported).\n")
w("**Status: AI-assisted drafts, not checked by a person.** Findings that rest on values read by eye "
  "from rendered figures are the least reliable; check them against the paper before relying on them. "
  "Some severities were raised or lowered after the validator's headline rule flagged them "
  "(see each review's `07_verification.md`).\n")
w("Listed: every Critical finding, plus every Contradicted claim rated Major. "
  "Ranking score = 3 x Critical + 2 x Contradicted + Unsupported.\n")
w("## Ranking\n")
w("| Rank | Paper | Title | Claims | Critical | Contradicted | Unsupported | Score |")
w("|---|---|---|---|---|---|---|---|")
for i, p in enumerate(papers, 1):
    w(f"| {i} | {p['id']} | {p['title'][:80]} | {p['n']} | {p['crit']} | "
      f"{p['v']['Contradicted']} | {p['v']['Unsupported']} | {p['score']} |")
w("\n## Findings by paper\n")
for p in papers:
    if not p["bad"]:
        continue
    w(f"### {p['id']}: {p['title']}\n")
    w(f"Folder: `{p['folder']}/`\n")
    w("| Claim | Verdict | Severity | Headline | Summary |")
    w("|---|---|---|---|---|")
    for c in p["bad"]:
        summ = c["summary"].replace("|", "\\|").replace("\n", " ")
        w(f"| {c['id']} | {c['verdict']} | {c.get('severity')} | "
          f"{'yes' if c.get('headline') else 'no'} | {summ} |")
    w("")
open(os.path.join(root, "CRITICAL_FINDINGS.md"), "w").write("\n".join(out) + "\n")
print(len(papers), sum(len(p["bad"]) for p in papers))
