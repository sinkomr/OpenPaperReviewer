# Verification log

Done in a fresh context: yes
Web access: yes

Numbers were recomputed from the paper's PDF with new code. The reviewer's working code and data were not read.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Murakami et al. 2021 | full text | error | unsupported | The review said the source starts and ends trajectories at zero separation. Its footnote 74 uses one lattice site for the Mott case, as the paper does. Statement removed from C-01 and the reference block. No verdict rested on it. |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (14 sources). C-013 and C-014 were unverified and have now been opened (publisher abstracts); the correction to C-014 (doi:10.1038/nature20809) was read and does not affect its conclusions. The record lookup matched 14 entries. The lookup for C-013 was rate-limited, and its authors, title, journal, volume, page and year were confirmed on the publisher page instead.

Supporting quotations for full-text sources and arXiv abstract were matched against the opened text; journal abstracts for C-004 to C-006 and C-009, C-010, C-012 were read through OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, Fig. 2 whole-trace fits | 0.27-0.31 fs/eV; H10-H6 0.52-0.64 fs | 0.25-0.33; 0.47-0.79 (all columns: 0.28; 0.54) | Color bar inversion of the five embedded images, sinusoid plus drift fits, 15 column and window choices | yes, within wider range |
| B-05, "about 0.3 or more, not 0.19" | value does not follow | 0.18-0.23 from first-maximum positions (all columns) | Smoothed maximum or parabola near the first peak, where the green dots sit (about 0.55, 0.78, 0.9, 0.96 fs); 0.22-0.31 with one-period fits | **no** |
| B-05, Fig. 4a oscillations | 0.49-0.66 fs for H10-H6 | 0.47-0.62 fs; four-order slope 0.12-0.27 in central windows | High-passed vector curves, common-period fits; H12 fits are poor | yes for H6-H10; H12 changes the picture |
| C-01 field | 0.48 V/A | 0.485 V/A | 6.3 x 0.30 V / 3.9 A | yes |
| C-01, E0 = 6.3 | x_max 1.19, 1.80, 2.26, 2.66 a; slope 0.201 | 1.19, 1.80, 2.26, 2.66 a; delays 0, 0.22, 0.33, 0.44 fs; slope 0.204 | New Bethe-ansatz dispersion (E_g 6.55-14.55 t_h) and Eqs. S2-S12; short branch | yes |
| C-01, 0.21 V/A | x_max 1.30, 2.29, 3.10, 3.90 a; 0.36 fs/eV | the same; 0.359 | E0 = 2.73 | yes |
| C-01, 0.13 V/A | 0.6 fs/eV | 0.61 (H6-H10; H12 not reached) | E0 = 1.69; 0.21 x 2/3.2 = 0.131 | yes |
| B-06, emission slope | 0.61 fs/eV | 0.606 (0.646 over H6-H10) | recombination time against photon energy, E0 = 6.3 | yes |
| C-07 | maximum order about 7.1 | 7.1-7.2; strict bound 8.6 | E0 = 0.68 | yes |
| C-02 | 1.13 eV and 1.96 eV gaps | 1.13, 1.96 | 3.77 and 6.55 x 0.3 eV | yes |
| C-03 | 155, 110, 77.5 fs | 155, 110, 77.5 | 30 x 2.19 = 65.8 fs; x 2.355; / sqrt 2 | yes |
| E-02 | 0.0049, 0.025, 0.065, 0.152, 0.254 | 0.0046, 0.025, 0.065, 0.156, 0.261 | moments of the min-max scaled vector curves | yes |
| E-03, symmetric window | 0.070, 0.024, -0.026, -0.045, -0.005 | 0.011, 0.000, -0.009, -0.011, 0.007 (fitted centers); -0.05 to 0.07 (maximum-based centers) | window symmetric about each center | conclusion yes; values replaced |
| E-03, symmetric Gaussian | -0.03 to 0.19 | -0.02 to 0.19 without baseline; -0.01, 0.03, 0.07, 0.17, 0.28 with fitted baseline | Gaussian (plus constant) on 0-200 fs | yes; the with-baseline values now quoted |
| E-01 | H4-H12 centers differ by 25 fs | 25.0 fs; stars 22.7 fs | Gaussian fits; star positions | yes |
| A-03 | field ratio 1/173; 27 times | 1/173; 27 | sqrt(2e7/6e11); 9e-4/3.3e-5 | yes |
| B-03 | H4 amplitude 0.018 against 0.05-0.08 | 0.012 against 0.030-0.041 | sinusoid fits, all columns | ratio similar; absolute values removed |

