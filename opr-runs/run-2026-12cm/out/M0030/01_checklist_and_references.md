# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: powder XRD, SEM/EDS, photoluminescence spectroscopy, ratiometric luminescence thermometry, lifetime thermometry. Ad hoc items are written for the last three. No core card was dropped; the items on randomization, blinding and image duplication have little bearing on a spectroscopy study and are merged or omitted.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the figures available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Do reported quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | Figs. 1-5 |
| P-4 | Are instrument calibrations (spectral response, temperature) described? | C-UNCERTAINTY | Methods |
| P-5 | Is there a comparison that separates the claimed effect (e.g. singly doped controls)? | C-CONTROLS | Fig. 2e |
| P-6 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS | pp. 11-17 |
| P-7 | Is every processing step stated (background, integration, derivative)? | C-PROCESSING | Figs. 3-5 |
| P-8 | Do headline features survive other processing choices (windows, fit ranges)? | C-PROCESSING | Figs. 4, 5 |
| P-9 | Do conclusions match the results in scope and strength? | C-EVIDENCE | abstract, conclusions |
| P-10 | Do values go beyond established limits or earlier best values, and is this discussed? | C-EVIDENCE | abstract |
| P-11 | Are samples and values the same everywhere; do figures show what the text says? | C-CONSISTENCY | whole paper |
| P-12 | Can derived numbers and units be recomputed? | C-CONSISTENCY | Eqs. 3-8 |
| P-13 | Are sample numbers, repeats and reproducibility stated? | C-STATISTICS | Methods |
| P-14 | Are analysis choices (temperature ranges kept or dropped) disclosed? | C-STATISTICS | Figs. 4, 5 |
| P-15 | Is each SR accompanied by the signal level or temperature uncertainty at which it holds? | ad hoc (ratiometric thermometry); benchmark C-009 | Fig. 4 |
| P-16 | Are integrated intensities free of baseline offsets where the ratio is small? | ad hoc (ratiometric thermometry); benchmark C-009 | Figs. 3, 4 |
| P-17 | Is SR for a given host compared with earlier reports for the same or similar system? | ad hoc (luminescence thermometry); benchmarks C-003, C-004 | abstract |
| P-18 | Are lifetimes of a given composition consistent with other reports, and are fit windows stated? | ad hoc (lifetime thermometry); benchmark C-003 | Figs. 2f, 5 |

## Part B: Reference triage

Record check: all 35 entries with DOIs were looked up with `verify_citations.py`; all 35 records match. Five had to be re-split by hand because page breaks in the text extraction joined two entries. No retraction or correction notice was reported. References 23 and 31 are one and the same work.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 12 | Earlier Cr3+/Ni2+ work; possible multi-readout precedent | pp. 3, 4 | matches | high |
| 27 | Ionic radii; inversion; disorder | pp. 8, 9, 22 | matches | high |
| 22 | Spinel inversion | pp. 4, 7 | matches | medium |
| 25 | Earlier Cr3+/Ni2+ spinel solid solutions | pp. 4, 7 | matches | medium |
| 13, 15 | Cr3+ sensitizer precedent | p. 3 | matches | medium |
| 7 | Cr3+ 4T2/2E thermal population | p. 15 area | matches | medium |
| 18 | Two-colour thermometry background | p. 3 | matches | low |

Background, low priority, records match: 1-6, 8-11, 14, 16, 17, 19-21, 23, 24, 26, 28-35.

Incomplete citations: none found. The radii on p. 8 are attributed to ref 27, a study of Cr3+ local structure, where the usual source for radii is Shannon's tables.

Relevant work not cited:
- Fang et al., Dalton Trans. 2024, doi:10.1039/d4dt00333k (C-004): Ni/Cr intensity-ratio thermometry in ZnGa2O4:Cr3+,Ni2+, reporting 4.21 %/K at 453 K. A reader would expect it because one of the eight hosts and one of the readouts coincide.
- Zhang et al., ACS Appl. Mater. Interfaces 2024, doi:10.1021/acsami.4c10476 (C-005): Cr3+/Ni2+ ratiometric thermometry in β-Ga2O3 with 5.26 %/K, a benchmark for "highly sensitive".
