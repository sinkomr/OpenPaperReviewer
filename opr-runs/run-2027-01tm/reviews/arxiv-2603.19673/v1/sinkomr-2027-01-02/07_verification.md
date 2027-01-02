# Verification log

Done in a fresh context: yes
Web access: yes (record lookup; sources were checked against the copies Phase 4 read)

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records of all six match by DOI (`verify_citations.py`). The quotations and values behind Critical and Major findings (C-001 canting of about 10 degrees; C-002 g of 1.3-1.4 and 5.7-8 T; C-005 above 13 T; C-006 about 9 T) were found in the text copies. C-004 rests on an abstract only, as the citations table says.

## 2. Numbers

All model values were recomputed with new code (global energy minimum on a fine grid; Smit-Beljers second derivatives).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: K1-K3 theta_c at 2, 5, 9 T | 40 deg | 40 deg | maxima of d sin(theta_H - theta_M)/dtheta_H; high-field limit depends only on the ratios of K, so a factor-of-two convention does not change it | yes |
| I-1 table: K1-K2 theta_c at 2 T | no pair | 54 deg | maxima at 36 and 144 deg | no, corrected |
| I-1: K1-K2 at 5, 9 T | 48, 45 | 48, 44.5 | same | yes |
| D-02: K2 = 0.5 T, K3 = 0 | 9, 11 deg; none at 2 T | 8.7, 11.3; none | same | yes |
| D-05: zero-field cone, 5, 20, 40 K | 42, 43, 47 deg | 41.9, 43.2, 46.6 | root of K1 + 2 K2 x + 3 K3 x^2 = 0, x = sin^2 theta | yes |
| D-04: K1-K2 cone, 5 K | 22 deg | 22.2 | x = -K1/(2 K2) | yes |
| D-03: alignment field | 0.8, 6.3 T | 0.8, 6.32 T | 2(K1 + 2 K2 + 3 K3) | yes |
| C-04: K1-K2, H//ab at 0.2, 0.4, 0.6 T | 13, 16, 14 GHz | 13.4, 15.6, 13.7 | g = 2.01, 13.996 GHz/T | yes |
| C-04: K1-K3 | 35, 50, 61 GHz | 35.2, 49.9, 61.0 (80 deg: 35.1, 49.9, 61.4) | same | yes |
| Red lines, Fig. 3a, b (300+ dpi crop) | 35, 47, 59 GHz | about 35, 47, 59 | axis calibration | yes |
| C-03: collinear law | 33, 47, 58 GHz | 32.6, 46.7, 58.1 | g x 13.996 sqrt(H(H + 6.5)) | yes |
| New: K2 = -0.43 T, K3 = 0, H//ab | - | 32.6, 46.7, 58.1 GHz | as above | added to C-05, C-06 |
| C-05: c-axis saturation | 4.8 T | 4.8 T | 2 abs(K1) | yes |
| E-01: minima at theta_H = 0, 1 T | 41, 50, 123 deg | 41.2, 49.7, 123.2 | global and local minima | yes |
| E-01: Fig. 4b (600 dpi crop) | 82 deg at 1 T; crossing near 97 | 82.6; 96 | digitised | yes |
| E-01: Fig. 4c end points | single K1 of 2.25-2.29 T | K1 = -2.25 T gives 77.2 deg, cos = 0.222 | cos theta_M = H/(2 abs(K1)) | yes |
| E-03: Fig. 4c slopes for cos theta_M 0-0.05 (600 dpi crop) | 46, 39, 29, 17 (+/-5) | about 50, 39, 30, 17 | re-read from the panel | yes |

## 3. Quotations

All 36 claim texts were matched against the paper text: 30 exactly. C-02, D-01, D-02, D-05, E-03 and F-02 were not matched because of line-break hyphenation; all six were checked by hand and are verbatim.

## 4. Consistency

Blocks, synthesis table and `claims.json` agree after rebuilding `claims.json` from the blocks. Group summaries in groups C, E and F were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | A K1-K2 model cannot fit theta_c, so a further term is needed | partly | answered with evidence (coarse grid found no K1-K2 fit); verdict and severity kept, because the quoted K3 gives 40 deg | - |
| D-05 | A different normalisation of K was used | no | answered with evidence: cone angle and high-field theta_c depend only on ratios of K; kept | - |
| C-05 | The values reproduce the lines once K3 is included | no | verdict lowered (Contradicted to Partially Supported), severity Critical to Major | Results p.5, global fit yielding K1/M, K2/M, and Fig. 3e value of K3/M: with these, the computed lines match Fig. 3a, b. The values survive as consistent with in-plane and 80 deg data, not as uniquely determined |
| C-06 | "Poorly constrained" refers to degeneracy with K2 | no | verdict lowered (Contradicted to Partially Supported); severity kept | Results p.5, "becomes strongly covariant with K2": holds, K2 compensates K3 |
| C-04 | The red lines are a K3 = 0 fit with other values | partly | verdict kept, confidence lowered to Medium | - (Fig. 3d diamonds tie the ESR-only fit to -2.40, 1.40 T) |
| C-07 | Another H//c formula was used | yes | none | - |
| C-02, C-03 | Data differ from Kittel expectations | yes | none | - |
| E-01 | Only K1, an extracted parameter, plus a hysteresis correction was used | partly | answered with evidence; kept | - (Conclusion says the K1-K2-K3 set was used) |
| E-02 | The mapping is non-linear over the full range | yes | none | - |
| E-04 | The field dependence does come from the mapping | partly | verdict lowered (Contradicted to Partially Supported); severity kept | Fig. 4b and inset of Fig. 4c: dtheta_M/dtheta_H rises with field, so that part of the sentence stands |
| F-01 | The mapping explains how the near-plane response evolves with field | no | verdict lowered (Contradicted to Partially Supported), severity Critical to Major | Fig. 4b, 4c: a simple easy-plane mapping gives the field dependence of the theta_H slope. The claim survives in that narrower form, not as an account of sharpness or canting |
| F-02 | The replot connects anisotropy to transport | yes | none; the replot uses neither canting nor higher-order terms | - |
| D-01, D-03, D-04, B-04, D-06, E-03 | Torque splitting and replot are qualitatively robust | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | K1-K2 theta_c at 2 T given as "no pair" | 54 deg | 06, group_D | D-04 | no |
| 2 | C-05 did not allow for K3 reproducing the lines | rewritten | group_C, 05, 06, claims.json | C-05 | yes; Critical to Major |
| 3 | C-06 treated degeneracy as absent | rewritten | group_C, 06, claims.json | C-06 | yes |
| 4 | E-04 rejected the part about field dependence | narrowed | group_E, 06, claims.json | E-04 | yes |
| 5 | F-01 rated as not standing in any form | narrowed | group_F, 06, claims.json | F-01 | yes; Critical to Major |
| 6 | Defences of C-04 and E-01 not stated | added; grid-search note added | group_C, group_D, group_E, 06 | C-04, D-02, E-01 | no (C-04 confidence High to Medium) |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 was read as an abstract only.
