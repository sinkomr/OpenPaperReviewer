# Does a cheap first pass plus an expensive second pass work? A two-model comparison on 20 papers

Date: 2026-12-21. Method: OpenPaperReviewer (OPR) 0.2.3. Status: draft for public posting.

Each statement is tagged **[data]** (counted from files in this folder), **[calculation]** (derived, with the arithmetic shown) or **[speculation]** (an inference, with what it rests on).

## Summary

**The question.** Could a lower-tier model review every paper, with a higher-tier model used only on the papers the first pass scores worst?

**The answer: partly.** The scheme needs three things to be true. This test supports the first and the second, and does not test the third.

| What the scheme needs | What this test shows |
|---|---|
| 1. The papers the cheap model flags really are problem papers | **Supported.** All 20 flagged papers had at least 5 real Major problems, by a blind grader. |
| 2. The expensive model adds something on the flagged papers | **Supported.** Two blind graders of different models each preferred the expensive model's review on 17 or 18 of 20 papers, and neither ever preferred the cheap one. The second grader's model wrote neither review. Both graders are Claude models; no human or outside-family grader has checked them. |
| 3. The cheap model does not pass a bad paper as clean | **Not yet tested.** Every paper graded so far was chosen because the cheap model scored it badly. Ten papers drawn at random from just below the cut have since been reviewed by the expensive model; they have not been graded. Raw counts are in `marginal/RESULTS.md`. |

Until the third is measured, the scheme can be defended as a way to spend extra effort where it is most likely to matter. It cannot be defended as a way to find all the weak papers.

## What was done

**Papers.** 131 recent arXiv preprints in experimental condensed-matter physics had already been reviewed with OPR 0.2.3 by Sonnet 5.5 at high effort. Each review lists the paper's claims and gives every claim a verdict and a severity (Critical, Major or Minor). Papers were ranked by an issue score, 3 × Critical + Major. The 20 with the highest score (13 to 25; the median over all 131 is 6) were selected.

**Second review.** Each of the 20 was reviewed again by Fable 5.2 at high effort, with the same method version, one isolated session per paper, and no access to the earlier review.

**Blind grading.** For each paper a grader received the paper and each review's claim list under a random letter, with model names and run records removed. It matched the Major and Critical issues across reviews, judged each against the paper, gave its own severity, and ranked the reviews. The grader was Fable 5.2 at high effort, one per paper.

**Second grading.** Because that grader shares a model with one reviewer, the same 20 blinded bundles were graded again by Opus 5.5 at high effort, which wrote neither of the two main reviews. Same brief, same checks, a fresh grader per paper.

**Terms used below.**
- *Raised*: the review rated the issue Major or Critical.
- *Real problem*: the grader judged the issue valid and rated it Major or Critical itself.
- *Recall*: the share of real problems a review raised.
- *Covered*: the review raised the problem at any severity, including Minor.

Other reviews of a few of these papers also exist (Sonnet 5.5 medium on five, Fable 5.2 medium on one, Opus 5.5 medium on one under an older method version). They were graded too, and are reported in `grading/REPORT.md`. They are too few to bear on the question here, apart from one note on medium effort below.

## Results

### 1. Counting issues, the two models look the same [data]

| Over the 20 papers | Sonnet 5.5 high | Fable 5.2 high |
|---|---|---|
| Claims extracted | 848 | 907 |
| Critical | 24 | 26 |
| Major | 251 | 270 |
| Minor | 360 | 324 |
| Critical + Major per claim | 0.324 | 0.326 |
| Mean cost per review | $7.61 | $26.71 |

The Fable 5.2 high score was higher on 9 papers, lower on 10 and equal on 1. The mean difference was +1.25 with a standard deviation of 4.7, which is not distinguishable from zero on 20 papers (sign test p = 1.0) **[calculation]**.

### 2. A blind grader preferred the expensive model's review [data]

| On the 256 issues either review raised | Sonnet 5.5 high | Fable 5.2 high |
|---|---|---|
| Papers where the grader preferred it | 0 | 17 (3 ties) |
| Raised issues that hold up | 209 of 211 (99%) | 228 of 230 (99%) |
| Raised issues the grader rates only Minor | 38 (18%) | 35 (15%) |
| Real problems raised | 172 of 197 (87%) | 194 of 197 (98%) |
| Real problems covered at any severity | 191 of 197 (97%) | 196 of 197 (99%) |
| Problems the grader rates Critical, raised | 13 of 14 | 14 of 14 |

- **Preference [calculation]:** 17 to 0 with 3 ties gives an exact sign test p = 1.5e-5.
- **Recall by paper [calculation]:** Fable 5.2 high had the higher recall on 13 papers, the lower on 1 and the same on 6 (sign test p = 0.002).
- **Neither model invented problems [data]:** the grader judged none of the 256 issues not valid.

