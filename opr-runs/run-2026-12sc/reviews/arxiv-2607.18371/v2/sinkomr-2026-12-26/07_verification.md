# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Ambegaokar and Halperin 1969 | metadata | could not open | none | kept as unverified; the formula was checked independently by computation |
| C-009 | Editorial expression of concern on [18] | metadata | could not open | none | kept as unverified; first author added to the reference |
| C-010 | Erratum on [18] | metadata | could not open | none | kept as unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-011 (8 sources). Each recorded quotation was found in the downloaded text (C-007: in the deposit's README).

Record lookup (`verify_citations.py`): 9 matches; C-007 not found (a Zenodo DOI, outside the registries the script asks; confirmed through the Zenodo record instead); C-009 flagged for first author (the reference gave no author; added).

## 2. Numbers

Recomputed with separate code from the deposit (series resistance 5490 Ω, excitation 5 nA x 0.95, Savitzky-Golay order 3 with 49 points where used) and compared with the published Fig. 3.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1 | factor 0.8 reaches Fig. 3c/d | yes | `pref = 0.8` in `theo_exp_core.jl`; 144.4 nA x 0.8 = 115.5 nA, as plotted at B = 0 in Fig. 3c; Fig. 3d theory minimum 0.32 (0.19 without). No later step cancels it; the 74.4 conversion enters Figs. 3c and S8 alike | yes |
| D-06, I-1 | 1L rms 0.13, max 0.25 at 0.135 T; unscaled 0.18, 0.39 | same | AH curve from scaled Ic interpolated to the data fields | yes |
| D-06, I-1 | 2L rms 0.05 (with factor) | 0.046; 0.037 without | as above | yes; unscaled value added |
| D-06, I-1 | 1L theory minimum +0.019 T | +0.016 T | minimum on the calculation's own field grid | no; corrected |
| D-06 | 1L centroids +0.016 theory, +0.027 data | 0.016, 0.027 | 0.085-0.24 T | yes |
| B-01 | R0/RN minima +0.034, -0.026 T; centroids +0.027, -0.016 T | +0.034, -0.026; +0.027, -0.012 | as above | 2L centroid corrected |
| C-01, I-2 point | AH peak 49 nA, 1.13 RN at 34.3 nA, 460 mK; data 32-33 nA, about 1.6 RN | 49.25 nA, 1.126; 32-34 nA, 1.56-1.59 | continued-fraction solution of the noisy overdamped junction, differentiated numerically | yes |
| C-02 | peak near 3 Ic in 2L (35 nA at 11.4 nA) | 35.5 nA | same | yes |
| C-01, C-03 | free fit 21-26 nA, 210-280 mK, rms 80-100 Ω | 21-26 nA, 209-279 mK, 80-105 Ω | least squares, abs(I) < 70 nA, 0.165-0.215 T | range of residuals corrected |
| C-04 | 2L peak 23-25 nA, IcAH 11 nA | 22.8 and 24.9 nA; 11.4 nA | 0.295 T | yes |
| A-02, A-03 | Fig. 2a from run 277_18, Fig. 3 from 275_16; 49 points, 73 nA, 98 mT | same | `plots.jl`, `data_reader.jl`; steps 1.5 nA, 0.217 nA, 2 mT | yes |
| A-02 | B = 0 peak 2.4 to 1.35 kΩ, 99 to 105 nA; offset -12 nA | same | filtered against unfiltered | yes |
| A-04 | about -270 Ω without the 0.95 factor | -262 to -282 Ω | B < 0.06 T | yes |
| D-03 | gate-run scales 0.39, 0.38, 0.53 | 0.388, 0.384, 0.527 | zero-field switching current / 144.4 nA | yes |
| D-07 | depleted within 0.006 T; fitted +0.013, -0.022 T | 0.004; +0.013, -0.020 | maxima and centroids | yes (window dependence of 0.002) |
| B-03, B-04 | 1L +0.031 T, 2L centroid +0.003 T; high-T within 0.008 T | same | unfiltered Fig. 2b file | yes |
| E-04 | 1L gate shifts +0.015 to +0.049 T | same | 0.085-0.24 T | yes |
| E-05 | 2L minima +0.014, +0.044, -0.021 T | +0.014, +0.059, -0.021 | the 25 V position depends on the window | 25 V value replaced by a qualitative statement |

Not recomputed: the rms comparison with the published Fig. 2b image in A-02 (16 against 63 Ω), which carries a Minor finding.

## 3. Quotations

The 31 claim texts were matched against the paper's text: 27 exactly, 2 ignoring numbers and symbols (B-01, E-02), 2 not found by the match (A-04, A-06). All four were checked by hand and are verbatim up to line breaks and symbol extraction. Quotations inside Major blocks and the synthesis ("well captured", "remarkable agreement") were found.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` after `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The five parameters belong to the microscopic model; the scale is outside it and amounts to a lower TN | partly | verdict lowered to Partially Supported (the five are as listed; the plotted curve has one more constant); severity stays Major; reply added to the block and I-1 | p. 3 names the parameters of the model; S-II.C treats a rescaling as a lower TN. Neither discloses the factor in Fig. 3, so the finding stands |
| D-06 | Agreement is meant for behaviour and skew direction; in Fig. 3d the factor is equivalent to Te = 575 mK | partly | answered with evidence; Major kept | none: p. 4 states agreement across the entire range with Te = 460 mK |
| E-02 | Depleted-core control, symmetric high-temperature data, prior prediction and tunneling support the mechanism | yes, in I-2 | none; Major kept | S-III answers only within the model |
| E-03 | The sentence is a statement about the model | yes, in the block | none; Major kept | none: the sentence extends to "the measured Ic" |
| C-01 | The skew does not depend on Te or the inversion | partly | severity lowered Major to Minor | p. 4, after Eq. (1): I0^-2 is monotonic, so skew in R0/RN reflects skew in Ic. No conclusion changes; an uncertainty on absolute Ic is needed |
| C-02 | The peak is offered as an estimate (I ∼ Ic) | partly | severity lowered Major to Minor | p. 2 ("an estimate of the critical current") and p. 4 (monotonic relation); the skew conclusions do not use the peak |
| C-03 | Te is an effective calibration | partly | severity lowered Major to Minor | p. 4 (monotonic relation); Fig. 3d theory depends only on scale over Te, so conclusions are unchanged and the finding is a missing uncertainty |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 judged Contradicted although its own strongest reading was a narrower true statement | Partially Supported | group_D, synthesis, claims | D-03 | yes |
| 2 | C-01 to C-03 rated Major though no conclusion changes | Minor; synthesis issue moved to section 4; issues renumbered | group_C, synthesis, claims | C-01, C-02, C-03 | no |
| 3 | 1L theory minimum +0.019 T; "about 60%" of the shift | +0.016 T; about half (47% to 59%) | group_D, synthesis | D-06 | no |
| 4 | Comparison without the factor omitted the same-Te condition, the better 2L fit and the Te equivalence | added | group_D, synthesis, methods | D-03, D-06 | no |
| 5 | 2L centroid -0.016 T; E-05 25 V value; fit residual range | corrected | group_B, group_C, group_E | B-01, E-05, C-01 | no |
| 6 | Excitation remark in the synthesis traced to no claim or topic | added to Methods Topic 1 | methods | none | no |
| 7 | Conversion constant in the code not mentioned | noted in D-03 as not offsetting the factor | group_D | D-03 | no |
| 8 | C-04 did not consider the other reading of footnote 38 | added | group_C | C-04 | no |
| 9 | C-009 reference without author | author added | citations | none | no |

Final sweep: after corrections, no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (attribution of Eq. (1) to Ambegaokar and Halperin; the formula itself was checked numerically), C-009 and C-010 (the existence of the notices on reference [18]; their content is not used). No Critical or Major finding and no Contradicted verdict rests on any of them.
