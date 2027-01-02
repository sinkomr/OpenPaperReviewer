# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Bartenev et al. [6], MRS Adv. 2023 | metadata | could not open | | kept as unverified; no verdict rests on it |
| C-007 | Thomsen et al., PRB 1986 | abstract | error | unsupported | B-01 re-sourced to C-004; B-02 to C-003, C-008; B-05 sentence now the reviewer's own, marked unchecked; B-07, C-01 and methods Topic 1 reworded to what the abstract says |

Valid: C-001, C-002, C-003, C-004, C-005, C-008 (6 sources). C-009 (the paper's [1]) was added for completeness, record only, unverified. The record lookup matched all 9 records; the title of C-005 was compared by hand (the record carries MathML).

Checked again in this phase: the quotations of C-001 and C-008 against cached full texts; C-003 (quotation, velocities 2456.77 and 1290.32 m/s, no 3100-3400 m/s value) against its cached full text; the abstracts of C-002, C-004, C-005 and C-007 against OpenAlex records. Hosts refused earlier were not retried.

## 2. Numbers

The digitization scripts were rerun. Calibration of panel (b) was checked against the axis ticks, and Table I evaluated on it follows the printed green curve, including the dip near 83 ps.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2 | rms 0.483 (R1+R2), 0.474 (R2) | same | residual on 696 points, 14-362 ps | yes |
| I-2 | 70-140 ps: 0.64 against 0.49 | 0.643, 0.493 | same | yes |
| Topic 3 | table of window residuals | same | same; panel (a) gives the same ordering | yes |
| I-2, B-03 | refit 0.35; 28.6 ± 1.5 GHz; tg,2 44 ± 5 ps | 0.351; 28.58 ± 1.48; 43.8 ± 5.4 | Levenberg-Marquardt, 14 parameters | yes, but not the lowest minimum (0.348); see corrections |
| B-01, C-02, Topic 3 | f2 = 8.18 or 8.20 GHz | 8.19 | 0.05149 rad/ps / 2π | no, corrected |
| B-04 | refit mode-2 width "considerably larger than 162 ps" | 161.7 ps | half-maximum points 43.3 and 205.0 ps of the refit L2 | no, corrected |
| B-02 | spectral peak 29 GHz (14-120 ps); surrogate p < 0.01 and about 0.16 | 29.0; 0.0005 and 0.16 | rerun | yes |
| B-05 | 30-36 GHz 0.46-0.49, later about 0.2 | 0.458, 0.494; 0.21, 0.24, 0.20 | rerun | yes |
| Topic 3 | two damped sinusoids 0.455 | 0.455 | rerun | yes |
| D-01 | 2640 m/s; 1320 m/s half-wave | 2640; 1320 | 4 × 80 nm / 121.2 ps | yes |
| I-3, C-03 | modes 8.25, 24.8, 41 GHz | same | odd multiples of 8.24 | yes |
| D-02 | 15-22 % below | 14.8-22.4 % | 1 - 2640/3100, 1 - 2640/3400 | yes |
| D-04 | LSAT 33-34 GHz | 32.5-34.0 | 2 × 2.0 × (6.5 to 6.8 km/s) / 800 nm | range corrected |
| Topic 4 | STO about 46 GHz | 45.8 | 43.6 × 840/800 | yes |

## 3. Quotations

All 21 claim texts were matched against `paper_raw.txt`: 17 exactly, 1 (D-02) as words only, 3 not (A-01, B-03, C-02). By hand, all four are verbatim: the extraction drops the hyphen in "single-crystal", "40-nm" and "logistic-function", and C-02 is split across a page break. Claim locations agree with the text; C-01 and C-02 quote wording that the abstract gives in shortened form.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json`. After the B-04 change all three were updated and `claims.json` rebuilt.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The wording is hedged ("suggesting", "consistent with") and rests on delayed onset plus shorter lifetime | no | answered with evidence; Critical kept | — |
| C-02 | "Suggest" claims no proof | no | answered with evidence; Critical kept | — |
| B-02 | Table I follows the early data well | yes, R1 helps at 14-70 ps and a feature is accepted | none | — |
| B-03 | The sentence only names the model used | no | answered in the block; Major kept, as the headline method on which the interpretation rests | — |
| B-04 | The widths are the FWHM of the fitted curves, and the conclusion drawn from them is visible in the traces | partly | severity lowered Major to Minor | Sec. III and Fig. 1(b): the fast feature disappears while the slow one persists (B-05), so "f1 is shorter-lived" stands as written; what is missing is an uncertainty and a caveat on the mode-1 value |
| B-06 | The refit also delays the slow mode, and no early 8 GHz swing is seen | partly | answered with evidence (two damped sinusoids without delay fit better than Table I); Major kept | — |
| C-03 | "Compatible with ... possibly" is speculation | yes, the paper's own boundary condition excludes 4 f2 | none | — |
| D-01 | A quarter-wave film mode is standard, with [4] cited | partly | answered with evidence (needs a much stiffer substrate; no impedances given) | — |
| D-02 | [3] and [5] are cited for the range | yes, neither could be checked | none | — |
| D-03 | "May be attributed" is hedged | yes, neither difference nor cause is shown | none | — |
| D-04 | 30 ps transit matches 1/f1 | yes, equivalent to f1 ≈ 4 f2 | period statement corrected | — |
| D-06 | Fig. 1(c) shows L2 rising near 50 ps, as 20 + 30 ps | partly: onset model dependent, transit time rests on the untested velocity | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 cited for statements its abstract does not make | re-sourced or reworded; status corrected | group_B, group_C, 05_methods, 01_checklist, citations.json, 06 | B-01, B-02, B-05, B-07, C-01 | no |
| 2 | Refit mode-2 width said to be much larger than the paper's | it is about 162 ps | group_B, 06 ("quoted widths" now "mode-1 width") | B-04 | severity Major to Minor (defence pass) |
| 3 | Synthesis gave the 28.6 GHz refit without saying it is not unique | other solutions, including one with no fast term and some unphysical, now stated | 06, 05_methods | B-02, B-03, B-06 | no |
| 4 | "A film resonance has period 2d/v or 4d/v, not d/v" is wrong for overtones | limited to the fundamental and the quarter-wave series | group_D | D-04 | no |
| 5 | f2 refit given as 8.18 and 8.20 GHz | 8.19 | group_B, group_C, 05_methods | B-01, C-02 | no |
| 6 | LSAT estimate range 33-34 GHz | 32.5-34 GHz | group_D | D-04 | no |
| 7 | Hedged wording of C-01, C-02 and other replies not addressed | added | group_B, group_C, group_D, 06 | B-03, B-06, C-01, C-02, D-01 | no |
| 8 | [1] mentioned without a citations entry | C-009 added | citations.json, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-007 for a statement its abstract does not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 ([6] as the source of Eq. (1); B-03 is judged on the paper's own data) and C-009 ([1], nothing rests on it). C-004 and C-005 are confirmed only for the sentences quoted from their abstracts; whether [3], [4] and the published [5] contain the velocity range and formula was not determined. LSAT constants, the expected rate of anharmonic decay and the frequency dependence of damping are the reviewer's unchecked knowledge; no Critical rating rests on them.
