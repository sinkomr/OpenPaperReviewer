# Method studies: model tiers and OPR versions

This branch holds the tests behind OpenPaperReviewer's choice of model, effort level and method version. It is `main` plus the study folders listed below. It is a record, not a release: nothing here is installed with the plugin, and the branch is not meant to be merged into `main`.

**Everything here is AI-generated.** The reviews, the gradings and the reports were produced by models. One finding has been checked by a person: the duplicated Fig. S7 panels in the review of arXiv:2611.33495v1 (row S0534, 2026-12-24). No other finding has been checked against its paper, and no author has responded. An issue score says how many objections a review raised, not that a paper is wrong.

The posted reviews themselves are on the [`reviews`](../../tree/reviews) branch.

## Start here

| If you want | Read |
|---|---|
| Whether a cheap first pass plus an expensive second pass works | [`opr-runs/run-2026-12s/fable-high/TIERED_REVIEW_REPORT.md`](opr-runs/run-2026-12s/fable-high/TIERED_REVIEW_REPORT.md) |
| Which model and effort to use on OPR 0.1 | [`opr-reviews/comparison/MODEL_COMPARISON_SUMMARY.md`](opr-reviews/comparison/MODEL_COMPARISON_SUMMARY.md) |
| Whether OPR 0.2.3 is better than 0.1 | [`opr-runs/run-2026-12s/grading-v01-vs-v023/REPORT.md`](opr-runs/run-2026-12s/grading-v01-vs-v023/REPORT.md) |
| How the models compare under a grader from outside the Claude family | [`RESULTS.md`](../../blob/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/opus-high/grading/astra/RESULTS.md) |
| Whether the Major/Critical line depends on the model or the effort | [`opus55-high-sample10/README.md`](../../blob/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/opus55-high-sample10/README.md), [`sonnet56-high-sample10/README.md`](../../blob/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/sonnet56-high-sample10/README.md) |
| Where a review's cost goes | [`opr-runs/run-2026-12s/COST_REDUCTION_REVIEW.md`](opr-runs/run-2026-12s/COST_REDUCTION_REVIEW.md) |

## Model and effort comparisons

