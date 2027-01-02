# Checklist and reference triage

## Part A: Checklist
Core cards: all seven apply. Dropped: protection against expectation (C-CONTROLS 2), not meaningful for a single-material spectroscopy study.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are samples characterized, with data, and counted? | C-AVAILABILITY, C-STATISTICS | Sec. II |
| P-2 | Is the reflectance reference and its uncertainty described and propagated? | C-UNCERTAINTY | Sec. II-III |
| P-3 | Are extrapolations, splices and KK checks disclosed and positivity respected? | C-PROCESSING | Sec. II, Fig. 3 |
| P-4 | Are transport values given with geometry uncertainty, and is the Hall analysis adequate? | C-UNCERTAINTY | Fig. 1 |
| P-5 | Does each dimensionality conclusion have a control that could have shown the opposite? | C-CONTROLS, C-EVIDENCE | pp. 4-5 |
| P-6 | Are fitted parameters tabulated with uncertainties? | C-UNCERTAINTY, C-STATISTICS | Fig. 3 |
| P-7 | Is optical σ1(ω→0) consistent with dc transport? | ad hoc: Schilling et al. use dc values in the KK analysis, arXiv:1707.09620 | p. 3 |
| P-8 | Do mode assignments follow from symmetry counting and polarization selection rules? | ad hoc: factor-group counting (textbook judgement, unverified); Homes et al. on FeSb2 | p. 3 |
| P-9 | Do text, figures and cited sources agree? | C-CONSISTENCY | throughout |
| P-10 | Is DFT compared quantitatively, with inputs stated and features assigned? | ad hoc: Santos-Cottin et al., arXiv:2104.05521 | Fig. 4 |
| P-11 | Is the multiband nature handled consistently between Hall, Drude and DFT? | ad hoc: Ye et al. two-band analysis, doi:10.1063/5.0086414 | pp. 2-5 |
| P-12 | Are the data behind every figure deposited? | C-AVAILABILITY | p. 6 |

Techniques: infrared reflectivity with KK and Drude-Lorentz analysis (P-2, P-3, P-7), transport (P-4, P-11), DFT (P-10), lattice dynamics (P-8).

## Part B: Reference triage
Identifiers taken from the PDF hyperlinks and checked with verify_citations.py.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [3] Xu 2020 | background; benchmark for transport and dimensionality | p. 1 | matches | high |
| [4] Huang 2023 | one of several | p. 1 | matches | medium |
| [5] Hao 2021 | one of several | p. 1 | matches (title with markup) | medium |
| [6] Li 2022 | one of several | p. 1 | matches | high |
| [7] Ye 2022 | source of a statement | p. 1 | matches | medium |
| [8] Chen 2021 | main support for 3D character | p. 1 | matches | high |
| [9] Ma 2023 | support for 3D character | p. 1 | matches (title with markup) | high |
| [10] Homes 1993 | method | p. 1 | matches | medium |
| [11] Tanner 2015 | method | p. 2 | matches | medium |
| [12] Kuzmenko 2005 | method | p. 2 | matches | medium |
| [15] Liimatta 1989 | structure | p. 2 | matches | medium |
| [18] Homes 2018 | basis of the quasi-1D expectation | p. 4 | matches | high |
| [20]-[22] | comparison materials | p. 4 | matches | medium |

No notice was reported by the record check. Other references, background or software, low priority: [1], [2], [13], [14], [16], [17], [19], [23] ([13], [17], [19] have no DOI and were not checked; [23] was opened as the data deposit; the registry used has no record for its DOI). The arXiv preprints read give no notices.

No placeholder citations. Relevant uncited work: none added.
