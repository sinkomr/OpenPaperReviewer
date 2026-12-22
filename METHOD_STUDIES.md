# Method studies: model tiers and OPR versions

This branch holds the tests behind OpenPaperReviewer's choice of model, effort level and method version. It is `main` plus the study folders listed below. It is a record, not a release: nothing here is installed with the plugin, and the branch is not meant to be merged into `main`.

**Everything here is AI-generated.** The reviews, the gradings and the reports were produced by models. No person has checked a finding against a paper, and no author has responded. An issue score says how many objections a review raised, not that a paper is wrong.

The posted reviews themselves are on the [`reviews`](../../tree/reviews) branch.

## Start here

| If you want | Read |
|---|---|
| Whether a cheap first pass plus an expensive second pass works | [`opr-runs/run-2026-12s/fable-high/TIERED_REVIEW_REPORT.md`](opr-runs/run-2026-12s/fable-high/TIERED_REVIEW_REPORT.md) |
| Which model and effort to use on OPR 0.1 | [`opr-reviews/comparison/MODEL_COMPARISON_SUMMARY.md`](opr-reviews/comparison/MODEL_COMPARISON_SUMMARY.md) |
| Whether OPR 0.2.3 is better than 0.1 | [`opr-runs/run-2026-12s/grading-v01-vs-v023/REPORT.md`](opr-runs/run-2026-12s/grading-v01-vs-v023/REPORT.md) |
| Where a review's cost goes | [`opr-runs/run-2026-12s/COST_REDUCTION_REVIEW.md`](opr-runs/run-2026-12s/COST_REDUCTION_REVIEW.md) |

## Model and effort comparisons

| Study | Method | What was compared | Papers | Main result | Report |
|---|---|---|---|---|---|
| Eight configurations | 0.1.0 | Opus 5.5 at medium and high; Sonnet 5.5 at medium, high, xhigh and max, with and without technique cards | 10, of which 5 got every configuration | No setting invented problems; every setting over-rated severity; effort bought judgement more than coverage; two identical runs differed by 9 points of recall | [`MODEL_COMPARISON_SUMMARY.md`](opr-reviews/comparison/MODEL_COMPARISON_SUMMARY.md), [`COMPARISON_REPORT.md`](opr-reviews/comparison/COMPARISON_REPORT.md) |
| Sonnet 5.5 high against medium | 0.2.3 | Effort level, same model | 5 highest-scoring | High was preferred on 4 of 5 (1 tie) by a Fable 5.2 medium grader; medium cost 42% less and lost on severity ratings, not on missed problems | [`medium-effort/COMPARISON.md`](opr-runs/run-2026-12s/medium-effort/COMPARISON.md), [`medium-effort/grading/REPORT.md`](opr-runs/run-2026-12s/medium-effort/grading/REPORT.md) |
| Fable 5.2 medium | 0.2.3 | Model tier at medium effort | 5 highest-scoring (1 graded so far) | Graded blind on S0083 with three other reviews: Fable 5.2 high first, Fable 5.2 medium tied with Sonnet 5.5 high, Sonnet 5.5 medium last, under both graders. $18.26 against $6.84 for Sonnet 5.5 high. One paper. | [`fable-medium/`](opr-runs/run-2026-12s/fable-medium/) |
| Fable 5.2 high against Sonnet 5.5 high | 0.2.3 | Model tier, same effort | 20 highest-scoring, and 10 at random from ranks 21 to 60 | Issue counts indistinguishable at 3.5 times the cost. Two blind graders preferred the Fable 5.2 high review: a Fable 5.2 high grader on 17 of 20 and an Opus 5.5 high grader on 18 of 20, neither ever preferring Sonnet 5.5 high. The gap is mostly severity, not detection. Ten papers drawn at random from just below the cut (ranks 21 to 60) have also been reviewed; they await a blind grading by a model outside the family, and until then whether the cheap pass misses bad papers is untested. | [`fable-high/TIERED_REVIEW_REPORT.md`](opr-runs/run-2026-12s/fable-high/TIERED_REVIEW_REPORT.md), [`fable-high/RESULTS.md`](opr-runs/run-2026-12s/fable-high/RESULTS.md), [`fable-high/grading/REPORT.md`](opr-runs/run-2026-12s/fable-high/grading/REPORT.md) |
| Opus 5.5 high | 0.2.3 | A third reviewer on the same papers as the Fable 5.2 high study | 20 highest-scoring | Reviews complete; not yet graded. To be graded with the Sonnet 5.5 high and Fable 5.2 high reviews by a model outside the family. | [`opus-high/`](opr-runs/run-2026-12s/opus-high/) |
| Sonnet 5.6 medium | 0.2.3 | A newer model at lower effort on the same papers | 20 highest-scoring | Reviews complete, all served by `claude-sonnet-5-6` with no fallback; $69.75 in total, mean $3.49 a review. Not yet graded. | [`sonnet56-medium/`](opr-runs/run-2026-12s/sonnet56-medium/) |
| Opus 5.6 medium | 0.2.3 | A newer top-tier model at lower effort on the same papers | 20 highest-scoring | Reviews complete; $134.82 in total, mean $6.74 a review. Not yet graded. | [`opus56-medium/`](opr-runs/run-2026-12s/opus56-medium/) |
| Outside-family grading | 0.2.3 | Every arm above on the 20 highest-scoring papers, and the 10 below-the-cut pairs | 30 | Blinded bundles built on the `astra-grading` branch: the 20 highest-scoring papers with 4 to 6 reviews each, and the 10 below-the-cut pairs. Grading not started. | [`opus-high/grading/astra/`](opr-runs/run-2026-12s/opus-high/grading/astra/) |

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
- `opr-runs/run-2026-12s/`: the 0.2.3 studies. `manifest.tsv` and `run.json` describe the 150-row run they draw on.

**The Sonnet 5.5 high reviews of run-2026-12s are not copied here.** They are the posted reviews on the `reviews` branch. Scripts that read them expect them at `opr-runs/run-2026-12s/reviews/`, which this command provides:

```
git worktree add opr-runs/run-2026-12s/reviews reviews
```

## Reading the numbers

- **Costs** are each session's reported usage at API list prices. The runs were made on a subscription, so they measure usage, not money spent.
- **Grading** in every study was done by a model. Where the grader shares a model with one of the reviewers, the report says so.
- **Noise.** Two identical runs of one setting differed by 9 points of recall in the 0.1 comparison. Differences smaller than that between settings should be read as unresolved.
