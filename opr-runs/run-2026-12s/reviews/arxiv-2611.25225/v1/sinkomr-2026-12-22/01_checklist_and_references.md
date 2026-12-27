# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: flux-free solid-state crystal growth, SCXRD, PXRD, SEM/EDS, diffuse-reflectance optics, DC magnetometry. Ad hoc items written for PXRD, optics and magnetometry (SCXRD is judged by its standard refinement indicators; SEM/EDS by the core cards). The benchmarks of P-18 and P-20 were not opened in this run, so those two items are unverified judgement.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and refinement files available? | C-AVAILABILITY | p. 26 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Are uncertainties stated on headline quantities? | C-UNCERTAINTY | Eg, C, θ, μeff |
| P-4 | Are uncertainties from model choices carried through? | C-UNCERTAINTY | Secs. optics, magnetism |
| P-5 | Are calibrations and backgrounds described? | C-UNCERTAINTY | PXRD, optics, magnetometry |
| P-6 | Is there a control where an effect should be absent (blank holder, baseline)? | C-CONTROLS | magnetometry, optics |
| P-7 | Are ordinary alternatives tested for each interpretation? | C-CONTROLS | θ, 50 K, 1.5 eV, yellow phase |
| P-8 | Is every processing step described? | C-PROCESSING | optics, magnetometry |
| P-9 | Do results survive other processing choices? | C-PROCESSING | Tauc and CW fit windows |
| P-10 | Do independent methods support headline claims? | C-EVIDENCE | all |
| P-11 | Do conclusions match results? | C-EVIDENCE | p. 25 |
| P-12 | Does any value exceed an established limit? | C-EVIDENCE | 1.5 eV line, μeff |
| P-13 | Are samples and values the same everywhere? | C-CONSISTENCY | Fig. 6 vs S3; abstract vs tables |
| P-14 | Do derived numbers recompute? | C-CONSISTENCY | Tables 1-3, fits |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-6, S1-S3 |
| P-16 | Is the number of independent samples stated? | C-STATISTICS | EDS, magnetometry, syntheses |
| P-17 | Does the scatter fit the measurement? | C-STATISTICS | Figs. 5, 6 |
| P-18 | Are PXRD positions, intensities and all extra reflections accounted for (e.g. by Rietveld fit)? Benchmark: B. H. Toby, "R factors in Rietveld analysis: How good is good enough?", Powder Diffraction 21, 67 (2006) | ad hoc | Fig. 2, S1 |
| P-19 | Is the high-temperature Curie-Weiss θ of Yb3+ separated from crystal-field effects? Benchmark: Guchhait et al., arXiv:2501.14590 [C-003] | ad hoc | Sec. magnetism |
| P-20 | Is the Tauc analysis baseline-corrected and the transition type justified? Benchmark: Makuła et al., J. Phys. Chem. Lett. 9, 6814 (2018) | ad hoc | Sec. optics |

No core card dropped; statistical-threshold and randomization questions do not apply.

## Part B: Reference triage

Record checks by `verify_citations.py` (Crossref/arXiv).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 12 Alonso 2004 | sole support for comparison of structure | pp. 4, 11, 13 | matches | high |
| 23, 24, 25 | sole support for the oxygen explanation of the 50 K feature | p. 23 | match | medium |
| 14 Aguadero 2011 | oxygen-deficient fluorite phase | p. 4 | matches | medium |
| 13 Armand 2021 | comparison of θ | pp. 4, 24 | matches | medium |
| 10 Hodges 2003 | properties of Yb2Mo2O7 | p. 3 | matches (DOI needs the hyphen lost at a line break) | medium |
| 11 Colmont 2020 | Kubelka-Munk precedent | p. 3 | matches | low |
| 15 Luz 2026 | Gd2MoO6 gap | p. 4 | matches | low |
| 21 Tauc 1966, 22 Sarikhani 2022 | basis of optical method | p. 9 | match | medium |
| 16 dissertation | detailed synthesis procedure | p. 6 | not checked (no identifier) | medium |

Background, low priority: refs 1-9 (record matches for all with a DOI), 17, 18 (software, not checked), 19, 20, SI ref 1 (match). No retraction or correction notice was reported for any record checked.

Incomplete or placeholder citations: none seen.

Relevant uncited work: literature on crystal-field effects on the Curie-Weiss θ of Yb3+ compounds, for example arXiv:2501.14590 [C-003], which a reader would expect beside the interpretation of θ.
