# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Ideue et al. 2017 | metadata | could not open | - | stays unverified; only D-11 (Cannot Evaluate) and the references list touch it |
| C-017 | Wawrzik et al., preprint of C-010 | full text | error | unsupported | removed; the quoted sentence is about Berry curvature on top and bottom, not reversal of arc velocity. E-02 now cites the paper's own p. 2 statement. Record year (2020) also differed from the reference text |

Valid: C-001 to C-012, C-014 to C-016, C-018, C-019 (17 sources). Records were looked up (18 matched, 1 mismatch: C-017). Quotations were matched against downloaded copies, or against the OpenAlex abstract for C-001, C-003, C-007 and C-019.

Record notices: correction on C-012 (10.1038/s41586-020-2304-y, not opened). Among the paper's other references: correction on ref. 8 (10.1038/s42254-021-00378-3) and erratum on ref. 11 (10.1038/nphys3493). None is a retraction; now named in the synthesis.

## 2. Numbers

Figure values behind Major and Critical findings were re-read from renders at 300 to 600 dpi, with device thicknesses checked against ED Fig. 1.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, Fig. 3 means | 2.6; 6.3 | 2.63; 6.31 | 18.4/7; 50.5/8 | yes |
| C-03, band width | about 5 | 5.3 | 8/1.5 | yes |
| C-04, ED 6b spread | 35; 6 above 1 µm | 36; 6.3 | 250/7; 250/40 | yes |
| C-04, factor 2 | 4.9e-4; 1.4e-5 | 4.9e-4; 1.36e-5 | 2×7.6e-12/3.1e-8; 2×1.5e-12/2.2e-7 | yes |
| C-04, ED 6a at 1.8 µm (added) | about 60 against 190 or 380 | 189; 378 | 105e-6×1.8e-6, then ×2 | new |
| B-05, ED 3b R2ω/I at +5 T | 57, 48, 39, 26, 12 | 57, 47, 38, 26, 12 | value/current | yes, within reading error |
| B-08, ED 5d ratios | about 5 | 5.1 left; about 23 right at high field; about 2.4 near 1 T | 4.6/0.9; 4.6/0.2; 1.8/0.75 | only for the left face; corrected |
| D-04, D6 scaling | factor about 26 | 26 | (8.9/3)^3 | yes |
| D-03, D-04, ED 8–10 amplitudes | as stated | same within reading error | panels re-read | yes |
| D-11 | 6900; 1300 | 6.9e3; 1.3e3 | 0.4/5.79e-5; 0.075/5.79e-5 | yes |
| E-05 | 15.1% | 15.14% | 4078/26938 | yes |

Nernst geometry: the voltage is read along the current (y), so a Nernst field needs a field component and a gradient both perpendicular to y and to each other. With the field in the ab-plane, its component normal to the substrate (perpendicular to current and c) and a gradient along c, the sidewall normal, satisfy this and give sin θ. The alternative is geometrically right. The gradient into the substrate does not contribute, so the size depends on sidewall cooling; the review now says so.

## 3. Quotations

All 40 claim texts were matched against the paper's text: 31 exact, 8 as words only (symbols), 1 not found by the script (D-02, split by a line-break hyphen; checked by hand on p. 5, verbatim).

## 4. Consistency

E-02 and E-03 were rated High while E-01, which blocks them, was Medium; both set to Medium. After the changes, blocks, synthesis table and claims.json agree (built by script).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-13 (Critical) | p. 6 says endpoints only "may underlie" the term | yes | none: the abstract states it as shown and p. 2 calls it most plausible; no evidence supports a narrower positive form | — |
| E-01 (Critical) | Sign reversal, Hall-sign test, side control and thickness data together point to arcs | yes | none; arcs remain a candidate | — |
| E-02, E-03 (Critical) | Arc theory predicts the reversal; bulk polarity cannot give it | yes | confidence set to Medium | — |
| B-03 | The bulk polar axis would give equal signs (p. 3) | yes | none; geometry caveat added | — |
| B-04 | ED Fig. 4: thermal signals are insensitive to temperature, unlike this one | no | answered with evidence: the paper's own NbAs panel varies more than tenfold | — |
| B-05 | ED Fig. 3 is a diagnostic beyond the linear regime | partly | answered with evidence: Fig. 2a lies on the 0.5 mA curves, nonlinear at 5 T | — |
| B-08 | "Order of magnitude" is loose; right face at high field is over ten times smaller; Methods say "significantly smaller" | partly | verdict lowered to Partially Supported; severity lowered to Minor | ED Fig. 5d and Methods, Nonlinear transport in trivial surfaces, item 2: side signals are still smaller, so the conclusion survives; the confound is carried by B-09 |
| B-09 | Side faces lack the reversal | yes | blocked-by B-08 removed; rests on the current-axis confound | — |
| C-02 | Signal survives to 300 K and in milled devices | yes | none | — |
| C-03 | Little change over a 22-fold thickness range compared with the 3D coefficient | yes | none: scatter is fivefold with a trend in the means | — |
| C-04 | Caption and Methods state the drop below 1 µm | yes | none: the main text still says sample-independent and the spread is sixfold above 1 µm | — |
| D-02 | p. 6 already says the symmetry terms are generic | yes | none: the conclusions still call them clear evidence | — |
| D-03 | The sentence refers to D6 (ED Fig. 8), where it holds | partly | D6 reading stated; verdict kept, the statement is unqualified and D3, D7 show three-fold structure at 0.3 T | — |
| D-04 | D6 grows monotonically | yes | none: D1 does not, and the sentence cites both | — |
| D-05, D-12 | Harmonics are clearly present | yes | none | — |
| D-09 | ARPES shows two arc topologies | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-017 did not support the statement | removed | group_E, citations.json, synthesis | E-02 | no |
| 2 | "Order of magnitude" called contradicted | narrowed, with face and field dependence | group_B, synthesis, methods | B-08, B-09 | B-08 yes |
| 3 | Current of Fig. 2a said to be unknown; ED 8 compared with Fig. 2a | matches 0.5 mA curves; comparison is with Fig. 2c | group_B, synthesis, methods | B-05 | no |
| 4 | Nernst alternative did not say which gradient and field component, or that the substrate path does not give it | stated | group_B, group_E, synthesis, methods | B-03, E-01 | no |
| 5 | Review treated opposite faces as readily giving opposite signals | added: in a uniform bar no local mechanism can (reviewer's argument, untested) | group_B, synthesis, methods | B-03 | no |
| 6 | ED 4's temperature argument not addressed | answered | group_B | B-04 | no |
| 7 | ED 6a mismatch at 1.8 µm missed | added | group_C, synthesis, methods | C-04 | no |
| 8 | Top and Bottom labels of ED 5d apparently exchanged, not noted | added | group_B, synthesis | B-08 | - |
| 9 | Device count | nine devices, ten sections with angular data | group_D, synthesis | D-07 | no |
| 10 | Notices not named in the synthesis | named | synthesis | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Ideue et al.), the Rashba analogue in D-11; no verdict or severity depends on it.
