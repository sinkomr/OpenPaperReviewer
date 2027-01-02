# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Records of all five were looked up with `verify_citations.py` (5 matches; for C-005 the registry title carries markup, so the title was compared by hand and agrees). Each recorded quotation was found in the copy read in Phase 4, and the statement attached to it was checked there.

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). C-003, C-004 and C-005 were read as arXiv versions; the published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-02: σxy, σxx | 2.18, 2.09, 1.89; 0.64, 0.74, 0.92 | 2.18, 2.09, 1.88; 0.64, 0.74, 0.92 | h·ρ/(ρxx²+ρxy²) with Fig. 4g-i readings | corrected (D5 1.88) |
| I-1: geometry alternative | length/width near 3 gives 2.33 | ED Fig. 1d suggests about 2; then σxy 2.32, 2.28, 2.20 and σxx 0.34, 0.40, 0.53 | ρxx divided by 2 before inversion | corrected |
| D-03 | 10.9, 11.0, 11.1 kΩ vs 11.06 | same | Fig. 4g-i; 3h/7e² = 11.06 kΩ | yes |
| D-02: zero-field ratios | 0.66, 0.77, 0.95 | 0.66, 0.78, 0.95 | pixel reading of Fig. 4j-l | corrected |
| D-04 | D2 0.95 (low 0.93), D1 0.97 (low 0.96) | D2 0.95 (low 0.92), D1 0.965 (low 0.95); 0.91 in D2 at 0.19 T | blue pixels of Fig. 4j,k, both field signs, 0.2-0.29 T | minima corrected |
| D-06 | ρxy 2.1-2.4; D1 ρxx 2.0 ± 0.15 | ρxy 2.0-2.3; D1 ρxx 1.9-2.3 | independent line-integral fit on high-pass filtered maps, 0.4-2.8 T; cell area for 1.37°; 7/3 line gives Δν = 0.155 at 3 T | no, corrected |
| D-07 gaps | 0.016, 0.041 meV; 12-30 times below 0.51 | values read as printed; ratios 12.4 and 31.9 | 0.51/0.041, 0.51/0.016; the drawn fit lines reproduce the order of both values | range corrected to 12-32 |
| C-09 ratios | 1.21, 1.25, 1.27; σxy 4.1, 4.7, 5.5 | same ratios; σxy 4.10, 4.70, 5.35 | ED Fig. 6 readings, tensor inversion | corrected (5.4) |
| E-01 | subband holds 1/3; total 4/9 | same | three subbands of one band per moiré cell; 1/3 + 1/3 × 1/3 = 4/9 | yes |
| A-04 | 0.85 V/nm; 0.76-0.94; about 15% | 0.850; 0.756-0.944; 15% | 0.18 × 15.35/3.25, anchor ±0.02; (0.85 − 0.74)/0.74 | yes |
| C-08 | 20-27% above h/Ce² | 21-27% | ED Fig. 6g-i | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text by `build_claims.py`: 34 exact. E-02 was not matched because of a line-break hyphen ("valley-entangled") and was checked by hand; it is verbatim. Quotations used in the defence pass were read in the text.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the changes below; `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | ρxy reaches 3h/7e² in three devices with hysteresis and a dispersing ridge; the σxy shortfall depends on an unstated geometry | partly | geometry argument restated; verdict and severity kept, since no plateau and σxx of at least 0.3 e²/h hold either way | — |
| D-08 (Critical) | 7/3 differs from νC, and the paper offers mechanisms | yes | none | — |
| D-03 (Major) | peak agrees to about 1% | yes | none | — |
| D-04 (Major) | accuracy exceeds 98% at the 0.3 T linecut (Fig. 4g) | partly: a single point at another D | none; the claim is for all B > 200 mT, and D2 and D1 average 95-97% there and are still rising | — |
| D-06 (Major) | drawn 7/3 lines lie along the ridges; fits are in Supplementary Fig. 2 | partly | numbers corrected and the agreement with 7/3 stated; severity kept, since a fit with uncertainty is the missing evidence | — |
| D-07 (Major) | 0.51 meV is at 0.3 T, from data in Supplementary Fig. 6 | partly | answered with evidence: ED Fig. 8d at 0.3 T falls from 0.97 to 0.77 of 3h/7e² between 0.03 and 0.3 K | — |
| F-02 (Major) | the platform is offered for exploring anyons, not as a measurement of them | yes | none; the first half of the sentence still needs the fractional state | — |
| C-04 (Major) | the claim is about the set \|C\| = 1-7, which is wider than ref. 39's 3, 5, 6, 7 | no | verdict Partially Supported → Supported, severity Major → none | Abstract, Figs. 2-3 and ED Table 1 show \|C\| = 1-7; ref. 39 is cited on p. 2. The difference from ref. 39 remains as a note |
| C-09 (Major) | offered as a possible scenario, and only partial melting need occur before the background degrades | partly | severity Major → Minor | p. 4 "we consider a possible scenario"; Methods, Hartree-Fock: "suggestive, though far from conclusive". Abstract and conclusion do not rely on it |
| C-10 (Major) | the paper only says the observations support a picture and that it needs further work | partly | verdict Unsupported → Partially Supported, severity Major → Minor | p. 4 "a quantitative understanding of this mechanism requires further theoretical investigation"; Methods "far from conclusive". The data are compatible with the picture, and no conclusion depends on it |
| E-01 (Major) | offered as one of two possible mechanisms | partly | severity Major → Minor; verdict Contradicted kept, as the counting error stands | p. 5 "So far, we cannot rule out other mechanisms"; the Conclusion does not use either mechanism |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 rated as a priority failure although the claim as written holds against the source used | Supported; kept as a note | group C, synthesis, ref_39 | C-04 | yes |
| 2 | C-09, C-10 rated Major despite the paper's stated caveat | Minor; C-10 Partially Supported; moved to minor points | group C, synthesis | C-09, C-10 | C-10 |
| 3 | E-01 rated Major though no conclusion rests on it | Minor | group E, synthesis | E-01 | no (severity) |
| 4 | Geometry alternative (length/width 3) ignored the layout drawn in ED Fig. 1d | σxy stated under both readings of ρxx | synthesis, group D, methods | D-02 | no |
| 5 | Slope ranges too narrow, D1 ρxx centred on 2.0 | 1.9-2.3, compatible with 7/3 and 2 | group D, synthesis, methods | D-06, D-02 | no |
| 6 | Small reading and rounding errors (D5 σxy, D1 zero-field ratio, D-04 minima, 5.5, 12-30) | values corrected | groups C, D, synthesis, extraction | C-07, C-09, D-02, D-04, D-07 | no |
| 7 | Answer to the 0.3 T objection on the gap was missing | ED Fig. 8d temperature dependence added | group D, synthesis | D-07 | no |
| 8 | Arrhenius crop included fragments of neighbouring panels | recropped | figures/edfig8cf.png | D-07 | no |
| 9 | Priority comparison limit not stated | added to Appendix C | synthesis | C-04 | no |

Figure crops: `fig4ghi.png` shows Fig. 4g-i and `edfig8cf.png` shows ED Fig. 8c,f, as their captions say.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review cites. Supplementary Figs. 1-12 and source data were not available.
