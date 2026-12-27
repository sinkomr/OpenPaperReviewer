# OPR v0.2 Stage 2: comparison against Stage 1

Status: AI-generated test results. No person has checked any review, grade or verdict here. Labels: [data] counted from the files, [calc] derived from those counts, [spec] judgement.

## Summary

Stage 2 made the reviews better calibrated and slightly less thorough, for about $3 more per paper.

- [data] **Calibration improved.** Stage 2 rated fewer issues more severe than the grader did (40 against 58), gave fewer Critical ratings (11 against 17 on the five worst papers) and its mean severity offset from the grader fell from +0.19 to +0.09 on the five worst and from +0.55 to +0.15 on the fresh papers.
- [data] **Recall fell.** Stage 2 found 52 of the grader's 75 Major issues (69%), Stage 1 found 61 (81%).
  - [calc] A bootstrap over the 9 papers puts the difference at −9 issues, 95% interval −17 to −2.
  - That interval covers paper-to-paper variation only. Two identical Sonnet 5.5 high runs earlier differed by 9 points of recall, so a 12-point drop is about one run's worth of noise: likely real, not established.
- [data] **The grader's overall scores did not separate them.** On the four fresh papers, Stage 2 averaged 7.0 of 10 and Stage 1 6.75.
- [data] **Running the skill in a real top-level session, with sub-agents, gave the same results as the orchestrated runs** and cost about twice as much.
- [data] **The separate Phase 7 cost about $3.47 a paper** and caused 1 of Stage 2's 5 misses on the fresh papers. Its other severity changes on the five worst papers mostly agreed with the grader.

## What was tested

| Arm | Method | Run as | Papers |
|---|---|---|---|
| Stage 1 | v0.2 Stage 1 (commit 3f77e34) | one Sonnet 5.5 high-effort agent per paper, Phases 0–7 | 5 worst + 4 fresh |
| Stage 2, orchestrated | v0.2 Stage 2 (commit 90b5089) | one Sonnet 5.5 high agent for Phases 0–6, then a fresh agent for Phase 7 that had not seen the reasoning | 5 worst + 4 fresh |
| Stage 2, real session | v0.2 Stage 2 | a separate cloud session per paper running the skill as a user would, with sub-agents (Phases 4 and 7, and part of Phase 3 on PrFeAsO) | 4 fresh only |

Every orchestrated run had its own sandbox with a pristine copy of the skill and no access to earlier reviews. The real sessions started from a fresh clone of the repository, which holds the earlier reviews of the five worst papers, so they were run only on the four fresh papers: YbFe₂O₄ (2612.07065), Si/SiGe charge fluctuator (2611.34812), EuS/InAs/Al (2611.21593) and PrFeAsO (2611.10083).

### Grading

- **Five worst papers:** an Opus 5.5 high-effort matcher mapped each review's findings onto the Fable 5.2 grader's existing list of 119 issues (55 judged real and Major or Critical). That list was built from earlier v0.1 reviews, not from these. Calibration check: the matcher reproduced the earlier mapping of a v0.1 review for 116 of 119 issues.
- **Fresh papers:** an Opus 5.5 high matcher listed every issue any of the three reviews rated Major or Critical, with the reviews blinded as A, B and C. A fresh Fable 5.2 high-effort grader then judged each issue against the paper (valid, overstated, partly valid, not valid; and its own severity), and in a second stage scored each review out of 10. 52 issues; the grader rated 20 of them real and Major.
- **Recall** counts only issues some review raised, so it is an upper bound on what any arm would find against a complete list.

## Results

### Five worst papers (against the grader's 55 real Major or Critical issues)

| | Stage 2 | Stage 1 | v0.1, Sonnet 5.5 high, no cards |
|---|---|---|---|
| Major issues found | 37 (67%) | 42 (76%) | 47 (85%)* |
| Issues it rated above the grader | 27 | 30 | 49 |
| Issues it rated below the grader | 16 | 10 | 9 |
| Mean severity offset | +0.09 | +0.19 | +0.39 |
| Critical ratings | 11 | 17 | 24 |
| Share of its Criticals the grader rates Critical | 27% | 29% | 21% |
| Cost per paper | $9.40 | $5.94 | $5.40 |

*The grader's list was built partly from this arm's reviews, so its recall is biased upward.

Per paper, Major issues found (Stage 2 / Stage 1): SrTaO₃ 10/9, nano-Nb 8/8, ZrN 7/8, Sr₂IrO₄ 8/12, DyPtSb 4/5. Most of the gap is Sr₂IrO₄.

### Fresh papers (against the grader's 20 real Major issues)

| | Stage 2, orchestrated | Stage 2, real session | Stage 1 |
|---|---|---|---|
| Major issues found | 15 (75%) | 16 (80%) | 19 (95%) |
| Issues raised at Major or above | 27 | 30 | 47 |
| Share of those the grader rates Major | 56% | 53% | 40% |
| Issues it rated above the grader | 13 | 15 | 28 |
| Issues it rated below the grader | 6 | 5 | 1 |
| Mean severity offset | +0.15 | +0.21 | +0.55 |
| Grader's score, mean of 4 | 7.0 | 6.75 | 6.75 |
| Cost per paper | $7.75 | $14–24 (see below) | $4.60 |

