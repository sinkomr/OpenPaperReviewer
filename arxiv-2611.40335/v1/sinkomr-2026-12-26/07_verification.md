# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Shikata et al. 1994 | none | could not open | - | kept as second-hand, marked unverified |
| C-008 | Tan and Larson 2022 | metadata | could not open | - | no verdict rests on it |
| C-009 | Okada et al. 2016 | metadata | could not open | - | no verdict rests on it |
| C-010 | Decruppe and Ponton 2003 | metadata | could not open | - | no verdict rests on it |

Valid: C-001, C-002, C-004, C-005, C-006, C-007 (6 sources). `verify_citations.py`: 10 of 10 records match. C-001 and C-002 were read again from the downloaded arXiv texts; the C-004 and C-005 abstracts were fetched again from OpenAlex. C-006 and C-007 rest on the quotations recorded in Phase 4. The search for open copies of the four unopened sources was logged in Phase 4 and not repeated.

One imprecision, not a source error: C-002 gives the shear independence attributed to Shikata et al. at constant free salicylate concentration, a condition the review had dropped.

## 2. Numbers

Fig. 6 was read again, independently, from the figure's embedded images (2250 x 1183 pixels, about 500 dpi): marker centres for Solutions I to VI, x = 100 to 500 Pa on pixels 521 to 1806, y one decade per 321.5 pixels. Solutions VII to XVII overlap; only the end points of XIII were read.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1: VI ratio | 4.0e-7 to 3.0e-7 | 3.96e-7 to 3.06e-7 | delta n/sigma, first and last point | yes (3.0 changed to 3.1) |
| V ratio | 3.7e-7 to 2.5e-7 | 3.59e-7 to 2.48e-7 | same | within reading error; updated |
| log-log slopes II-VI, I | 0.36 to 0.70; 0.95 | 0.45, 0.46, 0.56, 0.65, 0.73; 0.93 | least squares on logs | yes within reading error (II has 3 points); updated |
| drawn lines | slope 1 | slope 1.00 | VI line: 0.448 decade in x and in y | yes |
| free-intercept slopes I-VI | 0.55, 0.51, 0.94, 1.6, 1.8, 2.4e-7 | 0.54, 0.64, 0.92, 1.53, 1.91, 2.47e-7 | linear least squares | II differs; "not from I to II" removed |
| how C follows from Fig. 6 | through-origin ratio | mean of ratios | 0.58, 1.40, 2.06, 2.82, 3.04, 3.66e-7 against 0.58, 1.41, 2.04, 2.98, 3.04, 3.67 | no; corrected |
| not previously stated | - | delta n/sigma at 200 Pa: 0.58, 1.43, 2.01, 2.57, 3.23, 4.02e-7; exponent in c_V 1.05 | log interpolation | new |
| delta n0/C range | 153 to 257 Pa | 153 to 257 Pa | Table II | yes |
| sigma/G0 | 40 to 2400 | 39 to 2360 | 179/4.58; 236/0.10 | yes |
| D-01: stress needed, II, III | 2800, 1700 Pa | 2811, 1653 Pa | Eq. 22 with c_V in mol m^-3, l_e from Eq. 19 (units checked: l_e = xi^(5/3)/l_p^(2/3)); sigma_req = (delta n0/C)(L_table/L_calc)^1.5 | yes |
| D-01: L at delta n0/C, II, III | 4.6, 4.5 um | 4.59, 4.55 um | Eq. 22 | yes |
| D-01: other rows | 96 (X) to 470 (XVI) Pa | 96 to 467 Pa | same | yes |
| D-02: bound from 11 um | 43 um | 43.3 um | (11/3)^0.8 = 2.83; 3(2.83/0.317)^(1/0.82) | yes |
| D-02: from 15.2 um | 59 um | 59.3 um | ratio (15.2/3.05)^0.8, then Eq. 21 | yes |
| D-03 | 8.3 um | 8.32 um | 11.7 (1.70/4.28)^(-5/9) ((1.61/0.32)/(4.46/0.44))^(1/0.82) | yes |
| B-06: Figs. 7, 10a, 11a factor | 10^4, not 10^5 | Fig. 7 viewed at 300 dpi: VI at 0.94; Table II 9.38e-5 | 0.94e-4 | yes (Figs. 10a, 11a not re-viewed) |
| E-02 | slope 2.44e-7, R^2 0.965, exponent 0.98 | same | Table II, Eq. 25 | yes |
| E-01 | -84/+10, -7/+19, -8/+18% | same | medians | yes |
| C-03 | 7.9 to 12.7 A^3 | reproduced to 0.1 | Eq. 14 | yes |
| D-05, C-01: b_K | 12 to 114 nm; 12 to 68 for I-VI | 12 to 114; 12 to 71 | Eqs. 13, 14, 17 | I-VI corrected |
| E-04 | ratio varies 25 to 32% | falls 24% (VI), 31% (V) from maximum | 1 - min/max | updated |

