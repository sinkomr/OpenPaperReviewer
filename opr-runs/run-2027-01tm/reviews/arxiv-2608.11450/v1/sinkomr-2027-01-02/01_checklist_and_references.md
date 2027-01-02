# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: dual-gated low-temperature magnetotransport (items written), self-consistent electrostatic tight binding (items written), near-field stacking identification and AFM cutting (no ad hoc items: ancillary to the headline).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available in a form a reader can reuse? | C-AVAILABILITY | Data availability |
| P-2 | Are code and analysis steps (phase boundaries, Ec·d, Dc) described? | C-AVAILABILITY | Fig. 2, SI 6 |
| P-3 | Do Dc, gaps, densities carry uncertainties with a stated origin? | C-UNCERTAINTY | Fig. 2c,d, S4, S5 |
| P-4 | Are gate capacitances and D = 0 offset calibrated and stated? | C-UNCERTAINTY | Methods |
| P-5 | Is there a control where the surface-state behaviour should be absent, measured under matched conditions? | C-CONTROLS | Fig. S10, S11 |
| P-6 | Are ordinary alternatives (total-density dependence, contact equilibration, temperature, disorder) tested? | C-CONTROLS | Figs. 3, 4 |
| P-7 | Is the processing of maps and conductivity tensors described and raw data shown? | C-PROCESSING | Figs. 3, 4, S13 |
| P-8 | Is more than one independent line of evidence given per headline claim? | C-EVIDENCE | all |
| P-9 | Do abstract and discussion say no more than the results? | C-EVIDENCE | abstract, III |
| P-10 | Are samples, values, signs and captions consistent throughout? | C-CONSISTENCY | all |
| P-11 | Can derived numbers be recomputed from inputs? | C-CONSISTENCY | Fig. 2d, S4, S7 |
| P-12 | How many devices stand behind each layer-number statement? | C-STATISTICS | Figs. 2, 3, S1, S2 |
| P-13 | Is single-gate control shown by the slope of features in the two-gate plane, with capacitance ratio accounted for, not by one-gate line cuts? Benchmark: Kolář et al. [C-009]. | ad hoc (transport) | Fig. 3 |
| P-14 | Are counter-propagating edge states analysed including equilibration at contacts and spin protection? Benchmarks: [C-007], [C-008]. | ad hoc (transport) | Fig. 4, S13 |
| P-15 | Is the computed screening compared at the same D for the layer numbers being contrasted? Benchmark: Koshino [C-004]. | ad hoc (calculation) | Fig. S7 |
| P-16 | Are layer-number trends compared with earlier thickness-dependent measurements? Benchmarks: [C-001], [C-002]. | ad hoc (transport) | Fig. 2 |

Dropped: expectation-protection (randomization, blinding) items; significance-threshold item (no tests used).

## B. Reference triage

Record check by identifier lookup (`verify_citations.py`). All records with identifiers match as to first author, year and DOI/arXiv id.

Notices: ref. 4 has a correction (doi:10.1038/s41565-024-01604-6); ref. 6 (doi:10.1038/s41586-021-04181-z) and ref. 12 (doi:10.1038/s41586-020-2237-5) have corrections. None of the three carries a finding here.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 25 Shi 2020 | LAF disappears above 4 nm; prior thickness data; 9L point | pp. 4-5, Fig. 2c | matches | high |
| 27 Zhang 2025 STM | comparison for layer dependence | p. 5 | matches | high |
| 29 Pamuk 2017 | comparison with DFT | p. 5 | matches | medium |
| 3 Koshino 2010 | basis of screening argument and calculation | pp. 5-6 | matches | high |
| 39 Kolář 2026 | Gauss-law method | Methods | matches | medium |
| 4 Liu 2023/24 | LAF in 4L | p. 4 | matches, corrected | medium |
| 5 Han 2023/24 | LAF in 5L | p. 4, SI 2 | matches | medium |
| 14 Zhou 2024 | 7L point of Fig. 2c | Fig. 2c | matches | medium |

Background, low priority (all others: refs 1, 2, 6-13, 15-24, 26, 28, 30-38, 40): records match.

Incomplete or placeholder citations: none. Fig. 2c labels "Ref. 14" and "Ref. 25" apply to data points without saying whether both sides of D are taken from them.

Relevant work not cited: Lee et al. 2014 [C-005] and Bao et al. 2011 [C-006] (insulating gap in suspended r-3LG at n = D = 0, against the N = 3 point of Fig. 2c,d); Young et al. 2014 [C-007] and Sanchez-Yamagishi et al. 2017 [C-008] on spin-protected counter-propagating modes (the latter is ref. 37, cited only for the level labelling).
