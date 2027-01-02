# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by `verify_citations.py`); source contents were checked against the copies read in Phase 4, held in the work folder

## 1. Sources

No source had an error or could not be opened. The record lookup matched all eight entries (titles that the lookup could not match because of markup or short reference text were compared by hand). The quotations of C-002 to C-008 were matched mechanically; that of C-001 was checked by hand because its two-column layout interleaves the sentence. The statements attached to C-001 (phonon, 15-35 meV linear range), C-002, C-003, C-004, C-005 and C-006 were checked in the source text, and C-004 Figs. 3 and 4 and C-006 Fig. 4 on the page images. C-003's figures and supplement were not available.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

`used_for` was completed: C-001 (checklist), C-002 (B-05, checklist), C-003 (B-05, E-02), C-005 (B-05).

## 2. Numbers

Recomputed from the vector paths of the paper's Figs. 2, 3 and 4 and from renders of Fig. 5 at 900 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-09, I-2 (old) | 13.5 vs 1.5 GPa σ1 crossover 350-370 cm-1 | 349 (Nb), 368 (Ta) | sign change of the difference of Fig. 2 curves | yes, but against the wrong baseline for a statement about "above Pc"; against 7.8 / 7.9 GPa it is 552 cm-1 in both |
| B-09 (old) | ∫σ1 175-800 cm-1 +16% / +19% (top vs 1.5 GPa) | +16.0 / +19.1% | trapezoid on Fig. 3/4 curves | yes; against 7.8 / 7.9 GPa it is -8% / -19%, and 800-2000 cm-1 is +12% / +17% |
| B-08, I-1 (added) | ∫σ1 175-550 cm-1 | peaks at 9 GPa (Nb, 6.54) and 7.9 GPa (Ta, 8.83); 5.27 and 5.66 at the top pressure (1e5 Ω-1cm-2) | -19%, -36% | new |
| B-08 | half of the 800 cm-1 rise by 6.1 GPa (Nb) | 49% | (1549-1238)/(1876-1238) | yes |
| B-10, I-2 | Drude fits at 1.5 GPa: 5080/141, 4260/110 | 5087/140, 4275/109 | least squares on the plotted outline | yes |
| B-10, I-2 | at top pressure: 3720/38 (Nb), 4020/34 (Ta); σdc 6100, 7900 | 3834/35.8, 3930/35.5; σdc 6850, 7250 | ωp²/(60γ); rms 1.06-1.08 Ω-1cm-1 for any γ of 34-38, σdc 6100-7900 | within the fit uncertainty, which was not stated; values replaced by rounded ones with a range |
| B-03 | 28-31 times | 27.9, 31.1 | (4261/807)², (4500/807)² | yes |
| B-05 | Drude weight falls 40-50% | 51% (Nb), 45% (Ta) | 1-(3.86/5.49)², 1-(4.02/5.40)² | yes |
| F-03, I-7 | onset 134 meV = 1080 cm-1 | 134 meV = 1081 cm-1 | 2 × 67 meV × 8.066 | yes |
| C-03 | electron contours grow | red: larger at 4 GPa, about a third of the 0 GPa area at 14 GPa; outer green about 15% smaller at 14 GPa, larger in total with new pockets | filled areas on the render | no; see corrections |
| E-08 | c/a 3.37, 3.33, 3.32, 3.29-3.31 | 3.370, 3.335, 3.323, 3.295-3.310 | C-004 Fig. 3(c) | yes |

## 3. Quotations

All 49 claim texts were matched against the paper's text. A-04 and A-05 had lost a space after "cm−1" at a line break; it was restored. E-05 is not matched because page 8/9 and the Fig. 7 caption split the sentence; checked by hand, it is verbatim.

## 4. Consistency

