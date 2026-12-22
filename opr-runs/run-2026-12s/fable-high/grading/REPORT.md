# Blind grading of the Fable 5.2 high-effort reviews against every earlier review of the same papers

Date: 2026-12-21. Papers: the 20 of `../tracker.tsv` with a finished Fable 5.2 high-effort review (OPR 0.2.3).
Grader: one Fable 5.2 high-effort sub-agent per paper, blind to which review came from which run.

## Answer

**The grader ranked the Fable 5.2 high review above the Sonnet 5.5 high review on 17 of 20 papers, tied on 3 and below on none.** By its judgement Fable 5.2 high caught 194 of 197 real Major problems at Major or above, and Sonnet 5.5 high caught 172.

**A regrade by a different model agreed.** The grader above is the same model at the same effort as one of the two reviewers, so the same 20 bundles were graded again by Opus 5.5 at high effort, which wrote neither review. It ranked Fable 5.2 high above Sonnet 5.5 high on 18 papers, tied on 2 and below on none, with recall of 185 of 187 against 163 of 187. Same-model preference does not explain the result. Both graders are Claude models, so a shared family view of severity is not excluded. See "Opus 5.5 high regrade" below.

This changes the reading of `../RESULTS.md`. That report found the two arms indistinguishable on issue counts, which still holds as a count. Counts did not show what this grading suggests: that the two arms rate the same problems differently.

## What was compared [data, from each review's `run.json`]

| Earlier review | Papers | Rows |
|---|---|---|
| Sonnet 5.5 high, 0.2.3 | 20 | all (the `reviews` branch and the per-row branches hold identical copies) |
| Sonnet 5.5 medium, 0.2.3 | 5 | S0083, S0145, S0048, S0052, S0102 |
| Fable 5.2 medium, 0.2.3 | 1 | S0083 |
| Opus 5.5 medium, 0.1.0 | 1 | S0110 |

When this grading ran, no Opus 5.5 high review, and no Opus 5.5 review at any effort on 0.2.3, existed for any of these 20 papers. An Opus 5.5 high arm has since been run (`../../opus-high/`); it is not part of this grading. Fourteen papers were graded as two reviews, five as three, and S0083 as four.

## Fable 5.2 high against Sonnet 5.5 high, 20 papers [data]

Counted on the 256 issues that at least one of the two raised at Major or Critical.

| | Fable 5.2 high | Sonnet 5.5 high |
|---|---|---|
| Papers where the grader preferred it | 17 | 0 (3 ties) |
| Issues raised at Major or Critical | 230 | 211 |
| Raised issues that hold up | 228 (99%) | 209 (99%) |
| Raised issues the grader rates Minor | 35 (15%) | 38 (18%) |
| Real Major problems raised at Major or above | 194 of 197 (98%) | 172 of 197 (87%) |
| Real Major problems raised at any severity | 196 of 197 | 191 of 197 |
| Critical ratings given, and confirmed | 24, 11 | 20, 12 |
| Problems the grader rates Critical, caught at Major or above | 14 of 14 | 13 of 14 |

- **Preference [calculation]:** 17 to 0 with 3 ties gives an exact sign test p = 1.5e-5.
- **Recall [calculation]:** 25 real problems were raised at Major only by Fable 5.2 high and 3 only by Sonnet 5.5 high. Issues within a paper are not independent, so the paper-level test is the safer one: Fable 5.2 high had the higher recall on 13 papers, the lower on 1 and the same on 6 (sign test p = 0.002).
- **Where the recall gap comes from [data]:** of the 25 problems Sonnet 5.5 high did not raise at Major, it had extracted 19 and rated them Minor or Supported; 6 were absent from its review. Of Fable 5.2 high's 3, 2 were rated low and 1 was absent.
- **Severity against the grader [data]:** on the issues each review covered, Fable 5.2 high matched the grader's severity on 200 of 253 and Sonnet 5.5 high on 181 of 247. Both rated higher than the grader about equally often (48 and 46). The difference is under-rating: 5 for Fable 5.2 high, 20 for Sonnet 5.5 high.
- **Accuracy is at ceiling and so uninformative [data]:** the grader judged none of the 256 issues not valid (234 valid, 18 overstated, 2 partly valid, 2 undeterminable without the supplement). The two earlier gradings in this run found the same (63 of 64 and 57 of 57 held up).

## Paper by paper

FH Fable 5.2 high, SH Sonnet 5.5 high, SM Sonnet 5.5 medium, FM Fable 5.2 medium, O01 Opus 5.5 medium on v0.1. "Recall" is real Major problems raised at Major or above.

