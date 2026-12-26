# Verification log

Done in a fresh context: yes
Web access: yes (journals.ioffe.ru was refused by the network policy)

## 1. Sources

No entry in `citations.json` was found in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). C-001, C-002 and C-003 were re-read for the passages the findings rest on; for C-004 to C-008 the recorded quotation was matched in the downloaded text. All were read as arXiv versions.

Record lookup: seven entries matched; C-003 differed only in year (arXiv 2020, journal 2021). Its identifier was changed to the journal DOI, which matches. Crossref records were also re-checked for the triage statements on [7] and [14]; the DOI given for [21] returns 404.

## 2. Numbers

Fig. 4a and Fig. 3a were re-extracted from the PDF's vector paths, calibrated on the axis ticks (red marker reads 4.2606 GHz). The 3x3 model was rebuilt independently.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1 table, at 4.241 / 4.245 GHz (full, effective, unperturbed) | 2.85, 3.42, 2.84 / 17.7, 27.0, 16.0 | 3.0, 3.7, 3.0 / 17.9, 27.4, 16.1 | log-scale interpolation of the paths | no, corrected |
| same, at 4.261 GHz | 32.1, 49.6, 27.5 | 31.5, 48.2, 27.0 | as above | no, corrected |
| same, at 4.2525 / 4.2725 / 4.30 GHz | 51.1, 37.6 / 17.8, 17.6, 14.9 / 6.4, 5.4, 5.1 | 50.4, 37.1 / 17.5, 17.4, 14.7 / 6.3, 5.3, 5.1 | as above | no (small), corrected |
| same, at 4.36 GHz | 1.74, 1.39, 1.38 | 1.73, 1.39, 1.38 | as above | yes |
| D-04: effective below full above | 4.272 GHz, D < 18% | 4.2721 GHz, 17.8% | crossing of the two paths | yes |
| D-05: unperturbed low by | 14-26% | 14-26% | ratios 0.74-0.86 on the high branch | yes |
| D-02: no effective value between | 4.2465-4.2609 GHz | 4.2464-4.2608 GHz | path end points (D = 49.9%) | yes, digits corrected |
| D-03: unperturbed peak | 37.9% | 37.3% | path maximum | no, corrected |
| I-1: large-detuning ratio | 0.78 | 0.777 | 1/(1 + (7.861/14.675)^2) | yes |
| C-07 estimate | 1.07% | 1.07% | (14.675/161)^2 x 1.29 | yes |
| C-03 per-state weights | 24.5 and 6.0%; 0.95 and 0.09% | 24.5 and 6.0; 0.95 and 0.09 | 3x3 diagonalisation, Q tuned to minimum splitting | yes |
| §2 of synthesis | 48.5, 30.5, 1.04% | 48.45, 30.47, 1.04 | as above | yes |
| B-04, B-05 (curve readings) | 0.47; 7.4 and 1.0 MHz | 0.47; 7.39 and 1.0-1.1 MHz | Fig. 3a paths | yes |
| B-04 estimate | 0.48 MHz | 0.48 MHz | 0.234 - 7.861 x 14.675/161 | yes |
| B-06 | 5.56 MHz | 5.56; curves cross near 5.37 | sqrt((61.79 + 0.055)/2) | yes |
| A-02 | 29% | 29% of 7.2e-4; 32% of 6.5e-4 | 2.1e-4 over either total | yes, second total added |
| A-04 | 2.855 GHz minima | 2.855 GHz; maxima 5.307, 5.184 | charge-basis diagonalisation | yes |
| C-05 | 49%, "linear model gives 44%" | not obtainable from the quoted frequencies with gC-bus | splitting 27.83 MHz < 29.35 MHz | incomplete, see corrections |

## 3. Quotations

All 39 claim texts were matched by `build_claims.py`: 26 exact, 3 as words only, 10 not found because of symbols and line breaks. The 13 not matched exactly (B-02 to B-08, B-10 to B-12, D-02, E-02, E-04) were compared by hand with the extracted text and are verbatim. None belongs to a Critical or Major finding. The symbol in B-08 (f_C^c) was checked on the page image.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No difference remains between blocks, synthesis Appendix A and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | Sec. IV recaps Sec. III, which limits the upper estimate to near the critical point and states the high-frequency underestimate; in the gap the method can be read as D of at least 50% | partly | reply answered in block; severity kept Major, confidence High to Medium | — (the Sec. III restriction is dropped in the Sec. IV conclusion) |
| D-05 | "Reliable" means points of D; Sec. III already states the underestimate at high frequency | no | severity lowered Major to Minor; headline flag removed | Sec. III, p.5: "the second and third methods slightly underestimate D in the high-frequency region". The recommendation to rely on the method only at low D stands, because the error there is about 0.4 points |
| D-06 | Hedged by "straightforwardly"; N coupler eigenstates would need identifying | partly | answered with evidence; unchanged | — |
| E-05 | Hybridised states of the resonant pair have unequal coupler weights that separate measurements do not show | no | answered with evidence; verdict and severity kept, confidence High to Medium | — |

The D-05 headline flag was removed because the sentence is a caveat on one method in Sec. IV, not in the abstract; D-04, the paper's recommendation for use, stays headline.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4a readings off, mostly on steep parts | Replaced with re-extracted values; type-3 peak 37.3% | 00, 03 (C, D, E), 06 | C-04 to C-07, D-01 to D-05, E-05 | no |
| 2 | C-05 and C-06 did not say that the quoted frequencies with gC-bus do not give 49% or 26% | Added: no real solution and 30%; coupling used in Eq. (6) not stated | 03 (C), 06 | C-05, C-06 | no |
| 3 | "No solution" stated as if read from the figure | Reworded as no value plotted, with the inversion argument and the text's own reading | 03 (D), 06 | D-02, D-04 | no |
| 4 | D-05 rated Major although the paper states the underestimate | Minor, headline no, confidence Medium | 02, 03 (D), 06 | D-05 | severity only |
| 5 | D-04 and E-05 confidence High for judgements experts might weigh differently | Medium | 03 (D, E), 06 | D-04, E-05 | no |
| 6 | I-1 did not say the full and reduced values are different quantities (sum over two states, one mode) | Added | 06, 03 (D) | D-04 | no |
| 7 | A-01, A-02 gave ratios against one total only | Added ratios against the measured CZ error | 03 (A) | A-01, A-02 | no |
| 8 | Triage said a publisher lists the paper of [21]; no record of it could be confirmed here (host refused) | Clause removed | 01 | none | no |
| 9 | [14] correction note garbled | Reworded: the Crossref record flags a correction under its own DOI | 01 | none | no |
| 10 | C-003 identifier year differed from the reference | Journal DOI | citations.json | none | no |
| 11 | Citation verification marked partial although every entry is confirmed | all | 06, run.json | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. Background references of the paper were checked as records only, [23] was not checked, and the published JETP Letters text of the paper was not read.
