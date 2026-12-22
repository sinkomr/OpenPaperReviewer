# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none with result error or could not open | — | — | — | — |

Valid: C-001 to C-010 (10 sources). All ten records matched in the record lookup.

- Full text on disk (arXiv versions), searched and checked at the passages used: C-002, C-003, C-007, C-008, C-009. The Re 4f energies, the cell edges and the 117 cm-1 line of C-003 were checked on its figures.
- Abstract read directly in Phase 7: C-001, C-004 and C-006 in Crossref; C-005 and C-010 in OpenAlex.
- C-005, C-006 and C-010 had been known only through web search results. The recorded quotations for C-005 and C-006 were not the wording of the abstracts. They were replaced; the statements that use them hold.
- The mode frequencies in the full text of C-006 were not reached. The review says so and rests no verdict on them.

## 2. Numbers

Figures were rendered again at 400 dpi and read independently of the earlier readings.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-4 | fit maxima 0.045, 1.163, 1.722 ps; period 0.559 ps; 1.79 THz | 0.044, 1.166, 1.727 ps; 0.561 ps; 1.78 THz | (1.727 − 0.044)/3 = 0.561 ps; 1/0.561 ps | yes |
| E-01, I-4 | best 1.80 THz; residuals 23.4, 9.4, 22.3 | 1.80 THz; 23.4, 9.4, 22.4 | 27 points of Fig. 4a from 0.07 ps read again; sine plus line, grid of 0.01 THz | yes |
| E-01, methods | Fig. 2a window 1.85 THz | 1.84 THz, 65% of variance; 6% at 3.6 THz | colour bar inverted, quadratic background | yes |
| I-4 | other FFT peaks 0.6 to 0.85 of the marked one | 0.63, 0.78, 0.86 | heights 238, 294 and 323 over 377 pixels | yes |
| E-04, I-1 | phase lag 29° and 51° | 29° and 51° | 360 × 1.78 × 0.045; two-quadrature fit | yes |
| E-05 | negative band 1.9 THz, amplitude 0.7, 47%; r = 0.54 and −0.72 | 1.90 THz, 0.8, 54%; r = 0.56 and −0.74 | Fig. 2a, 47.0–48.2 eV | yes, within reading error |
| E-02 | scatter 0.7 before time zero; 0.9 at 41.3–42 eV | 0.72; 0.90 | standard deviations | yes |
| B-05, I-6 | lower theory peak 0.9 eV too low | 0.9 eV | 44.9 − 44.0 in Fig. 2b | yes |
| B-07, I-8 | peak ratio 1.16 at both delays | 1.16 and 1.16 | 11.0/9.45; 6.8/5.85 in Fig. S2a | yes |
| B-09, section 4 | Fig. S2c displaced by about 0.7 eV | 0.55 and 0.77 eV | 45.58 − 45.03; 46.97 − 46.20 | yes, as an average |
| C-05, I-5 | sum of Se hole signals 2.4 to 2.0 | 2.35 to 1.9 | 2.1 + 0.25; 0.93 + 0.97 in Fig. 3d | yes (± 0.2) |
| D-02, I-7 | bleach drops 46% | 48 ± 8% | (2.5 − 1.3)/2.5 | yes |
| D-04, I-7 | widths 0.38 and 0.29 eV | 0.38 and 0.29 eV | −0.75 to −1.13; 0.46 to 0.75 in Fig. 1c | yes |
| A-04, I-6 | 44 nm; 1.4 to 1.6 pairs per cluster; about 1000 K | 44 nm; 1.57 at 382 Å3; 1170 K | 1.81e16/4.1e21 cm; 4.1e21 × 3.82e-22; 4.86 eV/(48 kB) | yes |
| E-03 | range "three octaves wide" | 1.6 octaves | log2(5.25/1.69) | no; corrected |

New reading used in B-06 and I-6: the linear trend of the Fig. 4a points runs from 8.6 at 0.07 ps to 7.8 at 1.89 ps (1e-4).

## 3. Quotations

All 37 claim texts were compared by script: 36 exact, and B-06 matched as words only. B-06 is verbatim; the page number and Fig. 3 interrupt it between pages 6 and 7. Quoted strings in the synthesis and all scrutiny blocks were also compared with the paper. Those not found there are two quotations from C-008, which match that source, and the review's own word "Digitized".

## 4. Consistency

