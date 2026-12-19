# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: thermal laser evaporation (TLE) of a free-standing Nb target; X-ray reflectivity (XRR) with GenX fitting; θ-2θ X-ray diffraction with peak fitting and the Scherrer equation; AFM roughness; room-temperature van der Pauw sheet resistance; four-probe R(T) in a PPMS with midpoint Tc, ΔTc and RRR; resistive upper critical field with an empirical extrapolation; and comparison against literature series. Ad hoc items were written for XRR, XRD/Scherrer, resistivity and Tc, Hc2 extrapolation, and literature comparison. AFM is routine and got none.

Core cards (all seven in `references/checklists/INDEX.md`):

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement, p. 15 |
| P-2 | Is the analysis described well enough to repeat (XRR model, peak fits, Tc criteria)? | C-AVAILABILITY 2 | Methods; Results |
| P-3 | Does each headline quantity carry an uncertainty, with the way it was obtained stated? | C-UNCERTAINTY 1 | Abstract values; Tc, ΔTc, RRR |
| P-4 | Are uncertainties carried into derived quantities (ρ, RRR, ξ, strains)? | C-UNCERTAINTY 2 | pp. 8-13 |
| P-5 | Is the calibration of each instrument described (thickness, thermometry, field, vdP geometry)? | C-UNCERTAINTY 3 | Methods; pp. 5, 9 |
| P-6 | Is there a comparison where the effect should be absent (control)? Here: a film made by another technique in the same lab, or a different substrate | C-CONTROLS 1 | Comparisons, p. 11 |
| P-7 | Protection against expectation (randomization, blinding). Dropped: not applicable to a materials-growth characterisation with objective instrument readouts | C-CONTROLS 2 | none |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | pp. 7-8, 11-13 |
| P-9 | Is every step between raw and quoted result described (XRR fit, peak fit, flattening, R(T) scaling)? | C-PROCESSING 1 | pp. 5-8 |
| P-10 | Is unprocessed data shown or available alongside processed? | C-PROCESSING 2 | Figs. 1-5 |
| P-11 | Do the features a claim rests on survive reasonable processing choices (Tc criterion, ρn definition)? | C-PROCESSING 3 | p. 9 |
| P-12 | For each tier-3 claim is the evidence strong enough to exclude ordinary explanations? Likely not applicable: no tier-3 claim is made; confirm in Phase 2 | C-EVIDENCE 1 | all |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Tc/RRR/Hc2 |
| P-14 | Does each concluding statement correspond to a body result, stated no more strongly? | C-EVIDENCE 3 | Abstract; pp. 13-15 |
| P-15 | Does any value lie beyond an established limit or far beyond others' best values (the -2.2% strain; RRR 5.7)? | C-EVIDENCE 4 | pp. 7, 11 |
| P-16 | Are the same samples and values stated identically everywhere? | C-CONSISTENCY 1 | Abstract, text, figures |
| P-17 | Can derived numbers be recomputed (strains, Scherrer sizes, ξ, RRR, rate)? | C-CONSISTENCY 2 | pp. 6-13 |
| P-18 | Do figures show what the text says, with readable axes? | C-CONSISTENCY 3 | Figs. 1-5 |
| P-19 | Are separate measurements really different data? | C-CONSISTENCY 4 | Figs. 1-5 |
| P-20 | Is the number of independent samples stated, with what counts as one? | C-STATISTICS 1 | n = 2 films |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Comparisons |
| P-22 | Are analysis choices (which sample shown, which criteria) disclosed? | C-STATISTICS 3 | Sample A shown; B in text |
| P-23 | Does the scatter fit the stated measurement (A vs B; points in transition)? | C-STATISTICS 4 | pp. 9, 13 |

Ad hoc items (benchmark sources are in the citations table; each is marked as unverified judgement unless Phase 7 opens the source):