| Study | Method | What was compared | Papers | Main result | Report |
|---|---|---|---|---|---|
| Eight configurations | 0.1.0 | Opus 5.5 at medium and high; Sonnet 5.5 at medium, high, xhigh and max, with and without technique cards | 10, of which 5 got every configuration | No setting invented problems; every setting over-rated severity; effort bought judgement more than coverage; two identical runs differed by 9 points of recall | [`MODEL_COMPARISON_SUMMARY.md`](opr-reviews/comparison/MODEL_COMPARISON_SUMMARY.md), [`COMPARISON_REPORT.md`](opr-reviews/comparison/COMPARISON_REPORT.md) |
| Sonnet 5.5 high against medium | 0.2.3 | Effort level, same model | 5 highest-scoring | High was preferred on 4 of 5 (1 tie) by a Fable 5.2 medium grader; medium cost 42% less and lost on severity ratings, not on missed problems | [`medium-effort/COMPARISON.md`](opr-runs/run-2026-12s/medium-effort/COMPARISON.md), [`medium-effort/grading/REPORT.md`](opr-runs/run-2026-12s/medium-effort/grading/REPORT.md) |
| Fable 5.2 medium | 0.2.3 | Model tier at medium effort | 5 highest-scoring | Graded blind on S0083 with three other reviews: Fable 5.2 high first, Fable 5.2 medium tied with Sonnet 5.5 high, Sonnet 5.5 medium last, under both graders. $18.26 against $6.84 for Sonnet 5.5 high. One paper. All five have since been graded by Astra 6.3 (high): mean rank 3.80 of 7, with 67 of 102 real problems caught. | [`fable-medium/`](opr-runs/run-2026-12s/fable-medium/) |
| Fable 5.2 high against Sonnet 5.5 high | 0.2.3 | Model tier, same effort | 20 highest-scoring, and 10 at random from ranks 21 to 60 | Issue counts indistinguishable at 3.5 times the cost. Two blind graders preferred the Fable 5.2 high review: a Fable 5.2 high grader on 17 of 20 and an Opus 5.5 high grader on 18 of 20, neither ever preferring Sonnet 5.5 high. The gap is mostly severity, not detection. Astra 6.3 (high) agreed on the 20, preferring Fable 5.2 high 17 to 3. On the ten papers drawn at random from just below the cut (ranks 21 to 60) it preferred Fable 5.2 high 7 to 3 (p = 0.34), and both arms raised all 16 problems it called Critical. | [`fable-high/TIERED_REVIEW_REPORT.md`](opr-runs/run-2026-12s/fable-high/TIERED_REVIEW_REPORT.md), [`fable-high/RESULTS.md`](opr-runs/run-2026-12s/fable-high/RESULTS.md), [`fable-high/grading/REPORT.md`](opr-runs/run-2026-12s/fable-high/grading/REPORT.md) |
| Opus 5.5 high | 0.2.3 | A third reviewer on the same papers as the Fable 5.2 high study | 20 highest-scoring | Reviews complete; graded by Astra 6.3 (high). Mean rank 2.50 of 5; 266 of 373 real problems caught; $13.94 a paper. | [`opus-high/`](opr-runs/run-2026-12s/opus-high/) |
| Sonnet 5.6 medium | 0.2.3 | A newer model at lower effort on the same papers | 20 highest-scoring | Reviews complete, all served by `claude-sonnet-5-6` with no fallback; $69.75 in total, mean $3.49 a review. Graded by Astra 6.3 (high): mean rank 3.15 of 5; 269 of 373 real problems caught. | [`sonnet56-medium/`](opr-runs/run-2026-12s/sonnet56-medium/) |
| Opus 5.6 medium | 0.2.3 | A newer top-tier model at lower effort on the same papers | 20 highest-scoring | Reviews complete; $134.82 in total, mean $6.74 a review. Graded by Astra 6.3 (high): mean rank 2.00 of 5, the best; 279 of 373 real problems caught. | [`opus56-medium/`](opr-runs/run-2026-12s/opus56-medium/) |
| Outside-family grading | 0.2.3 | Every arm above on the 20 highest-scoring papers, and the 10 below-the-cut pairs, graded blind by Astra 6.3 (`gpt-6.3-astra`, high) | 30 | **Grading complete (2026-12-23).** Mean rank on the 20 papers: Opus 5.6 medium 2.00, Opus 5.5 high 2.50, Fable 5.2 high 2.90, Sonnet 5.6 medium 3.15, Sonnet 5.5 high 4.45. Sonnet 5.5 high is last: the preferences for Opus 5.5 high (20 to 0), Opus 5.6 medium (18 to 2) and Fable 5.2 high (17 to 3) over it survive a Holm correction. No difference among the other four does. The grader called none of 594 issues invalid, so accuracy is not tested. | [`RESULTS.md`](../../blob/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/opus-high/grading/astra/RESULTS.md), [design](../../blob/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/opus-high/grading/astra/README.md) |
| Sonnet 5.6 medium, main batch | 0.2.3 | No comparison: rows S0151 to S0800 of the run, reviewed by Sonnet 5.6 medium instead of Sonnet 5.5 high | 400 | 400 reviews, one per paper; 71 more papers skipped as out of scope and 1 withdrawn by its authors. All 400 pass the 0.2.3 validator. $1,489.17 in total, mean $3.72. 166 papers (42%) have a Critical finding, against 17 of 131 (13%) for Sonnet 5.5 high on other papers. Citation verification is partial in 259. Not graded. Later analyses leave out S0281, S0288, S0428 and S0440 (not experimental) and S0328 (only a supplement was posted). | [`reviews/`](../../tree/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/reviews), [`manifest.tsv`](../../blob/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/manifest.tsv) |
| Opus 5.5 high on Sonnet 5.6 medium's worst papers | 0.2.3 | Whether the high Critical count comes from the papers or the reviewer; includes a second Sonnet 5.6 medium review of each | 10, drawn from the worst 100 of the main batch | Critical findings: 55 in the first Sonnet 5.6 medium review, 44 in its repeat, 31 for Opus 5.5 high. All 31 were also raised by the first Sonnet 5.6 medium review, at Major or Critical. The reviewers mostly find the same problems and draw the Major/Critical line differently. | [`opus55-high-sample10/`](../../tree/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/opus55-high-sample10), [`sonnet56-medium-repeat10/`](../../tree/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/sonnet56-medium-repeat10) |
| Sonnet 5.6 high against medium | 0.2.3 | Effort level, same model | 10 of the 20 highest-scoring, and the 10 above | More effort did not lower the severity. Critical findings, high against medium: 41 against 33 (p = 0.30) and 50 against 44 (p = 0.58). At equal effort Sonnet 5.6 gave more than Opus 5.5 on both sets. | [`sonnet56-high/`](../../tree/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/sonnet56-high), [`sonnet56-high-sample10/`](../../tree/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s/sonnet56-high-sample10) |

