# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: Rietveld refinement of powder neutron data, heat capacity, ZF/LF muon spin relaxation, inelastic neutron scattering with polarization analysis. Ad hoc items were written for all four. All core cards apply.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Sec. II, III |
| P-3 | Do headline quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | alpha, E0, FWHM, moments |
| P-4 | Are model assumptions propagated into derived quantities? | C-UNCERTAINTY | FWHM, lambda, Delta |
| P-5 | Is there a measurement where each claimed effect should be absent (nonmagnetic analogue, high T)? | C-CONTROLS | C, INS, muSR |
| P-6 | Is each ordinary alternative to a headline interpretation tested by a measurement? | C-CONTROLS | CEF assignment, off-centering |
| P-7 | Is every processing step described, and do features survive other choices (background, fit window, subtraction)? | C-PROCESSING | INS, muSR, Cm |
| P-8 | Are the data behind processed results shown (XRD, ZFC/FC, gain side, 100 K ND)? | C-PROCESSING | Sec. III |
| P-9 | Do the conclusions match the results in scope and strength? | C-EVIDENCE | abstract, Sec. IV, V |
| P-10 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | all |
| P-11 | Do any values exceed established limits (e.g. moment above free-ion 3.58 µB)? | C-EVIDENCE | Fig. 2 |
| P-12 | Do text, figures and formulas agree, and can quoted numbers be recomputed? | C-CONSISTENCY | all |
| P-13 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 4, 6, 7 |
| P-14 | How many samples, and does the scatter fit the error bars? | C-STATISTICS | all |
| P-15 | Are excluded data and analysis choices disclosed? | C-STATISTICS | two-site fits, INS window |
| P-16 | Two-site Rietveld test: are coordinates, occupancy, displacement parameters, fit statistics and a detection limit given? Benchmark: McCusker et al., J. Appl. Cryst. 32, 36 (1999) [C-013]; not opened, so unverified judgement. | ad hoc | Sec. III |
| P-17 | XYZ polarization analysis: is the magnetic part separated by a background-free combination? Benchmark: Schweika (2010), Eq. 8 [C-012]. | ad hoc | Fig. 7g |
| P-18 | muSR: are quasi-static and dynamic parts separated by modelling ZF and LF together? Benchmark: static Gaussian Kubo-Toyabe in ZF and LF, checked here by direct Monte Carlo precession (Topic 3). | ad hoc | Figs. 4, 6 |
| P-19 | Heat capacity: is the proposed level scheme compared with the full Cm(T) magnitude and entropy, not only the peak position? Benchmark: two-level Schottky expression, as used in Kumar et al. [C-003]. | ad hoc | Fig. 3 |
| P-20 | INS assignment to a single-ion level: is the Q dependence shown? Benchmark: Bu et al. [C-004], which shows form-factor Q dependence for its CEF levels. | ad hoc | Fig. 7 |

## Part B: Reference triage

Record check: `verify_citations.py` on all references with a DOI (33 of 35 match). Refs. 16 and 26 had no DOI found by Crossref title search; Ref. 16 was read as arXiv:2410.07885 and Ref. 26 as arXiv:2408.15957, with the journal record of 26 seen only in a web search (doi:10.1126/sciadv.aed7778; the paper prints "eaed7778"). The record check reported no correction or retraction notice.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 12 Li 2024 | prior data, structure, "earlier INS" | pp. 1, 3, 4, 8 | matches | high |
| 13 Ma 2024 | prior data, alpha, INS continuum, LaMg baseline | throughout | matches | high |
| 14 Bu 2022 | sister compound, muSR and INS comparison | throughout | matches | high |
| 15 Cao 2024 | proposed Pr off-centering, point-charge claim | pp. 1-5, 8 | matches | high |
| 16 Kumar 2025 | split-singlet proposal under test | pp. 2, 4, 5, 8 | not checked (no DOI found) | high |
| 17 Kumar 2026 | same | pp. 2, 8 | matches | medium |
| 30 Khatua 2026 | muSR plateau comparison | p. 6 | matches | medium |
| 31 Cao 2025 | muSR plateau, two-site analysis | pp. 6, 8 | matches | medium |
| 32 Nagl 2024 | precedent for hyperfine mechanism | pp. 6, 9 | matches | medium |
| 35 Martin 2017 | random-strain precedent | p. 9 | matches | medium |
| 24 Schweika 2010 | XYZ method | p. 3 | matches | medium |
| 26 Gao 2026 | structural comparison | p. 3 | not checked (arXiv read) | low |

Background, low priority, records match: 1-11, 18-23, 25, 27-29, 33, 34.

No placeholder citations. Relevant uncited work: none named.
