# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Stratton 1962 | metadata | could not open | - | stays unverified; B-06 rests on the calculation from the paper's Eqs. 5-7, not on this source |
| C-009 | Gruverman et al. 2009 | full_text | error | other (recorded quotation not verbatim) | quotation replaced; statement unchanged |
| C-012 | Xiong and Delfanazari 2026 | full_text (preprint) | could not open (published version) | - | stays unverified; no verdict rests on it |
| C-013 | Garcia and Bibes 2014 | metadata | could not open | - | stays unverified; checklist and methods only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-010, C-011, C-014 (10 sources). Records with a DOI match (C-008 and C-011 by a second identifier lookup after a rate limit). C-004 has no DOI; its title, authors and quotation were matched in the downloaded accepted manuscript. The C-006 quotation was replaced by a more specific sentence of the same abstract (WO3).

## 2. Numbers

Recomputed with independent code (WKB of Eqs. 5-7, m1 = m0, no image term; points read from Fig. 4c, d at 900 dpi).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, 5 nm, J0 = 1, m2 = 0.25 | 1.7 eV within 1.7; 1.75 eV within 20% | 1.71 and 1.20 | max ratio over 1-3 MV/cm | yes |
| D-08, 3.5 nm | 1.2 eV at 0.6 within 1.8; 2.6 eV at 0.25 within 5 | 1.75; 4.4-5.1 at 2.55-2.6 eV | same | yes |
| D-08, added | literature mass 0.38-0.4 | 1.4 eV (5 nm), 1.65-1.7 eV (3.5 nm), factor 1.9-3.1 | same | added |
| D-02 tunneling share | 0.1, 3, 37, 93% (5 nm); 33, 46, 93% (3.5 nm) | 0.13, 3.0, 37, 93; 33, 46, 93 | QT/(QT + polynomial) | yes |
| D-02 reproduction of Fig. 4 | within 10% to 2 MV/cm | 5 nm up to 20%; 3.5 nm up to 30%; 1.7 high at 3 (5 nm) | model/data | corrected |
| B-06 rise, predicted | 1.02-1.06; 1.01-1.03 | 1.02-1.06; 1.01-1.03 | J(80 K)/J(2 K) | yes |
| B-06 rise, observed | 25-57% | 25, 47, 57; 31, 36% | Fig. 2e, f | yes |
| B-08 | 1.2 and 1.4 MV/cm | 1.22 and 1.43 | U0/d | yes |
| B-09 ratios | 13 at 2 K, about 10 at 100, 200 K | 13, 10, 11 | Figs. 2, 3 at 3 MV/cm | yes |
| B-10 ratio at 1 V, 400 K | about 50 | about 50-65 | J(3.5, 2.86 MV/cm)/J(5, 2) | yes |
| B-10 panel match | >97%; 22-69% | 97-100%; 20-63% | colored pixels, frames rescaled, 5 px of 600 | yes, wording adjusted |
| Figs. 2c-f units | about 1e4 times Fig. 2a | exp(9.8) = 1.8e4 against 1.9 A/cm2 | 5 nm, 400 K, 3 MV/cm | yes |
| F-01 at 300 K | about 0.1 or less | 0.01 (5 nm), 0.15 (3.5 nm) | Figs. 2, S3 at 1 MV/cm | refined |
| F-01 Table S1 | five of six at least 20 times | 2/0.15 = 13 is the smallest of the five | 10, 2, 8, 5, 3 A/cm2 over 0.15 | no, corrected |
| C-07 | 2.1 and 1.3 against 1.13 and 2.04 | 4.55/2.2 = 2.1; 5.2/4.0 = 1.3 | Fig. 2g, h at 1 MV/cm | yes; note on definition added |
| B-05 | 0.32 and 0.26 eV | 0.324 and 0.262 | slopes of ln J and ln(J/T^2) | yes |
| E-05 | 2.6e20 cm^-3 at 1 eV | a = 0.39 nm, 2.6e20 | (0.25/a)^3 | yes |
| F-02 | ratio 600 | 607 | J(0.85 eV)/J(1.65 eV) | yes |

## 3. Quotations

All 43 claim texts were matched against the paper text: 39 exactly, 4 as words only (B-01, B-06, D-01, D-04), 0 not found. The four differ only in symbols, spacing and superscripts.

## 4. Consistency

