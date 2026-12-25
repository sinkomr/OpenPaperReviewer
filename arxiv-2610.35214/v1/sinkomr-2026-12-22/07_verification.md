# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 6 match; C-006 has no identifier. Recorded quotations of C-001 to C-005 were found in the fetched texts, and the passages behind the Major findings (C-001, C-002) were re-read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Brainard, NASA TN D-5141 | none | could not open | — | stays unverified; D-01 is Cannot Evaluate |
| C-007 | Androulidakis and Galiotis 2020 | metadata | could not open | — | stays unverified; B-13 rests on the paper |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources).

## 2. Numbers

Points were re-digitized from the embedded figure images.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | −0.01382, ω0 417.95 | −0.01384, 417.97 | line through 20 bare points | yes |
| B-03, B-06 | −0.01214; −0.01213 | −0.01216; −0.01214 | lines through T ≥ 150 K; ≥ 298 K | yes |
| B-01 | residuals +0.32, −0.48, +0.58; rms 0.27→0.14; slopes −0.0167 to −0.0109 | same within 0.01 | linear and quadratic fits | yes |
| B-05 | −0.0140; −0.0123, −0.0118 | −0.01403; −0.01237, −0.01189 | windowed fits | yes |
| B-07 | 85 K, 240 K | 87 K, 239 K; 0 K anchor 123 and 140 K | 1000−298−0.0121×702/0.0138; 1000−(417.95−407.45)/0.0138; (419.55−407.45)/0.0138; (417.95−404.15)/0.0121 | yes; the 0 K case had been set aside |
| C-02, C-08 | −9, +13, −14, +22 meV | about −5 to −8 (overlapping markers), +14, −14, +22 | E0(point) − Eq. (2); ÷ 0.374 meV/K | yes, within reading |
| C-04 | α 3.9σ, Θ 2.8σ; 14 and 7 meV | 3.9, 2.75; 13.6, 6.8 | Eq. (2) with both sets | yes |
| C-10 | ±12–15 meV ≈ ±90–120 K | ±93–115 K | error bars ÷ 0.129 | yes |
| C-16 | 0.063 meV/K at 80 K | 0.0633 | derivative of Eq. (2) | yes |
| C-17 | rms 0.30 cm−1 (~25 K); 0.85 cm−1 at 1073 K | 0.298 (25 K); 0.85 | points ≥ 900 K | yes |
| E-03 | 0.005 meV (0–20 K), 0.08 meV (40 K) | 0.0050, 0.082 | Eq. (2) | yes |

## 3. Quotations

All 50 claim texts were matched by `build_claims.py`: 46 exact, 2 as words only (C-07, C-16; numbers checked by hand), 2 not found by the script (B-01, a line-break hyphen; C-01, the neutral-exciton symbol). Both were checked by hand and are verbatim. Short quotations in the Major blocks were checked against the text.

## 4. Consistency

`claims.json` was built from the registry and blocks. After repairs, verdicts, severities and confidences agree between blocks, Appendix A and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The Methods state both powers; the sentence is a slip | no | severity lowered (Major→Minor) | Methods p. 2 gives 1 mW and ≲10 µW; Abstract and Conclusion do not rest on simultaneity, so they stand |
| B-01 | Ranges are given in parentheses; departures are small (0.4 cm−1) | yes (B-01, B-09) | none; p. 8 still says either calibration is linear from 100 K | — |
| B-05 | Same platform and procedure | yes | none; the Introduction's aim on encapsulation is narrowed | — |
| B-07 | 12% is a slope-only figure, anchored at the Eq. (1) intercept | no | verdict Contradicted→Partially Supported; severity Major→Minor | p. 8 ("slope is a differential quantity") with Eq. (1): 123 K follows for a 0 K anchor; B-08 holds at any value |
| C-02 | Abstract says "well described"; R2 and RMSE are stated | no | none: the claim says "excellently", and the rubric requires Major for a narrowed headline claim | — |
| C-06 | Calibration is stated to be sample-specific | partly | answered in the block: no out-of-sample or post-anneal test | — |
| C-08 | It is defined as RMSE/α | yes | none | — |
| C-10 | It is stated as an rms residual | yes | none | — |
| C-16 | Called "statistical" | no | severity lowered (Major→Minor) | p. 9; the quoted accuracy (21 K, p. 7 and Conclusion) does not rest on it |
| C-17 | Stated to be converted fit uncertainties | partly | severity lowered (Major→Minor) | p. 9; neither Abstract nor Conclusion uses it, and the point made with it stands |
| D-02 | Both signals are measured at 1273 K | yes | answered with the paper's own p. 2 statement on defects | — |
| D-03 | The Conclusion leaves the extent of the extension open | yes | none; it still asserts an extension from one flake of each | — |
| E-01 | [7] is cited and used the data as a tool | partly | answered in the block | — |
| E-03 | The paper states the low-temperature limits (pp. 7, 9) | no | answered: Abstract and Conclusion go on to claim 5 K, so the stated-limitation rule does not lower it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-07 was called contradicted although 12% and ~120 K follow for the 0 K anchor of Eq. (1) | re-judged | group_B, synthesis, 05_methods, claims.json | B-07 | yes |
| 2 | Severity too high on the rubric's tests | lowered, see section 5 | group_A, group_C, synthesis, claims.json | A-05, C-16, C-17 | no |
| 3 | E-03 and C-06 did not say that the paper states its low-temperature limit | added | group_C, group_E, synthesis | E-03, C-06 | no |
| 4 | D-03 and E-01 did not use the paper's link between [7]'s slope and the bare dataset | added (for D-03, as probable) | group_D, group_E | D-03, E-01 | no |
| 5 | Issues regrouped and renumbered (I-1 to I-7) | — | synthesis | — | no |

Final sweep: no source was marked as an error, so none remains in use; a search of the phase files found no remaining use of the earlier B-07 verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (D-01, sulfur-sublimation mechanism); C-007 (B-13, hBN thermal expansion).
