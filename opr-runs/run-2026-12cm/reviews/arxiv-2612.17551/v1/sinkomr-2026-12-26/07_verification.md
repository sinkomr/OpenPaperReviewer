# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No entry in `citations.json` has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010 (9 sources). `verify_citations.py`: 9 records match (for C-004 and C-007 the reference text shortens the record's title; compared by hand). Each recorded quotation was matched by script against the text of the downloaded copy. The statements attached to C-002 (densities, fields, temperatures, Mexican-hat band), C-004 (ABA metallic, ABC saturation), C-001 (gamma-4, D up to 1.18 V/nm) and C-009 (17-layer, potassium dosing) were also searched for in those copies. C-005 is cited only to say which system it studies, and its quotation is its title. Published versions of C-003, C-004, C-005 and C-010 were not opened; the arXiv versions read are recorded.

## 2. Numbers

Figure readings were repeated on page renders at 400 to 600 dpi (the figures are raster images).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, Phase 0 (Fig. 2b) | calculated band crosses E_F near 0.04 and 0.075 1/A | 0.040 and 0.066 | pixel positions, 214 px per 0.1 1/A | no, corrected |
| E-03, I-6 | n = 1.3e13 cm^-2, about 30 times | 8.8e12 cm^-2, about 18 to 29 times | (0.066^2 - 0.040^2)/pi = 8.8e-4 1/A^2; divided by 0.3-0.5e12 | no, corrected |
| A-05, I-4, summary (ED Fig. 5a) | two gating points near 0.6 and 0.75 V/nm | at least three distinct overlapping circles, about 0.5 to 0.76 V/nm | pixel positions against axis ticks | no, corrected |
| A-05 | about eightfold extrapolation | 7.8 in 6U0, 8.4 in D | 820/105; 6.4/0.76 | yes |
| B-01, I-2 (Fig. 2a) | no points within 0.025 1/A of K | innermost points at about 0.02 to 0.03 | pixel positions | no, corrected |
| B-01, I-2 | upturn 10 to 15 meV at 15 meV resolution | about 10 to 12 meV | F1-4 and Fig. 2b points | yes |
| C-02, I-3 (Fig. 2d) | dip about a tenth; maxima at +/-0.016 eV; Bernal width 0.1 to 0.2 eV | 9%; +/-0.016; about 0.12 eV | pixel heights and widths | yes |
| D-03, I-5 (Fig. 3a) | uppermost row -0.12 eV; curves -0.08 and -0.22 | -0.13; -0.08 and -0.22 | 323 px per 0.3 eV | -0.12 changed to -0.13 |
| D-03 | neighbouring calculated curves disperse by 0.1 eV or more within 0.1 1/A | about 0.05 eV or less within 0.07 1/A | same render | no, sentence removed |
| D-02 (Fig. 3a) | dashed lines 44, 24, 30 meV | 44, 24, 30 | 983 px per eV | yes |
| A-03 (ED Fig. 2c,d) | markers -0.010 to -0.023 eV; positions -0.004 to -0.006 | same | visual re-reading | yes |
| 05_methods Topic 5 | characteristic x values | 1/sqrt30, 1/sqrt6, 2/sqrt15, 1/sqrt2, 2/sqrt3 | solved from Eq. 9 | yes |

## 3. Quotations