| Id | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Does the XRR thickness uncertainty reflect correlated fit parameters (densities, roughness, interface layers) and the layer model, not only a figure-of-merit range? | XRR | Parratt, Phys. Rev. 95, 359 (1954), doi:10.1103/PhysRev.95.359 (unverified judgement) | p. 6 |
| P-25 | Is a peak assignment confirmed by more than one reflection or by rocking curves or pole figures, and is the Scherrer size given as a lower bound with the instrumental width removed? | XRD | Patterson, Phys. Rev. 56, 978 (1939), doi:10.1103/PhysRev.56.978 (unverified judgement) | pp. 7-8 |
| P-26 | For a van der Pauw resistivity: contact size and position, geometry factor, current heating, and the thickness used (metallic or including oxide)? | Resistivity | Smits, Bell Syst. Tech. J. 37, 711 (1958), doi:10.1002/j.1538-7305.1958.tb03883.x (unverified judgement) | pp. 5, 8-9 |
| P-27 | Is the µ0Hc2(0) obtained by extrapolation from a temperature range and a model whose uncertainty is stated, and is the comparison with other studies on the same criterion? | Hc2 | Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966), doi:10.1103/PhysRev.147.295 (unverified judgement) | pp. 12-13 |
| P-28 | Do the compared literature films share substrate, thickness definition, vacuum, rate and Tc criterion with the present films? | Comparison | Pinto et al. (Ref. 37, opened in Phase 4): substrate changes Nb Tc and RRR | pp. 9-12 |

## Part B: Reference triage

Record check by `verify_citations.py` on the 38 references with a DOI or arXiv id: 36 match, 2 mismatch (year only: Ref. 34, 2025 as cited and 2026 in the record; Ref. 36, 2014 as cited and 2015 in the record; both look like online-first versus issue year). Two records show only "title not found in the reference text" (Refs. 10, 40; the records themselves match first author and year). Ref. 7 carries a correction notice (doi:10.1063/1.2875523), irrelevant to any claim here.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 37 Pinto 2018 | Source of the main comparison data (Tc, ρ300, ΔTc, RRR, ξ) and of the Hc2 function | pp. 9-13, Figs. 3-5 | matches | high |
| 30 Morohashi 2001 | Comparison: e-beam Nb Tc, RRR; deposition rate | pp. 7, 9-11 | matches | high |
| 41 Glotzer 2026 | Sole support for "Nb at 600 °C exceeds bulk Tc" | p. 14 | matches | medium (reading list: supplies the only outside evidence for the heating statement) |
| 36 Zhao 2014 | Comparison: Tc(d), ΔTc | pp. 9-11 | mismatch (year) | medium |
| 33 Sedai 2026 | Comparison: Tc(d), ξ; orientation | pp. 8-9, 12 | matches | medium |
| 35 Gubin 2005 | Comparison: Tc(d) | p. 9 | matches | medium |
| 39 Dobrovolskiy 2012 | Comparison: ξ | p. 12 | matches | low |
| 31 Drimmer 2025, 32 Wagner 1998 | Orientation versus substrate temperature | pp. 7-8 | matches | medium |
| 26 Smart thesis 2023 | Target morphology; prior TLE rate 0.34 Å/s at 250 W | pp. 3, 7 | not checked (thesis, no identifier) | medium |
| 1 Waldram 2017 | Bulk Tc 9.25 K | p. 2 | not checked (book) | medium |
| 38 CRC Handbook | Bulk ρ | p. 9 | not checked (book) | low |
| 40 Karki 2011 | Source of the empirical Hc2 form (with 37) | p. 12 | matches | low |
| 16, 8, 21-25 | Background on e-beam and TLE | pp. 2-3 | matches | low |
| 29 GenX | Fitting software | p. 6 | matches | low |

Background references 2-6, 9-15, 17-20, 27-28, 34, 42-43: low priority; records match except Ref. 34 (year).

Incomplete or placeholder citations in the text: none found. Relevant uncited work that could be named with confidence: none.

Reading list for Phase 4 (fixed at the end of Phase 2): Refs. 37, 30, 41, 31; Refs. 36, 33, 35 and 26 are attempted and marked not reached if closed.
