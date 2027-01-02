# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: single-crystal neutron diffraction, bulk magnetometry, DFT total energies, a classical spin model. Ad hoc items were written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | Table I, Figs. 2, S2 |
| P-4 | Are uncertainties carried into derived parameters? | C-UNCERTAINTY | J2, J3, B2, TN |
| P-5 | Is instrument and sample calibration (mass, geometry) described? | C-UNCERTAINTY | Magnetometry |
| P-6 | Is there a null comparison? | C-CONTROLS | 15 K neutron scan |
| P-7 | Were alternative explanations tested by measurement? | C-CONTROLS | Magnetic structure |
| P-8 | Is every processing step described? | C-PROCESSING | Absorption correction, MR |
| P-9 | Do headline features survive other processing choices? | C-PROCESSING | Refinement, β fit |
| P-10 | Is evidence in proportion for tier-3 claims? | C-EVIDENCE | Pressure, tunability |
| P-11 | Is there a second independent line of evidence? | C-EVIDENCE | Magnetic structure |
| P-12 | Do conclusions match results? | C-EVIDENCE | Conclusion |
| P-13 | Do any values exceed established limits? | C-EVIDENCE | M(B), µeff |
| P-14 | Same values everywhere? | C-CONSISTENCY | all |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | Spin model |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4, S2, S5 |
| P-17 | Is the number of samples stated? | C-STATISTICS | Methods |
| P-18 | Is scatter consistent with the noise? | C-STATISTICS | Fig. 2e |
| P-19 | Is the period-4 structure distinguished from helix and other relative angles with equal domains? | ad hoc (neutrons); benchmark: Soh et al., arXiv:2305.00295 | Sec. II |
| P-20 | Are refinement statistics, moment and domain treatment reported? | ad hoc (neutrons); benchmark: arXiv:2305.00295 | Sec. II |
| P-21 | Is the magnetization anisotropy corrected for demagnetization? | ad hoc (magnetometry); benchmark: Aharoni, doi:10.1063/1.367113 | Fig. 2b |
| P-22 | Are meV-scale energy differences tested for convergence, U and potential dependence? | ad hoc (DFT); benchmark: Lejaeghere et al., doi:10.1126/science.aad3000 | Table I |
| P-23 | Are helical states compared with collinear ones when fixing the spin model? | ad hoc (spin model); benchmark: Johnston, arXiv:1206.1183 | Sec. II |

No core item was dropped as inapplicable.

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 13 Jin 2021 | prior DFT claim being contrasted | intro, II | matches | none seen | high |
| 14 Laha 2021 | prior DFT claim; bulk properties | intro | matches | none seen | high |
| 12 Šmejkal 2022 | basis of AM and g-wave classification | intro, II | matches | none seen | high |
| 25 Zhao 2025 | basis of "Kondo coupling" statement | II | matches | none seen | medium |
| 4 Jost 2025 | support for "anomalous Hall effect" in AMs | intro | matches | none seen | medium |
| 26 Kartsev, 27 Slonczewski, 28 Fedorova | basis of biquadratic mechanism | II | match | none seen | medium |
| 11 Hu 2024 | support for "unconventional transport and spin textures" | intro | matches | none seen | low |
| 6 | background | intro | mismatch: title and journal match doi:10.1002/adfm.202409327, whose authors are L. Bai, W. Feng, S. Liu, L. Šmejkal, Y. Mokrousov, Y. Yao, not the list cited | none seen | low |

Background, low priority: 1–3, 5, 7, 9, 10 (records match); 20 (cited as 2026; arXiv:2411.18761 record dated 2024, possibly a later version); 8, 15–19, 21–24, 29–45 not checked.

Incomplete or placeholder citations: none found.

Relevant work not cited: Zhang et al., Materials Today Physics 38, 101228 (2023), a high-pressure study of EuAgAs up to tens of GPa that reports a structural transition; a reader would expect it next to a pressure prediction. Later work (not available or only just available when v1 was posted, so not an omission): Soh et al., arXiv:2605.19347, polarized neutrons on EuAgAs; Kowalczyk et al., arXiv:2609.18354, magnetometry and Mössbauer on EuAgAs.
