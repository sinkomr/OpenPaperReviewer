# Astra 6.3 grading: results

Date: 2026-12-23. Grader: gpt-6.3-astra, high effort (codex-cli 0.179.0), one fresh session per paper, blind to which arm wrote which review. Grades returned on `astra-grading` at 5bcd31d; copies are in `grades/`. All 30 passed the checker without a correction round, the inputs were unchanged, and the label key matches all 134 reviews claim for claim. Scores: `scripts/score.py grades key.json scores.json`.

## Main table: five arms on the 20 shared papers [data]

| Arm (all OPR 0.2.3) | Mean rank (1 best, 5 worst) | Issues raised | Real problems caught, of 373 | Raised, grader says Minor or can't tell | Critical given | Grader also Critical | Cost per paper |
|---|---|---|---|---|---|---|---|
| claude-opus-5-6 (medium) | 2.00 | 316 | 279 (75%) | 37 | 46 | 34 (74%) | $6.74 |
| claude-opus-5-5 (high) | 2.50 | 287 | 266 (71%) | 21 | 27 | 20 (74%) | $13.94 |
| claude-fable-5-2 (high) | 2.90 | 275 | 248 (66%) | 27 | 26 | 21 (81%) | $26.71 |
| claude-sonnet-5-6 (medium) | 3.15 | 311 | 269 (72%) | 42 | 64 | 42 (66%) | $3.49 |
| claude-sonnet-5-5 (high) | 4.45 | 246 | 219 (59%) | 27 | 20 | 17 (85%) | $7.61 |

"Raised" and "caught" mean rated Major or Critical. "Real" means the issue holds up and the grader itself rates it Major or Critical. The grader rates 66 of the 373 Critical; each arm raised 60 to 64 of those at Major or above.

Paired tests by paper, two-sided, 10 pairs, uncorrected p:

- claude-sonnet-5-5 (high) is last. Preferred against it: claude-opus-5-5 (high) 20–0 (p = 2e-6), claude-opus-5-6 (medium) 18–2 (p = 0.0004), claude-fable-5-2 (high) 17–3 (p = 0.003). These three survive a Holm correction. claude-sonnet-5-6 (medium) 14–6 (p = 0.12), but it caught 50 more real problems (p = 0.0002).
- The other four are not cleanly separated. claude-opus-5-6 (medium) over claude-sonnet-5-6 (medium) 16–4 (p = 0.012), over claude-fable-5-2 (high) 14–6 (p = 0.12), over claude-opus-5-5 (high) 12–8 (p = 0.50). None survives a Holm correction.

## Severity [data]

- claude-sonnet-5-6 (medium) rated 42 issues Critical that claude-opus-5-5 (high) did not. The grader sided with Critical on 25 and with Major on 17. The other way round there were 5, of which the grader called 3 Critical.
- No issue that any arm rated Critical was rated Minor or invalid by the grader.
- **This grader is severe.** On the 571 Major or Critical claims of claude-fable-5-2 (high) and claude-sonnet-5-5 (high) that earlier graders also judged, Astra 6.3 (high) put 146 under a Critical issue, claude-fable-5-2 (high) 49 and claude-opus-5-5 (high) 55. On the 50 claims the reviews themselves rated Critical, agreement was 42, 28 and 31. So "66% confirmed" depends on the grader; a grader as strict as the earlier two would confirm fewer. Those two never graded the claude-sonnet-5-6 or claude-opus-5-6 reviews.

## All seven arms on the five highest-scoring papers [data]

| Arm | Mean rank (of 7) | Real problems caught, of 102 | Critical given | Grader also Critical |
|---|---|---|---|---|
| claude-fable-5-2 (high) | 2.20 | 78 | 16 | 11 |
| claude-opus-5-5 (high) | 2.60 | 80 | 12 | 9 |
| claude-opus-5-6 (medium) | 3.00 | 80 | 19 | 13 |
| claude-fable-5-2 (medium) | 3.80 | 67 | 11 | 9 |
| claude-sonnet-5-6 (medium) | 4.00 | 74 | 20 | 11 |
| claude-sonnet-5-5 (high) | 5.40 | 63 | 11 | 9 |
| claude-sonnet-5-5 (medium) | 7.00 | 54 | 4 | 3 |

Within one model, less effort gave fewer Critical ratings and fewer real problems caught, for both claude-fable-5-2 and claude-sonnet-5-5. With five papers the smallest possible p is 0.0625.

## Ten papers below the cut [data]

claude-fable-5-2 (high) preferred 7–3 over claude-sonnet-5-5 (high) (p = 0.34); caught 78 and 73 of 94 real problems (p = 0.71); Critical 11 (7 confirmed) against 2 (2 confirmed). Both raised all 16 problems the grader calls Critical at Major or above. The large preference seen on the 20 highest-scoring papers is not established here.

## Agreement with the earlier graders

claude-fable-5-2 (high) over claude-sonnet-5-5 (high) on the 20 papers: Astra 6.3 17–3, claude-fable-5-2 (high) grader 17–0 with 3 ties, claude-opus-5-5 (high) grader 18–0 with 2 ties. A grader from outside the Claude family reaches the same ordering.

## Limits

- **Accuracy is not tested.** The grader called none of 594 issues invalid (447 valid, 101 overstated, 34 partly valid, 12 undeterminable). The earlier graders did the same. Either false objections are rare or no model grader finds them; these data cannot tell which.
- The grader sees each review's severities, and agreement on an issue is visible to it, so its own severity is not independent of theirs.
- Real problems are only those some review raised, so recall is relative to the pool. An arm that raises more issues has an advantage.
- One review per arm per paper. The 20 papers were chosen for high claude-sonnet-5-5 (high) scores, so they are not typical papers.
- One grader, one pass; its repeatability was not measured.
