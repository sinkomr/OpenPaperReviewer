# OPR v0.1 vs v0.2.3: blind Fable 5.2 grading on 24 papers

Date: 2026-12-19. Papers: the 24 v0.1 papers that run-2026-12s reviewed again at v0.2.3 (rows S0007 to S0147, stratum `redo`).

## Answer

**v0.2.3 is better calibrated, and v0.1 catches a few more real Major problems. Neither difference is statistically significant on 24 papers.**

| | v0.1 | v0.2.3 |
|---|---|---|
| Head-to-head: report an editor would rather rely on | 7 wins | **14 wins** (3 ties) |
| Major/Critical issues raised | 179 | 129 |
| Raised issues that hold up (valid, overstated or partly valid) | 96% | 98% |
| Raised issues judged valid with no overstatement | 66% | **80%** |
| Raised issues the grader rates Minor or no problem | 73 (41%) | **30 (23%)** |
| Critical ratings given / confirmed Critical by the grader | 18 / 2 | **2 / 2** |
| Real Major/Critical problems raised at Major or above | **105 of 111 (95%)** | 98 of 111 (88%) |
| Real problems covered at any severity | 109 of 111 (98%) | 108 of 111 (97%) |
| True-Critical problems caught at Major or above | 4 of 4 | 4 of 4 |
| Mean cost per review | about $7.40 [calc, batch mean, Opus 5.5 medium] | $8.26 [data, these 24, Sonnet 5.5 high] |

Labels: [data] = counted from the grades. [calc] = derived. [spec] = interpretation.

- **Head-to-head [data]:** 14 against 7, with 3 ties. A two-sided sign test on the 21 decided papers gives p ≈ 0.19 [calc]. That is a lean toward v0.2.3, not a result.
- **Recall [data]:** 13 real issues were raised at Major only by v0.1, and 6 only by v0.2.3. An exact McNemar test gives p ≈ 0.17 [calc].
- **Where the recall gap comes from [data]:** both versions saw nearly every real problem (98% and 97% covered at some severity). The gap is in the severity they assigned. Of v0.2.3's 13 real issues below Major, 10 were rated Minor or Supported with a caveat; only 3 were missing entirely. The same holds the other way: of v0.1's 6, 4 were rated low and 2 were missing.
- **Critical inflation [data]:** v0.1 gave 18 Critical ratings and the grader agreed on 2. v0.2.3 gave 2 and the grader agreed on both. This is the clearest single difference, and it is what the v0.2 headline-severity rule was meant to fix.

## Confounds, read first

1. **Model and setup differ as well as method [data].** v0.1 ran as Opus 5.5 at medium effort, as one sub-agent per paper inside one orchestrating session. v0.2.3 ran as Sonnet 5.5 at high effort, one separate cloud session per paper, with a separate Phase 7 sub-agent. The comparison is "v0.1 as run" against "v0.2.3 as run", not method alone.
2. **One grader, no human check.** Each paper was graded once by one Fable 5.2 agent (`claude-fable-5-2`), at medium effort. Earlier repeat runs showed that a review's issue list moves by a few issues from run to run. The grader's own run-to-run noise was not measured.
3. **Recall is relative.** The only problems counted are ones at least one of the two reviews raised at Major or above. Problems both versions missed are invisible here.
4. **The grader saw claim summaries, not full reasoning.** It got each review's `claims.json` (quote, location, verdict, severity, one-line summary) plus the full paper. It did not see the scrutiny files. A review with a correct objection and a muddled summary may be under-credited.
5. **Supplements were often missing.** Many graders note that the SI was not in the PDF; 9 raised issues were marked cannot_determine.
6. **Blinding gap.** Labels A and B were random, but in the first 20 bundles the v0.1 review was always listed first; the last 4 were fixed to list A first. The first-listed review won 8 times and the second-listed 13 times, so there is no sign of a first-position preference. However, position and version are confounded in those 20.

## What each version did better: examples