No difference between scrutiny blocks and the synthesis table before the changes below. `claims.json` was built from the blocks. Appendix B had a doubled "et al.", now fixed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-08 | J0 absorbs units, area and sample factors | partly | answered with evidence | - |
| E-01 | Arrhenius energies near 0.3 eV are low without any prefactor | no | answered with evidence; argument from the T^2 rise removed (a higher barrier does not explain it either) | - |
| E-07 | Sec. VII only suggests the band | no | answered; no narrower form without E-01 | - |
| F-01 | Table S1 films are thinner; lower barriers will give large currents | no | answered with evidence | - |
| B-06 | T^2 shape agrees; trap channel adds temperature dependence | yes | none | - |
| B-08 | the barrier profile is complex and the fits use the full WKB form | no | severity lowered Major to Minor | SM Sec. 7, p. 10, and Eqs. 5-7: the paper states the small-bias condition fails; no conclusion uses the p. 4 sentence |
| B-09 | main text calls bulk or interface control less than straightforward | partly | none: SM Sec. 6 still states the overlap and its meaning | - |
| B-10 | only shapes are compared | yes | none | - |
| C-05 | loop sense is opposite to FTJ switching; symmetric electrodes screen polarization | partly | verdict lowered to Partially Supported, severity Major to Minor, confidence Medium | p. 4 (Sec. III) loop sense; Sec. IV, p. 5, screening: switching stays an unlikely main cause, so only the premise and the word "unrelated" need changing |
| C-06 | offered as a natural, qualitative explanation | yes | none | - |
| D-02 | trap-assisted tunneling is also tunneling and is named; direct dominates the 3.5 nm fit above 1 MV/cm | no | answered; verdict kept | - |
| D-04 | the equation is a fitting form justified by analogy (SM 1.4) | yes | none | - |
| D-06 | the mass was only a consistency guide | yes | none | - |
| D-09 | per-temperature trap terms absorb the temperature dependence | partly | wording corrected | - |
| E-05 | the value exists, and a higher one only helps the argument | no | verdict Contradicted to Partially Supported; severity kept (density not measured in these films) | Sec. VI, p. 7, the cited density |
| E-06 | the arithmetic is right and the paper says levels were not measured | yes | none: conclusions go on to rely on it | - |
| F-03 | it is stated as a prediction with its inputs | no | verdict Unsupported to Partially Supported; severity kept | Fig. 5c caption and p. 8 "is predicted": the model result stands, not a device forecast |
| F-04 | a pathway is forward-looking and challenges are listed | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "at least 20 times" overstated against the 3.5 nm, 300 K current | at least 13 times; 400 K value stated | group_F, synthesis | F-01 | no |
| 2 | reproduction of Fig. 4 stated as within 10% | 20% (5 nm), 40% (3.5 nm, allowing for reading error) | group_D | D-02, D-07 | no |
| 3 | literature-mass result and Arrhenius reply missing | added | group_D, group_E, synthesis | D-08, E-01 | no |
| 4 | B-08 severity too high | Minor, moved to minor points | group_B, synthesis | B-08 | severity |
| 5 | C-05 did not weigh the paper's other grounds | as in Sec. 5 | group_C, synthesis | C-05 | yes |
| 6 | E-05 "Contradicted" for a number the source reports | Partially Supported | group_E, ref_54, synthesis | E-05 | yes |
| 7 | F-03 judged as if not labelled a prediction | Partially Supported | group_F, synthesis | F-03 | yes |
| 8 | C-07 omitted that 1.13 would fit the p. 1 definition | noted | group_C, synthesis | C-07 | no |
| 9 | quotation not verbatim (C-009); weak quotation (C-006) | replaced | ref_14, citations.json, synthesis | F-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (form of the T^2 expansion in B-06 and checklist P-16), C-012 (barrier values quoted from ref. 57, reported as not checkable), C-013 (checklist P-18 and methods Topic 5). Also not checked: Table S1 entries against their sources, the 328 K crossover of Fig. 5c, and the data link.

## 8. Follow-up check of 2026-12-24: Fig. S7

**Result.** The duplication reported in I-6 (B-10) is confirmed. Panels a (labelled 400 K) and c (300 K) show the same curves, and so do b (400 K) and d (300 K), for both film thicknesses.

**Who checked.** The figure was measured again in an AI session separate from the one recorded in `run.json`. A person then viewed the original panels, their overlay and the extracted curves, and confirmed the duplication. No other part of this review has had a human check.

**How it was measured.** Colour-selected markers in the lossless image embedded in the supplement, each panel calibrated on its own axis ticks, with nothing fitted. Points hidden behind the other curve were left out.

| Pair | Film | Readings | Median difference (decades) | Within one pixel | Largest |
|---|---|---|---|---|---|
| a, c | 5 nm | 92 | 0.0024 | 93% | 0.026 |
| a, c | 3.5 nm | 112 | 0.0024 | 98% | 0.013 |
| b, d | 5 nm | 76 | 0.0031 | 93% | 0.052 |
| b, d | 3.5 nm | 110 | 0.0032 | 94% | 0.038 |

One pixel is 0.0078 decades in a and c and 0.0091 in b and d. The largest values are isolated points where the two loop branches merge.

**Which temperature.** Rms difference in curve shape against Fig. 2a, b, after a vertical shift that aligns the curves at 2.0 to 2.6 MV/cm (Fig. S7 has no current scale):

| Comparison | 5 nm | 3.5 nm |
|---|---|---|
| Panel a (labelled 400 K) and Fig. 2, 400 K | 0.17 | 0.16 |
| Panel a (labelled 400 K) and Fig. 2, 300 K | 0.012 | 0.007 |
| Fig. 2, 400 K and Fig. 2, 300 K | 0.15 | 0.16 |

The repeated curves are therefore the 300 K data as far as shape can tell.

**What changed.** The text of B-10, I-6 and the methods entry now states the temperature; the human-check entries were updated. No verdict, severity or confidence changed. This note makes no statement about how the repetition arose.
