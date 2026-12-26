# Verification log

Done in a fresh context: yes
Web access: yes (records looked up by identifier; sources re-read from the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Coppari et al. 2022 | full_text | error (one use) | unsupported | Phase 5 remark that it shows background and window design mattering for diffraction removed (the text read has no mention of background); its use for pressure validation stands |
| C-006 | Coppari et al. 2021 | full_text | error | unsupported | Quotation and Phase 4 note gave a calculated (Mg,Fe)O phase-loop range as an Fe0.94O result; replaced. Data range 357–664 GPa added to E-03 |
| C-009 | Smith et al. 2018 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-010 | Zurkowski et al. 2026 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-011 | Pack and Monkhorst 1977 | metadata | could not open (record lookup only) | — | entry added; used only for the reference-list note |

Valid: C-001, C-002, C-003, C-004, C-007 (abstract), C-008 (6 sources). The record lookup matched all 11 identifiers. The notice on C-009 (a correction) is recorded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-3 table | 10.0, 11.6, 10.7, 14.2, 13.3, 8.5, 7.5 wt% | 9.98, 11.62, 10.67, 14.23, 13.34, 8.54, 7.46 | Fig. 7 at 340 GPa, read again at 300 dpi: 13.83, 11.26, 10.41, 10.01; PREM 12.89; endmembers 0, 23.36, 27.64, 30.06 wt% O | yes |
| E-03 | Fe2.6O = 9.93 wt%; 53 mol% Fe2O ≈ 9 wt% | 9.93; FeO0.346 = 9.0 | 16.00/(2.6×55.85+16.00); 0.53/(0.47+1.06) | yes |
| F-02 | w = 0.155; 7.61; +5.9–7.9%; +4.4–5.5% | 0.1546; 7.611; 5.9–7.9; 4.4–5.5 | 231.53/(231.53+9×140.69); mean of 7.160 and 8.062 | yes |
| F-02 | Fe3O4 density needed for 8% by volume: 13.6 | 14.6 | 1/(1.08×7.611) = 0.8454/7.611 + 0.1546/ρ | no; corrected |
| C-01 | scale factors agree to 0.7%; about 9.4 g/cm3 | 0.923 and 0.916; 9.38 | d(111) = 2.959, d(211) = 2.348 Å from the 67 GPa cell; Z = 4 | yes |
| C-05 | d = 2.120 Å, Q = 2.96; 2θ about 72° for Q1 | 2.120, 2.96, 71.8° | λ = 12.398/6.683 = 1.855 Å | yes |
| B-05 | 9.76 and 9.52 g/cm3 at 248 GPa | 9.76, 9.52 | a = d√6, d√10; Z = 4 | yes |
| B-05 | one-line shot has the smallest density error | 343 GPa has 0.04, below 0.09 | Table 1 | no; corrected |
| D-05 | 721/700 = 1.03; 721/113 = 6.4; 477/115 = 4.1 | same | — | yes |

## 3. Quotations

All 34 claim texts were run through the match against the paper's text. Four were not matched for extraction reasons (B-03 line-break hyphen; C-01, C-03 and D-03 Greek letters and dashes) and were checked by hand: verbatim. Reading each against its sentence found:

- B-04 joined two sentences with an ellipsis; replaced by the second sentence.
- D-06 stopped before "compression at relatively modest pressures", a qualifier that changes the verdict.
- D-02 omitted the opening proviso on finite temperature.
- F-05 omitted "and supports its likely stability for exoplanet mantle compositions".
- C-04 and C-06 omitted the basis and the comparison in the same sentence.

All are now quoted in full. Source quotations in `citations.json` were checked in the downloaded texts; only C-006 was wrong for its use.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before repair. `claims.json` was rebuilt from the registry and the repaired blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | η was compared and θ fits best; η is kinetically unlikely | partly; the review said no reason against η was given | answered with evidence; wording corrected; rating kept (no residual is shown in the main text) | — |
| D-02 | The claim is conditional on temperature not reordering phases, and η is lower in enthalpy, so observed θ is metastable | no (proviso left out of the quotation) | answered: calculations stop at 150 GPa and θ has no barrier at 200 GPa; confidence High to Medium | — |
| D-03 | η needs heating and is sluggish (Sec. 4.1), so what forms is non-equilibrium | no | answered in block: makes it plausible, does not fix the stable phase at 175–470 GPa; kept | — |
| C-04 | The inference is stated as resting on loss of lines, and Fe3O4 keeps lines at 477 GPa in a similar target | yes (block C-04, I-2) | none; the data are not in the supplied material | — |
| C-06 | Figs. S8 and S9 show the weakening | yes (Cannot Evaluate) | none | — |
| E-03 | Fig. S12 defines the fit; linear mixing is rejected in the text | partly | answered: quadratic choices alone span 10.0–14.2; confidence High to Medium | — |
| E-04 | Temperature can only lower the value (Sec. 4.2) | yes | kept; Blocked by E-03 added, since the temperature argument itself holds | — |
| F-02 | An initial estimate with a stated first-order caveat; only the direction is concluded | no | severity lowered, Major to Minor | Plain Language Summary and Sec. 5 state only that iron increases the density; neither relies on 8%, so both stand after the correction. The Sec. 4.3 caveat concerns transition pressure, not the average |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 quotation cut before its qualifier | Full sentence; Partially Supported (Minor) to Supported | registry, group D, synthesis | D-06 | yes |
| 2 | F-02 rated above what the conclusions rest on | Severity Major to Minor; issue I-4 moved to the minor points | group F, synthesis | F-02 | severity only |
| 3 | "13.6 g/cm3" miscalculated | 14.6 g/cm3 | group F | F-02 | no |
| 4 | "Smallest error" false; two uncertainty descriptions called inconsistent although they can coincide | Narrowed to the one-line shot | group B, methods, synthesis | B-05 | no |
| 5 | "No reason against η" overstated | Comparison and kinetic argument stated | group C, synthesis | C-01 | no |
| 6 | Quotations B-04, D-02, F-05, C-04, C-06 incomplete or stitched | Quoted in full; blocks answer the added text | registry, groups B, C, D, F | B-04, C-04, C-06, D-02, F-05 | no |
| 7 | D-02 and E-03 confidence higher than the unseen supplement allows | Medium | groups D, E, synthesis | D-02, E-03 | confidence only |
| 8 | E-04 lacked its dependence | Blocked by E-03 | group E | E-04 | no |
| 9 | C-006 misdescribed | Quotation replaced; extrapolation caveat added | citations, reference note, group E, synthesis | E-03 | no |
| 10 | C-005 cited for something it does not say | Remark removed | methods, citations | none | no |
| 11 | Source behind the Monkhorst DOI had no table entry | C-011 added | citations, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the two removed statements (C-005 background remark, C-006 phase-loop range as an Fe0.94O result).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-009 (Smith et al. 2018): the Fe curve is taken as plotted in Fig. 7 (E-02, E-03); its correction was not read.
- C-010 (Zurkowski et al. 2026): the paper's statement on isovalent substitution, noted in F-03.
- C-011: the identity of the work behind the printed Monkhorst and Pack DOI, from its record only.
- Rygg et al. 2020, Fratanduono et al. 2021 and Kim et al. 2022 are the paper's own citations, not opened; the review relies on none of them (A-02, E-05 are Cannot Evaluate).