**Real problems only v0.1 raised at Major [data]:**
- S0007 (2611.09510): Fig. S2(f) shows a cusp of about −48 mS at 1 T, inside the window the paper calls fluctuation-free. v0.2.3 did not raise it at all.
- S0013 (2612.10369): the field-following Bragg-peak shift is read as sub-picosecond c-axis strain, although the sound velocity rules that out. v0.2.3 did not raise it at all.
- S0055 (2611.20170): the 253 K "(La,Th)H16" second phase, and the hP13, cF80 and A15 phase identifications from a multiphase Le Bail fit. v0.2.3 rated both Minor.
- S0104 (2612.17190): the "thermally activated vortex motion" reading rests on 1 mA scans only, with no low-current control. v0.2.3 rated it Minor, and so raised nothing at Major for this paper.
- S0141 (2611.19853): the electron–neon cross-section used is about 9 times too large. v0.2.3 marked it Cannot Evaluate, Minor.

**Real problems only v0.2.3 raised at Major [data]:**
- S0013: the −3% second-harmonic change matches the linear transmission change in sign, size and timing, which is a linear-optics confound. v0.1 did not raise it at all.
- S0025 (2612.14952): the "unchanged bulk gap" rests on an 80–110 K Arrhenius fit whose error bars (about 1–6 meV) cannot exclude a change. v0.1 did not raise it at all.
- S0031 (2611.10225): the 200 K 4πMeff and KU come from an unconstrained Kittel fit. The grader reproduced the roughly 400 Oe mismatch.
- S0135 (2612.03451): the Fig. 3c rocking curves give FWHM ≈ 0.074° vs 0.064°, not the stated 0.10° vs 0.07°. The grader digitised the figure; v0.1 judged the claim Supported.

**Calibration [data]:** the papers where v0.2.3 won were mostly won on severity, not coverage. Examples:
- S0062 (2610.17701): v0.1 gave five Critical ratings, and the grader found four of them over-rated.
- S0086 (2612.15635): v0.1 raised 11 Majors, 6 of them really Minor.
- S0098 (2610.20249): v0.1 raised 7 Majors; only one problem is truly Major, and both versions found it.

**The papers v0.1 won [data]:** almost all on one or two real Majors that v0.2.3 rated Minor (S0007, S0043, S0049, S0055, S0068, S0104, S0141).

## What this means for the method [spec]

- **Detection is not the problem.** Both versions see about 97–98% of the real problems. The question is where the Major/Minor line sits.
- **v0.2.3's line is better on average but slightly too high.** It halves over-rating and nearly removes false Criticals. However, about one real Major in eleven ends up as Minor.
- **Don't fix this with a blanket floor.** A rule making every headline-dependent finding at least Major (commit 4100d67) was tested and reverted: it recovered recall but rated about twice as many findings Major as the grader did (`CHANGELOG.md`, `opr-reviews/SCALE_UP_REVIEW.md`). A narrower fix would be a short Phase 7 re-check, a second look only at Minor ratings attached to headline or tier-3 claims. It should be tested on these 24 papers before any adoption, by re-grading the same way and checking that recall rises without over-rating rising.
- **Cost is not a reason to prefer either version here.** Both are about $7–8 per paper, measured on different bases (Opus 5.5 pricing for v0.1, Sonnet 5.5 for v0.2.3).

## Files

- `grades/<arxiv-id>.json`: one grade per paper: the matched issues, each review's status and severity, the grader's assessment and true severity, the comparison, and notes. Inside these files the reviews are labelled A and B.
- `key.json`: unblinds A and B for each paper, and gives the v0.1 and v0.2.3 review folders.
- `scores.json`: the totals above, plus per-paper rows.
- `grader_brief.md`: the exact grader instructions. `{DIR}` was each paper's work folder.
- `scripts/build.py`, `scripts/score.py`: bundle building and scoring. Both use scratchpad paths that no longer exist; edit `G` and `R` to rerun.

The papers (PDF and text) were used for grading but are not committed.
