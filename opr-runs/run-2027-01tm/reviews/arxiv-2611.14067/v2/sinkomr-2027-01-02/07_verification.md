# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). Records looked up with `verify_citations.py` (10 matches); each quotation in `citations.json` was found in the downloaded source text; the passages behind the statements the review attaches to C-001 to C-006 were read again by search. Versions read are in the `citations.json` notes. A journal reference for the paper's [17] given from recall in the Phase 1 file was deleted.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1 | Rxy ≈0.48, 0.26, 0.19 h/e² at base, 0.8, 1.0 K | same | Fig. 4C re-read | yes |
| D-03 | 54 %, 3 %, 15 % | 54, 3, 15 % | 0.26/0.48; 0.1/3.5; 0.04/0.26 | yes |
| D-03 | ordinary Hall ≈17 Ω ≈7e-4 h/e² | 17 Ω, 6.7e-4 | 0.05/(1.8e16×1.6e-19); /25813 | yes |
| C-04, I-3 | noise ridge 21 nA to 8.5 nA at 0.8 K | 20.7 to 9.0 nA | brightest colour per row of Fig. 4B | yes within ±1 nA; now written "about 9 nA" |
| C-04 | 0.26 mV, ≈3 K, ≈5 pW at 20 nA | 0.258 mV, 3.0 K, 5.2 pW | I h/2e²; eV/k; I² h/2e² | yes |
| C-07, I-3 | 14 nA spot at ν≈-2.38, D≈0.056, resistive, mixed Rxy | same | Fig. S8A against Fig. 1G-H | yes |
| B-03, I-5 | n_M = 0.716e12; 0.05 in ν | 0.716e12; 0.049 | 2/(√3 (12.7 nm)²); 2.5×(0.73/0.716-1) | yes; direction of the shift added |
| B-03 | C = 2 Rxy ≥0.47 for ν -2.54 to -2.50; C = -1 plateau -2.36 to -2.32 | about -2.55 to -2.49; about -2.38 to -2.32 | Fig. 1H colour reading | yes within ±0.02 |
| B-01, I-5 | C = -2 reads -0.35 to -0.45, Rxx 0.05-0.07 up to 0.17 | -0.46 to -0.50, Rxx 0.01-0.04 | Fig. 1G-H at ν -2.43 to -2.40, D 76-82 mV/nm, the tail of the label arrow | **no**: the earlier box took in the surroundings |
| C-06 | guides at 17 and 13-15 nA | same | Fig. 3B-C | yes |
| C-05 | field 3.5 times coercive | 3.6 | 0.25/0.07 | yes |

## 3. Quotations

All 34 claim texts match the paper's text exactly (`build_claims.py --paper`). Quoted sentences in the blocks of Critical and Major findings match their claim texts.

## 4. Consistency

Verdicts, severities and confidences agreed between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | "Parental" means charge order already exists where the Chern insulator forms on cooling; unquantized Hall signal is not a Chern insulator, and at ±50 mT may be field-induced | partly | answered with evidence; wording on "time-reversal-broken" signal limited; verdict, severity, confidence kept | — |
| D-04 | A threshold above breakdown shows the noisy object is more robust | partly | answered with evidence | — |
| A-05 | Fig. 3A excludes magnetic domains, and hysteresis tracks the noise | no | answered with evidence | — |
| B-01 | Fig. 1G-H show nearly quantized values for all three labels; a loop for C = -2 is only a further check | no | verdict raised to Supported, severity Major removed | Fig. 1G-H (p. 13): Rxy -0.46 to -0.50 with Rxx ≤0.04 in the C = -2 region |
| B-03 | Three Chern numbers at three fillings would need three commensurate orders | no | answered with evidence; severity kept | — |
| C-04 | Telegraph noise is not thermal noise, and is confined to one region | partly | answered with evidence | — |
| C-07 | Noise fills quantized regions, guides are flat across the boundaries; the 14 nA spot is where dissipation is largest | no | answered with evidence | — |
| C-09 | Wording is hedged; imaging left to future work | no | answered with evidence | — |
| E-01 | Only "evidence" is claimed; imaging called for | no | answered with evidence | — |
| E-05 | The distinction from extended QAH states rests on the absent integer parent, whatever their topology | no | verdict Unsupported to Partially Supported; severity Major to Minor | Abstract and p. 7, absence of integer-filling Chern states (B-05): the distinction stands with the sentence hedged |
| E-06 | A side remark, with the twist-angle role left open | no | severity Major to Minor; verdict kept | p. 8, "Future studies are required to further understand the twist-angle dependence and the moiré effect": no headline claim uses the sentence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C = -2 values read over too large a region | B-01 rewritten; I-5 narrowed to B-03; strengths, appendix, section 9 updated | 00, group_B, 06 | B-01 | yes: Partially Supported/Major to Supported |
| 2 | E-05 verdict and severity stronger than its effect | narrower form named; moved to section 4 | group_E, 06 | E-05 | yes: Unsupported/Major to Partially Supported/Minor |
| 3 | E-06 rated Major for a side remark | moved to section 4 | group_E, 06 | E-06 | severity only: Major to Minor |
| 4 | Hall signal at 0.8 K called time-reversal-broken response without a loop | limit stated | group_D, 06 | D-03 | no |
| 5 | Calibration ambiguity given without its direction | added | group_B, 06 | B-03 | no |
| 6 | C-003 described without saying its fluctuators and transition are in a charge-density-wave material; the point is "without sliding" | reworded | group_C, 06 | C-09 | no |
| 7 | Fig. 3C guide rise not mentioned; authors' replies missing from blocks | added | groups A, C, D, E | A-05, C-04, C-07, C-09, D-03, D-04, E-01 | no |
| 8 | Citation verification marked partial although every source the review relies on is confirmed | set to all; unopened paper references listed in the limits | 06, run.json | none | no |
| 9 | Unverified journal reference for [17] | deleted | 01 | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none relied on. The paper's references [20], [22], [29], [34], [35] and its background references were not opened, and the review draws no conclusion about what they say.
