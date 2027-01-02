# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Yang et al., PRX 11, 011003 | full_text (arXiv:2006.07216v1) | error | unsupported | narrow: no hysteretic multi-step loops of a finite stack are reported; kept for layer-number and parity dependence, even-layer surface hysteresis, multi-step transitions |
| C-009 | Sass et al., PRL 125, 037201 | full_text (arXiv:2006.07656v1) | error | unsupported | the source finds no up-down hysteresis at the surface spin flop; statements offering it as a cause of hysteresis removed or rewritten; kept for transition fields |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010, C-011 (9 sources). Record lookup with `verify_citations.py`: 11 of 11 match (titles it could not find in the reference string agree by hand). Quotations of the sources read as full text were matched against the saved arXiv texts; the C-002 and C-011 quotations against the abstracts served by OpenAlex.

## 2. Numbers

Recomputed independently from the vector paths of the PDF (pdfplumber), calibrated on the axis ticks; integrals over |B| < 11.9 T.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1: Rxx areas D2, D3, D4 | 5.6, 2.36e3, 2.60e4 Ohm.T | 5.63, 2.362e3, 2.598e4 | integral of abs(branch1 - branch2); 1e-3 h/e2 = 25.81 Ohm | yes |
| B-05: largest separations | 4 Ohm, 475 Ohm, 3.9 kOhm | 4.3, 475, 3949 | max of the same difference | yes |
| B-05: per mean resistance | 0.0016, 0.40, 1.8 T | 0.0016, 0.40, 1.8 | A / mean R (3.61, 5.85, 14.5 kOhm) | yes |
| B-05: |B| < 3 T | 3, 1.4e3, 9.9e3 | 3.3, 1.40e3, 9.86e3 | same, restricted | yes |
| B-06: ratios to Fig. 2a | 0.09, 6, 220 (inverse 12, 0.16, 0.005) | 0.087, 6.2, 217 | area / 65, 380, 120 | yes |
| B-05: geometry factor spread | about 2000 | about 2500 | (65/5.6) / (120/26000) | no; corrected |
| B-07: Ryx areas | 2.0e2, 2.8e3, 5.8e3 Ohm.T | 198, 2.82e3, 5.81e3 | as above | yes |
| New: per device's own resistance range | not in the draft | Rxx 1.13, 1.71, 0.87 T; Ryx 0.28, 2.48, 0.23 T | A / (max - min of both branches) | added to B-05, B-07, E-02, E-10, I-1 |
| New: Fig. 3a against Fig. 1c, D3 at 0 degrees | not in the draft | 300.6, 300.6, 299.5 Ohm per mOhm.cm | 1383 Ohm / 4.601; 475 / 1.580; 2362 / 7.886 | added to B-06, I-1 |
| E-05: D4 branch shift at 5-8 T | about 0.3 T | 0.28-0.30 T | field at equal R on each branch | yes |
| D-04: per-sweep fit residuals | 0.04-0.77 mOhm.cm | 0.039-0.77 | least squares a + b cos2(theta) | yes |
| D-04, I-3: factor over Fig. 5 | about ten times | 4 to 30 times | residual / Fig. 5 value at each field | no; corrected |
| D-04, I-3: Hall CW-CCW peak | 1.57 at 3 T | 1.57 | RMS of the difference of the two sweeps | yes |
| C-02: relative areas from Fig. 3a | 1, 1.6, 2.4, 2.8, 3.3, 2.2, 1.9, 0.85, 0.74 | same | ratio to 7.89 mOhm.cm.T | yes |
| D-05: CW-CCW RMS at 2-6 T | 0.4-1.6 | 0.37-1.57 | as above | yes |
| C-05: intervals at 0 and 75 degrees | 4.53, 2.49; 0.88, 6.29 T | consistent with Fig. 3d | differences of plotted Bc | yes |

## 3. Quotations

