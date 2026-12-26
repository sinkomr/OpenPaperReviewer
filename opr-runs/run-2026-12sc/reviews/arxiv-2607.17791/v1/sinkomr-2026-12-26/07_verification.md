# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Thomas et al. 2020 | full_text | error | unsupported | patch: the review said it described the distorted locus from quasiparticle heating; narrowed (correction 6) |
| C-012 | Mattis and Bardeen 1958 | metadata | could not open | none | stays unverified; nothing rests on it |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources).

Record lookup: 11 matched and 1 mismatched on year (C-010, arXiv 2014 against journal 2015); with the journal DOI all 12 match. Supporting quotations for C-001, C-003, C-005 to C-011 were matched mechanically against the downloaded texts, C-002 by eye (two-column layout), C-004 against the Crossref abstract.

## 2. Numbers

Model re-solved independently (bisection on Eq.8). Figures re-read from 600 dpi renders of pages 8 and 9.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | dashed plateaus 0.976, 0.963, 0.945, 0.917 | same | 1/(uth + 1/1.1), uth = 1/8.6791 etc. | yes |
| C-02, I-1 | Qr/Qc at most 0.52 | 0.524 | 1/(1 + 1 + 1/1.1) | yes |
| C-02 (new) | points equal Fig.7a peak heights | 0.716, 0.50, 0.302, 0.224 against 0.715, 0.50, 0.303, 0.226 | peaks -2.9, -6.0, -10.4, -13 dB at -10, -5, 0, 3 dBm | yes |
| C-02 (new) | factor 3.8 against at most 3.2 | 3.76; 3.16 | 0.715/0.19; 10^(1.5/3). Bound: dln u/dln γ <= (u+a)/(3u+a) | yes |
| C-02 (new) | refit misses by up to 22% | 22% | least squares in Pc, uth, a >= 1 on 20 mK points, -40 to 5 dBm; -40 to -5 dBm alone still misses by 6.5% | yes |
| C-02 | temperature ratios within 1.5% | 0.949, 0.979, 0.949 against 0.937, 0.967, 0.949 | Fig.8b inset at -70 dBm; Fig.6b | yes |
| C-01 | height/width 1.10, 1.16, 1.22, 1.25 | 1.10, 1.16, 1.22, 1.25 | Eq.8, Pc = 0.0311 mW, a = 1.909 | yes |
| C-01, B-09 | data 1.09, 1.29, 1.50, 1.32 | 1.09, 1.30, 1.51, 1.31 | Fig.8a widths 0.787, 0.576, 0.335, 0.268; heights 0.855, 0.751, 0.506, 0.351 | yes |
| C-01 (new) | height/width below 1.375 | 1.3747 | limit u(u^2+4w^2) = γ gives 3^(1/2)/2^(1/3); grid over γ, uth, a stays below it | yes |
| C-04, I-1 | density ratios 1 : 3.7e3 : 3.7e5 : 6.9e6 | 3.7e3, 7.0e6 (ends) | sqrt(T) exp(-14.08/T) | yes |
| C-04 | Table 1 changes 1.6 fold | 1.575 | 8.6791/5.5095 | yes |
| B-04, I-6 | exp(-20) = 2e-9; added loss 2.0e-6, 6.7e-6 | 1.9e-9; 1.99e-6, 6.67e-6 | 14.08/0.7; 1/7904 - 1/8030; 1/7622 - 1/8030 | yes |
| C-03 | 0.973 to 0.991 at 0.5 K | about 0.970 to 0.990 | Fig.8b inset | yes, within reading; stated as "about 0.97 to 0.99" |
| B-01 | 4.595 GHz | 4.594 GHz | c/(2 x 13 mm x sqrt 6.3) | yes |
| Methods Topic 3 | 2 mW; about 10 uW | same | 3 dBm; 3 - 23 = -20 dBm | yes |

## 3. Quotations

