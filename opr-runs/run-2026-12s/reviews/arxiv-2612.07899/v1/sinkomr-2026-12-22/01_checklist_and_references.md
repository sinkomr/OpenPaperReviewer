# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: C-AVAILABILITY, C-CONTROLS, C-CONSISTENCY, C-EVIDENCE, C-PROCESSING, C-STATISTICS, C-UNCERTAINTY. Dropped: the randomization and blinding item of C-CONTROLS (device physics, no allocation). Techniques with ad hoc items: pulsed photoresponse and reset-time measurement; timing-jitter measurement; detection-regime (photon statistics) measurement. DC transport has no ad hoc item.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 11 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | pp. 5-7 |
| P-3 | Is there a control in which each effect should be absent (no light, no bias, dark)? | C-CONTROLS | Figs. 2-4 |
| P-4 | Are the ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | jitter model, latch-free mechanism, threshold switch |
| P-5 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-6 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 4-9 |
| P-7 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-8 | Do separate panels show different data? | C-CONSISTENCY | Figs. 2-4 |
| P-9 | Is evidence in proportion, and do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-10 | Are headline claims supported by more than one kind of measurement and more than one device? | C-EVIDENCE | Device 1, Device 2 |
| P-11 | Are raw data shown and are features robust to processing choices (30% threshold, trigger level)? | C-PROCESSING | Figs. 2, 4 |
| P-12 | Are sample sizes, selection rules and number of pulses stated? | C-STATISTICS | Figs. 2-4 |
| P-13 | Does the scatter fit the stated uncertainties? | C-STATISTICS | Figs. 2c, 3c, 4c |
| P-14 | Do headline quantities carry uncertainties and calibration (optical power, spot, amplifier)? | C-UNCERTAINTY | abstract, Fig. 4 |
| P-15 | Is the pulse fall time shown to be longer than the readout response (step or impulse response, symmetric-pulse check)? Benchmark: bandwidth can obscure the pulse shape of short devices [C-003]; a fast-recovery study separates L/R from readout limits [C-005]. | ad hoc | Fig. 2 |
| P-16 | Is recovery verified by an inter-pulse or repetition-rate measurement? Benchmark [C-005] reports a count-rate test alongside pulse shape. | ad hoc | pp. 5, 9 |
| P-17 | Is electrical-noise (slew-rate) jitter measured or bounded at each bias and temperature? Benchmark: signal-to-noise of the pulse is an important jitter factor [C-004]. | ad hoc | Fig. 3 |
| P-18 | Is the count rate measured against incident power to identify the detection regime? Benchmark: the standard single-photon test [C-001]. | ad hoc | Fig. 4 |

## Part B: Reference triage

Record checks by identifier lookup (verify_citations.py) for refs 14, 15, 19, 25, 30, 32, 33, 35, 37, 38, 45, 47, 49, 59, 60, 61. All match; 45 and 49 differ only in year because the arXiv versions were looked up; ref 20's lookup returned HTTP 429 and the article was opened directly at the publisher. Notice: ref 47 has a published erratum (doi:10.1063/5.0364088), title only checked; ref 47 is used only for the form of the L/R reset-time expression.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 14 | source of numbers (cuprate efficiencies); definition of τ30 | pp. 2, 5 | matches | high |
| 15 | source of numbers (0.033%) | p. 2 | matches | high |
| 20 | source of Lk values; comparison | pp. 2, 9 | matches (opened) | high |
| 45 | basis: L/R reset time; amplitude statement | pp. 5, 7 | matches | high |
| 61 | sole support for NbSe2 shunt comparison | p. 9 | matches | medium |
| 33, 32 | flake thickness limit | pp. 2, 9 | matches | medium |
| 60 | latching expectation | p. 8 | matches | medium |
| 25, 30 | gap values | p. 4 | matches | medium |
| 47 | form of τ30 expression | p. 5 | matches; erratum | medium |
| 49, 59, 35, 38, 19 | comparison and background | pp. 2, 5, 7, 9 | matches | low |

Background, low priority, record not checked (no identifier printed): 1-13, 16-18, 21-24, 26-29, 31, 34, 36, 39-44, 46, 48, 50-58, 62-67.

Incomplete or placeholder citations: none found.

Relevant uncited work: none named. A search for earlier current-biased photoresponse in iron-based superconductors found no prior switching-detector demonstration.