Grader's score per paper (Stage 2 orchestrated / real session / Stage 1): YbFe₂O₄ 8/7/6, Si/SiGe 7/6/7, EuS 5/8/7, PrFeAsO 8/6/7. Each arm ranked first on at least one paper. The grader's comments were consistent: Stage 1 finds nearly everything but rates almost every issue Major (20 of 21 on YbFe₂O₄, 11 of 12 on Si/SiGe); Stage 2 is better calibrated and misses a few.

No review in any arm raised an issue the grader judged not valid, except one Stage 1 issue on PrFeAsO (phase fractions it said were missing are in the SI).

### Where Stage 2's misses come from

[data] On the fresh papers Stage 2 missed 5 of the grader's 20 Major issues:

- 3 were raised but rated Minor:
  - Si/SiGe: the ~200 µV sensor shift, the constraint that removes the competing dipole solutions, is quoted without an interval. Stage 2 noted the missing interval and rated it Minor.
  - Si/SiGe: "determined to be vertically oriented" rests on a search over three axis-aligned orientations only. Stage 2 called "determined" too strong and rated it Minor.
  - EuS: device 2's reversed gate trend is explained in words only. Phase 7's defence pass lowered this from Major to Minor because the supplement itself calls the account "qualitative".
- 2 were not raised at all: one on YbFe₂O₄ and one on EuS.

On the five worst papers the misses were mostly issues never raised in Phases 0–6, not Phase 7 downgrades.

[spec] In all three, Stage 2 saw the problem and judged it as a matter of wording or a stated caveat, without asking whether a headline conclusion depends on it. In each case one does. So the recall loss comes mostly from the new severity scale and the "strongest reading" step in Phase 3, which make the reviewer slower to call a problem Major, and only partly from the separate Phase 7.

### The separate Phase 7

- [data] Cost: Phase 7 in its own agent averaged $3.47 a paper across the nine papers ($2.69–4.10), against Phases 0–6 at $4.16–6.86. That is why Stage 2 costs about $3 more than Stage 1.
- [data] On the five worst papers, Phase 7 changed the severity of 6 findings. Three moved to where the grader puts them (two to Minor on Sr₂IrO₄, one to none on DyPtSb), one was mixed, one had no grader counterpart, and one went the wrong way: ZrN F-07 was raised from Minor to Major because the headline rule forced it, where the grader rates it Minor.
- [spec] Phase 7 in a fresh context does what it is meant to: it catches overstatement the first agent missed. Its cost is the main reason Stage 2 is dearer.

### Real sessions against orchestrated runs

- [data] Quality: the same within noise. Major issues found 16 against 15, mean offset +0.21 against +0.15, grader's score 6.75 against 7.0. Both arms missed the same YbFe₂O₄ issue and the same two Si/SiGe issues.
- [data] Cost: Si/SiGe $14.02, EuS $15.56, PrFeAsO $24.45, read from the sessions' records. The YbFe₂O₄ session's worker restarted, and its recorded $1.87 covers only the part after the restart. Mean of the three complete ones: $18.01, about 2.3× the orchestrated runs.
- [spec] The extra cost is the sub-agents for Phase 4 (citation reading) and the session overhead; they did not buy findings here. The orchestrated runs are a fair stand-in for a real run, so the cheaper test setup can be trusted for further method tests.

## Caveats

- Nine papers, one run per arm per paper. Run-to-run noise measured earlier is about as large as the differences here.
- The Stage 2 changes were written after seeing the grader's verdicts on the five worst papers, so the five-worst results are partly fitted. The fresh papers are the fair test, and they are only four.
- One grader, run once per paper. Its verdicts have not been checked by a person.
- The fresh-paper issue list is the union of these three arms' findings, so an issue none of them raised is invisible.
- Isolation: three agents listed sibling sandbox folders (with `ls` or `pgrep`); none exposed an earlier review of the same paper. The audit script cannot block listings.

## Recommendation [spec]

Keep Stage 2's severity scale and its separate Phase 7: calibration is the change the grader rewarded most, and Stage 1's habit of rating almost everything Major is the clearest weakness this test showed. To win back recall:

1. **Make the severity test ask first whether a headline conclusion depends on the problem.** If it does, the finding is at least Major, however it is worded and whether or not the paper states the limitation; the cap at Minor for author-stated caveats applies only when the conclusion survives the caveat. All three under-rated misses fail this test: a missing interval on the constraint the result rests on, a "determined" that rests on a three-orientation search, and an out-of-sample test the paper argues only in words.
2. **In Phase 7's defence pass, require that a downgrade name the passage that answers the objection and say why the headline claim survives.** The one Phase 7 miss lowered a finding because the paper called its own account qualitative, which concedes the point rather than answering it.
3. **Run the repeat test before more method changes:** Stage 2 run twice on the four fresh papers, about $65, would say whether the 12-point recall gap is larger than run-to-run noise.

Run in a real session only to check the method end to end; for testing method changes the orchestrated runs give the same answer at less than half the cost.

## Files

- Reviews: `v02-stage2-sonnet-high/` (9), `v02-stage1-fresh-sonnet-high/` (4), `v02-stage2-real-sessions/` (4). The five-worst Stage 1 reviews are in `v02-stage1-sonnet-high/`.
- Grading: `v02_stage2_grading/five_worst/` (matcher briefs and maps, `score.py`, `scores.json`, blinding key) and `v02_stage2_grading/fresh/` (bundles, matcher output, the grader's `eval.json` and `grade.json` for each paper, `score.py`, `scores.json`, blinding key).
