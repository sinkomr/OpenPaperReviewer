# Checklist and reference triage

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available where the paper says? | C-AVAILABILITY | p. 9 |
| P-2 | Are analysis steps (PIV, segmentation, clustering, extrapolation) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | pp. 11–12 |
| P-3 | Do the ± values say what they are, and on how many independent units they rest? | C-UNCERTAINTY, C-STATISTICS | p. 3 |
| P-4 | Are calibration of speed, area fraction and length described and carried into the model mapping? | C-UNCERTAINTY | pp. 2–3, 11, 18–19 |
| P-5 | Is there a comparison in which streams should be absent (other density, speed, cell, dimer-free suspension)? | C-CONTROLS | Sec. II |
| P-6 | Are ordinary alternatives (electrode inhomogeneity, large-scale EHD flow, confinement, defects, EHD attraction) tested? | C-CONTROLS | Sec. II, VII |
| P-7 | Do processing choices (threshold, cutoff rcl, extrapolation) change the result? | C-PROCESSING | pp. 7, 11–12, 15 |
| P-8 | Does each conclusion match a result, with the same scope? | C-EVIDENCE | abstract, Sec. VIII |
| P-9 | For tier-3 claims (generic mechanism; missing from Toner–Tu), is the evidence strong enough? | C-EVIDENCE | abstract, pp. 6–8 |
| P-10 | Do samples, conditions and values agree across text, figures, captions and movies? | C-CONSISTENCY | throughout |
| P-11 | Can derived numbers and equations be recomputed from what is given? | C-CONSISTENCY | Eqs. (8), S.13–S.16, S.66–S.74, Table I |
| P-12 | Are sample size, stopping and selection of the streams shown disclosed? | C-STATISTICS | Sec. II |
| P-13 | PIV in a two-phase field: is window size relative to particle spacing and orientational disorder given, so that velocity magnitudes can be compared between phases? | ad hoc (PIV): Raffel, Willert, Scarano, Kähler, Wereley, Kompenhans, *Particle Image Velocimetry* (Springer, 2018), doi:10.1007/978-3-319-68852-7. Benchmark not opened: unverified judgement. | pp. 3, 11 |
| P-14 | Phase separation: are two coexisting states shown, with onset, time evolution or dependence on control parameters? | ad hoc (active phase separation): Cates & Tailleur, Annu. Rev. Condens. Matter Phys. 6, 219 (2015), doi:10.1146/annurev-conmatphys-031214-014710. Not opened: unverified judgement. | Sec. II, III |
| P-15 | Hydrodynamic theory: are all coefficients entering the instability criterion determined and their values given, and is the linearisation consistent with the stated equations? | ad hoc (linear stability of flocks): Toner, Phys. Rev. E 86, 031918 (2012), doi:10.1103/PhysRevE.86.031918 | Sec. VII, S4 |
| P-16 | Is the pair distribution function used in the closure measured in the state whose stability is tested (homogeneous flock)? | ad hoc (kinetic closure): Zhang et al., Nat. Phys. 17, 961 (2021), doi:10.1038/s41567-021-01238-8 (method followed by the paper) | pp. 5, 7, 11 |

Techniques with ad hoc items: particle image velocimetry, active phase separation, flock linear stability, pair-distribution closure. None for Brownian dynamics or microscopy beyond the core cards. No core card dropped.

## Part B: Reference triage

Record check: `scripts/verify_citations.py` on the 72 references that carry a DOI or arXiv identifier gave 70 matches and 2 "year" mismatches ([6], [66]) that arise because the reference text passed to the script was truncated before the year; both years agree with the records. No correction or retraction was reported. [42], [70], [75] carry no identifier: not checked.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [57] Miller & Toner 2024 PRL | theoretical basis; prior prediction of streams | pp. 6, 7, 28 | matches | high |
| [58] Miller & Toner 2024 PRE | same | pp. 6, 7, 28 | matches | high |
| [13] Das et al. 2024 | method and experimental system | pp. 2, 4, 6, 11 | matches | high |
| [19] Zhang et al. 2021 | method, parameter values, Dr | pp. 4, 11, 17–19 | matches | high |
| [47] Toner 2012 | theoretical basis (Toner–Tu) | pp. 4, 6 | matches | high |
| [28] Chao et al. 2025 | dimer/chain structure | p. 2 | matches | medium |
| [34] Zhang, Yan, Granick 2016 | hydrodynamics negligible | p. 3, S1 | matches | medium |
| [29] Ristenpart et al. 2007 | propulsion mechanism | p. 2 | matches | medium |
| [24] Yan et al. 2016 | synthesis protocol, dipole values | pp. 2, 11, 16–17 | matches | medium |
| [20] Bhattacharyya & Yeomans 2023 | analogy to active nematics | pp. 1, 6 | matches | low |

Background, low priority, records match: [1]–[12], [14]–[18], [21]–[23], [25]–[27], [30]–[33], [35]–[41], [43]–[46], [48]–[56], [59]–[69], [71]–[74].

- Incomplete or placeholder citations: none found.
- Relevant work not cited: none that I can name from a source opened in this run.
