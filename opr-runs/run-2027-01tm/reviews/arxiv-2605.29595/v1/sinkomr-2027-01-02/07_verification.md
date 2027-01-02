# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Bac et al., npj Quantum Mater. 7, 46 | abstract and selected passages of the preprint | error | unsupported | dropped from E-03; access lowered from full_text to abstract |

Valid: C-001, C-002, C-004, C-005, C-006, C-007 (6 sources). The record lookup (`verify_citations.py`) matched all 7 records. The quotations of C-001, C-004, C-005 and C-006 and the facts attached to them under Critical and Major findings were searched for in the opened texts. The C-006 dates (arXiv 23 April 2026; published online 20 May 2026) were confirmed from the arXiv listing and the Crossref record. C-005 was checked against its abstract. C-007 was read as a preprint: its finding is only that no frequency test was found there.

## 2. Numbers

Marker and path coordinates were extracted independently from `pdftocairo -svg` pages 3, 5 and 7.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 exponents | 1.85 ± 0.05, 2.17 ± 0.11, 2.30 ± 0.19 | 1.845 ± 0.054, 2.165 ± 0.109, 2.310 ± 0.186 | least squares of a·I^k to 13, 16, 19 markers, each panel with its own axis origin | yes |
| B-03 guide curves | not stated | 1.84, 2.16, 2.74 | log-log slope of the drawn paths above 0.3 µA | added |
| B-03 anchored predictions | 0.08 µV, 0.016 µV, 13.5 µV | same | 0.53×(0.84/1.24)^5; 0.254×(1.00/1.48)^7; 1.693×2^3 | yes |
| D-06 fit | α 1.66 ± 0.07, β -979 ± 42 | 1.663 ± 0.068, -978.6 ± 42 | 11 markers | yes |
| D-06 cancellation | 1.02e6, -0.98e6, 4 % | 1.020e6, -0.979e6, 4.0 % | α×613 + β = 41e3 | yes |
| D-06 extrapolation | 33 times | 32 times | 604.1 / 18.7 | corrected |
| D-06 power form | (σ²)^25, rms 0.34 | 24.4, rms 0.36 | free log-log fit (rms 1.23 for the line) | corrected |
| D-06 halves, residuals | -800, -1225; +2.0, -1.6, +2.0 | same | separate fits to points 1-6 and 6-11 | yes |
| E-05 Fig. 3d | 2ω 2.4e-6, 5ω 7e-7, 7ω 1.4e-7, 4ω 1.6e-7 | 2.24e-6, 6.74e-7, 1.33e-7, 1.49e-7 V | marker centres on the log axis | corrected; ratios hold |
| E-01 Fig. 3a | 2ω varies by about 5 µV | 6.5 µV (5ω 6.6, 7ω 1.9, 3ω 27) | peak to peak of trace paths, 3.75 pt per µV | corrected |
| E-03 fields | ±6.3 T against about 7.5 T | -6.27, +6.39 T; 7.5 T | dashed-line positions; Fig. 3c by eye | yes |
| C-02, B-03 power | 0.5 µW, 0.03 K, 0.7 nW | same | (80 µA)²×75 Ω; ×6e4 K/W; (2 µA)²×184 Ω | yes |

Fig. 1c panel check: the ordinate is in µV (the text extraction reads "mV"; the rendered page shows µV). The current axis is the same in all three panels. The values are signed, with 5ω negative; an odd nonlinearity expanded in harmonics gives alternating signs, so the signs do not bear on the comparison. The 3ω markers stop at 1.00 µA, where they reach the top of the panel. Whether the plotted quantity is X, Y or a background-subtracted value is not stated.

## 3. Quotations

