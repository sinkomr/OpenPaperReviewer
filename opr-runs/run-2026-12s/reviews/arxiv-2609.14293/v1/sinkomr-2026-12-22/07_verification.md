# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Morsy et al., Sci. Rep. 10 (2020) | full_text | error | unsupported | The review said it calibrates parasitic loss with low- and high-emittance references. It uses gold mirrors only; the black sample shows the range. Reworded in checklist, methods and reference report; supporting quotation replaced; status corrected. |
| C-004 | Tang et al., Science 374 (2021), [15] | abstract | could not open (vacuum-test statement) | — | Stays unverified. No claim or finding rests on it. |

Valid: C-001, C-003, C-005, C-006 (4 sources). Record lookup with `verify_citations.py`: 6 of 6 records match. C-001: the preprint text and Fig. S4 were checked for spacing and view factor, hysteresis, the 10% hemispherical reduction, the doped-Si statement and the sensitivity values. C-003, C-005, C-006: quotations compared with the OpenAlex abstracts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | S changes 2.4 times, -25 to 100 C | 2.39 | 2.74/1.15 (Fig. 5a, re-rendered) | yes |
| D-01, I-1, methods, ref [42] | comparison of 2.4 with about 1.25 in C-001 | 1.71 against 1.26 over 0-100 C | 2.74/1.60; 1.80/1.43 | no: unlike ranges; corrected |
| D-01, ref [42] | C-001: S = 1.44 to 1.79 | 1.43 to 1.80 | Fig. S4 | corrected |
| D-01 | 290 W/m2, 0.19 W | 286 W/m2, 0.18 W | 0.95 x 0.45 x sigma x (373^4 - 295^4) x 6.45 cm2 | rounded value corrected |
| D-02 | 10-20% above curves at low T | 10-21% | marker/curve at -24, -14, 0, 7, 12 C | yes |
| E-01 | 313/89 = 3.5; model 2.6 | 3.52; 2.58 | 340/132 | yes |
| E-02 | 20-37% low, 24-72 C (heating) | 26-37% | 1 - marker/curve | summary corrected |
| E-03 | 241/98 = 2.5; model 2.1 | 2.46; 2.11 | 264/125 | yes |
| E-04 | 15-29% low, 20-46 C | 15-29% | heating markers only | yes, qualified |
| E-06 | plotted curves about 9% below Eq. 3 | 8.8-9% | 445/488; 498/547 | yes |
| F-01 | 158, 652, 4.1 | 158, 653, 4.1 | eps x sigma x T^4 | yes |
| F-02 | 177, 500, 2.8 | 177, 500, 2.8 | eps x sigma x T^4 | yes |
| C-01, A-02, C-03, B-01 | 39%; 22 C per at.%; 66%; 13% outside window | same | 1 - 2.90/4.76; 36/1.63; 0.93/1.4; Planck integral | yes |

Fig. 3a,b, Fig. 5c and Fig. 6 were looked at again; the values read off them agree with those used, within the stated reading error.

## 3. Quotations

All 25 claim texts were matched with `build_claims.py --paper`. Degree, micro and epsilon symbols lost in extraction were restored in A-04, B-04, B-05 and B-06. After this, B-06 is still not matched because of a hyphen at a line break; it was checked against the rendered page 8. A-03, A-04, B-05 and C-03 match as words only (symbols and ellipses).

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | An empirical two-reference calibration absorbs stray exchange and is validated on three wafers. | partly | none; Major kept: calibration view factor is not stated, F differs between mounts, validation departs at low temperature | — |
| D-02 | The wafers follow the curves over most of the range; plotted curves may be slightly off from Eq. 3. | no | answered with evidence (lightly doped wafer still 17-25% high against Eq. 3 below 10 C); Major kept | — |
| E-01 | 3.5 is a ratio of two measured fluxes. | yes | reply added (cooling gives 3.0); Major kept: no uncertainty budget | — |
| E-02 | Agreement holds in the metallic phase and better on cooling. | partly | answered with evidence; Major kept (cooling markers still about 20-25% low from 23 to 47 C) | — |
| E-03 | As E-01. | yes | none; Major kept | — |
| E-04 | Cooling markers follow the model in the upper transition. | no | answered with evidence; Major and Contradicted kept: the quoted 31-to-52 C heating factor is 2.5 against about 2.1 in the model | — |
| F-01 | The values are stated as model predictions from the measured emittance; they do not use the calibrated sensor. | no | verdict Partially Supported to Supported; severity Major to none | Sec. 6, p. 14 ("the modeling predicts"), Fig. 6 caption (solid lines "to predict"), Sec. 7 ("It is predicted"). The arithmetic follows from Fig. 3 emittance. The model-data mismatch is carried by E-02, and if the data are right the predicted ratio is larger, not smaller. |
| F-02 | As F-01 ("is predicted to vary"). | no | verdict Partially Supported to Supported; severity Major to none | Sec. 6, p. 14; Fig. 6b solid lines; Sec. 7. Same reasons as F-01. |

The missing uncertainty and the lack of calorimetric confirmation of the insulating-phase values remain stated in the F-01 and F-02 blocks and in the synthesis.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Calibration in [39] misdescribed | Reworded; C-002 corrected | 01, 05, ref_39, citations.json, 06 | A-01, D-01 | no |
| 2 | Sensitivity ratios compared over different temperature ranges | 1.7 against 1.26 over 0-100 C | 03 D, 05, 06, ref_42 | D-01 | no |
| 3 | F-01 and F-02 judged on a validation they do not claim | Supported, as model predictions; removed main problem I-4; dependencies on E-02 and E-04 removed from the registry | 02, 03 E and F, 05, 06, claims.json | F-01, F-02 | yes |
| 4 | Model-data offset did not say it was for heating points | Heating and cooling separated; percentages adjusted | 03 E, 06 | E-02, E-04 | no |
| 5 | Symbols missing in quoted claim texts | Restored | 02, 03 B | A-04, B-04, B-05, B-06 | no |
| 6 | Small items: B-03 summary range; 0.19 W; A-01 pointer to reference files that do not exist | Corrected | 03 A, B, D | A-01, B-03, D-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 ([15]): only the paper's statement about its vacuum test at 195 K, which is not a registered claim and supports no finding; the synthesis marks it unverified.