### 2b. A grader of a different model agreed [data]

Opus 5.5 at high effort graded the same 20 bundles. It split the issues more finely (279 against 256), so counts differ slightly between the two gradings.

| | Fable 5.2 high grader | Opus 5.5 high grader |
|---|---|---|
| Papers: Fable 5.2 high review preferred / Sonnet 5.5 high review preferred / tied | 17 / 0 / 3 | 18 / 0 / 2 |
| Real problems raised, Fable 5.2 high review | 194 of 197 (98%) | 185 of 187 (99%) |
| Real problems raised, Sonnet 5.5 high review | 172 of 197 (87%) | 163 of 187 (87%) |
| Real problems only the Fable 5.2 high review raised / only the Sonnet 5.5 high review raised | 25 / 3 | 24 / 2 |
| Real problems absent from the Sonnet 5.5 high review / from the Fable 5.2 high review | 6 / 1 | 5 / 0 |
| Raised issues the grader rates only Minor, Fable 5.2 high / Sonnet 5.5 high | 15% / 18% | 25% / 26% |
| Issues judged not valid | 0 | 0 |

- **Preference [calculation]:** 18 to 0 with 2 ties gives an exact sign test p = 7.6e-6. Recall was higher for Fable 5.2 high on 16 papers, lower on none and equal on 4 (p = 3e-5).
- **Agreement between graders [data]:** the two graders gave the same verdict on Fable 5.2 high against Sonnet 5.5 high on 17 of 20 papers. The three differences are all between "Fable 5.2 high" and "tie" (S0052 and S0106 tie under the Fable 5.2 high grader, S0110 ties under the Opus 5.5 high grader). Their counts of real problems per paper have a rank correlation of 0.93.
- **Where they differ [data]:** the Opus 5.5 high grader is stricter about severity. It rated about a quarter of both models' Major calls as only Minor, against about a sixth for the Fable 5.2 high grader. It applied that equally to both reviewers, so it does not change the comparison.
- **One sign of self-preference [data, one paper]:** on S0110, which also has an Opus 5.5 medium review under an older method version, each grader ranked the review written by its own model first. The Fable 5.2 high grader put the Fable 5.2 high review first and the Opus 5.5 high grader put the Opus 5.5 medium review first. One paper cannot show a bias, but it is the pattern a bias would produce.

### 3. Most of the gap is severity, not detection [data]

Sonnet 5.5 high did not raise 25 real problems that Fable 5.2 high raised. It had extracted 19 of those 25 and rated them Minor or Supported. Only 6 were absent from its review. In the other direction the figures are 3, 2 and 1.

Both models rated issues higher than the grader about equally often (46 and 48 issues). The difference is in rating lower than the grader: 20 issues for Sonnet 5.5 high, 5 for Fable 5.2 high.

The Opus 5.5 high grader gives the same picture: of 24 real problems only Fable 5.2 high raised, Sonnet 5.5 high had extracted 19 and rated them lower, and 5 were absent. Sonnet 5.5 high rated 18 issues lower than that grader and Fable 5.2 high rated 7.

So on these papers the cheap model saw nearly everything the expensive model saw. What the expensive model added was mainly a judgement that a known weakness matters more.

### 4. The cheap model's score flags real problem papers, but not in a stable order

- **Every flagged paper was a problem paper [data].** The grader found between 5 and 17 real problems in each of the 20 (mean 9.9), and at least one Critical problem in 10 of them. The Opus 5.5 high grader found between 5 and 15 (mean 9.4), and at least one Critical problem in 11.
- **The order within the 20 is loose [calculation].** The rank correlation between the two models' scores is 0.72. Six of the 20 would fall below the selection cut of 13 on the Fable 5.2 high score. All five papers at ranks 15 to 19, the ones nearest the cut, scored lower on the second review.
- **Why [speculation].** A paper just above a cut is there partly by chance, so a second measurement tends to come out lower. This rests on the score spread between reviews (standard deviation 4.7) being large compared with the gap between neighbouring ranks (1 point or less through most of the list).

## The question

### What the test supports

1. **The first pass finds real problem papers.** Twenty of 20 is as good as this sample can show. With zero failures in 20, the 95% upper bound on the share of flagged papers that are in fact fine is 14% **[calculation: 1 − 0.05^(1/20)]**.
2. **The second pass is worth something on those papers.** Two graders of different models agree on this. Figures below are from the first grading. Adding the Fable 5.2 high review to the Sonnet 5.5 high review brought 25 more real problems to Major level across 20 papers: 19 escalations and 6 new detections. That cost $534, or about $21 per problem, and about $89 per new detection **[calculation]**.
3. **The cost case is strong.** See the table below.