Before the corrections, `build_claims.py` found no difference between the blocks, the synthesis table and `claims.json`. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-09 | The sentence compares with spectra at Pc, not at 1.5 GPa; weight below 800 cm-1 does fall | no | verdict and severity lowered (Contradicted, Major to Partially Supported, Minor) | Sec. III A p.6 ("Above this critical pressure") and Fig. 2(b,d): the redistribution stands with a crossover near 550 cm-1 |
| B-09 | Above Pc weight moves from below 800 cm-1 to above it | no | verdict raised to Supported; severity removed | Fig. 2(b,d): -8% / -19% below 800 cm-1, +12% / +17% at 800-2000 cm-1 |
| B-08 | "This behavior" includes the turnover of low-frequency weight and of ωp, not only the interband rise | no | verdict Unsupported to Partially Supported; severity kept | Sec. III A p.6; Figs. 3(c), 4(c): a change of trend is shown, a phase transition is not |
| E-01, E-03 | Several quantities turn over near 7-9 GPa in both compounds; new pockets appear between 6 and 10 GPa | in part | answered with evidence; verdicts kept | — |
| C-03 | The contours shrink at high pressure | no | severity lowered (Major to Minor); finding replaced | Sec. V p.10 ("shrinking and fragmentation of the electron and hole pockets") with Fig. 5(c): with the labels exchanged back, that sentence stands for the plane shown |
| D-03 | Neither published X-ray study reports an anomaly at Pc; the transition near 2 GPa is far from it | in part | verdict Contradicted to Partially Supported; severity kept, since the 1T' report is not addressed | Sec. IV p.8 ("at Pc") |
| F-02 | The comparison with [43] is of σ1,inter, which rises in Fig. 4(e) | in part | verdict Unsupported to Partially Supported; severity lowered (Major to Minor) | Sec. III A p.5 and Fig. 4(e); no conclusion in Sec. V rests on it |
| B-05 | The text itself allows a change of m* | yes | none | — |
| B-10 | "Metallic character" means ωp (Sec. IV p.9) | in part | answered in the block and I-2; severity kept (headline rule) | — |
| C-05 | The wording is "linked to", "imply" | yes | none: no Fermi velocity or plasma frequency is calculated | — |
| C-07 | Electronic structure evolves without structural input | yes | wording on topology changes corrected | — |
| D-02, E-02 | Raman data are in the supplement; one earlier study agrees | yes | none | — |
| E-04 | The text calls the transport data heterogeneous | yes | none | — |
| E-06 | No passage shows release data | yes | none | — |
| E-09 | "We relate" is a proposal | yes | none | — |
| F-03 | Stated as alignment with theory | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A statement about spectra above Pc was tested against 1.5 GPa | Recomputed against 7.8 / 7.9 GPa | group_A, group_B, 05, 06, figure | A-09, B-09 | A-09 Contradicted/Major to Partially Supported/Minor; B-09 Partially Supported/Major to Supported |
| 2 | Electron and hole labels of Fig. 5(c) taken from the caption, which Fig. 5(a,b) contradicts; contour sizes misread | Block and summary rewritten | group_C, 06 | C-03, C-05 | C-03 severity Major to Minor |
| 3 | B-08 judged on the interband rise alone | Turnover of low-frequency weight added | group_B, group_E, 06 | B-08, E-01 | B-08 Unsupported to Partially Supported |
| 4 | A-04 marked Supported although the level of 0.8 is not shown below 800 cm-1 | Block written out | group_A, 06 | A-04 | Supported to Partially Supported/Minor |
| 5 | D-03 marked Contradicted although the narrower statement about Pc holds | Block revised | group_D, ref_21, ref_22, 06 | D-03 | Contradicted to Partially Supported (Major kept) |
| 6 | F-02 rated as if the comparison were of total σ1 | Block revised | group_F, 06 | F-02 | Unsupported/Major to Partially Supported/Minor |
| 7 | High-pressure Drude values given without their uncertainty | Rounded values and range | group_B, 05, 06 | B-10 | no |
| 8 | "Nothing is special at 7-8 GPa" overlooked pockets appearing between the 6 and 10 GPa panels | Reworded | group_C, group_E, 06 | C-07, E-03 | no |
| 9 | Lost spaces in two claim texts | Restored | 02, group_A, claims.json | A-04, A-05 | no |
| 10 | Figure showed the 1.5 GPa comparison | Replaced by a crop of Fig. 2(b,d) with 550 and 800 cm-1 marked; credit kept | figures, 06 | A-09, B-09 | no |

Issues in the synthesis were renumbered: the former I-2 (A-09, B-09) and I-5 (C-03) are no longer Major.

Final sweep: after corrections, no source is marked as an error. The open questions in `00_extraction.md` are left as written at Phase 0; Q-1 and Q-7 are settled by rows 1 and 2.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not checked in this phase: C-007, C-008 beyond their quotations; the C-005 magnetoresistance and Hall values against its figures; Figs. 6 and 7 values other than by the earlier phases.
