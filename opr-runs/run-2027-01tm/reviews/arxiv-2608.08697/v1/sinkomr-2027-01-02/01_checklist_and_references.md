# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply; none dropped. Techniques: scanning SQUID-on-tip differential magnetometry (ac gate modulation), dual-gate transport with differential Hall response, magnetization reconstruction by untrained neural network, self-consistent Hartree-Fock. Ad hoc items written for the first three and for first-order-transition inference.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available in a repository? | C-AVAILABILITY | p18 |
| P-2 | Do headline numbers (Δ, Dc1, Dc2, D_QAH, δn, peak widths) carry uncertainties, and is calibration (capacitances, D_ac, field) given? | C-UNCERTAINTY | pp. 6-10, 19 |
| P-3 | Are there control or null measurements (modulation-amplitude series, sweep-rate series, continuous-transition control)? | C-CONTROLS | pp. 8-10, 24 |
| P-4 | Are ordinary alternatives to a first-order step (narrow crossover, disorder, transition into a metal, lag) tested by measurement? | C-CONTROLS | pp. 8-11 |
| P-5 | Is each processing step described (area threshold, integration, reconstruction)? | C-PROCESSING | pp. 6, 7, 30 |
| P-6 | Do colour scales and plot ranges let the reader check the statements? | C-CONSISTENCY | Figs. 3, 4, ED 10 |
| P-7 | Do labels and values agree between sections and figures? | C-CONSISTENCY | Figs. 1b, 4c, ED 6; Figs. 2d, 4g |
| P-8 | Is the evidence strong enough for the tier-3 claims? | C-EVIDENCE | abstract |
| P-9 | How many devices, and how were shown images selected? | C-STATISTICS | throughout |
| P-10 | Is the width of a differential peak larger than, equal to, or smaller than what the modulation amplitude gives; is an amplitude dependence shown? Benchmark: lock-in harmonic response of a step (derivable; no outside source). | ad hoc (ac-modulation) | pp. 10, 22 |
| P-11 | Is a first-order assignment supported by a discontinuity resolved beyond instrumental width, and hysteresis shown not to be a sweep-rate effect? Benchmark: Amaricci et al., PRL 114, 185701 (2015), on hysteresis as a signature of first-order topological transitions. | ad hoc (phase transitions) | pp. 8-10, 24 |
| P-12 | Is the stray-field inversion tested beyond forward reproduction of the input (noise, regularization, synthetic data)? Benchmark: Dubois et al., Phys. Rev. Applied 18, 064076 (2022). | ad hoc (reconstruction) | pp. 7, 30 |
| P-13 | Is the conversion from lock-in Bz_ac to absolute δM given (harmonic factor, amplitude, offset)? Unverified judgement (follows from lock-in theory). | ad hoc (SOT) | p7 |
| P-14 | Is spatial resolution consistent with tip diameter and scan height? Unverified judgement. | ad hoc (SOT) | pp. 13, 19 |

## Part B: Reference triage

Record check by `verify_citations.py` unless stated.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 11 Han et al., Science 2024 | prior observation of C=±5 in same system; "interpreted as continuous" | pp. 2, 6 | matches | none found | high |
| 12 Sha et al., Science 2024 | "interpreted as continuous" | pp. 2, 6 | matches | none found | high |
| 4 Amaricci et al., PRL 2015 | theoretical basis for first-order topological transitions | p2 | matches | none found | high |
| 43 Uri et al., Nature 2020 | MATBG disorder benchmark | p6 | matches | none found | medium |
| 52 Zhao et al., Nature 2020 | cited only as prior QAH; bears on "record" | p13 | matches | none found | high |
| 40, 41 Xiao; Ceresoli | orbital magnetization formulae | pp. 2, 4, 27 | match | none found | medium |
| 18 Auerbach et al., Nat. Phys. 2025 | SOT method, U-D conversion | pp. 19, 23, 30 | not checked (paper gives no DOI; a guessed DOI had no record) | not checked | low |
| 63 Dubois et al., PR Applied 2022 | reconstruction method | p30 | matches | none found | medium |
| 5 Zhang et al., PRL 2011 | phase basis | pp. 2, 3, 13 | matches | none found | medium |
| 21 Deng et al., arXiv:2508.15909 | background | pp. 2, 13 | listed year 2026, arXiv record 2025 | none found | low |

Background, low priority: refs 1-3, 6-10, 13-17, 19, 20, 22-39, 42, 44-51, 53-62, 64, 65. Records of 1 and 53 match; the others not checked (no DOI or arXiv identifier printed).

## Incomplete citations and uncited work

- No placeholder citations found. The reference list is numbered 1-65; all are cited in main text or Methods.
- Li et al., "Quantum anomalous Hall effect from intertwined moiré bands", Nature 600 (2021), arXiv:2107.01796: electric-field topological transition with no charge-gap closure in compressibility, which the authors call likely weakly first order. A reader would expect it against "first direct thermodynamic evidence".
- Chang et al., arXiv:2602.15466 (2026): consecutive correlated topological transitions with compressibility, the first likely weakly first order.
- Sheekey et al., arXiv:2605.30316 (2026): SOT imaging of orbital magnetization and metastable domains in rhombohedral multilayers; bears on "first real-space imaging of the fluctuating phases".