All 26 claim texts were matched by `build_claims.py` against the paper's text: 19 exact, 3 as words only (A-03, B-02, C-02: symbols), 4 not found (D-04, D-06, D-09, E-01), all checked by hand and verbatim apart from words hyphenated or joined across lines in the extraction ("flat-band", "surface-derived", "quantum-geometric"). The short quotations in the synthesis ("a possible origin", "uniquely identify its microscopic origin") are in the paper where stated.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was edited to match the three verdict or severity changes. The reading list in the registry gave wrong citation ids (C-005 to C-010 for [26], [4], [23]-[25]); corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | The paper says only "possible origin" (p.3), states the origin is not identified (p.9), and the Bernal region rules out dose-related artifacts | partly | answered with evidence; Critical kept. The hedges are not carried into the abstract, the Bernal curves are too broad and of different bands to exclude disorder, and no measurement favours correlations. A reader who counts "possible origin" as a narrower claim would rate it Major | — |
| B-01 (Major) | p.3 says "consistent with" a W shape; the calculated minima coincide with the intensity | yes, I-2 | none: the abstract and discussion say "resolve" | — |
| B-04 (Major) | The paper itself states the curvature discrepancy | no | severity lowered to Minor | p.3, "although the measured band curvature appears smaller than predicted": the finding is that stated limitation, and the W identification is judged at B-01 |
| A-05 (Major) | The field is called effective and estimated, the line is shown as an extrapolation, and no conclusion quotes a V/nm value | no | severity lowered to Minor | ED Fig. 5 caption ("shows the extrapolation"), Methods p.7; abstract and p.4 speak of "stronger" fields, which survives relabelling |
| C-01 (Major) | Two treatments and independent high-resolution data; p.9 limits the claim to qualitative suppression | yes, I-3 | none: both treatments share k and E_F, neither shown | — |
| C-02 (Major) | The Bernal control shares device, ground and dose | yes, I-3 | none: the dip is shallow and the control broad | — |
| C-03 (Major) | The Bernal curves show no shift | yes | none: symmetrized curves cannot show a meV Fermi-edge shift | — |
| D-01 (Major) | Three features are visible in the raw spectrum and EDC; the claim is an observation | no: the objection raised belonged to D-03 | verdict raised to Supported, severity removed | Fig. 3a and ED Fig. 7i: the three features are seen as claimed; the calculation mismatch is judged at D-03, and a second device is a note |
| D-03 (Major) | Only qualitative reproduction is claimed; two of three features match | yes, I-5 | none: the strongest feature has no calculated band at its energy | — |
| D-07 (Major) | One field value per dose has to fit several branches | no | answered with evidence: it makes the comparison a consistency check, which is the narrowing stated; Major kept | — |
| E-03 (Major) | The claim is about the band structure, and p.3 states the temperature gap | yes, I-6 | none: it rests on B-01 and the density also differs | — |
| E-04 (Major) | The results are a first spectroscopic view of the regime | yes | none: it follows B-01 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | ED Fig. 5a described as having two gating points | several overlapping circles, caption says two; range given | 00, group_A, 06 | A-05 | severity Major to Minor (defence pass) |
| 2 | Fig. 2b crossing momentum and the density estimate | 0.066 1/A; 9e12 cm^-2; 20 to 30 times | 00, group_B, group_E, 06 | B-04, E-03 | no |
| 3 | Bandwidth extraction called undescribed | ED Fig. 7 caption gives window and definition | group_D, 05, 06 | D-02 | no |
| 4 | Dispersion of calculated curves overstated; -0.12 eV | sentence removed; -0.13 eV | group_D, 06 | D-03 | no |
| 5 | Innermost-point momentum | 0.02 1/A | 00, group_B, 06 | B-01 | no |
| 6 | D-01 lowered for a matter belonging to D-03 | Supported | group_D, group_E, 06 | D-01, E-04 | yes |
| 7 | B-04 rated above a limitation the paper states | Minor | group_B, 06 | B-04 | severity only |
| 8 | Missed: Fig. 2c caption gives a different calibration basis from Methods; grey bar marks doses, not energy; ED Fig. 2c caption names the wrong panel; ED Fig. 7 device assignment | added as minor or cosmetic points | group_A, 06 | A-05 | no |
| 9 | Wrong citation ids in the registry reading list; ref_24 listed A-05 as a use by the paper | corrected | 02, ref_24 | none | no |
| 10 | Citation verification recorded as partial although every cited source is confirmed | all | 06, run.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review cites. The paper's own references that the review does not rely on were only record-checked, partly read or not checked, as stated under the limits of the review.
