# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: ARPES (ad hoc items written), DFT and tight-binding band analysis (ad hoc items written). No core card was dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code for ARPES and DFT available? | C-AVAILABILITY | whole paper |
| P-2 | Are the analysis steps (EDC fits, image processing) described enough to repeat? | C-AVAILABILITY | Figs. 2, 3 |
| P-3 | Do peak positions, energies and dispersions carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3 |
| P-4 | Is the energy calibration (E_F, resolution, k_z) described? | C-UNCERTAINTY | Figs. 2, 3 |
| P-5 | Is there a comparison where a flat or saddle feature should be absent? | C-CONTROLS | Figs. 2, 3 |
| P-6 | Are ordinary alternatives (k_z broadening, angle-integrated DOS, overlapping bands) tested? | C-CONTROLS | Figs. 2, 3 |
| P-7 | Were calculated and measured positions compared without after-the-fact adjustment? | C-CONTROLS | Figs. 2, 3 |
| P-8 | Is every processing step described? | C-PROCESSING | Fig. 2f, Fig. 3 |
| P-9 | Do the features survive other processing choices, or show in raw data? | C-PROCESSING | Fig. 2f, Fig. 3 |
| P-10 | Is evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-11 | Is each headline claim supported by independent lines of evidence? | C-EVIDENCE | abstract |
| P-12 | Do the conclusions match the results in scope and strength? | C-EVIDENCE | pp. 7-8 |
| P-13 | Does any value or behaviour exceed an established limit? | C-EVIDENCE | DOS divergence |
| P-14 | Same values for the same quantity across figures and text? | C-CONSISTENCY | Figs. 1, 2, 3 |
| P-15 | Can derived numbers (Z2 indices) be recomputed from the inputs? | C-CONSISTENCY | Table I |
| P-16 | Does each figure show what the text says? | C-CONSISTENCY | Figs. 2, 3 |
| P-17 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Fig. 3 |
| P-18 | How many crystals and cleaves, and what is the unit of replication? | C-STATISTICS | ARPES |
| P-19 | Are effect sizes compared with their uncertainties? | C-STATISTICS | Fig. 3 |
| P-20 | Are the choices of representative cuts and EDCs disclosed? | C-STATISTICS | Figs. 2, 3 |
| P-21 | Is the scatter of fitted positions consistent with the noise? | C-STATISTICS | Fig. 3 |
| P-22 | Is k_z selectivity (inner potential, k_z broadening) established for the cuts used? Benchmark: Damascelli, Hussain, Shen, Rev. Mod. Phys. 75, 473 (2003), arXiv:cond-mat/0208504 | ad hoc (ARPES) | Figs. 2, 3 |
| P-23 | Is a dispersion comparable with resolution and line width before a curvature sign is claimed? Benchmark: same review | ad hoc (ARPES) | Fig. 3 |
| P-24 | Is a saddle point shown to have zero gradient and mixed-sign curvature? Benchmark: arXiv:2604.07806 (ref. [62]) | ad hoc (bands) | Figs. 1, 3 |
| P-25 | Is a Z2 invariant assigned only to a set of bands separated by a gap? Benchmark: Fu and Kane, Phys. Rev. B 76, 045302 (2007), arXiv:cond-mat/0611341 | ad hoc (bands) | Table I |
| P-26 | Is a DOS enhancement attributed to a feature by resolving the DOS in momentum or band? (unverified reviewer judgement) | ad hoc (bands) | Fig. 1f |

## Part B: Reference triage

Record checks used `verify_citations.py` with DOIs or arXiv identifiers supplied by the reviewer where the paper prints none. No retraction or correction notice was reported for any record checked.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [3] Van Hove 1953 | theoretical basis: DOS at saddle points | pp. 3, 5 | matches | high |
| [40] Meng et al. 2015 | definition of type-II SP; pairing | pp. 4, 7 | matches | medium |
| [41] Yao, Yang 2015 | definition of type-II SP; pairing | pp. 4, 7 | matches | medium |
| [51] Philip et al. 2023 | structure, DPs, SOC | p. 4 | matches | medium |
| [57] Oh et al. 2024 | ARPES of RbBi2, DPs | p. 4 | matches (arXiv; no year printed) | medium |
| [61] Song et al. 2025 | strong-coupling superconductivity | p. 6 | matches (doi:10.1103/6jq5-fgxl) | medium |
| [62] Li et al. | source of Fig. 1c,d and DOS; noncritical SP classification | pp. 5, 7, 15 | matches (arXiv; no year printed) | high |
| [46] Huang et al. | d-orbital flat band in CeRu2 | pp. 3, 7 | matches (arXiv; no year printed) | low |
| [58] Fu, Kane 2007 | basis of Z2 analysis | p. 5 | matches | high |

Background, low priority (records match or not checked): [1], [2], [4]-[39], [42]-[45], [47]-[50], [52]-[56], [59], [60], [63], [64]. Records checked and matching: [1], [2], [4], [28], [42]-[45], [53], [54], [56], [59], [63]. [52] and [55]: not checked (no DOI printed; the reviewer's recalled DOIs returned no record). The remaining background entries carry no identifier and are marked not checked.

- **Record problem:** entry [29] gives "J. Jobst, V. Stalman, ... F. Baumberger, Nat. Phys. 17, 189-193 (2021)". This is the same volume and pages as [28] (Lisi et al.), and its author string is the tail of [28]'s. It duplicates [28] with the first authors cut off.
- Placeholder citations in the text: none found.
- Uncited work a reader would expect: Young et al., "Dirac semimetal in three dimensions", Phys. Rev. Lett. 108, 140405 (2012), arXiv:1111.6483, which analyses the symmetry-enforced Dirac point at X of space group 227.
