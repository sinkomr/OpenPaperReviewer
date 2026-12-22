# Fable 5.2 high vs Sonnet 5.5 high on OPR 0.2.3: the 20 worst-scoring papers

> **Update, 2026-12-21.** A blind grading of these 20 reviews against every earlier review of the same papers is in `grading/REPORT.md`. Its grader preferred the Fable 5.2 high review on 17 of 20 papers, with a same-model-grader caveat that is not yet resolved. Read it alongside the count comparison below.

## Answer

On the 20 papers that the posted Sonnet 5.5 high-effort reviews scored worst, Fable 5.2 at high effort raised about the same number of Critical and Major issues, per paper and per claim, at 3.5 times the cost. The counts do not separate the two models. Which issues are real has not been checked.

## Design

- **Papers.** Ranks 1–20 of the 131 reviews posted on `reviews`, ordered by 3 × Critical + Major (`ranking.tsv`).
- **Arms.** Sonnet 5.5 high: the posted review. Fable 5.2 high: a new review in its own cloud session. Both use OPR 0.2.3 at commit 1fbbf50, unmodified, with Phase 7 in a separate sub-agent.
- **Blinding.** Each Fable 5.2 high session had a sparse checkout holding only the skill, and a brief that names no earlier review and tells it not to look for one.
- **Checks.** All 20 Fable 5.2 high reviews pass the pinned `validate_review.py`, and `run.json` in each records `claude-fable-5-2` at effort `high` with `verification_context` `separate`.
- **One run per paper.** There is no repeat at either setting, so rerun noise is not measured here.

## Results [data]

C / M / m are claims rated Critical, Major and Minor. Score is 3 × Critical + Major. S is Sonnet 5.5 high and F is Fable 5.2 high.

| Rank | Row | Paper | Sonnet 5.5 high C / M / m (claims) | Fable 5.2 high C / M / m (claims) | Score S → F | Cost S → F |
|---|---|---|---|---|---|---|
| 1 | S0083 | 2609.10500v1 | 4 / 13 / 10 (31) | 4 / 18 / 11 (41) | 25 → 30 | $6.84 → $33.59 |
| 2 | S0145 | 2609.31545v1 | 4 / 10 / 8 (29) | 3 / 9 / 12 (37) | 22 → 18 | $7.29 → $22.59 |
| 3 | S0048 | 2609.11203v2 | 1 / 16 / 27 (57) | 4 / 14 / 16 (52) | 19 → 26 | $8.62 → $36.37 |
| 4 | S0052 | 2609.27101v1 | 3 / 9 / 10 (28) | 3 / 17 / 9 (39) | 18 → 26 | $8.14 → $26.27 |
| 5 | S0102 | 2610.12726v1 | 1 / 15 / 14 (40) | 2 / 17 / 20 (55) | 18 → 23 | $7.90 → $27.00 |
| 6 | S0078 | 2609.30047v1 | 1 / 14 / 26 (59) | 1 / 13 / 20 (48) | 17 → 16 | $10.06 → $27.06 |
| 7 | S0090 | 2609.16577v1 | 3 / 7 / 31 (52) | 1 / 9 / 16 (44) | 16 → 12 | $7.84 → $26.04 |
| 8 | S0051 | 2609.24803v2 | 2 / 10 / 11 (29) | 1 / 12 / 8 (35) | 16 → 15 | $7.11 → $22.43 |
| 9 | S0087 | 2609.12351v1 | 1 / 13 / 18 (40) | 1 / 20 / 23 (60) | 16 → 23 | $8.74 → $30.07 |
| 10 | S0110 | 2610.39523v1 | 1 / 13 / 10 (37) | 0 / 14 / 15 (38) | 16 → 14 | $7.82 → $28.92 |
| 11 | S0116 | 2611.04649v1 | 0 / 16 / 19 (41) | 2 / 17 / 17 (46) | 16 → 23 | $7.20 → $26.72 |
| 12 | S0021 | 2609.08734v1 | 2 / 9 / 18 (46) | 2 / 15 / 12 (43) | 15 → 21 | $6.07 → $23.32 |
| 13 | S0122 | 2609.11992v1 | 0 / 15 / 26 (44) | 0 / 15 / 24 (55) | 15 → 15 | $5.41 → $25.98 |
| 14 | S0035 | 2611.30748v1 | 0 / 15 / 24 (51) | 1 / 16 / 30 (59) | 15 → 19 | $5.89 → $26.57 |
| 15 | S0106 | 2609.22376v1 | 0 / 14 / 18 (49) | 0 / 8 / 15 (41) | 14 → 8 | $9.47 → $24.36 |
| 16 | S0059 | 2610.34292v1 | 1 / 10 / 20 (44) | 0 / 10 / 12 (43) | 13 → 10 | $8.28 → $27.08 |
| 17 | S0054 | 2609.12626v1 | 0 / 13 / 15 (36) | 0 / 12 / 8 (31) | 13 → 12 | $6.43 → $20.94 |
| 18 | S0091 | 2609.37516v1 | 0 / 13 / 19 (46) | 0 / 10 / 24 (53) | 13 → 10 | $7.11 → $29.20 |
| 19 | S0124 | 2610.33595v2 | 0 / 13 / 16 (49) | 0 / 9 / 17 (46) | 13 → 9 | $7.75 → $24.69 |
| 20 | S0071 | 2611.13363v1 | 0 / 13 / 20 (40) | 1 / 15 / 15 (41) | 13 → 18 | $8.23 → $24.99 |

