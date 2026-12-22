# Below the cut: Fable 5.2 high on a random sample of ranks 21 to 60

Written 2026-12-21, before any review in this folder was started. The draw and the outcome definitions below are fixed from this commit on.

## Question

Does the first pass (Sonnet 5.5 at high effort) rate as ordinary papers that have serious problems? This is requirement 3 in `../TIERED_REVIEW_REPORT.md`, which the first 20 papers could not test because all of them were chosen for a high first-pass score.

## Sample

- **Population.** Ranks 21 to 60 of `../ranking.tsv`: 40 papers with a Sonnet 5.5 high issue score (3 × Critical + Major) of 7 to 12. The first 20 were cut at 13; the median over all 131 papers is 6.
- **Draw.** `draw.json` holds the seed, the population and the full random order. The sample is the first 10 of that order. If the sample is extended, the next papers in the order are used, with no redraw.
- **Not sampled.** Ranks 61 to 131 (scores 0 to 7). Whatever this test finds applies to the band just below the cut, not to the lowest-scoring papers.

## Protocol

Identical to the first 20: Fable 5.2 at high effort, OPR 0.2.3 at commit `1fbbf50`, one isolated session per paper with a sparse checkout of the skill only, `../brief_template.md` unchanged, no access to the earlier review. `tracker.tsv` here lists the rows; `python3 ../arm.py --tracker marginal/tracker.tsv <command>` works on them.

## Outcomes, fixed in advance

Each paper will be graded blind with its Sonnet 5.5 high review and its Fable 5.2 high review, by a grader whose model wrote neither. From that grading, per paper:

1. **Primary: missed-problem paper.** The grader finds at least one real Critical problem (holds up, grader's severity Critical) that the Sonnet 5.5 high review did not raise at Major or above.
2. **Secondary: should have been flagged.** Grader-implied score = 3 × real Critical + real Major, over all real problems. The paper should have been flagged if this is 13 or more while Sonnet 5.5 high's own score was below 13. The same score counting only problems Sonnet 5.5 high covered at any severity is reported beside it.
3. **Secondary: missed Major problems.** The number of real Major-or-above problems Sonnet 5.5 high did not raise at Major or above, compared with the same count on the first 20 under the same grader.

## What the sample size can show [calculation]

With 0 missed-problem papers in n, the 95% upper bound on the miss rate in this band is 1 − 0.05^(1/n): 26% for n = 10, 14% for n = 20, 7% for all 40. With one or more misses, the exact Clopper-Pearson interval is reported instead.

## Limits known in advance

- One review per model per paper. Scores moved by about 4.7 points (standard deviation) between the two models on the first 20, so a raw score crossing 13 on a second review is weak evidence; outcome 2 uses the grader's judgement for that reason.
- One field (experimental condensed matter), one method version.