## Method version development

| Study | What it tested | Main result | Report |
|---|---|---|---|
| Process review of 0.1 | Cost, time and failure points over 131 reviews | About $7.40 a review at list price; the headline-severity rule drove many after-the-fact changes | [`PROCESS_REVIEW.md`](opr-reviews/PROCESS_REVIEW.md), [`METHOD_NOTES.md`](opr-reviews/METHOD_NOTES.md) |
| 0.2 Stage 1 | Core cards only, bookkeeping script, headline rule applied while writing | Cost and recall unchanged within noise; validator failures fell | [`V02_STAGE1_BASELINE.md`](opr-reviews/comparison/V02_STAGE1_BASELINE.md) |
| 0.2 Stage 2 | Separate verification agent and new severity handling | Better calibrated, slightly lower recall, about $3 more a paper | [`V02_STAGE2_COMPARISON.md`](opr-reviews/comparison/V02_STAGE2_COMPARISON.md) |
| 0.2 Stage 2 repeat and severity rules | Run-to-run noise, and two changed severity rules | The recall gap exceeded run-to-run noise | [`V02_STAGE2_REPEAT_AND_SEVERITY.md`](opr-reviews/comparison/V02_STAGE2_REPEAT_AND_SEVERITY.md) |
| Scale-up review | Readiness for a 100 to 1000 paper run | Ready for 100, not for 1000; counts of Critical and Major mostly measure how a paper was cut into claims | [`SCALE_UP_REVIEW.md`](opr-reviews/SCALE_UP_REVIEW.md) |
| Cost test, 0.2.1 to 0.2.3 | Cost of each version in top-level sessions, and whether 0.2.3 kept the issues | See the report | [`cost_test/README.md`](opr-runs/run-2026-12s/cost_test/README.md), [`cost_test/ISSUE_MATCH_0.2.3.md`](opr-runs/run-2026-12s/cost_test/ISSUE_MATCH_0.2.3.md) |
| Cost reduction review | Where 0.2.3's cost goes and what could be cut | Defensible changes bring the mean from $7.65 to about $5.6 | [`COST_REDUCTION_REVIEW.md`](opr-runs/run-2026-12s/COST_REDUCTION_REVIEW.md) |
| 0.1 against 0.2.3 | Blind grading, by a Fable 5.2 medium grader, of both versions' reviews of the same papers | 0.2.3 better calibrated; 0.1 caught a few more real Major problems; neither difference significant | [`grading-v01-vs-v023/REPORT.md`](opr-runs/run-2026-12s/grading-v01-vs-v023/REPORT.md) |

## Layout

Paths are the ones the studies were run in, kept unchanged so that the reports' links and the scripts still work.

- `opr-reviews/comparison/`: the 0.1 model comparison and the 0.2 development tests, with every review each arm produced, the judges' output and the table scripts.
- `opr-reviews/opr-review-*/`: the 34 OPR 0.1 reviews those studies and the 0.1-against-0.2.3 grading compare against. The other 0.1 reviews are not on this branch.
- `opr-runs/run-2026-12s/`: the 0.2.3 studies. `manifest.tsv` and `run.json` describe the run they draw on, as it stood on 2026-12-22 before the main batch. The current copies are on the batch working branch, [`claude/intelligent-bardeen-igugb7`](../../tree/claude/intelligent-bardeen-igugb7/opr-runs/run-2026-12s), with the 400 Sonnet 5.6 medium reviews and the studies whose links lead there.

**The Sonnet 5.5 high reviews of run-2026-12s are not copied here.** They are the posted reviews on the `reviews` branch. Scripts that read them expect them at `opr-runs/run-2026-12s/reviews/`, which this command provides:

```
git worktree add opr-runs/run-2026-12s/reviews reviews
```

## Reading the numbers

- **Costs** are each session's reported usage at API list prices. The runs were made on a subscription, so they measure usage, not money spent.
- **Grading** in every study was done by a model. Where the grader shares a model with one of the reviewers, the report says so.
- **Noise.** Two identical runs of one setting differed by 9 points of recall in the 0.1 comparison. Differences smaller than that between settings should be read as unresolved.