## 3. Quotations

All 25 claim texts were matched by `build_claims.py`: 24 exact. B-02's was not matched because of the line break in "filament-thinning"; checked by hand, verbatim. Source quotations behind Major findings (C-001, C-002, C-004, C-005) were compared with the text read.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; `validate_review.py` checks it against the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The relation is called "nearly linear"; Fig. 5c ratios roughly coincide; [40] shows it linear and C constant in extension rate. | partly | answered with evidence: the drift is monotonic, 24 to 31% for VI and V, and visible in Fig. 5c. Major kept | - |
| B-03 | f = 1 is an assumption, and the paper says it need not mean perfect alignment. | yes, partly | none: delta n changes 2.2-fold within a run (Fig. 6) although delta n0 is fixed by composition, and C-03 depends on it | - |
| B-04 | Fig. 6 shows the birefringence ordered by concentration at a common stress. | no | answered with evidence and added. Severity stays Major by the headline rule, since only the narrower form (measured, not intrinsic) stands | - |
| C-01, E-02 | Same: at 200 Pa delta n/sigma is proportional to c_V, so unequal windows do not produce the trend. | no | review's suggestion that the windows may produce the trend removed; verdicts and Major kept (headline claim, narrower form: a ratio at these stresses) | - |
| C-03 | The paper assumes comparable orientation (Sec. III C). | no | stated in I-2; Major kept, because the abstract drops the condition | - |
| D-01 | A different, unstated stress was used per row. | yes, D-01 | none: II and III need stresses far outside Fig. 6 | - |
| D-02 | xi and l_e agree with Granek and Cates, and the bounds are still met with correct arithmetic. | no | verdict Contradicted to Partially Supported; severity Major to Minor | Sec. IV A, p. 12: xi = 313 nm, l_e = 3.05 um, L = 15.2 um > 11 um, which Eq. 21 turns into 59 > 43 um. The consistency statement survives; only the printed 59 and 114.9 um and the test of the modified law fail, and D-01 carries the length problem |
| E-03 | The wording is "suggest" and "more closely associated"; Sec. V B disclaims mechanism. | partly | none: title and abstract state the reading, and the ratio's dependence on stress is not addressed | - |
| E-04 | "Potential approach", with further validation requested (Sec. V B). | no | noted in the block; Major kept: the request concerns accuracy and flow type, not the stress dependence that the inversion requires | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review implied the concentration trend could be produced by the stress windows; Fig. 6 shows it at matched stress | stated; I-1 rewritten; recommendation 1 changed | group_B, group_C, group_E, synthesis, methods | B-04, C-01, E-02, E-03 | no |
| 2 | C described as reproduced by a through-origin fit | it is the mean of point ratios | group_B, synthesis | B-02 | no |
| 3 | Digitized values refined | new ratios and slopes | group_B, group_C, group_E, synthesis | B-02, C-01, E-04 | no |
| 4 | D-02 rated on arithmetic that leaves the comparison standing | verdict and severity lowered; removed from Major topic I-3 | group_D, synthesis | D-02 | yes |
| 5 | Shear result quoted without "constant free salicylate"; [40]'s C proportional to c_V/sigma_E and its defence of the rule omitted | added | group_B, group_C, ref_40, ref_uncited_2404, citations.json, synthesis | B-02, C-01 | no |
| 6 | b_K range for I-VI | 12 to 71 nm | group_C | C-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (the shear independence and the value of about 14 A^3, both second-hand through C-002 and C-001); C-008 (prefactor 0.317 of Eq. 21 not checked); C-009 (Eq. 11); C-010 (comparison value). No Critical severity or Contradicted verdict rests on them.
