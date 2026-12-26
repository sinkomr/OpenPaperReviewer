# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth and characterization, ARPES, DFT edge-state calculation, lithographic Nb/SnTe junctions, SQI (critical-current interference), Ic(T), Josephson diode measurement. Ad hoc items are written for SQI, Ic(T)/short-junction analysis, diode/CPR, and the topology calculation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and is the analysis described well enough to repeat? | C-AVAILABILITY | p.14-17 |
| P-2 | Do headline quantities carry uncertainties and a stated method? | C-UNCERTAINTY | Wedge, τ, fields, fractions |
| P-3 | Is there a control where edge confinement should be absent? | C-CONTROLS | thickness series |
| P-4 | Is each ordinary alternative tested by measurement? | C-CONTROLS | edge, helicity |
| P-5 | Is every processing step (Ic extraction, SQI inversion, fits) described? | C-PROCESSING | Figs. 2c, 3b |
| P-6 | Does the evidence match the size of tier-3 claims, with independent lines? | C-EVIDENCE | abstract |
| P-7 | Are any values beyond established limits? | C-EVIDENCE | Ic per mode |
| P-8 | Do samples, values and figures agree throughout? | C-CONSISTENCY | all |
| P-9 | Do separate panels show separate data? | C-CONSISTENCY | SQI maps |
| P-10 | How many devices support each result? | C-STATISTICS | d=10, d series |
| P-11 | Is the SQI inversion valid (near-zero minima, sinusoidal CPR, known effective length)? | ad hoc, Hui et al. [C-001] | Fig. 2c |
| P-12 | Do minima, period and device geometry agree with two edge paths? | ad hoc, Hui et al. [C-001] | Figs. 2-4 |
| P-13 | Is Ic compatible with the number of modes, N eΔ/ħ? | ad hoc, Beenakker [C-002] | Ic values |
| P-14 | Are Ic(T) fit parameters unique given Δ, Tc and thermal fluctuations? | ad hoc, Beenakker [C-002]; Ambegaokar-Halperin [C-003] | Fig. 3b |
| P-15 | Does the diode effect discriminate the edge-state type? | ad hoc, Seoane Souto et al. [C-004] | Fig. 3 |
| P-16 | Is the topological phase fixed at the actual strain and thickness? | ad hoc, Liu and Fu [C-005]; Safaei et al. [C-006] | Figs. 1, 5 |

No core card was dropped.

## Part B: Reference triage

The paper's list gives no DOIs or arXiv identifiers. Records were checked only for references opened or looked up in this run (see citations.json); the rest are marked not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 11 Hart 2014 | edge supercurrent benchmark; low-field statement | p.2-3, 9 | matches | none found | high |
| 12 Pribiag 2015 | same | p.2-3, 9 | matches | none found | high |
| 15 de Vries 2018 | trivial edge alternative | p.3 | matches | none found | high |
| 25 Le 2024 | low-field statement | p.3 | matches | none found | medium |
| 27 Liu and Fu 2015 | 2D TI prediction | p.3, 5 | matches | none found | high |
| 28 Safaei 2015 | 2D TI prediction | p.3, 5 | matches | none found | high |
| 36 Dynes and Fulton 1971 | basis of Js(x) | p.7, 10 | matches | none found | high; not opened |
| 37 Barrier 2024 | 1D channels and field resilience | p.7 | matches | none found | medium |
| 43-46 | Ic(T) and Eq. 1 | p.8 | not checked | - | medium |
| 51 Chen 2018, 52 Choi 2020 | JDE, edge interference | p.10 | not checked | - | low |

Background, low priority, not checked: refs 1-10, 13, 14, 16-24, 26, 29-35, 38-42, 47-50, 53-59.

Incomplete or placeholder citations: none found.

Relevant work not cited: Hui et al. on the limits of Dynes-Fulton inversion in exactly this use [C-001]; Seoane Souto et al. on diode effects in two-junction interferometers without spin-orbit coupling [C-004]. A reader would expect both because they bear directly on the two main inferences.
