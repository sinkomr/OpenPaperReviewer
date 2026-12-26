# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Ad hoc items were written for two techniques: polarization-resolved Raman symmetry analysis, and magnetic Raman modelling (two-magnon and phonon-magnon). Benchmark: Devereaux and Hackl, Rev. Mod. Phys. 79, 175 (2007) [C-012].

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or fully described? | C-AVAILABILITY | whole paper |
| P-2 | Do peak positions, weights and the A2g values carry uncertainties? | C-UNCERTAINTY | Figs. 3-5, S4, S6, Tables IV, V |
| P-3 | Is there a control where each magnetic feature should be absent (T above TN)? | C-CONTROLS | Figs. 3, 5, S6 |
| P-4 | Are alternatives to each headline interpretation tested by measurement? | C-CONTROLS | 377 cm⁻¹, A2g |
| P-5 | Is each processing step described and reproducible from the values given? | C-PROCESSING | background, smoothing, Eq. (1), Table V |
| P-6 | Do features survive other reasonable processing choices? | C-PROCESSING | A2g, spectral weights |
| P-7 | Is evidence in proportion to each claim; do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values and statements agree between text, captions, figures, SM and tables? | C-CONSISTENCY | whole paper |
| P-9 | Is the number of samples or spots stated? | C-STATISTICS | methods |
| P-10 | Does the polarization set satisfy the symmetry sum rule Iaa + Iab* = Irr + Irl? | ad hoc [C-012] | Fig. 3, Eq. (1) |
| P-11 | Is the A2g residual larger than the sum-rule violation? | ad hoc [C-012] | Fig. 5 |
| P-12 | Are two-magnon energies and line shapes obtained without adjusting exchange constants, and intensities compared honestly across geometries? | ad hoc [C-012] | Fig. 4 |
| P-13 | Does a mode assignment use phonon symmetries measured in the right polarization geometry? | ad hoc [C-012] | 278 cm⁻¹ overtone |
| P-14 | Does the phonon-magnon model make a prediction that could fail (energy, width, temperature, polarization) with parameters fixed independently? | ad hoc [C-012] | Fig. 4, SM |

No core-card item was dropped except the second part of C-CONTROLS 2 (blinding and randomization), which does not apply to a spectroscopy study of one crystal.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on records with identifiers.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] Liu 2024 | source of exchange constants | intro, theory | matches | none found | high |
| [19] Zhang 2020 | prior Raman work | intro | matches | none found | high |
| [30] Kimura 2026 | source of the 17.2 meV phonon | two-phonon paragraph | matches (arXiv copy) | none found | high |
| [35] Kung 2015 | support for A2g interpretation | A2g paragraph | matches | none found | high |
| [34] Chelwani 2018 | method and comparison for A2g | A2g paragraph | matches | none found | high |
| [18] Cui 2026 | phonon energies | phonon paragraph | matches (arXiv) | none found | medium |
| [8], [12] | ARPES splitting | intro | matches | none found | medium |
| [14] Jost 2026 | RIXS dichroism | intro | matches | none found | medium |
| [40] Amin 2024 | domain average | theory | matches | none found | medium |
| [45] Devereaux-Hackl 2007 | Bose correction | methods | matches | none found | medium |
| [2] Šmejkal 2022 | La2CuO4 as altermagnet | A2g paragraph | matches | none found | low |
| [22] Mobasser-Hart 1985 | earlier phonon work | intro | matches | none found | medium |
| [24] Fleury-Loudon 1968 | theory basis | theory | matches | none found | medium |

Background, low priority: [1] and [28] record matches; [3]-[7], [10], [11], [13], [15]-[17], [20], [21], [23] (record matches), [26] (matches, arXiv), [27], [29], [31]-[33], [36]-[39], [41]-[44], [46]-[48] not checked (no identifier printed). No mismatch of substance was found (the only script mismatches were years absent from the reference strings I typed).

Incomplete citations: [25] "[URL will be inserted by publisher]".

Relevant work not cited: R. D. Gonzalez Betancourt et al., Phys. Rev. Lett. 130, 036702 (2023) [C-002], which states how the weak magnetization depends on the in-plane Néel direction; a reader would expect it where weak ferromagnetism is invoked.
