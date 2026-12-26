"""Draw 10 papers at random from the 100 worst claude-sonnet-5-6 (medium) reviews of run-2026-12s.

Worst = highest 3 x Critical + Major, the score used for the earlier 20-paper arms.
Ties are broken by run_id. Run from the repository root; writes tracker.tsv if absent.
"""
import collections, csv, json, os, random

RUN = "opr-runs/run-2026-12s"
OUT = f"{RUN}/opus55-high-sample10/tracker.tsv"
MODEL = "claude-sonnet-5-6 medium"
SEED = "opus55-high-sample10-2026-12-22"
# Not experimental papers, or only a supplement was posted (see README).
EXCLUDE = {"S0281", "S0288", "S0328", "S0428", "S0440"}

pool = []
with open(f"{RUN}/manifest.tsv", newline="") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["status"] != "done" or r["model"] != MODEL or r["run_id"] in EXCLUDE:
            continue
        with open(os.path.join(r["folder"], "claims.json")) as g:
            sev = collections.Counter(c.get("severity") for c in json.load(g)["claims"])
        pool.append((3 * sev["Critical"] + sev["Major"], sev["Critical"], sev["Major"], r))
pool.sort(key=lambda t: (-t[0], t[3]["run_id"]))
worst = [(i + 1, *t) for i, t in enumerate(pool[:100])]
print("eligible", len(pool), "| score at rank 100:", worst[-1][1], "| rank 101:", pool[100][0])
print("worst 100: Critical", sum(w[2] for w in worst), "Major", sum(w[3] for w in worst))
picked = random.Random(SEED).sample(worst, 10)
if os.path.exists(OUT):
    raise SystemExit("tracker.tsv exists; not overwritten")
with open(OUT, "w") as f:
    f.write("order\trid\tarxiv\tworst_rank\tsession\tstatus\tcost_claude-opus-5-5_high\t"
            "cost_claude-sonnet-5-6_medium\tcritical_claude-sonnet-5-6_medium\tmajor_claude-sonnet-5-6_medium\ttitle\n")
    for n, (rank, score, crit, major, r) in enumerate(picked, 1):
        row = [n, r["run_id"], r["arxiv_id"] + r["version"], rank, "-", "queued", "-", r["cost_usd"], crit, major, r["title"]]
        f.write("\t".join(map(str, row)) + "\n")
