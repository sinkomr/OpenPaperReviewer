# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-008 (6 sources). Records matched by identifier lookup; each recorded quotation was found mechanically in the arXiv version named in the table. C-004 (behind E-01) was reread at the passage; C-001 rate figures (behind E-04) were looked at again. The paper's references [31] and [33] appear in the Phase 1 reference table as record checks only; no statement of the review rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-01 | pure dephasing rate 6.9e6 /s | 6.87e6 /s | 1/144 ns - 1/(2 x 6.62 us) | yes |
| C-09 | model f02 minimum 3.555 GHz at EJ 3.22; f01(0) range gives 3.555-3.70 GHz | same | own diagonalization of Eq. (2), 80 oscillator states, EC 0.883, EL 0.999 | yes |
| C-09 | measured minimum 3.615 GHz; gap 60 MHz, about 0.2 GHz at upper end | 3.616 GHz; 0.06 and about 0.2 GHz | Fig. 3b,e cropped at 600 dpi | yes |
| C-09 | 3.618 GHz at 0.48 flux is a rise of "only a few MHz" | a rise of about 60 MHz | 3.616-3.618 minus 3.555 | no, corrected |
| C-02 | d2f02/dEJ2 about 0.40 /GHz | 0.405 | finite difference | yes |
| A-05 | cos phi element 0.65, n element 0; f01 about 0.74 GHz | 0.652, 3e-16; 0.734 | diagonalization | yes |
| C-04 | 65 to 87 GHz/V, 76 not reproduced | 76 GHz/V reproduced | 49 x (4.60 + 0.883)/(4 x 0.883) | no, corrected |
| D-03 | eps/r_n 0.067 against 0.14 | 0.067; 0.143 | 0.087/1.3; 76/532 | yes |
| D-03 | r_n 1.3 against 0.26 | 0.262 | 1.1/4.2; holds for equal line transmission | yes, caveat added |
| D-04 | one scale 8.0 GHz/V to 2% | 7.8 to 8.1 GHz/V | maxima at 0.500 flux from Fig. 4b,d at 600 dpi: 0.041, 0.124, 0.165, 0.185 V; 0.32, 1.00, 1.32, 1.48 GHz | roughly; now "about 3%" |
| C-10, B-06 | coinciding 0.48-flux curves need line coupling ratio near 1 | the cos phi term was omitted | at 0.48 flux, cos/n matrix-element ratio 3.4 at EJ 3.22; with finite-element and dc values gate/drive = 0.26 x sqrt(1 + (0.14 x 3.4)^2) = 0.29 | argument corrected; the discrepancy survives |
| D-06 | decay factor about 0.8, "not negligible" | about 0.89 under drive | exp(-35 ns/289 ns), 1/289 = (1/6620 + 1/144)/2 | no, corrected |

## 3. Quotations

All 34 claim texts were matched against the paper's text: 32 exactly. C-07 and E-05 were checked by hand and are verbatim; a page break (C-07) and a line-end hyphen (E-05, "non-reciprocity") defeat the match. Locations are correct.

## 4. Consistency

Before the corrections, the scrutiny blocks, the synthesis table and claims.json agreed. claims.json was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (I-1) | "Susceptibility" means the slope of the frequency, not a measured coherence time. p. 5, Eq. (4) and Fig. 3a,e show df02/dEJ = 0 at VG*, and the sentence says first-order. No T2 gain is claimed. | partly | answered with evidence; verdict and severity kept; confidence High to Medium | — |

Judgement on E-01: the reply establishes first-order insensitivity of this transition (D-05, C-02, both Supported). The sentence goes further, to the critical-current noise susceptibility of hybrid devices, and T2R at the protected point is 144 ns with no reference point. E-01 is a headline claim of which a narrower form stands, which the rubric rates Major. An expert could instead read the sentence as purely spectral and judge it Supported; hence Medium confidence.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 said reasonable inversions do not single out 76 GHz/V; the transmon-like formula with -EC gives it | Value reproduced; missing method kept as a note (p. 5, Fig. 3b; supplement p. 11 gives EC) | group_C, synthesis | C-04 | Partially Supported (Minor) to Supported |
| 2 | C-10 judged the claim on beta_D and beta_G, which the sentence does not mention | Judged on EC and beta_R (supplement p. 11); line-coupling discrepancy stays in D-03 | group_C, synthesis, methods | C-10 | Partially Supported (Minor) to Supported |
| 3 | D-06 used exp(-35/144) for a driven oscillation and called 10-20% loss disqualifying | Driven decay is about 10% and does not move fringes (Methods 2; Fig. 7) | group_D, synthesis | D-06 | Partially Supported (Minor) to Supported |
| 4 | E-03 was Unsupported although one of its three applications is demonstrated, and E-05, also prospective, was Supported | Narrower statement established (Conclusions; Fig. 4 for dark-transition control); C-005 noted for the first application | group_E, synthesis, citations | E-03 | Unsupported to Partially Supported (Minor unchanged) |
| 5 | C-09 said half flux to 0.48 flux raises the model f02 by a few MHz; it is about 60 MHz | Flux offset now excluded by the measured flux dependence in Fig. 3c,f | group_C | C-09 | no |
| 6 | Fig. 2d argument ignored the gate line's cos phi term; B-06 spoke of equal capacitive couplings | Both terms included; factor 5 marked as assuming equal line transmission | group_B, group_C, group_D, synthesis, methods | B-06, D-03 | no |
| 7 | Fringe scale quoted to 2% | About 3% | group_D, synthesis, methods | D-03, D-04 | no |
| 8 | E-01 said "nothing shows a reduction" and did not answer the spectral reading | Authors' reply added and answered; confidence Medium | group_E, synthesis | E-01 | no |
| 9 | C-09 relied only on pairing two sweeps for the upper-range misfit | Added that the paper's Fig. 6 fit misses both f01 and f02 | group_C, synthesis | C-09 | no |

Final sweep: no source is marked as an error. A search of the phase files found none of the withdrawn statements in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-003, C-004 and C-008 were read as arXiv versions. The driven time evolution was not re-simulated, so the fitted r_n and eps were not refitted. The relative transmission of the gate and drive lines is not known.
