# Blind grading of the Fable high-effort reviews against every earlier review of the same papers

Date: 2026-12-21. Papers: the 20 of `../tracker.tsv` with a finished Fable 5.2 high-effort review (OPR 0.2.3).
Grader: one Fable 5.2 high-effort sub-agent per paper, blind to which review came from which run.

## Answer

**The grader ranked the Fable high review above the Sonnet high review on 17 of 20 papers, tied on 3 and below on none.** By its judgement Fable high caught 194 of 197 real Major problems at Major or above, and Sonnet high caught 172.

**This does not yet show Fable high writes the better review**, because the grader is the same model at the same effort as one of the two reviewers. Most of the gap is severity agreement, not detection, which is where a same-model grader would side with its own output. A regrade of the same bundles by a different model is the control that would settle it; it has not been run.

This changes the reading of `../RESULTS.md`. That report found the two arms indistinguishable on issue counts, which still holds as a count. Counts did not show what this grading suggests: that the two arms rate the same problems differently.

## What was compared [data, from each review's `run.json`]

| Earlier review | Papers | Rows |
|---|---|---|
| Sonnet 5.5 high, 0.2.3 | 20 | all (the `reviews` branch and the per-row branches hold identical copies) |
| Sonnet 5.5 medium, 0.2.3 | 5 | S0083, S0145, S0048, S0052, S0102 |
| Fable 5.2 medium, 0.2.3 | 1 | S0083 |
| Opus 5.5 medium, 0.1.0 | 1 | S0110 |

No Opus high review, and no Opus review on 0.2.3, exists for any of these 20 papers. Fourteen papers were graded as two reviews, five as three, and S0083 as four.

## Fable high against Sonnet high, 20 papers [data]

Counted on the 256 issues that at least one of the two raised at Major or Critical.

| | Fable high | Sonnet high |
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
- **Recall [calculation]:** 25 real problems were raised at Major only by Fable high and 3 only by Sonnet high. Issues within a paper are not independent, so the paper-level test is the safer one: Fable high had the higher recall on 13 papers, the lower on 1 and the same on 6 (sign test p = 0.002).
- **Where the recall gap comes from [data]:** of the 25 problems Sonnet high did not raise at Major, it had extracted 19 and rated them Minor or Supported; 6 were absent from its review. Of Fable high's 3, 2 were rated low and 1 was absent.
- **Severity against the grader [data]:** on the issues each review covered, Fable high matched the grader's severity on 200 of 253 and Sonnet high on 181 of 247. Both rated higher than the grader about equally often (48 and 46). The difference is under-rating: 5 for Fable high, 20 for Sonnet high.
- **Accuracy is at ceiling and so uninformative [data]:** the grader judged none of the 256 issues not valid (234 valid, 18 overstated, 2 partly valid, 2 undeterminable without the supplement). The two earlier gradings in this run found the same (63 of 64 and 57 of 57 held up).

## Paper by paper

FH Fable high, SH Sonnet high, SM Sonnet medium, FM Fable medium, O01 Opus medium on v0.1. "Recall" is real Major problems raised at Major or above.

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

**Three arms on the five worst papers [data].** Recall: Fable high 59 of 60, Sonnet high 53 of 60, Sonnet medium 50 of 60. Raised issues the grader rates Minor: 9, 8 and 2. Fable high was preferred to Sonnet medium on 4 papers and tied on 1; 10 real problems were raised at Major only by Fable high and 1 only by Sonnet medium (p = 0.01). Sonnet medium is the best calibrated of the three and the least complete.

**Four arms on S0083 [data, one paper].** Fable high, then Sonnet high and Fable medium tied, then Sonnet medium. Recall of 17 real problems: 16, 15, 15 and 14.

**The v0.1 review on S0110 [data, one paper].** Fable high, then Sonnet high and Opus medium v0.1 tied. Fable high was preferred although it raised 8 of the 9 real problems and Sonnet high raised all 9. One paper on an older method version is an anecdote.

## How far to trust it

1. **Same-model grader [the main limit].** Model judges tend to recognise and favour their own output ([Panickssery et al., arXiv:2404.13076](https://arxiv.org/abs/2404.13076)). Here the grader's severity scale is, by construction, Fable high's own. The two earlier gradings in this run did not have this problem, because no review they compared was written by the grader's model.
   - *For a real difference:* 6 real problems were absent from the Sonnet high review against 1 from Fable high, which is detection and not severity. Several graders reported verifying a Fable-only finding against the figures (for example the identical ON branches across three panels in S0035, and the in-plane against through-plane ZT mismatch in S0021).
   - *For grader affinity:* 19 of the 25 are severity disagreements on problems Sonnet high had already seen, and over-rating is equal between the arms.
   - *Not separable with this data.* The detection gap of 6 to 1 on its own gives p = 0.13.
2. **Grader repeatability [data].** The five worst papers were graded before for Sonnet high against Sonnet medium (`../../medium-effort/grading/`). The verdict on that pair matched on 3 of 5 papers here (earlier: high on 4, tie on 1; now: high on 3, medium on 1, tie on 1). Single-paper verdicts are noisy. Noise of that size does not produce 17 to 0.
3. **Blinding held [data].** Bundles carried claim-level fields only, labels were shuffled per paper, and the key sat in a folder the graders were never pointed at. `scripts/audit_blinding.py` over all 20 grader logs found no call outside the grader's own folder; the one flagged call was a grader reading its own oversized command output.
4. **Label position [data].** Fable high was label A on 10 papers, B on 8 and C on 2. The top-ranked label was A on 8, B on 7 and C on 1, with 4 ties.
5. **Supplement access differs between arms [data, each review's `run.json`].** Sonnet high had the supplement on four papers where Fable high did not (S0083, S0052, S0021, S0122), and the reverse on S0124. The confound runs against Fable high. The grader never had the supplement.
6. **Claim lists only.** Graders saw each claim's verdict, severity and one-line summary, not the scrutiny or synthesis text.
7. **Selection.** These are the 20 papers Sonnet high scored worst, as described in `../README.md`.

## What would overturn it

A grader of a different model, given the same 20 bundles, preferring Sonnet high or splitting about evenly would show the 17 to 0 is grader affinity. The same grader agreeing on roughly 14 or more papers would show it is not.

## Cost [data]

About $53 for the 20 graders and the orchestration, from the session's usage record ($20.51 before the first grader, $73.14 after the last).

## Files

- `grader_brief.md`: the brief, with placeholders for the number of reviews.
- `scripts/build.py`: builds the blinded bundles and the key. `scripts/make_prompts.py`: fills the brief per paper.
- `scripts/check_grade.py`: the output check each grader ran. `scripts/audit_blinding.py`: the audit of grader logs.
- `scripts/score.py`: unblinds and scores; writes `scores.json`.
- `grades/<arxiv_id>.json`: the 20 grades, labels still blind. `key.json`: label to arm, per paper.
