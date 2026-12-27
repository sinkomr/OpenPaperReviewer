# claude-sonnet-5-6 at high effort on the 10 papers from the worst 100

Question: on these papers claude-opus-5-5 (high) gave 31 Critical findings and the repeat claude-sonnet-5-6 (medium) review gave 44. Is that gap due to the model or to the effort level?

The same 10 papers as `../opus55-high-sample10/` and `../sonnet56-medium-repeat10/`. OPR 0.2.3 at commit 1fbbf50, one cloud session per paper, Phase 7 in a separate sub-agent. The brief is the `../sonnet56-high/` one. It does not say how the paper was chosen or that other reviews exist.

Fixed before the results:

1. Critical and Major counts per paper. Main comparison: claude-sonnet-5-6 (high) minus claude-opus-5-5 (high), the model at equal effort. Second: claude-sonnet-5-6 (high) minus the repeat claude-sonnet-5-6 (medium), the effort within one model. Paired two-sided sign-flip tests. The first medium review is not a baseline, because its scores were used to choose the papers.
2. Reading: a total near 44 or higher points to the model; a total near 31 points to effort.
3. For the 14 findings that both medium reviews rated Critical and claude-opus-5-5 (high) rated Major (`../opus55-high-sample10/critical_matches.tsv`), the severity in this arm.

Limits: ten papers, one review each. One claude-sonnet-5-6 (medium) review varies by about 2.3 Critical findings per paper, so only a large shift will show.

## Result (2026-12-23)

All 10 reviews are done, $74.92 in total. The gap to claude-opus-5-5 stays at equal effort. Critical / Major:

| Paper | claude-sonnet-5-6 (medium), repeat | claude-sonnet-5-6 (high) | claude-opus-5-5 (high) |
|---|---|---|---|
| S0370 | 1 / 18 | 4 / 16 | 1 / 22 |
| S0199 | 1 / 11 | 0 / 18 | 0 / 17 |
| S0232 | 0 / 15 | 1 / 16 | 0 / 10 |
| S0552 | 2 / 15 | 1 / 9 | 0 / 9 |
| S0207 | 12 / 5 | 11 / 9 | 11 / 7 |
| S0584 | 5 / 14 | 7 / 11 | 5 / 10 |
| S0321 | 4 / 16 | 10 / 10 | 0 / 22 |
| S0179 | 4 / 9 | 2 / 15 | 2 / 12 |
| S0286 | 8 / 11 | 7 / 30 | 7 / 14 |
| S0374 | 7 / 5 | 7 / 11 | 5 / 8 |
| Total | 44 / 119 | 50 / 145 | 31 / 131 |
| Claims | 441 | 514 | 490 |

Paired sign-flip tests, two-sided, not corrected for testing several quantities:

| Comparison | Critical | Major | Claims |
|---|---|---|---|
| claude-sonnet-5-6 (high) minus claude-opus-5-5 (high): the model at equal effort | +19, p = 0.031 | +14, p = 0.58 | +24, p = 0.38 |
| claude-sonnet-5-6 (high) minus claude-sonnet-5-6 (medium), repeat: the effort | +6, p = 0.58 | +26, p = 0.35 | +73, p = 0.062 |

By the reading fixed above, 50 points to the model. The result is less even than the total suggests: S0321 alone supplies 10 of the 19 extra Critical findings. Without it the difference is +9 with p = 0.062. claude-sonnet-5-6 (high) is above claude-opus-5-5 (high) on six papers and equal on four, never below.

Not planned beforehand, both 10-paper sets together (this one and `../sonnet56-high/`), Critical findings on 20 papers: claude-sonnet-5-6 (high) 91 against claude-opus-5-5 (high) 47, p = 0.0007, higher on 14 papers, equal on 5, lower on 1. claude-sonnet-5-6 (high) 91 against (medium) 77, p = 0.20.

The severities of the 14 disputed findings (step 3) are in `../severity-blind-check/key.tsv` and are not summarized here until the blind sheet has been scored.

Limits: ten papers, one review each. claude-opus-5-5 at medium effort has not been run on these papers, so the effect of effort is measured for claude-sonnet-5-6 only. Counts show how reviewers rate, not who is right. Citation verification was partial in eight of the ten reviews (all but S0232 and S0207).
