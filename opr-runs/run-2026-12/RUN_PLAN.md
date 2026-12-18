# Run plan: run-2026-12

The first large run of OpenPaperReviewer 0.2.0, set up as `opr-reviews/SCALE_UP_REVIEW.md` recommends.

## Purpose

A documented random sample of recent experimental condensed-matter papers, reviewed with one pinned method, for later study: how often claims hold, what kinds of problems recur, how stable the method is between identical runs. Nine papers already graded in the v0.2 tests are included as controls.

Not the purpose: posting reviews. Nothing from this run goes to the public `reviews` branch. Every review records `human_check: "none"`, and the owner has decided not to hand-check findings, so the reviews are AI drafts. Severity labels and counts are not to be quoted as findings about the papers.

## Sample

- **Population:** papers whose primary arXiv category is cond-mat.str-el, cond-mat.supr-con, cond-mat.mes-hall or cond-mat.mtrl-sci, first posted between 2026-09-01 and 2026-11-30.
- **Screens, by script (`batch/run.py sample`):**
  - drop papers already reviewed (135 ids, `batch/already_reviewed.txt`);
  - drop old papers reposted, where the journal reference is more than a year older than the window;
  - drop titles saying review, perspective, roadmap, tutorial or overview;
  - keep abstracts with at least 3 distinct experimental terms and at most 1 theoretical term.
- **Experimental check:** each paper agent first checks whether the paper reports new measurements, and skips it if not. This check belongs to this run's brief, not to the method.
- **Counts:** 6,942 papers listed; 760 passed the screens (str-el 133, supr-con 66, mes-hall 176, mtrl-sci 385); a seeded draw (seed 20261217) took 23, 23, 23 and 22, which is 91 random papers.
- **Controls:** the 9 papers graded in the v0.2 tests (`batch/controls.txt`).
- **Repeats:** 10 of the random papers, drawn with the same seed, run a second time to measure run-to-run variation.
- **Total:** 110 runs. Every paper dropped, and why, is in `candidates.tsv`.

The sample is equal per category, not proportional: supr-con is over-represented and mtrl-sci under-represented relative to the pool. Weight by the pool sizes above when estimating anything for the population.

## Method

- Pilot (R0001-R0020): OpenPaperReviewer 0.2.0, skill pinned at commit 539be44.
- Main run and repeats: OpenPaperReviewer 0.2.1, pinned at commit e9a5cda. It adds one check, on lists of samples across sections (`CHANGELOG.md`), found missing in the pilot. Every repeat is of a main-run paper, so each repeat pair uses one version.
- Each agent uses a copy of the skill taken from the pinned commit, and `batch/run.py check` rejects any review whose `run.json` names another version or commit than `run.json` here. `earlier_pins` there records the pilot's pin.
- To switch an existing run root to the new pin: delete `<root>/skill` and run `prepare` again; it re-copies the skill and rewrites the briefs.
- Sonnet 5.5 at high effort for both agents. One agent does Phases 0–6; a fresh agent does Phase 7 (`verification_context: separate`).
- Briefs: `batch/brief_p06.md` and `batch/brief_p7.md`.

## Order and gates

1. **Pilot, 20 runs:** the 9 controls and the first 11 random papers. Then stop and report.
2. **Pilot gates.** Continue only if all of these hold:
   - at most one review folder needed repair by hand;
   - version, commit and dates are right in all 20 (`check` enforces this);
   - mean cost per run is under $10;
   - on the 5 control papers with Critical issues from the earlier grading, those issues are raised at Major or above;
   - at most 2 of the 11 random papers were skipped as not experimental.
3. **Main run:** the other 80 random papers, then the 10 repeats.

**Stop conditions during the run** (`batch/run.py stats` reports them):
- rolling mean cost of the last 25 runs over 1.5 times the pilot's;
- more than 10% of runs failed after one resume and one retry;
- Cannot Evaluate over 5% of claims;
- more than half of sources unverified;
- more than 15% of papers skipped as not experimental.

## Cost and time [calc]

- Per run, $6.84–7.75 from the v0.2 tests on fresh papers, $9.40 on the five worst; plan on $7.30–8.
- 110 runs: about $800–880 at API prices.
- About 15–20 runs fit in one 5-hour usage window at five in parallel, so 6–8 windows, or 2–4 days in practice.

## Records

In this folder:
- `run.json`: the settings;
- `candidates.tsv`: the pool, with drop reasons;
- `manifest.tsv`: one row per run, with status, agent ids, attempts and folder;
- `ledger.tsv`: cost, turns and times per agent, from the transcripts;
- `stats.tsv`: per-review measures;
- `reviews/` and `repeats/`: the finished reviews.

## After the 100

Decide on a larger run only with a named use for the output. Without a hand check, the best quality estimate available is a model grader on a sample of findings, and that estimate isn't calibrated against a person.