Verdict, severity and confidence agree between the blocks, the synthesis table and `claims.json`, which was rebuilt from the blocks after the corrections. The counts in the synthesis and group summaries were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | "Localization" means heavy electrons in narrow bands | no | answered with evidence: that is a ground-state property of a calculation, not a localization observed after excitation | — |
| E-06 | Above-gap pumping makes a displacive drive natural, and the oscillation sits in the hole signal | yes, E-04 to E-06 | none | — |
| F-01 | Relaxation and phonon share the first 2 ps | yes, F-01: the oscillation is at its maximum at 0.045 ps | none | — |
| E-01 | The FFT peaks at 3.6 THz | yes: neither the drawn fit nor the points have that period | none | — |
| E-02 | Three cycles are visible and coherent phonons are known here | yes; hence Partially Supported | none | — |
| E-03 | Ref. 18 reports twisting modes in the cited range | yes: the match is made for the wrong frequency | wording corrected | — |
| E-04 | A small lag is compatible with a cosine | yes: the time step is worth 45°, so phase is undetermined | none | — |
| E-05 | The negative band looks flat by eye | yes: read off the map again, modulated at 1.9 THz | none | — |
| B-01 | A model with Re 5p alone gives two peaks | yes: 4f lies in the window and the lower peak misses by 0.9 eV | none | — |
| B-05 | The trend with cutoff is right | yes; hence Partially Supported | none | — |
| B-06 | Loss of holes would lower the band-edge signal too, and it hardly falls | no | answered with evidence: loss as sole cause withdrawn. Severity stays Major, since the extent of cooling and the electron half still need narrowing | — |
| B-07 | Component 1 looks like the calculated hole spectrum | yes: fixed shape, contains the electron bleach | none | — |
| B-08 | The late blueshift is the recovery of an early red shift | no | objection to the direction of the shift withdrawn; the other grounds suffice (no spectrum with a reduced gap, component 3 not shown alone) | — |
| B-09 | Hole and electron features separate by sign | yes | none | — |
| C-02 | The model gives hole peaks at 56.7 and 57.5 eV and puts them above its own static dip | no | severity lowered, Major to Minor | Figs S3b and S5c: the calculation has the same energy order and the same two lines, so the assignment stands with a caveat on overlap |
| C-05 | Cooling alone predicts a larger fall of the Se signal than is seen | no | answered with evidence: noted as allowing some supply to Se, but the model does not conserve holes | — |
| D-02 | The Re bleach does not shift or decay (p. 5) | yes: no shift is accepted, but the Se bleach halves | none | — |
| D-03 | The calculated bands are narrow | yes; hence Partially Supported | none | — |
| D-04 | The calculated valence edge is the more dispersive, and no conduction bandwidth has been measured | no | Contradicted changed to Partially Supported; Major kept, because "much more" must be narrowed | Fig. 1c (0.38 against 0.29 eV): the direction of the claim holds in the calculation |

C-04 (Minor) was also re-judged: the highest valence band in Fig. 1c is Re-weighted along most of the path, so the claim fails only at the maximum at Γ. Contradicted was changed to Partially Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Hole features above the static dip used against the assignment, though the model has the same order | withdrawn; model support stated | group_C, synthesis | C-02 | no; severity Major to Minor |
| 2 | "Moves the wrong way" for gap renormalization | withdrawn; other grounds stated | group_B, synthesis | B-08 | no |
| 3 | Hole loss said to look like cooling, without noting the nearly constant band-edge signal | evidence from Figs 2d and 4a added; I-6 retitled | group_B, synthesis, methods | B-06 | no |
| 4 | D-04 called Contradicted without a measured conduction bandwidth or a stated temperature | re-judged | group_D, synthesis, ref_40 | D-04 | Contradicted to Partially Supported |
| 5 | C-04 called Contradicted although Fig. 1c supports it away from Γ | re-judged | group_C, synthesis | C-04 | Contradicted to Partially Supported |
| 6 | Cooling model said to reproduce the late Se spectrum, without its larger fall in amplitude | added | group_C, synthesis | C-05 | no |
| 7 | "Three octaves" for a factor of 3.1 | removed; origin of the 2.6 THz mode stated | group_E | E-03 | no |
| 8 | Quotations and addresses for C-005, C-006 and C-010 taken from search results | replaced from abstracts opened in this phase | citations.json, ref_5, ref_18, ref_38, synthesis Appendix C | A-02, E-02 to E-04, F-04 | no |
| 9 | Reply on heavy electrons not addressed | added | group_D, citations.json | D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, and none of the withdrawn statements or search-result addresses.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Five sources were read at abstract level only (C-001, C-004, C-005, C-006, C-010).
