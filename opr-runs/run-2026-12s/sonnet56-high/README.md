# claude-sonnet-5-6 at high effort on 10 of the shared 20 papers

Question: does less effort make claude-sonnet-5-6 rate problems as more severe?

Ten of the 20 papers in `../sonnet56-medium/`, drawn with `random.Random('sonnet56-high-2026-12-22').sample(sorted(ids), 10)`. The medium-effort reviews of these papers already exist and were not used to choose them. They hold 33 Critical and 135 Major findings.

OPR 0.2.3 at commit 1fbbf50, one cloud session per paper, Phase 7 in a separate sub-agent. The brief matches the `../opus55-high-sample10/` one except for the model and arm name. It does not say how the paper was chosen or that other reviews exist.

Fixed before the results: compare Critical counts paper by paper (high minus medium), then match each medium-effort Critical finding to the high-effort review and note its severity there. A clear drop at high effort supports the effort explanation for this model. No drop, or a rise, counts against it.

Limits: ten papers and one review per paper at each effort, so run-to-run noise is included. `../sonnet56-medium-repeat10/` measures that noise on other papers. These briefs name the model and effort in their first line; the `../sonnet56-medium/` ones name only the arm.

## Result (2026-12-23)

All 10 reviews are done, $78.28 in total. More effort did not lower the severity.

| Paper | Medium, Critical / Major | High, Critical / Major |
|---|---|---|
| S0048 | 5 / 12 | 6 / 16 |
| S0110 | 6 / 8 | 4 / 15 |
| S0124 | 0 / 10 | 2 / 12 |
| S0054 | 0 / 15 | 4 / 14 |
| S0102 | 3 / 16 | 6 / 25 |
| S0116 | 2 / 15 | 0 / 23 |
| S0083 | 4 / 19 | 6 / 14 |
| S0091 | 4 / 9 | 4 / 15 |
| S0087 | 5 / 14 | 5 / 13 |
| S0035 | 4 / 17 | 4 / 25 |
| Total | 33 / 135 | 41 / 172 |

Paired sign-flip tests, two-sided, not corrected for testing several quantities:

| Quantity | Medium | High | p |
|---|---|---|---|
| Critical | 33 | 41 | 0.30 |
| Major | 135 | 172 | 0.047 |
| Claims extracted | 389 | 496 | 0.002 |

### The same problems, rated differently

Every Critical finding was matched to the other review of the same paper (`critical_matches.tsv`). Two readings: the closest claim, and the most severe finding that states the same problem.

- Medium to high, 33 Criticals: by closest claim 22 are Critical, 10 Major and 1 has no severity; by same problem 27 are Critical and 6 Major.
- High to medium, 41 Criticals: by closest claim 22 are Critical and 19 Major; by same problem 27 are Critical and 14 Major.

No Critical problem in either review was missed by the other or rated below Major there. What changes between the reviews is the line between Major and Critical.

### All reviewers on these 10 papers

| Reviewer | Critical | Major | Claims | Papers with a Critical |
|---|---|---|---|---|
| claude-sonnet-5-6 (high) | 41 | 172 | 496 | 9 |
| claude-sonnet-5-6 (medium) | 33 | 135 | 389 | 8 |
| claude-opus-5-6 (medium) | 25 | 157 | 390 | 9 |
| claude-opus-5-5 (high) | 16 | 166 | 499 | 6 |
| claude-fable-5-2 (high) | 14 | 147 | 481 | 6 |
| claude-sonnet-5-5 (high) | 8 | 140 | 428 | 5 |

At the same effort (high), claude-sonnet-5-6 gives 41 Critical against 16 for claude-opus-5-5 (paired p = 0.016), with similar Major counts and claims. So the model matters more than the effort here.

Limits: one review per paper and arm. The matching was done by one AI reader who knew which review was which. No finding was checked against its paper, so this says nothing about which reviewer's severity is right.
