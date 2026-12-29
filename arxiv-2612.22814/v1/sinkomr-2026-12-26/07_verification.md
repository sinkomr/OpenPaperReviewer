# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open among those a finding rests on. Two background sources, already marked unverified, could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Steck, Rubidium 87 D line data | none | could not open | — | kept as unverified; α recomputed from Breit–Rabi |
| C-010 | Ridley and Rodgers 2024 | metadata | could not open | — | kept as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). The record lookup matched 9 records; C-008 has no identifier. Quotations of C-002 to C-005 were matched mechanically in the downloaded preprints; C-001 and C-007 were checked by eye (column layout and inline mathematics defeat the match); C-006 and C-009 were matched against the OpenAlex abstracts. Refs. 4, 6, 38, 40 and 45 of the paper were also looked up; all match, and the corrections on refs. 4 and 38 are as reported.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-03, I-1 | sites-1,3,5 midpoint departure near −1 mrad | two optima, +50 and −1 mrad | likelihood refit, 600 starts, 2 % floor: log-likelihood 172.5 (+50, 7 % of starts) and 171.4 (−1); 1 % floor: −9 (173.9), +55 (173.6); 3 % floor: +38, −3 | no; corrected |
| D-01, D-02, I-1 | bootstrap widths 85 and 44 mrad | 90 and 42 mrad | 1000 paired resamples, 8 starts each | no; corrected (paper: 90 and 43) |
| D-01, I-1 | expected standard-error ratio 1.0 to 1.6, below the 2 observed | true-spread ratio 2.3 (uniform phases), 1.3 (record phases) | the earlier simulation used unweighted least squares; redone with the paper's likelihood | no; corrected |
| D-03 | residuals 23, 92, 66 mrad; fitted 77 | same magnitudes; 78 | refit of Fig. 4b points | yes |
| C-07 | 1.7σ from zero; Σ(value/error)² ≈ 3.8; 1.4 error bars | 1.69; 3.81; 1.36 | 0.150/0.089; four terms; 0.121/0.089; values confirmed from the vector paths of Fig. 3d | yes |
| C-09 | model 0, 0.033, 0.065, 0.095, 0.121; β² law 0, 0.019, 0.045, 0.079, 0.121 | 0, 0.034, 0.065, 0.094, 0.121; same | vector vertices; k(β² − 1.44²) | yes |
| A-04 | about 11 peaks; neighbouring arms about 5 pixels apart; about 21 ms | as stated | embedded raster enlarged; 0.25 mm / 11.8 mm/s | yes |
| E-01 | observed 169.5; shuffled maximum 159.9; p ≈ 0.002 | 169.5; 159.7; 0.002 | 500 shuffles, 20 starts each | yes |
| A-07 | −287.57 Hz/G² | −287.57 | Breit–Rabi, second order | yes |
| C-01 | uniform-gradient slope 1.59 rad/mm, ratio 0.90 | 1.59; 0.90 | Keff T² · 2h\|α\|G²/m | yes |
| D-06 | 2.32 against 2.48 rad/mm | 2.33; 2.47 | (18.36/4.32)² × 0.09 × 1.59 × 0.90; sum of refit steps | yes |
| E-05 | about 8 µGal | 8.5 | 0.12 rad × √(30/1838) / 1.81 × 10⁵ | yes |

## 3. Quotations

All 35 claim texts were matched mechanically: 34 exactly and one (A-07) as words only; its number and units were checked by hand against p. 11 and agree. Other quotations from the paper in the phase files (18 characters or more) were matched mechanically and all were found.

## 4. Consistency

`build_claims.py` found no difference between the scrutiny blocks and `claims.json`. All 35 rows of the synthesis table (Appendix A) were compared mechanically with `claims.json`; no difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | The claim is qualitative; the gain reproduces on the same shots; the text limits it to "operating conditions" (p. 7) and discusses its dependence (p. 9) | partly; the review wrongly said the discussion gave no condition, and its simulation argument was wrong | answered again with corrected evidence; verdict and severity retained | — . The conditions are stated, but the supplied evidence is still one record at one of four settings, and it relies on a detection that is not described. This is a closer call than before the correction |
| A-04 (Major) | Methods state site-specific regions; fringe fits have small residuals | yes, A-04 | none | — |
| C-07 (Major) | The value and its error are printed, and the text claims only agreement within uncertainty | yes, C-07 and I-2 | none: printing the error does not state that no change also fits, and the Discussion (p. 8) calls it a test | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The sites-1,3,5 midpoint departure was given as about −1 mrad. It came from a local optimum that 20 random starts did not leave | both optima reported, with their dependence on the noise floor | group_D, 05_methods, 06_synthesis | D-01, D-03 | no |
| 2 | The simulation of the five-site gain used unweighted least squares, not the paper's likelihood, and concluded that the observed ratio was above expectation | redone; the observed ratio is not unusual | group_D, 05_methods, 06_synthesis | D-01, D-04 | no |
| 3 | Bootstrap widths 85 and 44 mrad were fitted from a single start | 90 and 42 mrad | group_D, 05_methods, 06_synthesis | D-01, D-02 | no |
| 4 | The review said the discussion states no condition on the gain | p. 9 cited | group_D, 06_synthesis | D-01 | no |
| 5 | The Fig. 4a image was called a single-shot image, which the paper does not say | "figure image" | 06_synthesis | A-04 | no |
| 6 | Refs. 6, 40 and 45 were reported as unchecked for lack of a DOI; they have DOIs | looked up; 44 entries match | 01_checklist_and_references, 06_synthesis | — | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the superseded values.

The checks for this phase were run in a scratch folder that is not part of the review.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Steck data sheet), cited for α in A-07, whose value was recomputed independently; C-010 (Ridley and Rodgers), a background reference for ellipse-fit bias, on which no verdict rests.