| Row | arXiv | Grader's ranking, best first | FH raised / held up | FH recall | SH raised / held up | SH recall |
|---|---|---|---|---|---|---|
| S0083 | 2609.10500v1 | FH > SH = FM > SM | 18 / 18 | 16/17 | 16 / 16 | 15/17 |
| S0145 | 2609.31545v1 | FH = SM > SH | 12 / 11 | 9/9 | 12 / 11 | 8/9 |
| S0048 | 2609.11203v2 | FH > SH = SM | 14 / 14 | 11/11 | 12 / 12 | 9/11 |
| S0052 | 2609.27101v1 | FH = SH > SM | 8 / 8 | 7/7 | 7 / 7 | 7/7 |
| S0102 | 2610.12726v1 | FH > SH > SM | 17 / 17 | 16/16 | 15 / 15 | 14/16 |
| S0078 | 2609.30047v1 | FH > SH | 10 / 10 | 10/10 | 9 / 9 | 8/10 |
| S0090 | 2609.16577v1 | FH = SH | 8 / 8 | 6/6 | 7 / 7 | 6/6 |
| S0051 | 2609.24803v2 | FH > SH | 12 / 12 | 10/10 | 10 / 10 | 9/10 |
| S0087 | 2609.12351v1 | FH > SH | 17 / 16 | 10/10 | 14 / 13 | 8/10 |
| S0110 | 2610.39523v1 | FH > SH = O01 | 9 / 9 | 8/9 | 10 / 10 | 9/9 |
| S0116 | 2611.04649v1 | FH > SH | 14 / 14 | 12/12 | 13 / 13 | 11/12 |
| S0021 | 2609.08734v1 | FH > SH | 14 / 14 | 13/13 | 10 / 10 | 7/13 |
| S0122 | 2609.11992v1 | FH > SH | 11 / 11 | 11/11 | 12 / 12 | 10/11 |
| S0035 | 2611.30748v1 | FH > SH | 13 / 13 | 9/9 | 12 / 12 | 7/9 |
| S0106 | 2609.22376v1 | FH = SH | 6 / 6 | 5/6 | 7 / 7 | 5/6 |
| S0059 | 2610.34292v1 | FH > SH | 6 / 6 | 5/5 | 7 / 7 | 4/5 |
| S0054 | 2609.12626v1 | FH > SH | 9 / 9 | 8/8 | 7 / 7 | 7/8 |
| S0091 | 2609.37516v1 | FH > SH | 10 / 10 | 10/10 | 11 / 11 | 10/10 |
| S0124 | 2610.33595v2 | FH > SH | 9 / 9 | 7/7 | 9 / 9 | 7/7 |
| S0071 | 2611.13363v1 | FH > SH | 13 / 13 | 11/11 | 11 / 11 | 11/11 |
## The smaller comparisons

**Three arms on the five worst papers [data].** Recall: Fable 5.2 high 59 of 60, Sonnet 5.5 high 53 of 60, Sonnet 5.5 medium 50 of 60. Raised issues the grader rates Minor: 9, 8 and 2. Fable 5.2 high was preferred to Sonnet 5.5 medium on 4 papers and tied on 1; 10 real problems were raised at Major only by Fable 5.2 high and 1 only by Sonnet 5.5 medium (p = 0.01). Sonnet 5.5 medium is the best calibrated of the three and the least complete.

**Four arms on S0083 [data, one paper].** Fable 5.2 high, then Sonnet 5.5 high and Fable 5.2 medium tied, then Sonnet 5.5 medium. Recall of 17 real problems: 16, 15, 15 and 14.

**The v0.1 review on S0110 [data, one paper].** Fable 5.2 high, then Sonnet 5.5 high and Opus 5.5 medium v0.1 tied. Fable 5.2 high was preferred although it raised 8 of the 9 real problems and Sonnet 5.5 high raised all 9. One paper on an older method version is an anecdote.

## Opus 5.5 high regrade [data, `opus-regrade/`]

Same bundles, same brief, same checker, one Opus 5.5 high-effort grader per paper. Every grader log records `claude-opus-5-5` as the model. The Opus 5.5 high graders split issues more finely (281 in all against 258), so counts are not identical between the gradings.

