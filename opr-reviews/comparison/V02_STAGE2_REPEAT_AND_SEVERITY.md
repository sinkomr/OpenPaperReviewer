# v0.2 Stage 2: repeat run and the new severity rules

Two tests on the four fresh papers (arXiv 2612.07065, 2611.34812, 2611.21593, 2611.10083), Sonnet 5.5 at high effort, without technique cards, with Phase 7 run by a separate agent:

- **Repeat:** Stage 2 run a second time, unchanged (skill at commit 90b5089), to measure run-to-run noise.
- **New rules:** Stage 2 with the two changes in commit 4100d67:
  - a finding a headline claim or substantial conclusion depends on is at least Major, even when the paper states the limitation;
  - a Phase 7 downgrade must name the passage that answers the objection.

Both were scored against the Fable 5.2 grader's verdicts from the Stage 2 comparison (`V02_STAGE2_COMPARISON.md`), with the first Stage 2 run and Stage 1 alongside. No person has checked any of this.

## Result

- [data] **Stage 2's recall gap is bigger than run-to-run noise.** The repeat found 14 of the 20 Major issues on the grader's list, against 15 for the first run and 19 for Stage 1.
- [data] **The new rules close the gap, but they bring Stage 1's over-rating back with them.** They found 18 of 20, but rated about twice as many findings Major, and their severities sit as far above the grader's as Stage 1's did.
- [spec] **Most of the over-rating comes from a definition mismatch, not from bad findings.** The new floor makes "a headline conclusion depends on it" sufficient for Major. The grader rates Major only when a conclusion is materially weakened. The new rules raised 12 Major issues that weren't on the grader's list. All 12 are real, but the grader rates 9 of them Minor.

## Listed issues (20 the grader rated Major)

| | Stage 1 | Stage 2, first run | Stage 2, repeat | New rules |
|---|---|---|---|---|
| Found at Major or above | 19 (95%) | 15 (75%) | 14 (70%) | **18 (90%)** |
| Findings rated Major that matched a listed issue | 47 | 27 | 29 | 44 |
| Share of those the grader also rates Major | 40% | 56% | 48% | 41% |
| Rated above the grader / below | 28 / 1 | 13 / 7 | 16 / 4 | 26 / 1 |
| Mean severity offset from the grader (levels) | +0.55 | +0.13 | +0.25 | +0.53 |
| Critical ratings | 0 | 0 | 0 | 0 |

Stage 1's figures come from the earlier mapping in the Stage 2 comparison; the three Stage 2 columns were mapped together, blinded, by one fresh mapper per paper. The first run scores the same 15 of 20 under both mappings.
| Cost per paper | $4.60 | $7.75 | $7.44 | $6.84 |

How to read it:
- [data] The two identical Stage 2 runs differ by one issue in recall and by 3 in over-rating. Stage 1 and the new rules sit well outside that.
- [calc] Paired bootstrap over issues (resampled within each paper, 4,000 draws), on all 24 Major issues including the four only these runs raised:
  - recall, new rules minus first run: +5 to +46 points (95% interval);
  - recall, repeat minus first run: −18 to +33 points, consistent with zero;
  - precision, new rules minus first run: −33 to −4 points.
- [data] Agreement on whether an issue is raised at Major or above, over all 65 issues: first run vs repeat 69%, first run vs new rules 49%, repeat vs new rules 52%. So identical runs disagree on about a third of issues, and the new rules change about half.
- [calc] Cost: Phases 0–6 averaged $4.26 (repeat) and $3.94 (new rules); Phase 7 averaged $3.19 and $2.90. The first Stage 2 run cost $7.75. The difference between the three Stage 2 runs is within noise.

