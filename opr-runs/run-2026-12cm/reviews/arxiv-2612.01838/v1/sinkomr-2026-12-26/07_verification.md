# Verification log

Done in a fresh context: yes (an agent that had the phase files, the review folder and the paper, not the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Hidalgo-Jiménez et al. 2025 (preprint) | full_text | error | unsupported | dropped "0.036 without co-catalyst for TiZrHfNbTaO11": the source quotes 0.036 while saying that oxide needs a co-catalyst. G-08 still stands on reactor and methanol volume |
| C-003 | Saha et al. 2024 | full_text | error | unsupported | "air-fired" replaced by "calcined at 900 °C"; no atmosphere is stated |
| C-005 | Hai et al. 2026 (preprint) | full_text | error | other | "same recipe" replaced by a statement of the differences (1.3 W cm⁻², vessel, argon purge) |
| C-011 | Edalati et al. 2020, JMCA | metadata | could not open | — | stays unverified; search logged in Phase 4 |
| C-012 | Wang, Mueller, Crumlin 2024 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-013 | Edalati et al. 2020, ACS AEM | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-004, C-007, C-008, C-009, C-010 (7 sources).

Records: all 13 match the record lookup (C-001 and C-013 titles compared by hand, because of markup in the record). Authors and years were completed for C-003, C-004, C-008 and C-009. Quotations of C-001 to C-009 were matched against the downloaded arXiv texts. C-010: the local copy is a CAPTCHA page, so it was reopened by web fetch (first 100,000 of 141,787 characters) and the quotation was shortened to the part returned verbatim.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-4 | about 20 times | 19.2 and 21.0 | 0.249/0.013; 0.273/0.013 | yes |
| D-02 | pure water 15 to 40 times lower | 15 and 41 | 0.75/0.05; 0.82/0.02 | yes |
| E-07, I-8 | CO 73 and 69 µmol/g | 72.8 and 69.0 | sum of 24 hourly readings of Fig. 9a, 9b × 1 h | yes |
| E-07, I-8 | CH4 12 and 28 µmol/g | 11.7 and 28.0 | sum of Fig. 9c, 9d | yes |
| E-07 | electrons 240 and 360 µmol/g | 239 and 362 | 2 CO + 8 CH4 | yes |
| E-01 | about 7 µmol CO | 7.3 | 73 µmol/g × 0.1 g | yes |
| B-01, I-3 | Fe 2p splitting 9.2 to 10.0 eV | 10.0, 9.3, 9.6, 9.2 | peak positions, Figs. 3d, 4d, 11d, 11j | yes |
| C-04 | −6.1 eV from the marked points | −6.1 | −21.2 + (13.8 + 1.3) | yes |
| C-05, I-6 | 1.38 eV; 620 nm | 1.38; 620 | 1239.8/900; 1239.8/2 | yes |
| D-08, I-5 | replicate points agree within 1 pixel | dy 0.1 to 1.1 px at 90 to 180 min (≤0.004 mmol/g) | marker centroids, 316 px per mmol/g; 30 and 60 min not measurable cleanly because of overlaps | yes |
| B-07 | sol-gel widths about 3 and 7 eV; HPT 2.3 and 1.2 | about 3.3 and 7; 2.5 and 1.3 | half-height widths on Figs. 3d, 4d | yes |
| A-10 | 0.21 and 0.08 m² g⁻¹ | 0.206, 0.083 | 6/(ρd), ρ = 6.06 g cm⁻³ | yes |
| A-09 | HPT at% sum 101.0 | 101.0 | 9.1+10.7+7.2+7.1+6.9+60.0 | yes |
| F-04 | TΔS about 0.04 eV | 0.046 | 298 K × 1.79 × 8.314 J mol⁻¹ K⁻¹ | yes |
| F-02, minor point | shifts "0.5 to 1.5 eV" | 0.5 to 1.6 | Sn 3d5/2 485.0 to 486.6 | corrected |

Figure checks: the weak reflections of Fig. 10 (24.5°, 35.5°, 43.0°, sol-gel "After" only) and near 28° in Fig. 1 were seen on the native images. They are very weak.

## 3. Quotations

All 56 claim texts were matched against the paper's text: 49 exact and 1 as words only. A-01, A-04, B-08, C-03, C-04 and D-02 were not matched and were checked by hand against the layout text, as was B-05; all are verbatim (line breaks, hyphenation, page numbers and symbols defeat the match).

## 4. Consistency

No difference in verdict, severity or confidence was found between blocks and synthesis table before the changes below. `claims.json` was built from the registry and blocks. The group F count was updated. The source table of the synthesis was rebuilt from `citations.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Fe³⁺ substitution must create vacancies, and black oxides are known [20]-[23] | yes: no comparison separates vacancies from Fe | none | — |
| C-06 | Sec. 4.2 argues from the observed reduction products | yes: circular for an attribution | none | — |
| A-01 | SAED shows no extra rings (Sec. 3.4) | partly: SAED does not remove the XRD reflection | none | — |
| A-05 | HPT peaks are visibly broader | yes: size and strain not separated | none | — |
| B-01 | Peaks sit at Fe³⁺ positions | yes: splitting and Fe⁴⁺ | none | — |
| B-03 | The text says "estimated" from charge balance | yes: the abstract states it as fact | none | — |
| B-04 | TEM and O 1s both point to more defects in HPT | yes: neither measures oxygen. Marked not headline because the combined HPT statement survives without it (boundaries, broader peaks) | none | — |
| C-04 | Both samples treated alike, so the comparison holds | yes: the absolute value is what is claimed | none | — |
| C-05 | The paper says openly the gap is assumed | yes: the abstract's attribution ignores the limitation | none | — |
| D-02 | H2 is seen from pure water | yes: no O2 | none | — |
| D-03 | Sec. 4.4 names methanol | yes: the abstract says water splitting | none | — |
| D-04 | Sec. 4.4 and Fig. 8 show these are methanol runs | the abstract's ratio is already judged in D-03 | severity lowered, Major to Minor | Sec. 4.4 ("methanol as sacrificial agent with no co-catalyst") and Sec. 3.6, Fig. 8: after a caption correction the data and conclusions stand, subject to D-02 and D-03 |
| D-08 | Sample #2 still shows reproducibility | yes: the #1/#2 pair for sol-gel is the evidence in doubt | none | — |
| E-01 | Catalyst-free blank and CO2 purge were run (Sec. 2.4) | yes: they cannot exclude carbon on the catalyst | none | — |
| E-07 | "Yields" means late-time rates (Sec. 4.3) | yes: integrated CH4 differs, rates still drift | none | — |
| F-01 | The new features are tiny, and the text says "no obvious" new peaks and same main positions | no | verdict Contradicted to Partially Supported; severity Major to Minor | Sec. 3.6, Fig. 10: main reflections unchanged; with D-09 (Fig. 8c, 8d) the stability conclusion survives with a caveat |
| F-02 | All elements and main states remain | partly | severity lowered, Major to Minor | Stability rests on activity (Sec. 3.6, Fig. 8c, 8d) and bulk XRD (Fig. 10); neither abstract nor Conclusion claims surface stability |
| G-01 | Design principle is taken from [14], [15] | yes: no control here | none | — |
| G-02 | BaTiO3 is negligible, the black oxide is active | yes: many variables change | none (wording of the C-005 comparison corrected) | — |
| G-08 | "Identical" means lamp and scavenger; the values are called moderate | no | severity lowered, Major to Minor | Sec. 4.4 calls the values moderate; neither abstract nor Conclusion carries the ranking against other oxides (the BaTiO3 ratio is D-03) |
| G-10 | "Promising" is modest wording | yes: UV-containing lamps, mostly methanol | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 cited for 0.036 without co-catalyst | statement removed | group_G, ref_12, synthesis, citations | G-08 | no |
| 2 | "air-fired" ferrite | "calcined" | group_B, synthesis, citations | B-01, B-03 | no |
| 3 | C-005 test called the same recipe; comparison said vacancies not shown essential without noting those samples' own vacancy signals carry both ways | reworded | group_G, ref_8, synthesis, citations | G-02 | no |
| 4 | C-004 system (SnO2) not stated | stated | group_B, synthesis, citations | B-04 | no |
| 5 | F-01 overstated | see defence pass | group_F, synthesis | F-01 | yes |
| 6 | Severities of D-04, F-02, G-08 | see defence pass | group_D, group_F, group_G, synthesis | D-04, F-02, G-08 | no |
| 7 | Incomplete records; unreturned part of a quotation | completed; shortened | citations | — | no |
| 8 | XPS shift range 0.5 to 1.5 eV | 0.5 to 1.6 | synthesis | F-02 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a removed statement. No source was removed. `04_references/ref_12.md` keeps the 0.036 quotation as a record of what the source says.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Table 1 value 0.000, unchecked), C-012 (the paper's O 1s assignment), C-013 (Table 1 value 0.060, unchecked). No verdict of the review rests on them.