All 28 claim texts were matched against the paper's text: 25 exactly, 2 as words only (A-03, A-04: superscripts) and 1 not found (B-02: split by a page break). The three were compared by eye with pp.5-7 and are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table agrees with it after the changes below. Group summary counts in the Phase 3 files were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Model and data both turn oval; agreement is meant qualitatively, and p.9 allows other mechanisms at high power | only in part | verdict lowered to Partially Supported; severity lowered Critical to Major | Fig.3 with Fig.8a, and Sec.3 p.9 ("overall morphology remains qualitatively consistent"): the qualitative statement survives. The caveat does not cover 0 dBm, and no fit is shown |
| C-02 | The axis or the fit label is a slip and the model still fits | no | answered with evidence: points are Fig.7a peaks; no parameters fit them; confidence raised to High | none |
| D-05 | Loss rises with power and p.9 already allows other mechanisms at the highest powers | yes, I-2 | none | none |
| B-04 | "Qualitative" agreement only; a low-gap layer could supply thermal quasiparticles | yes, I-6 | none | none |
| B-06 | The later fits and the common trend support the attribution | yes, via C-02 and D-05 | none | none |
| B-07 | Up to -10 dBm the traces do behave as Fig.2; the caveat covers high power | only in part | verdict lowered to Partially Supported (the narrower statement holds); severity kept | Fig.7a traces -80 to -10 dBm against Fig.2a: single peaks falling and broadening. Also consistent with C-01 |
| C-03 | Three of four fitted temperatures are flat; the 0.5 K rise is 2% against 9% at 20 mK | no | verdict lowered to Partially Supported; severity lowered Major to Minor | Fig.8b, 0.7-1.1 K points, and Table 1: the premise holds there and no conclusion depends on the 0.5 K value |
| C-04 | Table 1 values are effective parameters | yes, C-04 (the text on p.10 assigns them to thermal quasiparticles) | none | none |
| D-01 | The experimental observation in Nb is new; [20] is cited | yes, I-4 | none (wording about [20] narrowed) | none |
| D-02 | Qualitative corroboration is what is claimed | yes, I-5 | none | none |
| D-03 | Pc and Qother are held fixed across temperatures, a form of test | yes: the high-power curves hardly depend on temperature | none | none |
| D-06 | The abstract already conditions it on other nonlinearities being weak | yes, I-4 and the D-06 block | none | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 rated Contradicted, Critical although a qualitative form stands | Partially Supported, Major; narrower statement given; moved to Major issues | group_C, synthesis | C-01 | yes |
| 2 | C-01 lacked a parameter-free test and did not say that the fitted values give loci of the wrong size | added the 1.375 bound and the size comparison | group_C, synthesis | C-01 | no |
| 3 | C-02 left open a mislabelled axis | ruled out with Fig.7a and a bound on the model's slope; confidence High; dashed curve noted as above the points at 3 and 5 dBm | group_C, group_D, synthesis, methods | C-02, D-05 | no |
| 4 | C-03 rated Contradicted, Major | Partially Supported, Minor; moved to minor points | group_C, synthesis | C-03 | yes |
| 5 | B-07 rated Contradicted although agreement holds up to -10 dBm | Partially Supported, Major | group_B, synthesis | B-07 | yes |
| 6 | [C-001] described as reporting the locus from quasiparticle heating | wording narrowed; status corrected | group_D, synthesis, ref_20, citations | D-01, D-04 | no |
| 7 | A-07 text attributed "inelastic" to [C-005] | each source now described separately | group_A | A-07 | no |
| 8 | C-010 identifier gave a year mismatch | journal DOI | citations | none | no |
| 9 | Main issues renumbered after corrections 1 and 4 (old I-2, I-3, I-1 are now I-1, I-2, I-3; old I-8 removed) | renumbered | synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its uncorrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Mattis and Bardeen 1958); no statement or verdict rests on it. C-004 was read as an abstract only.
