# Checklist and reference triage

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results in an identified repository? | C-AVAILABILITY | Figs. 2, 3 captions |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | pp. 2-4 |
| P-3 | Are uncertainties stated, with their origin? | C-UNCERTAINTY | pp. 3-5 |
| P-4 | Are uncertainties carried into derived values and model assumptions? | C-UNCERTAINTY | D, L_TT |
| P-5 | Are spatial and time calibrations and instrument responses given? | C-UNCERTAINTY | Sec. II |
| P-6 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | Figs. 1-4 |
| P-7 | Is each headline interpretation tested against ordinary alternatives by measurement? | C-CONTROLS | pp. 5-6 |
| P-8 | Is every processing step described with parameters? | C-PROCESSING | Figs. 2-4 |
| P-9 | Are unprocessed data shown for headline results? | C-PROCESSING | Figs. 2-4 |
| P-10 | Do features survive other processing choices? | C-PROCESSING | Fig. 4 |
| P-11 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | 650 nm, beats |
| P-12 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE | all |
| P-13 | Do abstract and conclusion match specific results? | C-EVIDENCE | abstract, Sec. IV |
| P-14 | Do values agree wherever they appear? | C-CONSISTENCY | pp. 3-6 |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 4-5 |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-17 | Are the numbers of crystals and repeats stated? | C-STATISTICS | Sec. II |
| P-18 | Are analysis choices (regions, windows, shown examples) disclosed? | C-STATISTICS | p. 4, Fig. 4 |
| P-19 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 2-4 |
| P-20 | Is the excitation density given and is D shown to be independent of it (annihilation broadens profiles)? | ad hoc, spatially resolved PL; benchmark C-010 | Sec. II, Figs. 2b, 3b |
| P-21 | Is the fitted width law variance-additive, sigma^2 = sigma0^2 + 2Dt? | ad hoc, spatially resolved PL; benchmark: sum of variances for Gaussian spreading (textbook statement used by C-010's diffusion model) | Eqs. (1), (2) |
| P-22 | Is it allowed for that fusion-generated PL goes as the square of the triplet density? | ad hoc, TTA-detected diffusion; benchmark C-003, C-002 | Eq. (3), Fig. 2b |
| P-23 | Are quantum beats shown with and without a magnetic field, with a noise estimate? | ad hoc, quantum beats; benchmark C-005 | Fig. 4 |
| P-24 | Is assignment of an emission band to a triplet pair backed by evidence that excludes defect or disorder emission? | ad hoc, PL spectroscopy; benchmarks C-008, C-009 | pp. 5-6 |

Ad hoc items were written for spatially and time-resolved PL microscopy, TTA-detected diffusion, quantum-beat spectroscopy and band assignment. No core card was dropped; C-CONTROLS item 2 (blinding) is of little relevance here.

## Part B: Reference triage

Record checks were run with the record-lookup script. The paper's reference list mostly prints no DOI; DOIs were supplied by the reviewer and found through Crossref.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Naeimi et al., zone-sectored crystals | basis of method, samples, 3.8 ns, T0gamma comparison | pp. 1-5 | matches | none reported | high |
| [32] Wolf & Biaggio 2021 | hopping times | p. 4 | matches | none reported | high |
| [40] Wolf et al. 2018 | 4 ns signature; beats | p. 5 | matches | none reported | high |
| [42] Curran et al. 2025 | beats without field | p. 6 | matches | none reported | high |
| [41] Curran et al. 2024 | beats with field | p. 6 | matches | none reported | medium |
| [5] Biaggio 2026 review | hopping times, lifetime | pp. 1, 4, 5 | matches (DOI found through Crossref) | none reported | medium |
| [13] Irkhin & Biaggio 2011 | diffusion length 4 um | pp. 1, 2, 6 | matches | none reported | medium |
| [30] Ryasnyanskiy & Biaggio 2011 | Eq. (3) | p. 4 | matches | none reported | medium |
| [17] Zhu & Huang 2018 | 3.5e-3 and 2.3 cm^2/s | pp. 1, 3, 4 | matches | none reported | medium |
| [31] Zhu et al. 2016 | 3.5e-3 cm^2/s | p. 4 | matches | none reported | medium |
| [21] Chen et al. 2011 | 650 nm origin | p. 1 | matches | none reported | medium |
| [22] Bossanyi et al. 2024 | structural inhomogeneity | p. 1 | matches | none reported | medium |

Background, low priority, records match and no notice reported: [1]-[4], [6]-[9], [11], [12], [14]-[16], [18]-[20], [23]-[29], [33]-[36], [38], [39]. [37] is a book with no DOI: not checked.

No placeholder citations. Relevant work not cited, where a reader would expect it: a treatment of how nonlinear recombination distorts measured exciton spreading, for example Kulig et al., PRL 120, 207401 (2018) (C-010), since no excitation density is reported.
