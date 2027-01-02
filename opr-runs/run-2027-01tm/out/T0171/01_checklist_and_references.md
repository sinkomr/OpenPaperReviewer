# Checklist and reference triage

## Part A: Checklist

Techniques used: susceptibility, unpolarized neutron diffraction (ND), soft x-ray resonant scattering (REXS), spherical neutron polarimetry (SNP), ARPES, DFT. Ad hoc items are written for SNP, REXS, ND, ARPES and DFT, the techniques behind the headlines. Core-card items on blinding and sample-size justification do not apply and are dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with an identifier? | C-AVAILABILITY | p. 6 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 2, 3, 5 |
| P-3 | Do reported quantities carry uncertainties, carried into derived ones? | C-UNCERTAINTY | δ1, δ2, period, Pij |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | SNP, ARPES |
| P-5 | Is each ordinary alternative to a headline interpretation tested by measurement? | C-CONTROLS | helix, TN2, Weyl nodes |
| P-6 | Is every processing step (peak fits, band shift) described and robust? | C-PROCESSING | Figs. 2, 5 |
| P-7 | Is there more than one independent line of evidence per headline? | C-EVIDENCE | helix, Weyl nodes |
| P-8 | Do conclusions match results in scope? | C-EVIDENCE | Discussion |
| P-9 | Are values and sample descriptions the same everywhere? | C-CONSISTENCY | EF shift, sample mass |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | beat period, turn angle |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-5 |
| P-12 | Is the unit of replication (crystals) stated for each result? | C-STATISTICS | all |
| P-13 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 2, 3 |
| P-14 | SNP: is a helix separated from collinear order with equivalent domains (chiral terms, or biased domains)? | ad hoc; Soh et al. 2024 [C-001] | Fig. 3 |
| P-15 | SNP: are all reflections and a fit statistic reported, with rival models? | ad hoc; [C-001] | Fig. 3 |
| P-16 | REXS: are tensor (second-order) contributions excluded before reading 2q as moment distortion? | ad hoc; Nagao and Igarashi [C-008] | Fig. 4 |
| P-17 | ND: are two nearby propagation vectors shown to occupy the same volume? | ad hoc; unverified judgement | Fig. 2 |
| P-18 | ARPES: is kz of data and calculation stated and matched? | ad hoc; unverified judgement | Fig. 5 |
| P-19 | DFT topology: is the node charge computed (Berry flux or Wilson loop) and its symmetry protection named? | ad hoc; Fang et al. [C-010], Soh et al. [C-001] | Fig. 5j |

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 8 Soh 2024 | theoretical basis and main analogy for Weyl nodes; support for SNP discrimination | pp. 1, 5 | matches | none seen | high |
| 10 Laha 2021 | A-type proposal, TN, heat capacity | pp. 1, 2, 5 | matches | none seen | high |
| 11 Jin 2021 | predicted topological states | p. 1 | matches | none seen | medium |
| 12 Zhang 2023 | prior magnetism | pp. 1, 2 | matches | none seen | medium |
| 13 Liu 2025 | prior magnetism | pp. 1, 2 | matches | none seen | medium |
| 15 El Gazzah 2026 | comparison result | p. 5 | matches | none seen | high |
| 16 Malick 2022 | growth method | p. 5 | matches | none seen | medium |

Background, low priority (records match unless named): 1-7, 9, 14, 17-23. References 24 and 25 (ILL data DOIs) have no record in the registries the script queries; both DOIs redirect to doi.ill.fr.

Incomplete or placeholder citations: none.

Relevant work not cited: Fang et al., PRL 108, 266802 (2012), on the rotation symmetry that protects multiply charged Weyl nodes [C-010]; resonant-scattering treatments of second harmonics from helices [C-008, C-009].
