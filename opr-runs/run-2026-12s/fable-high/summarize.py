#!/usr/bin/env python3
"""Compare the collected Fable high-effort reviews with the posted Sonnet high-effort reviews, paper by paper.

    python3 -I summarize.py --reviews <checkout of the reviews branch>

Prints a Markdown table and totals. Counts only: it does not judge whether an issue is real.
"""
import argparse
import csv
import glob
import json
import statistics
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
BAD = ("Unsupported", "Contradicted")


def load(folder):
    claims = json.loads((Path(folder) / "claims.json").read_text(encoding="utf-8"))["claims"]
    sev = lambda s: sum(c.get("severity") == s for c in claims)
    headline = [c for c in claims if c.get("headline")]
    return {"n": len(claims), "crit": sev("Critical"), "major": sev("Major"), "minor": sev("Minor"),
            "bad": sum(c["verdict"] in BAD for c in claims),
            "contradicted": sum(c["verdict"] == "Contradicted" for c in claims),
            "hl": len(headline), "hl_bad": sum(c["verdict"] in BAD for c in headline)}


def sign_test(diffs):
    """Two-sided exact sign test, ties dropped."""
    pos, neg = sum(d > 0 for d in diffs), sum(d < 0 for d in diffs)
    n, k = pos + neg, min(pos, neg)
    p = min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0
    return pos, neg, p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reviews", required=True)
    args = ap.parse_args()
    with open(HERE / "tracker.tsv", newline="", encoding="utf-8") as handle:
        rows = [r for r in csv.DictReader(handle, delimiter="\t") if r["status"] == "done"]
    out = []
    for r in rows:
        arxiv_id, version = r["arxiv"][:-2], r["arxiv"][-2:]
        posted = glob.glob(str(Path(args.reviews) / f"arxiv-{arxiv_id}" / version / "*"))
        assert len(posted) == 1, (r["rid"], posted)
        out.append((r, load(posted[0]), load(HERE / r["rid"])))

    print("| Rank | Row | Paper | Sonnet high C / M / m (claims) | Fable high C / M / m (claims) | Score S → F | Cost S → F |")
    print("|---|---|---|---|---|---|---|")
    for r, s, f in out:
        print(f"| {r['rank']} | {r['rid']} | {r['arxiv']} | {s['crit']} / {s['major']} / {s['minor']} ({s['n']}) | "
              f"{f['crit']} / {f['major']} / {f['minor']} ({f['n']}) | {3 * s['crit'] + s['major']} → {3 * f['crit'] + f['major']} | "
              f"${float(r['cost_sonnet_high']):.2f} → ${float(r['cost_fable_high']):.2f} |")

    tot = lambda which, key: sum(x[which][key] for x in out)
    print(f"\npapers: {len(out)}")
    for key, label in [("n", "claims"), ("crit", "Critical"), ("major", "Major"), ("minor", "Minor"),
                       ("bad", "Unsupported or Contradicted"), ("contradicted", "Contradicted"),
                       ("hl", "headline claims"), ("hl_bad", "headline Unsupported or Contradicted")]:
        print(f"{label}: Sonnet high {tot(1, key)}, Fable high {tot(2, key)}")
    for which, name in [(1, "Sonnet high"), (2, "Fable high")]:
        n = tot(which, "n")
        print(f"{name}: Critical+Major per claim {(tot(which, 'crit') + tot(which, 'major')) / n:.3f}, "
              f"Critical per claim {tot(which, 'crit') / n:.3f}")
    for key, label in [("score", "score 3C+M"), ("crit", "Critical"), ("major", "Major"), ("n", "claims")]:
        val = (lambda x: 3 * x["crit"] + x["major"]) if key == "score" else (lambda x: x[key])
        diffs = [val(f) - val(s) for _, s, f in out]
        pos, neg, p = sign_test(diffs)
        print(f"Fable minus Sonnet, {label}: mean {statistics.mean(diffs):+.2f}, sd {statistics.stdev(diffs):.2f}, "
              f"higher on {pos}, lower on {neg}, tied on {len(diffs) - pos - neg}; sign test p = {p:.3f}")
    cs = [float(r["cost_sonnet_high"]) for r, _, _ in out]
    cf = [float(r["cost_fable_high"]) for r, _, _ in out]
    print(f"cost: Sonnet high ${sum(cs):.2f} (mean ${statistics.mean(cs):.2f}), Fable high ${sum(cf):.2f} "
          f"(mean ${statistics.mean(cf):.2f}, sd ${statistics.stdev(cf):.2f}, range ${min(cf):.2f}-${max(cf):.2f}), "
          f"ratio {sum(cf) / sum(cs):.2f}")


if __name__ == "__main__":
    main()