### Totals over the 20 papers [data]

| | Sonnet 5.5 high | Fable 5.2 high |
|---|---|---|
| Claims extracted | 848 | 907 |
| Critical | 24 | 26 |
| Major | 251 | 270 |
| Minor | 360 | 324 |
| Verdict Unsupported or Contradicted | 231 | 250 |
| Verdict Contradicted | 32 | 45 |
| Headline claims Unsupported or Contradicted | 22 of 167 | 24 of 163 |
| Cost | $152.20 | $534.19 |
| Cost per paper, mean | $7.61 | $26.71 |

Fable 5.2 high's cost per paper ranged from $20.94 to $36.37 (standard deviation $3.68). Each session took 40 to 65 minutes.

### Paired differences, Fable 5.2 high minus Sonnet 5.5 high [calc]

| Quantity | Mean | SD | Fable 5.2 high higher / lower / tied | Sign test p |
|---|---|---|---|---|
| Score | +1.25 | 4.68 | 9 / 10 / 1 | 1.00 |
| Critical | +0.10 | 1.12 | 5 / 5 / 10 | 1.00 |
| Major | +0.95 | 3.58 | 11 / 7 / 2 | 0.48 |
| Claims extracted | +2.95 | 8.43 | 12 / 8 / 0 | 0.50 |

- The mean score difference is +1.25 with a standard error of 4.68 / √20 = 1.05, so it is within about one standard error of zero.
- Critical plus Major per claim is 275 / 848 = 0.324 for Sonnet 5.5 high and 296 / 907 = 0.326 for Fable 5.2 high. Fable 5.2 high's higher Major count goes with its longer claim lists.
- The difference is not uniform down the ranking. On ranks 1–14 Fable 5.2 high's score is higher on 8 papers, lower on 5 and tied on 1. On ranks 15–19 it is lower on all 5, and on rank 20 it is higher.

### The five worst papers across arms [data]

Critical / Major, with claims in brackets. The Sonnet 5.5 medium and Fable 5.2 medium reviews are in `../medium-effort/` and `../fable-medium/`.

| Row | Sonnet 5.5 high | Sonnet 5.5 medium | Fable 5.2 medium | Fable 5.2 high |
|---|---|---|---|---|
| S0083 | 4 / 13 (31) | 3 / 12 (25) | 2 / 15 (38) | 4 / 18 (41) |
| S0145 | 4 / 10 (29) | 0 / 9 (21) | not run | 3 / 9 (37) |
| S0048 | 1 / 16 (57) | 2 / 10 (34) | not run | 4 / 14 (52) |
| S0052 | 3 / 9 (28) | 0 / 11 (28) | not run | 3 / 17 (39) |
| S0102 | 1 / 15 (40) | 0 / 14 (30) | not run | 2 / 17 (55) |
| **Total** | **13 / 63** | **5 / 56** | | **16 / 75** |

## How much to read into this [spec]

- **Counts are not validity.** In the two earlier blind gradings (both by Fable 5.2 at medium effort), a share of Critical ratings were judged over-rated. Nothing here says whether Fable 5.2 high's 26 Critical ratings are the right 26, or whether its issues overlap Sonnet 5.5 high's. Only a blind grading against the papers can tell; `../medium-effort/grading/` has the brief and scripts for one.
- **Selection.** These papers were chosen because the Sonnet 5.5 high review scored them worst, so a rerun was expected to score lower on average. The Sonnet 5.5 medium rerun on the five worst did (13 / 63 to 5 / 56). Fable 5.2 high did not (16 / 75 on those five, +1.25 in score over all 20). That is weak evidence that Fable 5.2 high is at least as severe as Sonnet 5.5 high on these papers. It is weak because no Sonnet 5.5 high repeat was run on the same papers to measure the size of the selection effect.
- **Noise.** With one run per paper and a paired SD of 4.7 in score, 20 papers can detect a mean shift of roughly 2 or more. A smaller real difference would not show.
- **One thing to check by hand.** The S0083 session reported that three of that paper's cited references do not exist. I did not verify this. A reference the session could not reach through this environment's network allowlist could look the same.

## What was not done

- Ranks 21–39 were queued as an extension. The weekly usage allowance reached its warning level after 12 reviews, so the extension was halted. Ranks 21 and 22 were stopped within a minute of starting, at a cost of $1.65 and $1.20, before either produced a review.
- No issue matching and no blind grading.