## 3. Quotations

All 28 claim texts were compared mechanically with a non-layout extraction. 22 matched exactly; B-02, B-06, C-02, C-05, E-03 and E-06 were matched after extracting the two columns separately (line-break hyphenation). None was mislocated or altered.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py`. No verdict, severity or confidence differed between the blocks and the synthesis table after the corrections below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | 0.19 is the slope of the fitted first maxima marked in Fig. 2 | no | verdict and severity lowered (Contradicted/Major to Partially Supported/Minor) | Fig. 2 and caption (p. 3): the dots mark the delay of maximum yield; positions there give 0.18-0.23, so the sign and the comparison stand; only an uncertainty is missing |
| E-03 | The envelope maxima really do move earlier, so emission is concentrated earlier | partly | verdict lowered (Contradicted to Unsupported); severity kept | Fig. 4a stars and p. 4: the shift is real, so the data do not contradict concentration toward early times; skewness still does not show it, and the asymmetric profile and late suppression lose this support |
| E-04 | Carrier-induced dephasing is established [70, 90] and higher orders peak earlier | yes, E-04 | none | — |
| E-05 | The claim is hedged ("can be understood"); longer excursions are computed | yes | none; the SI caveat does not reach the abstract | — |
| E-06 | Stated as an order-of-magnitude estimate (p. 5; SI II) | yes: the number is not a measured length at all | none | — |
| F-01 | The order-dependent phase shows sub-cycle coherence | yes | none | — |
| C-01 | 0.21 V/A is only "similar to the experimental conditions" | yes: plotted values need 0.48 V/A | none | — |
| C-04 | Sign and magnitude agree, and at 0.21 V/A (0.36) the model is near the whole-trace estimates | partly | answered in the block; kept Major (headline claim, narrower form) | — |
| B-06 | Two-color optimum phase is the accepted in-situ chirp method, and the paper compares it forward with the model | yes: the model's emission slope is three times the measured slope and the paper does not convert | none; a judgement experts may weigh differently | — |
| D-01 | An order-dependent phase is the accepted signature of recollision [C-002, C-014], and theory expects doublon-holon recombination [C-001] | partly | answered in the block; kept, confidence Medium; a judgement | — |

Severities of the other Major findings were re-rated on the rubric's tests and unchanged.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 said the figure data do not give 0.19 | First-maximum positions recover it; range stated | group_B, 05, 06 | B-05, C-04 | yes: B-05 Partially Supported, Minor |
| 2 | Main problem I-2 rested on B-05 | Removed; moved to minor points; later issues renumbered | 06 | B-05 | — |
| 3 | C-04 used 0.29 and was blocked by B-05 | Range 0.19-0.33; blocked by C-01 only | group_C, 06 | C-04 | no |
| 4 | Misread of C-001 (zero separation) | Removed | group_C, ref_62, citations.json | C-01 | no |
| 5 | E-03 window-test values not reproduced; verdict too strong | Values replaced; Unsupported | group_E, 05, 06 | E-03, E-04 | yes: E-03 Unsupported |
| 6 | C-013, C-014 unverified | Opened and confirmed | citations.json, ref_33_34, group_B, 06, run.json | B-04, D-01 | no |
| 7 | [86] abstract's mention of zigzag Ca-doped SrCuO2 omitted | Added | group_A, ref_84-86 | A-01 | no |
| 8 | D-01 did not answer the standard reading of the two-color phase | Added | group_D | D-01 | no |
| 9 | B-03 amplitudes, C-07 bound | Restated | group_B, group_C | B-03, C-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the removed statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Dudovich 2006 and Vampa 2015 were read in abstract only.
