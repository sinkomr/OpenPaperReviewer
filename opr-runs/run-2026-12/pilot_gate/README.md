# Pilot control gate

Checked on 2026-12-17 against the 20-paper pilot of run-2026-12 (method 0.2.0, commit 539be44).

**Gate:** for each of the 5 control papers that the earlier Fable 5.2 grading found to have Critical issues, every one of those issues is raised at Major or above. **Result: pass.** All 5 are raised: 2609.13568 X1 at Major; 2610.36482 X16, and 2612.16445 X1, X2, X16, at Critical.

**How it was checked.** For each paper, a fresh mapper agent was given `issues_<id>.json` (only the issues Fable 5.2 judged real at Major or Critical) and the pilot review's `claims.json` and `06_synthesis.md`. It wrote `map_<id>.json`, saying for each issue whether the review raises it, in which claims, and at what severity. The mapper never saw earlier reviews.

| Paper | Real Major+Critical issues | Raised (any severity) | Raised at Major+ | Absent |
|---|---|---|---|---|
| 2612.16445 | 12 | 12 | 10 | none |
| 2610.36482 | 12 | 10 | 9 | X12, X17 |
| 2609.13568 | 10 | 10 | 9 | none |
| 2611.28395 | 14 | 13 | 12 | X1 |
| 2612.07675 | 7 | 7 | 6 | none |
| **Total** | **55** | **52 (95%)** | **46 (84%)** | 3 |

For comparison, the two v0.1 Sonnet 5.5 high runs in the model comparison found 87% and 78% of the grader's Major issues, with about 9 points of run-to-run noise. The issue lists differ slightly (this one counts Critical issues too), so treat this as "no regression", not as an improvement.

**Caveats.** There is one mapper per paper and no hand check. Recall counts only issues that some earlier review raised, so it is an upper bound.