| Fable 5.2 high against Sonnet 5.5 high, 20 papers | Fable 5.2 high grader | Opus 5.5 high grader |
|---|---|---|
| Preferred FH / SH / tied | 17 / 0 / 3 (p = 1.5e-5) | 18 / 0 / 2 (p = 7.6e-6) |
| FH: raised, hold up, over-rated | 230, 228, 35 (15%) | 248, 247, 63 (25%) |
| SH: raised, hold up, over-rated | 211, 209, 38 (18%) | 221, 220, 58 (26%) |
| Recall FH | 194 of 197 (98%) | 185 of 187 (99%) |
| Recall SH | 172 of 197 (87%) | 163 of 187 (87%) |
| Real problems only FH raised / only SH raised | 25 / 3 (p = 2.7e-5) | 24 / 2 (p = 1.0e-5) |
| of those, absent from the other review | 6 / 1 | 5 / 0 |
| Critical given and confirmed, FH | 24, 11 | 24, 13 |
| Critical given and confirmed, SH | 20, 12 | 21, 14 |
| True Critical caught, FH / SH | 14 of 14 / 13 of 14 | 18 of 18 / 17 of 18 |
| Per-paper recall: FH higher / lower / equal | 13 / 1 / 6 | 16 / 0 / 4 |
| Severity against the grader, FH: same / higher / lower | 200 / 48 / 4 | 192 / 74 / 7 |
| Severity against the grader, SH: same / higher / lower | 180 / 46 / 20 | 179 / 65 / 18 |
| Issues judged not valid | 0 | 0 |

The severity rows count every issue a review included and the grader gave a severity for. They were recomputed for both graders with one script and differ by one from the figures quoted earlier in this report.

**Agreement between the graders.** Same FH-against-SH verdict on 17 of 20 papers. The three differences are all "FH" against "tie": S0052 and S0106 tie under the Fable 5.2 high grader and go to FH under Opus 5.5 high; S0110 goes to FH under Fable 5.2 high and ties under Opus 5.5 high. Real problems per paper: 5 to 17 (mean 9.85) under Fable 5.2 high, 5 to 15 (mean 9.35) under Opus 5.5 high, rank correlation 0.93. At least one Critical problem in 10 papers under Fable 5.2 high and 11 under Opus 5.5 high, 10 in common.

**What differs.** The Opus 5.5 high grader is stricter on severity: it rates about a quarter of each reviewer's Major calls as Minor. It does this to both reviewers equally. The asymmetry that drives the preference is the same under both graders: Sonnet 5.5 high rates real problems too low between two and a half and five times as often as Fable 5.2 high (20 against 4, and 18 against 7).

**Smaller arms under the Opus 5.5 high grader.**
- Five worst, three arms: recall FH 57 of 57, SH 50 of 57, SM 47 of 57; over-rated 16, 12 and 6. FH against SM: preferred 4, tied 1 (S0145 again). Rankings match the Fable 5.2 high grader's on four of five papers and differ on S0052 (FH = SH > SM under Fable 5.2 high, FH > SH > SM under Opus 5.5 high).
- S0083, four arms: FH first, SH and FM tied, SM last, the same order as under the Fable 5.2 high grader. Recall of 15 real problems: 15, 13, 13 and 13.
- S0110 with the v0.1 review: Opus 5.5 medium v0.1 first, then SH and FH tied. Under the Fable 5.2 high grader FH was first and the other two tied. Each grader put its own model's review first. One paper cannot establish a bias, but this is the pattern self-preference would produce, and it is the only place in this data where the Opus 5.5 high grader had a review by its own model in front of it.
- Sonnet 5.5 high against Sonnet 5.5 medium on the five worst: high preferred on 3, medium on 1, tied on 1, the same tally as the Fable 5.2 high grader.

**Sonnet 5.5 medium's recall.** 83% here under the Fable 5.2 high grader and 82% under Opus 5.5 high, against 90% in the earlier high-against-medium grading (`../../medium-effort/grading/`, grader Fable 5.2 at medium effort). The three figures come from different graders and grader runs over different issue sets (here the set includes issues only Fable 5.2 high raised), so they are not comparable. Sonnet 5.5 high's recall on the same five papers is 95% in that grading and 88% in this one, while the high-minus-medium gap is 5 points in both: absolute levels move by about 7 points between gradings, differences between arms within a grading are steadier. The earlier grader ran at medium effort and this one at high, so the 7 points mix run-to-run variation with grader effort.

**Scope of this control.** Opus 5.5 high is independent of both arms only in the Fable 5.2 high against Sonnet 5.5 high comparison. For any comparison that includes a review written by Opus 5.5 at any effort (the medium review on S0110 here, or the later Opus 5.5 high arm in `../../opus-high/`) it is a same-model grader and has the problem this regrade was run to remove.