### What the test does not support

1. **It says nothing about papers the cheap model passed.** This is the failure that matters most for a screening scheme: a weak paper that the cheap model scores as ordinary never reaches the second pass. Measuring it needs second reviews of papers from below the cut, and none were run.
   - *Indirect evidence, for [speculation]:* on the flagged papers the cheap model covered 97% of real problems and 13 of 14 Critical ones, so it rarely fails to notice a problem the expensive model notices.
   - *Indirect evidence, against [data]:* its characteristic error is to extract a claim and rate the problem too low. That is exactly the error that would lower a paper's score and keep it below the cut.
2. **Both graders are models from one family.** Model judges are known to favour their own output ([Panickssery et al., arXiv:2404.13076](https://arxiv.org/abs/2404.13076)). The first grader shared a model with the expensive reviewer. The second did not, and reached the same result, so same-model preference does not explain it. Fable 5.2 high and Opus 5.5 high are still both Claude models and may share a sense of what counts as Major. A human referee or a grader from another model family has not checked the result. The Opus 5.5 high grader is a control for the Fable 5.2 high-against-Sonnet 5.5 high comparison only: it could not serve as an independent grader for any comparison that includes a review written by Opus 5.5 high. The difference in outright misses (6 to 1, and 5 to 0) is small under either grader: p = 0.13 and p = 0.06 **[calculation]**.
3. **A hard cut at a fixed rank is not reproducible.** Scores move by several points between reviews of the same paper. Any threshold should be treated as a band.

### Cost [calculation]

Costs throughout are each session's reported usage at API list prices. The runs were made on a subscription, so the figures measure usage, not money spent.

Cost per paper for the two-pass scheme is c_scan + f × c_deep, where f is the fraction of papers sent to the second pass. With c_deep = $26.71 (Fable 5.2 high, 20 papers) and c_scan = $7.65 (Sonnet 5.5 high, 131 papers):

| Fraction re-reviewed, f | Cost per paper | Against the expensive model on every paper | Against the cheap model alone |
|---|---|---|---|
| 0.03 | $8.45 | 68% less | 10% more |
| 0.05 | $8.99 | 66% less | 17% more |
| 0.10 | $10.32 | 61% less | 35% more |
| 0.15 (this test: 20 of 131) | $11.66 | 56% less | 52% more |
| 0.25 | $14.33 | 46% less | 87% more |
| 0.50 | $21.01 | 21% less | 175% more |
| 1.00 | $34.36 | 29% more | 349% more |

The scheme is cheaper than the expensive model on every paper while f is below 1 − c_scan / c_deep = 0.71. The result is most sensitive to f and to the cost ratio; costs per review varied little (standard deviation $1.41 for Sonnet 5.5 high, $3.68 for Fable 5.2 high).

**A cheaper first pass [data, five papers only].** Sonnet 5.5 at medium effort cost $4.48 a review. On the five highest-scoring papers it raised all 8 problems the grader rated Critical at Major or above, but rated only 3 of the 8 as Critical (Sonnet 5.5 high and Fable 5.2 high: 7 of 8 each). It had 83% recall overall and the fewest over-rated issues of any arm. The Opus 5.5 high grader gave it 82% recall and also 8 of 8 Critical. (An earlier grading of Sonnet 5.5 medium against Sonnet 5.5 high on these five papers, by Fable 5.2 at medium effort, reported 90%; that figure comes from a different grader setting and run over a different set of issues and is not comparable. The same Sonnet 5.5 high reviews scored 95% there and 88% here, so absolute recall moves by about 7 points between gradings while the gap between the two settings stays at 5 points. Differences between arms inside one grading are more reliable than levels compared across gradings.) That makes it a candidate for the first pass, on five papers that were all selected as problem papers.

## Limits

1. **Selection.** The 20 papers were chosen on one model's score. Every comparison here is conditional on that model having already found the paper bad.
2. **Graders from one model family.** Described above. The same-model objection was tested and did not hold. The same-family objection has not been tested.
3. **One pass per grader.** Five of these papers were graded in an earlier comparison of two other settings. The grader's verdict on that pair agreed with its earlier verdict on 3 of 5 papers, so single-paper verdicts are noisy. Noise of that size does not produce 17 to 0.
4. **Claim lists only.** The grader saw each claim's verdict, severity and one-line summary, not the full review text.
5. **Supplements.** By their own run records, Sonnet 5.5 high had the paper's supplement on four papers where Fable 5.2 high did not, and the reverse on one. This runs against Fable 5.2 high. The grader never had the supplement.
6. **One field, one method version.** Experimental condensed-matter preprints, OPR 0.2.3.
7. **An issue score is a model's output.** A high score means a review raised many objections. It is not a finding that a paper is wrong, and the authors have not responded.

## What would settle it

| Test | What it answers | Result that would change the conclusion |
|---|---|---|
| Regrade the same 20 blinded bundles with a grader of a third model | Is the 17-to-0 same-model preference? | **Done.** Opus 5.5 high preferred the Fable 5.2 high review on 18, tied on 2 and never preferred Sonnet 5.5 high. The conclusion stands. |
| Have a human referee, or a grader from another model family, rank the two reviews on a subset | Do Claude models share a severity scale that favours the larger model? | Preference for the Sonnet 5.5 high review, or an even split |
| Review about 20 randomly chosen papers from below the cut with the expensive model, then grade blind | Does the cheap model pass bad papers? | Several papers where the expensive review finds a Critical problem the cheap review rated Minor or missed. With none in 20, the miss rate is below 14% at 95% confidence. **Reviews done, grading pending:** ten papers drawn at random from ranks 21 to 60 (`marginal/`), with the outcome definitions fixed before the reviews started. Zero misses in 10 bounds the miss rate in that band below 26%. |
| Repeat the cheap review on the same papers | How wide should the threshold band be? | Rank changes large enough that the top 20 is mostly different papers |

## The papers

Scores are 3 × Critical + Major from each review. The last two columns are each blind grader's ranking of the two reviews.

| arXiv | Sonnet 5.5 high score | Fable 5.2 high score | Real problems (Fable 5.2 high grader) | Fable 5.2 high grader | Opus 5.5 high grader |
|---|---|---|---|---|---|
| 2609.10500v1 | 25 | 30 | 17 | Fable 5.2 high | Fable 5.2 high |
| 2609.31545v1 | 22 | 18 | 9 | Fable 5.2 high | Fable 5.2 high |
| 2609.11203v2 | 19 | 26 | 11 | Fable 5.2 high | Fable 5.2 high |
| 2609.27101v1 | 18 | 26 | 7 | tie | Fable 5.2 high |
| 2610.12726v1 | 18 | 23 | 16 | Fable 5.2 high | Fable 5.2 high |
| 2609.30047v1 | 17 | 16 | 10 | Fable 5.2 high | Fable 5.2 high |
| 2609.16577v1 | 16 | 12 | 6 | tie | tie |
| 2609.24803v2 | 16 | 15 | 10 | Fable 5.2 high | Fable 5.2 high |
| 2609.12351v1 | 16 | 23 | 10 | Fable 5.2 high | Fable 5.2 high |
| 2610.39523v1 | 16 | 14 | 9 | Fable 5.2 high | tie |
| 2611.04649v1 | 16 | 23 | 12 | Fable 5.2 high | Fable 5.2 high |
| 2609.08734v1 | 15 | 21 | 13 | Fable 5.2 high | Fable 5.2 high |
| 2609.11992v1 | 15 | 15 | 11 | Fable 5.2 high | Fable 5.2 high |
| 2611.30748v1 | 15 | 19 | 9 | Fable 5.2 high | Fable 5.2 high |
| 2609.22376v1 | 14 | 8 | 6 | tie | Fable 5.2 high |
| 2610.34292v1 | 13 | 10 | 5 | Fable 5.2 high | Fable 5.2 high |
| 2609.12626v1 | 13 | 12 | 8 | Fable 5.2 high | Fable 5.2 high |
| 2609.37516v1 | 13 | 10 | 10 | Fable 5.2 high | Fable 5.2 high |
| 2610.33595v2 | 13 | 9 | 7 | Fable 5.2 high | Fable 5.2 high |
| 2611.13363v1 | 13 | 18 | 11 | Fable 5.2 high | Fable 5.2 high |

## Files

- `RESULTS.md`, `tracker.tsv`, `ranking.tsv`, `summarize.py`: the count comparison and how the 20 were chosen.
- `S0083/` … `S0071/`: the 20 Fable 5.2 high-effort reviews.
- `grading/REPORT.md`: the full grading report, including the smaller arms.
- `grading/grades/`, `grading/key.json`, `grading/scripts/`: the 20 grades, the label key and the scripts that built, checked, audited and scored them.
- `grading/opus-regrade/`: the 20 Opus 5.5 high grades of the same bundles and their scores.
- `marginal/`: ten Fable 5.2 high-effort reviews of papers drawn at random from below the cut, the frozen draw, the outcomes fixed in advance and the count comparison. Not yet graded.