All 32 claim texts were matched by `build_claims.py`: 26 exactly, 5 as words only (B-01, B-03, D-05, E-07, F-01; subscripts and symbols), 1 not found (D-03, split across pp. 4-5 around Fig. 2; checked by hand, verbatim). One quotation inside a block was not verbatim: G-01 quoted p. 8 as "can not be compared directly"; the paper says "can unfortunately not be compared directly in the theoretical calculations". Corrected.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Critical) | A negative intercept is physically allowed, and with constant α and β the line itself explains the factor-2 change; the paper reports the same in other devices. | no; the block wrongly said the model allows a log-log slope of at most 1 | reasoning rewritten; verdict and severity kept: the near-equality follows from the steepness of any such line, constancy of α and β is untested, the residuals are curved and the signal is not shown to be cubic; other devices are not shown | — |
| G-01 (Critical) | The body says the analysis "indicate[s]" contributions; symmetry allows both terms. | yes | none; "candidates" is not the identification the abstract states | — |
| B-03 (Major) | Low-current points are noise, and higher-order terms mix in at high drive. | partly | answered with evidence (restricted and offset fits, guide-curve slopes) | — |
| C-05, C-07 (Major) | Details are in Supplementary Note 1. | yes | none; the note was not supplied and the exponents remain unexplained | — |
| D-03 (Major) | "Suggests" is hedged; signals are clear only in the ordered state, as in the sister compound. | no | answered with evidence; ref. 18 description corrected | — |
| D-07 (Major) | Supplementary Note 2 shows them. | yes | none | — |
| E-01, E-08 (Major) | 2ω is far below 3ω; the dominance holds at zero field. | yes | numbers corrected | — |
| E-03 (Major) | Device 2 may saturate lower than Device 3; 5ω has features at ±6.3 T. | partly | answered; confidence lowered to Medium; severity kept | — |
| E-05 (Major, Contradicted) | Meant as neighbour against neighbour. | no | answered: 3ω/2ω is 4 and 5ω/4ω 4.5 | — |
| E-06 (Major) | Ref. 18 says the Drude term ignores magnetic order. | yes | none | — |
| E-07 (Major) | The spin-flop features are unambiguous. | yes | none | — |
| G-02 (Major) | It is an outlook sentence. | yes | none; the title repeats it | — |
| B-04 (Minor) | "Almost exclusively" already allows exceptions. | no | verdict changed to Supported | p. 3: "so far almost exclusively been limited to the second and third harmonic orders"; one group's report in a sister compound is such an exception |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 said the model allows a log-log slope of at most 1; true only if β ≥ 0 | replaced by |β|/(ασ²) = 1 - 1/slope and a fair statement on negative intercepts | group_D, synthesis | D-06 | no |
| 2 | D-06 said the factor-2 change must come from something other than τ | reworded: the fitted line reproduces it if α and β are constant, which is untested | group_D, synthesis | D-06 | no |
| 3 | Extrapolation factor and power-law form | 32; (σ²)^24.4, rms 0.36 | group_D, synthesis | D-06 | no |
| 4 | B-04 judged against a stronger claim than written | Supported, no severity; citation kept as a note | group_B, synthesis, ref_uncited | B-04 | yes: Partially Supported / Minor to Supported |
| 5 | D-03 said ref. 18's abrupt change at T_N was in the transverse signal only | it is reported in V_xx too (peak, then sharp drop) | group_D, citations | D-03 | no |
| 6 | C-008 cited for surface spin transitions near 6 T; listed as full text | dropped; access abstract | group_E, synthesis, citations | E-03 | no (confidence High to Medium, on the device-to-device judgement) |
| 7 | Fig. 3d and 3a readings | vector values | group_E, synthesis, extraction | E-01, E-05 | no |
| 8 | G-01 quotation not verbatim | corrected | group_G | G-01 | no |
| 9 | Supplement described only as "not available" | "not supplied with the preprint" (not in the PDF, no ancillary files) | synthesis | — | no |
| 10 | B-03 lacked the authors' own guide-curve slopes and offset fits | added | group_B, synthesis | B-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those relied on. Limits: C-005 was read as an abstract; C-002, C-004 and C-007 as preprints; the supplement of C-001 was not obtained. Background references of the paper that no review statement rests on were not opened.
