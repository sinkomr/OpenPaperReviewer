# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: DC V-I transport of nanowires; gate dependence of switching current with leakage monitoring; quasi-static logic-gate time traces; resistor-network calculation. Ad hoc items written for the last three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available and identified? | C-AVAILABILITY | p. 6 |
| P-2 | Is the analysis (and the SFig. 6 calculation) reproducible from the description? | C-AVAILABILITY | SI pp. 1, 7-9 |
| P-3 | Do headline and tabulated quantities carry uncertainties and calibration? | C-UNCERTAINTY | Tables 1-9 |
| P-4 | Is there a control in which gate switching should be absent? | C-CONTROLS | gating, logic |
| P-5 | Are ordinary alternatives for the output behaviour (bias reset, latching) addressed? | C-CONTROLS | Fig. 3 |
| P-6 | Is every step from raw data to figure described? | C-PROCESSING | SI p. 1 |
| P-7 | Does each conclusion correspond to a result, no more strongly? | C-EVIDENCE | abstract, Sec. 4 |
| P-8 | Do quoted values lie beyond established limits? | C-EVIDENCE | output voltages |
| P-9 | Are values the same in text, tables, figures and data? | C-CONSISTENCY | SI pp. 2-6 |
| P-10 | Can derived numbers (outputs from I and R) be recomputed? | C-CONSISTENCY | SI pp. 4-6 |
| P-11 | Are sample size, repetitions and error rates stated? | C-STATISTICS | SI p. 1, Fig. 3 |
| P-12 | Can one gate's output drive the next (levels, gain, offsets)? Benchmark: McCaughan and Berggren [C-001]; Ruf et al. [C-002] | ad hoc | Fig. 3 |
| P-13 | Is the bias/reset waveform, clocking and time scale of the logic measurement reported? Benchmark: [C-001] | ad hoc | Sec. 3B-C |
| P-14 | Is gate leakage measured at the working points and its power accounted for? Benchmark: [C-002] | ad hoc | Fig. 2b, SFig. 2 |
| P-15 | Are working points and margins consistent with the measured Isw(Vg) and V-I? | ad hoc (benchmark: [C-001] bias-window condition) | SI pp. 3-6 |

No core card dropped. Card items on randomization, blinding and image duplication do not apply to this kind of measurement.

## Part B: Reference triage

Record check by identifier lookup (Crossref-matched DOIs through `verify_citations.py`).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] McCaughan 2014 | comparison (half adder, SC devices), reset | pp. 1-4 | matches | none found | high |
| [26] Scherübl 2025 | sole/main support for fast switching in abstract argument | pp. 1, 5 | matches | none found | high |
| [35] Ruf 2024 | output voltage in other devices | p. 2 | matches | none found | high |
| [13] Solinas 2021 (one of [8-17], [11-23]) | listed among devices with lower output voltage | p. 3 | matches | none found | medium |
| [18]-[25] | leakage mechanism | pp. 1, 3 | match | none found | medium |
| [32] Razavi | four-transistor NAND | p. 2 | not checked (textbook) | - | low |
| [20], [41] | unconventional gate-voltage sum rule | p. 4 | match | none found | medium |

Background, low priority (others): [1]-[7], [8]-[12], [14]-[17], [27]-[30], [33], [34], [36]-[40], [42]. Year differs from the record for [33] (2016 cited; issue 2017) and [40] (2013 cited; record 2012). [32] not checked.

- Placeholder citations: none. Ref. [41] is incompletely formatted.
- Uncited work: none named.