All 39 claim texts were matched against the paper text by `build_claims.py`: exact for most; E-09, E-10 and E-11 match once numbers and symbols are ignored (subscripts in MnBi2Te4); C-04 is not matched because figure captions split the sentence across pp. 3-4, and was checked on the page: verbatim. The E-01 claim text was replaced (see below).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. E-01's claim text contained the non-monotonic thickness dependence, which the review judges Contradicted in B-05, while E-01 was judged Supported on the multi-step part only; the text was replaced by a verbatim clause of the conclusion that states only that part.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The two curves are not sweep directions, or are paired wrongly | no | answered: each branch is the mirror of the other about B = 0, so abs(up - down) is their difference whichever is called up | — |
| B-05 | Units, axis labels, sheet against absolute resistance | partly | answered: D3 agrees with Fig. 3a; reconciling Fig. 2a needs factors spread by 2500; thickness differs by under 1.6 | — |
| B-05 | D4's area is sweep lag, or high-field background | yes | none: abs(B) < 3 T keeps the order | — |
| B-05 | Areas should be compared relative to each device's resistance change, and then D3 is highest | no | stated in B-05 and I-1; confidence High to Medium; verdict and severity kept, since the paper defines and plots an unnormalized area (p. 2, Fig. 2a) and states no such normalization | — |
| E-02 | Non-monotonic under a relative measure | no | stated; confidence to Medium; premise that a surface effect must be monotonic is still unargued, one flake per thickness | — |
| E-03 | "Simple" transitions cannot give three closure fields and multi-step loops | partly | answered in E-03: that restates E-01 and does not exclude layer-resolved transitions; confidence to Medium | — |
| B-06 | Fig. 2a uses resistivity or another normalization | yes | none | — |
| B-07 | Relative to the Hall range the trend is the same as claimed | no | stated; confidence to Medium | — |
| C-05 | The drop at 75 degrees is the opposite trend | yes | none | — |
| C-06 | Bc1 falls while Bc2, Bc3 rise, which one field projection cannot give | no | answered in C-06: different transitions need not scale alike | — |
| C-07 | Bulk transition fields do depend weakly on thickness | partly | block now says the within-parity change is modest and parity is the large effect | — |
| D-01 | cos2 theta is the textbook AMR form | yes | none: holds only when moments follow the field | — |
| D-04 | Another reference function or averaging | partly | mean-of-sweeps and division by root N tried; neither reproduces Fig. 5 | — |
| D-06 | Coherent rotation is reversible | yes | confidence to Medium (C-011 read as abstract; rotation argument is the review's) | — |
| E-05 | Temperature and angle dependence show a magnetic origin | yes | none | — |
| E-06 | The text says domain walls are "possibly" responsible | yes | none: the conclusion says "most consistently explained" | — |
| E-07, E-08 | Offered as expectation, not result | yes | none: both support the mechanism claim and neither is tested | — |
| E-10 | Loops are plainly larger in thin flakes | no | block and I-5 now say this holds for absolute area, not relative to resistance range | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Surface spin flop from C-009 offered as a source of hysteresis; the source reports none | removed or rewritten | group_C, group_D, group_E, 06, citations | C-02, C-06, C-07, D-06, E-02, E-06 | no |
| 2 | C-008 cited for hysteretic multi-step loops | narrowed | group_C, group_E, 06, citations | C-06, C-07, E-03, E-06 | no |
| 3 | A normalization that reorders the devices was not disclosed | disclosed, wording limited to the area the paper defines | group_B, group_E, 05, 06 | B-05, B-07, E-02, E-10 | no; confidence B-05, B-07, E-02 to Medium |
| 4 | "No window" stated; the paper gives one without limits | reworded | 05, 06 | B-05, B-06 | no |
| 5 | Geometry-factor spread and Fig. 5 ratio misstated | 2500; 4 to 30 times | group_B, 06 | B-05, D-04 | no |
| 6 | E-01 claim text included a contradicted part | replaced | 02, claims | E-01 | no |
| 7 | Figure: a label overlapped a curve; own vertical scales not stated | redrawn from the PDF paths, caption amended | figures, 06 | B-05 | no |
| 8 | Doubled "et al." in Appendix B | fixed | 06 | none | no |
| 9 | Confidence of D-06 and E-03 | lowered to Medium | group_D, group_E, 06 | D-06, E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was in error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002 and C-011 were read as abstracts only; the other sources as arXiv preprints.