**Blinding.** `scripts/audit_blinding.py` over the 20 Opus 5.5 high grader logs flagged nine calls in seven graders. Seven were a grader reading its own oversized command output (checked: each file holds that grader's own bundle listing or paper text, with no model or effort names). Two were one grader (2610.12726) writing a helper script one folder above its own and then moving it into its work folder; it read nothing there.

## How far to trust it

1. **Same-model grader [tested by the Opus 5.5 high regrade above; what follows describes the first grading].** Model judges tend to recognise and favour their own output ([Panickssery et al., arXiv:2404.13076](https://arxiv.org/abs/2404.13076)). Here the grader's severity scale is, by construction, Fable 5.2 high's own. The two earlier gradings in this run did not have this problem, because no review they compared was written by the grader's model.
   - *For a real difference:* 6 real problems were absent from the Sonnet 5.5 high review against 1 from Fable 5.2 high, which is detection and not severity. Several graders reported verifying a Fable 5.2 high-only finding against the figures (for example the identical ON branches across three panels in S0035, and the in-plane against through-plane ZT mismatch in S0021).
   - *For grader affinity:* 19 of the 25 are severity disagreements on problems Sonnet 5.5 high had already seen, and over-rating is equal between the arms.
   - *Not separable with this data.* The detection gap of 6 to 1 on its own gives p = 0.13.
2. **Grader repeatability [data].** The five worst papers were graded before for Sonnet 5.5 high against Sonnet 5.5 medium (`../../medium-effort/grading/`), by Fable 5.2 at medium effort. That is the same grader model at a lower effort, so this is not an exact repeat. The verdict on that pair matched on 3 of 5 papers here (earlier: high on 4, tie on 1; now: high on 3, medium on 1, tie on 1). Single-paper verdicts are noisy. Noise of that size does not produce 17 to 0.
3. **Blinding held [data].** Bundles carried claim-level fields only, labels were shuffled per paper, and the key sat in a folder the graders were never pointed at. `scripts/audit_blinding.py` over all 20 grader logs found no call outside the grader's own folder; the one flagged call was a grader reading its own oversized command output.
4. **Label position [data].** Fable 5.2 high was label A on 10 papers, B on 8 and C on 2. The top-ranked label was A on 8, B on 7 and C on 1, with 4 ties.
5. **Supplement access differs between arms [data, each review's `run.json`].** Sonnet 5.5 high had the supplement on four papers where Fable 5.2 high did not (S0083, S0052, S0021, S0122), and the reverse on S0124. The confound runs against Fable 5.2 high. The grader never had the supplement.
6. **Claim lists only.** Graders saw each claim's verdict, severity and one-line summary, not the scrutiny or synthesis text.
7. **Selection.** These are the 20 papers Sonnet 5.5 high scored worst, as described in `../README.md`.

## What would overturn it

A grader of a different model, given the same 20 bundles, preferring Sonnet 5.5 high or splitting about evenly would show the 17 to 0 is grader affinity. The same grader agreeing on roughly 14 or more papers would show it is not.

**Outcome:** the Opus 5.5 high grader preferred Fable 5.2 high on 18. The test was passed. What remains open is whether graders from one model family share a severity scale; a human referee or a grader from another family ranking the two reviews on a subset would test that, and a preference for Sonnet 5.5 high or an even split would overturn the result.

## Cost [data]

About $53 for the 20 graders and the orchestration, from the session's usage record ($20.51 before the first grader, $73.14 after the last).

The Opus 5.5 high regrade cost at most about $29: the session's usage went from $77.12 to $106.61 over a period that also included other work.

## Files

- `grader_brief.md`: the brief, with placeholders for the number of reviews.
- `scripts/build.py`: builds the blinded bundles and the key. `scripts/make_prompts.py`: fills the brief per paper.
- `scripts/check_grade.py`: the output check each grader ran. `scripts/audit_blinding.py`: the audit of grader logs.
- `scripts/score.py`: unblinds and scores; writes `scores.json`.
- `grades/<arxiv_id>.json`: the 20 grades, labels still blind. `key.json`: label to arm, per paper. Arm names there and in `scores.json` are short forms: `fable-high` is `claude-fable-5-2` at high effort, `fable-medium` the same model at medium, `sonnet-high` and `sonnet-medium` are `claude-sonnet-5-5` at high and medium, and `opus-medium-v0.1.0` is `claude-opus-5-5` at medium effort on method 0.1.0.
- `opus-regrade/grades/<arxiv_id>.json`, `opus-regrade/scores.json`: the Opus 5.5 high grades of the same bundles, and their scores from the same `score.py`.
