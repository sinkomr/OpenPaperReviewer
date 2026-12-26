# Verification log

Done in a fresh context: yes
Web access: yes (record lookup run again; sources checked against the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Semenov et al. 2001 [7] | metadata | could not open | none | stays unverified; only a Cosmetic finding (F-02) mentions it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012 (11 sources). The record lookup matched all 12 records. The quotations for the sources read in full text (C-001 to C-006, C-011, C-012) were matched mechanically against the downloaded text; those for C-008 to C-010 are from abstracts and were taken as recorded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, B-06 | dashed curves of Fig. 2c and 2f coincide | yes | embedded image and overlay viewed; same features in both panels, solid curves differ | yes |
| B-03 | 0.28 | 0.275 | (44−25)/(44+25) | yes |
| D-03 | κ 3.23 ideal; 9.4 measured | 3.226; 9.41 | condition number of rows (1, V·n), V = 1; V = 0.27, 0.27, 0.27, 0.49 | yes |
| D-09 | diagonals 0.41/0.59, imaginary 0.38 | 0.415/0.585, 0.380 | Stokes vector (−0.171, 0.628, 0.759) | yes |
| D-09 | bars ≈0.83/0.15, ≈0.3, ≈0.1 | ≈0.85/0.15, ≈0.33, ≈0.1 | edge heights on a 600 dpi render, unit ≈205 px | yes, within ±0.05 |
| D-09, D-10 | F = 99.57% | 99.55% | (1 + S_in·S_out)/2 | yes (rounding of angles) |
| D-04 | mean passes 98% near 40 ms | about 30 ms; ends 98.5–99% | dark trace located in the 600 dpi render | no; corrected |
| D-07 | 1.5×10³ at 1 ms against 1.5×10⁶ at 75 ms | confirmed | 1.5×10³ × 75 = 1.1×10⁵; 1.5×10⁶ / 0.075 s = 2×10⁷ s⁻¹; a first label of 1.5×10⁴ would agree | yes; alternative added |
| D-06 | noise ≈0.04 at 3×10⁴, ≈0.12 at 4×10³ | 0.043, 0.117 | 1/(0.27·√(N/4)) | yes |
| E-01 | three pixels keep rank; 83% | rank 3 for H,D,L and V,D,L; 0.833 | algebra; (2 − 1/3)/2; Fig. 5c viewed | yes |
| E-05 | ratio ≈1.5 against 3.5 | 1.5; (3.23/1.73)² = 3.49 | Fig. 5d curves at V = 1 and 0.2 | yes |
| C-09 | 0.75 | 0.751 | 19.3/(19.3+6.4) | yes |
| C-06 | 0.269 | 0.269 | 27.1/100.7 | yes |
| E-04 | 31.5% | 31.5% | 1 − 1/1.46 | yes |

## 3. Quotations

All 40 claim texts were matched mechanically: 35 exact, 3 as words only (C-04, C-06, E-06), 2 not found (C-08, a formula; D-07, a figure axis label). None of the five belongs to a Critical or Major finding. The numbers of C-04, C-06 and C-08 agree with the text, and the D-07 label was read on the figure.

## 4. Consistency

No disagreement in verdict, severity or confidence was found between blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Count rates (Fig. 3c,d) show selectivity and FDTD shows the absorption | yes | none | — |
| B-04, B-06 | One panel is right | yes; which one cannot be told | none | — |
| B-05 | The model agrees with whichever data are right | yes, in B-05 | none | — |
| C-05 | Same 6–7 ns recovery and similar dark counts as an identical bare wire | partly | answered: recovery noted; absolute rates still absent | — |
| D-02 | Counts are stated to be taken simultaneously, and calibration absorbs imperfect pixels | simultaneity was doubted | alternative about sequential acquisition withdrawn; severity kept, since V and D responses and the matrix are not shown | — |
| D-03 | The sentence gives κ of the targeted states | dismissed in the block | verdict lowered to Partially Supported; severity Major to Minor | Tomography section, "Each pixel targets one of the states…"; Fig. 5d varies V separately; calibration paragraph shows reconstruction uses the measured matrix, so no result rests on 3.23 for the real array |
| D-04 | Six-state calibration and 19 test states, mean >98% in Fig. 4b | yes | none | — |
| D-06 | The sentence is a gloss; the 98% is read where traces are stable | no | severity Major to Minor | Fig. 4b and "As counts accumulate, all reconstructions converge": the headline mean is taken after about 30 ms and stands without the explanation |
| D-07 | A label typo; no conclusion is stated in photons from this axis | partly | severity Major to Minor | Abstract, Results and Fig. 4b caption state results in integration time, on the lower axis |
| D-09 | Input and output agree; only the plot convention is wrong | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 4c labels give angles with F = 99.55–99.57%, and both plotted panels look alike; replotting leaves the claim and conclusions as written |
| D-10 | The mean also reaches near unity on a millisecond timescale | no | severity Major to Minor | Fig. 4b: ensemble above 98% from about 30 ms; Fig. 4b caption, ">98% within 100ms" |
| E-01 | Flux is normally unknown, so four measurements are needed | no | answered with evidence; severity kept: the calibration paragraph says rates are normalized to the flux | — |
| F-01 | The next sentences say complete discrimination is meant | partly | severity Major to Minor | Main, first paragraph, "are only limited to linear polarimetry… it is still incomplete"; the full-basis novelty stands with one word added |
| F-04 | The response is linear in ρ, so a full-rank calibration covers mixed states | no | answered: mixed-state test reduced to a note; severity kept because matrix, state list and reference uncertainty are absent | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | κ of target axes rated Contradicted, Major | Partially Supported, Minor | group_D, synthesis, claims.json | D-03 | yes |
| 2 | Figure error rated as contradicting the input/output match | Partially Supported, Minor; S1/S3 lead added | group_D, synthesis, claims.json | D-09 | yes |
| 3 | Severities above the rubric tests | D-06, D-07, D-10, F-01 to Minor; main problems renumbered | group_D, group_F, synthesis, claims.json | D-06, D-07, D-10, F-01 | no |
| 4 | Crossing of 98% put near 40 ms | about 30 ms | extraction, group_D | D-04, D-10 | no |
| 5 | A one-digit slip in the Fig. 4b label not considered | added as alternative | group_D, synthesis | D-06, D-07 | no |
| 6 | Doubt about simultaneous acquisition against the paper's statement | withdrawn | group_D | D-02 | no |
| 7 | Mixed-state test treated as required | note; linearity argument added | group_F, synthesis | F-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref [7]), part of the F-02 remark that refs [7-11] do not demonstrate linear polarimetry. Ref. [12] was not read; no verdict rests on it.
