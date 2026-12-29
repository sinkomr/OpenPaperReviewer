# Checklist and reference triage

## Part A: Checklist

Core cards applied: all seven. Dropped items: randomization and blinding (C-CONTROLS 2), significance thresholds (C-STATISTICS 2), image duplication beyond a visual comparison. Ad hoc items written for two techniques: high-pressure transport scaling analysis and upper-critical-field analysis.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Do n, ρ0, Tc, Hc2 and pressure carry uncertainties? | C-UNCERTAINTY | Figs. 3, 4 |
| P-2 | Are pressure calibration and geometric factor described? | C-UNCERTAINTY | Sec. II |
| P-3 | Is each quantity the same everywhere? | C-CONSISTENCY | whole paper |
| P-4 | Do derived numbers follow from the inputs? | C-CONSISTENCY | RRR, moments, Hc2 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 3 |
| P-7 | How many independent specimens and loadings stand behind each result? | C-STATISTICS | Sec. II |
| P-8 | Is every processing step described (fit windows, criteria, averaging, interpolation)? | C-PROCESSING | Figs. 3, 4 |
| P-9 | Do the results survive other processing choices? | C-PROCESSING | n, ρ0, Hc2 |
| P-10 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | Secs. III C, IV |
| P-11 | Are conclusions matched to results and supported by independent evidence? | C-EVIDENCE | abstract, conclusion |
| P-12 | Do values exceed established limits, and is that accounted for? | C-EVIDENCE | Hc2 |
| P-13 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-14 | Is the exponent stable against fit window, and is the disorder crossover considered? | ad hoc; benchmark Rosch 1999 (C-002) | n |
| P-15 | Are further valence-criticality signatures shown (A collapse, TK scaling, ρ0 peak against Tc maximum)? | ad hoc; benchmark Miyake and Watanabe (C-003) | Sec. III C |
| P-16 | Are the Hc2 formula and Tc criterion stated, and does the plotted curve follow the formula? | ad hoc; benchmark WHH relation (C-011) | Fig. 3c |
| P-17 | Are pressure gradients near a steep boundary assessed? | ad hoc; unverified judgement | ρ0, Tc |

## Part B: Reference triage

Record lookups were run with verify_citations.py on refs 1-16 and 18-21; 17 has no identifier and was not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 4 | theoretical basis of valence argument | I, III C | matches | none | high |
| 5 | support for valence signatures | I, III C | matches | none | high |
| 6 | support for valence signatures | I, III C | matches | none | medium |
| 7 | support for valence channel | I, III C | matches | none | medium |
| 11 | prior result and source of comparison numbers | abstract, I, III | matches | correction record (10.1103/physrevb.99.100501, December 2019); content not opened | high |
| 12 | structure under pressure | I, III B, III C | matches | none | high |
| 13, 14 | exponent theory and 2D argument | I, III C | match | none | high |
| 19 | Hc2 formula | III C | matches | none | high |
| 20, 21 | 2D directional statement | III C | match | none | high |
| 8, 9 | magnetic structure | I, III A | match | none | medium |
| 10 | magnetic properties | I | matches | none | low |

Background, low priority: 1, 2, 3, 15, 16, 17, 18. Ref 3 is cited as 2021 and the record year is 2020 (online publication). Refs 15-18 are apparatus and calibration papers. The first DOI this review assigned to ref 15 was wrong (the list gives no DOI); the correct record is doi:10.1080/08957950410001661909 and agrees with the list.

**Incomplete citations:** none seen. **Relevant work not cited:** A. Rosch, Interplay of disorder and spin fluctuations in the resistivity near a quantum critical point, Phys. Rev. Lett. 82, 4280 (1999), which gives near-linear exponents from three-dimensional antiferromagnetic fluctuations with disorder (C-002).
