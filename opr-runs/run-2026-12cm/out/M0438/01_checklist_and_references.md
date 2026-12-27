# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: static-rotation electron diffraction with 3D-ΔPDF analysis; Monte Carlo pair-interaction modelling; X-ray total-scattering PDF. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is the sample's composition and phase purity measured, not only nominal? | C-CONSISTENCY, C-UNCERTAINTY | p. 3, p. 11-12 |
| P-2 | Do quoted quantities carry uncertainties that cover more than fit statistics? | C-UNCERTAINTY | p. 3, p. 9 |
| P-3 | Are there replicates or controls that separate sample signal from instrument and crystal effects? | C-CONTROLS | Supplementary Fig. 10 |
| P-4 | Are labels, units and numbers consistent across text, figures and supplement? | C-CONSISTENCY | all |
| P-5 | Is every processing step described well enough to repeat? | C-PROCESSING | Methods, Supplementary Methods 2 |
| P-6 | Do the results survive reasonable changes to punch, fill and integration parameters? | C-PROCESSING | Supplementary Methods 2 |
| P-7 | Do integrated 3D-ΔPDF values come with an error estimate from noise and null vectors? | ad hoc (benchmark [C-006]) | Fig. 1f |
| P-8 | Is model-data agreement measured by a residual or fit, not only by eye? | ad hoc (benchmark [C-007]) | Fig. 2, Supplementary Figs. 7, 11-13 |
| P-9 | Are other interaction sets and ordinary alternatives tested? | C-CONTROLS | pp. 4-9 |
| P-10 | Is the number of independent crystals stated, with how they were chosen? | C-STATISTICS | p. 3 |
| P-11 | Are PDF models compared with equal freedom and with a control that isolates each ingredient? | ad hoc (benchmark [C-004]) | Fig. 2f, g |
| P-12 | Do quantities derived from the model state their dependence on the model's assumptions? | ad hoc (benchmark [C-001]) | Fig. 4, pp. 9-10 |
| P-13 | Are data, code and definitions available for every headline number? | C-AVAILABILITY | p. 10, p. 13 |

Core-card items dropped: significance thresholds (C-STATISTICS 2; no tests are used), blinding (C-CONTROLS 2; not meaningful for this measurement), values beyond established limits (C-EVIDENCE 4; none found).

## Part B: Reference triage

Record checks used `verify_citations.py` on DOIs that I supplied from the titles (the paper prints no DOIs). "Not checked" means no identifier I supplied resolved, or none was supplied.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] Liu et al. 2026 | Theory behind the 0-TM prediction; comparison | pp. 1, 4, 9 | matches | none | high |
| [3] Ji et al. 2019 | Common DRX diffuse patterns; comparison | pp. 2-3, 7 | matches | none | high |
| [4] Szymanski et al. 2023 | Displacements dominate low-r PDF | pp. 1, 6 | matches (Phase 7) | none seen | high |
| [10] Ouyang et al. 2020 | Li-F ordering raises 0-TM | pp. 1, 8 | matches | none | medium |
| [12] Sun et al. 2023 | Distortions open 1-TM paths | pp. 1, 9 | matches | none | medium |
| [35] Roth et al. 2021 | Basis of box integration | p. 4 | matches | none | high |
| [26] Schmidt et al. 2023 | Electron 3D-ΔPDF method | p. 2 | matches | none | medium |

Background, low priority (record matches unless noted): [1], [2], [5]-[8], [11], [14]-[16], [18], [22]-[24] ([24] carries a published correction, doi:10.1038/s41563-019-0545-7; no claim leans on it), [27]-[33], [36]-[39], [41], [47], [49], [52]. Not checked: [13], [17], [19]-[21], [25], [34], [40], [42]-[46], [48], [50], [51].

Incomplete or placeholder citations: none seen.

Relevant work not cited: none that I verified in this run.
