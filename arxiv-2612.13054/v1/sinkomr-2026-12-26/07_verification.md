# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts blocked)

## 1. Sources

Record lookup (verify_citations.py): first run 11 match, 2 mismatch (C-002, C-003: no authors in the reference text); after adding authors and six entries, all 19 DOI/arXiv records match. Quotations of the abstract-only sources C-004 to C-009, C-014 and C-015 were found verbatim in the OpenAlex abstracts fetched in this phase. The passages relied on in C-001, C-002 and C-003 were re-read in the downloaded texts; those files were not re-read end to end.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Fitts et al. 2005 | metadata | could not open | - | stays unverified; D-03 does not rest on it |
| C-012 | Kevorkyants et al. 2016 | metadata | could not open | - | stays unverified; B-09 does not rest on it |
| C-016 | Stefanov et al. 2016 (paper ref 78) | metadata | could not open (urn.kb.se unreachable) | - | added; B-11 rests on C-004 |
| C-017 to C-021 | paper refs 62-64, 85, 86 | metadata | record only, not opened | - | added for completeness; no finding rests on them |

Valid: C-001, C-002 (authors added), C-003 (authors added), C-004, C-005, C-006, C-007, C-008, C-009, C-014, C-015 (11 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 per film volume | 0.147, 0.143, ratio 1.03 | same | 0.52×0.283; 0.44×0.325 | yes |
| A-03 per TiO2 mass | ratio 0.97 | 0.97 | (0.147/0.717)/(0.143/0.675) | yes |
| A-03, Fig. 1e | peak ratio 1.18; area not computed | area ratio about 1.0 | curves read by eye every 50 cm⁻¹, 2500-3550: 45.0/44.1 | added |
| C-07 | about 0.7 | 0.715, 0.69 | 0.85-4.5×0.03; 0.9-7×0.03 | yes |
| C-05, C-06 slopes | -50, -80 | -49, -83 | dashed lines of Fig. 3d | yes |
| C-05 change in χ | 0.3-0.4 | 0.30, 0.42 | ends of dashed lines | yes |
| D-10 | 0.5, 0.8 | 0.52, 0.81 | 1.64-1.12; 1.87-1.06 | yes |
| D-08 | 7 nm Na 1.06, Li 1.15 | same | Fig. 4f enlarged | yes |
| D-05 | 0.17, 0.62, 0.77, 0.40 | same | Fig. 4c values | yes |
| B-04 | χ 1.87, 2.89 | 1.87, 2.89 | 65.1/34.9; 74.3/25.7 | yes |
| B-08 guide lines | 1645, 1637 cm⁻¹ | 1640, 1625 cm⁻¹ | 50 cm⁻¹ ticks of Fig. 2b | no, corrected |

## 3. Quotations

All 48 claim texts were matched against paper_raw.txt by build_claims.py: 48 exact. Source quotations: see section 1. Locations were checked by hand for the Critical and Major claims only.

## 4. Consistency

claims.json was rebuilt from the registry and blocks (0 problems, 0 warnings); the synthesis appendix table was regenerated from it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01, C-04, C-05 | CB absorbs weakly and was subtracted with a reference; under-subtraction would give the opposite trend; the lamp control lowers χ | partly | answered with evidence: only over-subtraction gives the growth, and the reference and factor cannot be checked; the corrected band still differs from the other water spectra. Verdicts and severities kept | - |
| C-06 | slopes differ clearly and the 7 nm shoulder falls | yes | kept; "one run each" reworded to one displayed run, number of runs not stated | - |
| C-03 | known titania photocatalysis | yes | none | - |
| C-09 | p. 14 shows UV lowers χ, so light alone gives no rise | no | severity Major to Minor | p. 14, control sentence: the sign stands; what is left is the unsupplied figure and missing time course |
| A-03 | the Fig. 1e peak ratio is 1.18, about the 20% used | no | answered with band areas (ratio about 1.0); severity Major to Minor, confidence High to Medium | abstract and Conclusion (p. 20) use neither the area nor the SHG normalisation, so they stand |
| A-08 | the next sentence gives ν1 as similar | no | severity Minor to Cosmetic | p. 7: "for the ν1 mode, both films are similar"; only ν3 is used later (A-09) |
| B-00, B-01, E-01 | a defined descriptor with a model used in the cited literature | yes | none | - |
| B-03 | cited NMR and simulation establish the layer; the evaporation series agrees | no | verdict Partially Supported to Supported, severity Major to none | p. 4 and p. 11-12 (refs 42, 50, 51) with Fig. 2e,f |
| B-05 | the claim concerns dry films, where two measurements agree; other figures have CB or salt | no | verdict Contradicted to Partially Supported, severity Major to Minor, confidence High to Medium | p. 9 and Fig. 2f: lower χ for 3 nm under the stated condition; the cause is worded "may be" |
| B-08 | the fitted positions are in Fig. S14 | no | figure re-read; verdict Contradicted to Partially Supported | p. 12, Fig. 2b: the redshift is visible |
| B-11 | ref 78 may support the statement | partly | kept Contradicted for porous TiO2 on ref 48; ref 78 noted as not opened | - |
| D-01, D-09, E-02 | minima and salt differences are visible | yes | none | - |
| D-02 | the paper calls it an approximation; ±0.01 is the pH reading | no | severity Major to Minor | p. 18 "as an approximation of the PZC"; p. 22 pH error. The minimum near the PZC is judged under D-01 |
| D-04 | extreme pH films do hold most water | yes | kept: pH 10 equals pH 4, and the statement supports the PZC reasoning on p. 18 | - |
| D-08 | the Sec. 4b conclusions do not use the Li/Na order | no | severity Major to Minor | p. 19: conclusions on ion identity and confinement stand with the corrected order |
| E-03 | priority is for films by FTIR; prior studies used aerosols or unspecified samples | no | verdict Contradicted to Unsupported | p. 20 wording "films" |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2b guide lines misread | 1640 and 1625 cm⁻¹ | group_B, 00_extraction, synthesis | B-08 | yes |
| 2 | B-05 contradicted by data taken under other conditions | narrowed | group_B, group_E, synthesis | B-05, E-02 | yes |
| 3 | B-03 lowered although cited work establishes it | Supported | group_B, synthesis | B-03 | yes |
| 4 | E-03 called Contradicted on sources that leave a narrow priority open | Unsupported | group_E, ref_35, synthesis | E-03 | yes |
| 5 | severities above the rubric tests | A-03, C-09, D-02, D-08 to Minor; A-08 to Cosmetic | groups A, C, D, synthesis | as listed | no |
| 6 | direction of a possible subtraction error and sign of the lamp control not stated | added | group_C, synthesis | C-01, C-05 | no |
| 7 | A-07 and A-03 did not consider Fig. 1e band areas; D-01 and D-09 missed the twofold NaCl amplitude difference (Fig. 4a, 4d) | added | groups A, D | A-03, A-07, D-01, D-09 | no |
| 8 | C-002, C-003 lacked authors; six mentioned paper references had no entry | added | citations.json, synthesis | - | no |
| 9 | Fig. 3 axis labels unevenly spaced, not noted | noted as a limit | 00_extraction, synthesis | C-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the 4.8 value quoted by the paper; D-03 is judged without it); C-012 (the 1560 cm⁻¹ attribution; B-09 is judged on Fig. 2b); C-016 (whether ref 78 reports inhibition for its films; B-11 rests on C-004); C-017 to C-021 (no statement rests on them).
