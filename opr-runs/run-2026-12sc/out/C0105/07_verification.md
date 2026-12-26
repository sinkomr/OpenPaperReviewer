# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Records looked up with `verify_citations.py`: four match; C-003, C-005 and C-006 differ only in year (preprint year against journal year, the latter as given in the paper's reference list). Supporting quotations of C-002 to C-007 were found in the copies of the arXiv versions read in Phase 4 (C-003, C-004 and C-007 across line breaks, checked by eye). C-001 is the paper itself. Published versions were not opened.

## 2. Numbers

Recomputed from the PDF's vector paths, with new scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1: Fig. 2(b) drawn curve | Γ2 1.78 | 1.80 (FWHM 0.574 MHz) | fit of Eq. 6 to the path; FWHM = Γ2/π | corrected |
| B-03: Fig. 2(b) data | 1.82 ± 0.06 | 1.82 ± 0.06 | 201 points, free baseline | yes |
| B-03: Fig. 2(a) map | 1.40-1.47 | 1.37-1.53 | colour map inverted, lowest powers | yes, as "1.4-1.5" |
| B-04: B3c, B3d, B4d drawn curves | 0.59 MHz (1.88) | 0.59 MHz (1.84) | as above | corrected |
| B-04: B4e, B4f drawn curves | 0.59 MHz | 0.49 MHz (1.54) on printed labels | labels 6.813-6.818 and 6.924-6.929 span 5 MHz; the review had assumed 6 MHz | **no** |
| B-04: data, B3c, B3d, B4d-f | 1.63, 1.87, 1.84, 2.36, 3.05 | 1.64, 1.87, 1.84, 1.98, 2.56 | as above, printed labels | **no** for B4e, B4f |
| B-04: ratio to quoted | 1.4-1.7 | 1.3-1.6 (6 GHz: 1.3-1.5) | 1.44, 1.48, 1.56, 1.34, 1.40; Fig. 2(b) 1.34 | **no** |
| B-06, I-1: change of A_L | 1.1-2.3 dB | 1.1-1.8 dB at 6 GHz | 10 log10(1.3), 10 log10(1.5); refit of Fig. 2(c) with scaled rates gives 1.14 and 1.76 dB | corrected |
| A-04: refit and bound | 74.28 and 73.12 dB, rms 0.0193; 1.0-1.5 dB | same | 34 points; Γnr = 2Γ2 − Γ1 | yes |
| B-05: Fig. 2(c) offset | 76.3 to 73.7 dB | 76.3 to 73.5 dB | 4.159 and 4.537 pt/dB | corrected |
| C-06: Fig. 4(a) offset | 86 to 82 dB | 86.0 to 82.0 dB | 3.740 and 3.400 pt/dB | yes |
| C-03: χ², differences of H_r | 35.7; up to 11 dB | 35.7; about 11 dB (HP2) | weighted mean 78.9 dB; Fig. C3(b) read again | yes |
| D-04: means | 79.9, 76.0, 75.38, 63.39 dB; relative sd 1.45 | 79.93, 75.97, 75.38, 63.39; 1.449 | linear mean less 4.56 dB (6 GHz) or 0.71 dB | yes |
| D-04: uncertainty, 6 GHz | ±6.1 dB | 6.1 dB with a second-order conversion (4.8 first-order) | k about 1.29 | yes |
| E-04, I-3: overlap | 68.5-82.3 dB, factor 24 | 68.6-82.2 dB, factor 23 | 75.4 ∓ 6.8; 10^1.36 | corrected |
| E-04: distance from LP mean | HP1 6.7, HP3 2.1 | 6.7, 2.1 | combined uncertainties | yes |
| Random: B-02 minimum | 0.055 | 0.055 | (1 − 0.765)² | yes |
| Random: B-07 χ², p | 3.3, 0.19; p 0.06 | 3.3; χ² 5.6, p 0.06 | Table 1 | yes |
| Random: B-10 difference | 1.07 dB | 1.07 dB | 75.74 − 74.67 | yes |
| Random: C-04 half and full differences | 2.5-6.2; 1.3-3.1 dB | same | relative to the uSimmics value | yes |

## 3. Quotations

All 40 claim texts were matched with `build_claims.py`: 38 exact, E-06 as words only, B-10 not found because a page break and Table 1 split it. Both were checked by hand and are verbatim. Page numbers of claims from the end of Sec. 5 and the conclusions were one too high (B-06, D-02, D-04, E-03 to E-07, F-03, F-06 and some basis lines); corrected.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Intrinsic loss is far below Γ1: the same chip shows T1 = 28 µs | partly | severity Major to Minor | SM C.5, Fig. C6, pp. S16-S17: HP3 total relaxation near 0.04×10^6 s^-1, about 2 % of LP Γ1, so A_L moves under 0.1 dB and the values stand |
| B-03, B-04 | The drawn curves are a plotting slip; the fits are right | yes: the data points are wider too | verdicts kept; figures corrected | — |
| B-04 | The B4 frequency labels are rounded or wrong | no | answered with evidence: B3 labels span 6 MHz exactly and curve depths do not depend on the frequency scale | — |
| B-06 | p. 11 excludes Type B terms | yes | kept Major: the rate mismatch is not a stated limitation | — |
| C-03, D-04, C-07 | The paper says the dispersive values are less reliable and blames H_r | yes | kept Major: the abstract still gives means and a range as results, and p. 11 uses the overlap as support | — |
| D-01 | Three qubits with scatter and coverage factor are repeated measurements | partly | severity Major to Minor; no longer marked headline (it describes the method) | pp. 10-11, five-step recipe: rewording the sentence leaves every conclusion standing |
| E-04, E-05 | Only a "first step" is claimed and more work is said to be needed (p. 12) | partly | kept Major: the agreement is still offered as "Most importantly" and as validation | — |
| F-02, F-03 | "Quantitative" means referred to feedline power | yes | kept Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Figs. B4(e,f) read with a 6 MHz span against 5 MHz printed labels; "all five curves 0.59 MHz", data 2.36 and 3.05, ratios 1.4-1.7 | rewritten from recomputed values | 00, 03 (B-04), 05, 06 | B-04, B-06 | no |
| 2 | Shift in A_L of 1.1-2.3 dB rested on those ratios | 1.1-1.8 dB at 6 GHz | 03 (B-06), 06 | B-06 | no |
| 3 | Figure showed the B4 panels on the wrong scale | redrawn with the three 6 GHz panels; caption rewritten | figures/lp_linewidths.png, 06 | B-03, B-04 | no |
| 4 | A-04 rated Major | Minor; moved to Sec. 4 of the synthesis | 03, 06, claims.json | A-04 | no (severity) |
| 5 | D-01 rated Major and marked headline | Minor, not headline; finding I-4 moved to Sec. 4, I-5 renumbered I-4 | 02, 03, 06, claims.json | D-01 | no (severity) |
| 6 | Small numbers (drawn-curve Γ2, Fig. 2(c) offset, overlap range and factor) | as in section 2 | 03, 06 | B-03, B-05, E-04 | no |
| 7 | Page numbers one too high | corrected | 00, 01, 02, 03, 06 | listed in section 3 | no |
| 8 | Citation verification given as partial although every cited source was opened | all | 06, run.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review cites. The paper's background references ([1]-[15], [22]-[34]) were not checked and no finding rests on them.