Per paper, Major issues found at Major or above (first run / repeat / new rules, with the paper's total in brackets):

| Paper | First run | Repeat | New rules |
|---|---|---|---|
| YbFe₂O₄ ultrafast polarization (10) | 8 | 7 | 9 |
| Si/SiGe charge fluctuator (7) | 3 | 5 | 6 |
| EuS/InAs/Al Josephson phase (5) | 2 | 3 | 4 |
| PrFeAsO pelletization (2) | 2 | 2 | 2 |

These totals include the unlisted issues the grader rated Major.

## Issues not on the grader's list

The mapper found 13 Major issues that none of the earlier reviews raised. Fable 5.2 judged each, with the same brief as before:

| Paper | Raised by | All real? | Grader's severity |
|---|---|---|---|
| Si/SiGe | new rules 6, repeat 3 (2 shared) | yes (one partly) | 2 Major, 5 Minor |
| YbFe₂O₄ | new rules 2 | yes | 1 Major, 1 Minor |
| EuS/InAs/Al | new rules 4, repeat 1 (1 shared) | yes | 1 Major, 3 Minor |
| PrFeAsO | none | — | — |

- [data] **The new rules find real problems the other runs missed**, for example:
  - EuS: the paper's own model gives at most 0.12π of the measured 2.1–2.6π excursion, and there's no control device. The grader rates this Major.
  - YbFe₂O₄: the 1.4 THz period rests on one trace of about 1.5 cycles, with a decay time shorter than the period. Major.
- [data] **But most are rated a level too high.** Si/SiGe examples the grader puts at Minor: "readily accessible" inputs, "independent constraints" from one correlated fit, and a lever arm not found in the cited source.
- [data] The repeat run's one Si/SiGe-only issue is the strongest of the set: the simulated near-gate trap shift used to exclude charge traps is 4–40× larger than the paper's own dipole numbers. The new rules missed it.

## What each run lowered in Phase 7

- **Repeat (old rules):** 4 findings lowered on 3 papers, most because the paper states the limitation. Two of these (YbFe₂O₄ F-03, F-04) are exactly the case the new rule would keep at Major.
- **New rules:** 5 findings lowered on 2 papers, each naming the passage or source that answers it; 1 raised (YbFe₂O₄ A-03, no heating estimate anywhere). [spec] The passage requirement didn't stop downgrades, but each one now cites its evidence, which makes them checkable.
- [data] The new rules missed 3 of the 24 Major issues. One of those misses (EuS X4) the review raised but rated no problem. The other two (YbFe₂O₄ X14, Si/SiGe U7) it didn't raise.

## Caveats

- **Priming in the repeat run.** The harness copies the user's recent chat messages into each new sub-agent as context. All eight repeat agents received the message describing the new rules. Their verdicts follow the old rules: they lowered findings on stated limitations, which the new rules forbid. But two Phase 7 agents named the answering passages anyway, as only the new rules require. Details are in `v02_stage2_grading/repeat_and_severity/priming_notes.txt`. [spec] If anything, this pushes the repeat towards the new rules, so the real gap between them may be slightly larger.
- **One grader.** Fable 5.2 ran once per paper and sets the reference. Its idea of Major ("a conclusion is materially weakened") is not the new rule's ("a headline conclusion depends on it"), so "over-rated" here partly means "rated by a different definition".
- **Small sample.** Four papers, 24 Major issues, one run per setting. The bootstrap resamples issues, not papers, so it understates the uncertainty.
- **Recall is an upper bound.** It only counts issues some review raised.
- **Fresh papers only.** The new rules weren't run on the five worst papers, where Stage 2's main gain was fewer Critical ratings (11 against 17). None of the 12 runs here rated anything Critical.
- **Isolation.** The audit flagged no outside reads. One new-rules agent wrote a copy of its prompt into the repo folder and an empty folder in the home directory; both were removed before any commit.

## Recommendation [spec]

The new floor works as a recall fix and fails as a calibration rule, because it collapses two questions into one: *does a headline depend on this?* and *how much does it hurt?* I'd separate them:

1. **Keep the Phase 7 passage requirement.** It costs nothing and makes every downgrade checkable.
2. **Replace the severity floor with a separate field.** Record `headline_dependency: yes/no` on each finding, and set severity by impact alone (Major = a conclusion is materially weakened). A reader, or the summary, can then list every finding a headline rests on without inflating the severity scale.
3. **Test that on the same four papers plus the five worst** (about $65). That shows whether it keeps the new rules' 90% recall while getting back Stage 2's calibration, and whether the Critical count on the worst papers stays down.

Files:
- Reviews: `v02-stage2-repeat/`, `v02-stage2-new-severity/`.
- Briefs: `brief_v02_stage2_repeat_p06.md`, `brief_v02_stage2_repeat_p7.md`, `brief_v02_stage2_new_severity_p06.md`, `brief_v02_stage2_new_severity_p7.md`. The two arms' briefs are identical apart from the sandbox path.
- Grading: `v02_stage2_grading/repeat_and_severity/` holds the blinded maps, Fable 5.2's judgements of the unlisted issues, `rscore.py` and `scores.json`. The labels are in `key.json`.
