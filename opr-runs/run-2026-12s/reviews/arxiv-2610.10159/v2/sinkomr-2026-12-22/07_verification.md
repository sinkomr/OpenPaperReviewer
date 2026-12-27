# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Chen et al. 2011 (ref 28) | metadata | could not open | — | stays unverified; no finding rests on it |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (12 sources). All 13 DOI records match (record lookup). The recorded quotations of the full-text preprints C-002 to C-008 and C-010 were found in the saved source texts (C-010 by hand, across a column break). C-009, C-011, C-012 and C-013 are abstract level. One correction concerns how C-003 was applied, not the source (item 1 in section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, synthesis | C = 12-42 "as in ref. 15" | 12-42 on Eq. 2; 22-77 in ref. 15's form | 0.0112/9.26e-4 = 12.1, 0.039/9.26e-4 = 42; 0.0112/5.07e-4 = 22.1, 0.039/5.07e-4 = 76.9 | No: corrected |
| C-05 | 0.5-0.7 equals 300 K / T | 0.51-0.67 | 300/592, 300/447 | Yes |
| C-01 | 592 K, 447 K | 591.7, 446.8 K | Eq. 2 inverted for 0.039, 0.0112 | Yes |
| D-02, D-04 | free slopes 24, 18, 8, 8, 6 W^-1 | 23.9, 18.1, 8.3, 8.3, 6.3 (errors 4.9, 3.8, 7.6, 2.2, 4.0) | least squares on values read from Fig. 3b; points checked on a 300 dpi crop | Yes |
| D-03 | 0.00093 (cubic), 0.0011 (fourth power) | 9.26e-4, 1.132e-3 | (17385/14221)^3 or ^4 times exp(-7.587) | Yes |
| B-03, B-04 | back-gate points from about 110 meV; none at neutrality | same | Fig. S6 at 300 dpi | Yes |
| E-01 | slope -6.8e-5 per meV, rms 0.0024, break 0.3 +/- 2.9e-5 | same | rerun of the fit | Yes |
| A-01 | about eightfold density mismatch | 7.8 | 9.5e12 / 1.22e12 | Yes |
| F-01 | occupation estimate near 0.01 | not reproducible | no calculation or inputs recorded | Removed; no verdict used it |

## 3. Quotations

All 38 claim texts were matched against the unlaid-out paper text: 34 exact, 2 as words only (C-05, D-04; page breaks), 2 not found by the match (F-05, G-05). F-05 and G-05 were checked by hand against p. 16 and p. 17 of the layout text and are verbatim apart from line-break hyphenation.

## 4. Consistency

No difference between blocks and synthesis table was found before the changes. After them, `claims.json` was rebuilt from the registry and blocks, and Appendix A, sections 1-4, 6, 8 and 9 of the synthesis were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | All platforms show the same qualitative suppression; Fig. S4 and Fig. S5 show it clearly | partly | block now says the back-gate pair shows clear suppression; Major kept, confidence High kept | — (reversibility and ratios are still not shown beyond electrolytes, so the headline sentence must be narrowed) |
| B-04 | Back-gate points overlap the electrolyte cloud and fall with E_F | no | verdict lowered to Unsupported; Major kept | Fig. S6: triangles overlap at about 135-200 and 277 meV, so the data are not inconsistent; chemical data are absent and the collapse is not established |
| C-05 | A side remark; thermometry results are reported with C = 1 | no | severity lowered Major to Minor | p. 9-10 (C = 1); the abstract and Conclusions, p. 16-17, never use the C values, so correcting the sentence leaves every conclusion standing |
| D-01 | "Approximately linear"; the ratio rises with power at every voltage | partly | severity lowered Major to Minor | Fig. 3b: 3.0 mW exceeds 1.5 mW at all five voltages; the conclusion about maximum response at neutrality does not need exact linearity |
| D-02 | The intercept is the physical zero-power limit, and the maximum is at 0 V either way | partly (refit reproduced the maximum) | verdict raised to Supported; severity Major removed; confidence Medium | p. 10-11 and Fig. 3b,c: free intercepts all agree with the thermal value within about 1.3 standard errors; 0 V stays steepest and +/-0.5 V about three standard errors lower |
| D-04 | Constrained fit is symmetric and physically anchored | yes, under the constraint | severity lowered Major to Minor | Fig. 3b,c and p. 10-11: slopes fall on both sides in both fits and no asymmetry is resolved; the abstract claim does not depend on symmetry |
| F-01 | Offered as one of two things that "may account" (p. 14); enhanced electron-lattice transfer does lower the steady state | yes for the second point | none: the text calls the effect "directly evidenced", and heat capacity does not set a CW steady state | — |
| F-05 | Only an abstract was read; the lifetimes are only a hint (p. 16) | partly | verdict lowered Contradicted to Unsupported; severity lowered Major to Minor | p. 16: "such a contribution may also be present" rests on the doping dependence, so removing the hint leaves it standing |
| G-01 | "Suggests"; the paper says twice it cannot separate the contributions (p. 15, p. 16) | partly | none. The stated caveat covers separating phonon population from correlation, not whether electronic phase space is the route; a headline claim holding only in narrower form is Major | — |
| G-03 | "Sensitive probe" means only that the ratio responds | yes, in the block | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C = 12-42 was attributed to ref. 15's definition, which has no photon factor | 12-42 on Eq. 2, 22-77 in ref. 15's form | group_C, synthesis, citations | C-05 | No |
| 2 | B-04 Contradicted although the missing data show absence, not inconsistency | Unsupported | group_B, synthesis | B-04 | Yes |
| 3 | Severity re-rated on the rubric's tests | C-05, D-01, D-04 to Minor | group_C, group_D, synthesis | C-05, D-01, D-04 | No |
| 4 | D-02 objections concerned symmetry and errors, which the claim does not state | Supported, Medium | group_D, synthesis, methods | D-02 | Yes |
| 5 | F-05 contradiction rested on an abstract and a preprint | Unsupported, Minor | group_F, ref_35, ref_38, synthesis | F-05 | Yes |
| 6 | Unrecorded occupation estimate | Removed | group_F | F-01 | No |
| 7 | Major findings I-2 (power slopes) and I-3 (C factor) no longer Major | Moved to minor points; remaining findings renumbered | synthesis | D-01, D-02, D-04, C-05 | — |

Final sweep: no source is marked as an error, so no phase file uses one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (ref. 28), source of Eq. 1; A-04 does not rest on it. Refs 27, 37 and 38 (and 18) were read at abstract level only.
