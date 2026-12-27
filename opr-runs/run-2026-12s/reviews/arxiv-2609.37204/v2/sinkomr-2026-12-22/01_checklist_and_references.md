# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: PLD/sputter fabrication; STEM-HAADF/EDS; pulsed resistive-switching measurements; normalized-curve descriptors; a two-state phenomenological model; neural-network simulation. Ad hoc items were written for the pulsed measurements, the normalized descriptors, the model and the simulation.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do derived values carry uncertainties? | C-UNCERTAINTY | Figs. 2-5, Fig. 1 EDS |
| P-3 | Is there a control in which the effect is absent, matched except for Ag? | C-CONTROLS | Figs. 2-4 |
| P-4 | Are normalization and other processing steps disclosed, and do features survive other choices? | C-PROCESSING | Figs. 5, S6-S9 |
| P-5 | Is each conclusion no stronger than its result? | C-EVIDENCE | Abstract, §IV |
| P-6 | Are samples, values and descriptions the same everywhere? | C-CONSISTENCY | whole paper |
| P-7 | How many devices and repeats stand behind each result? | C-STATISTICS | Figs. 3-5, S6 |
| P-8 | Were pulse trains repeated and run in a stated or randomized order, showing reversible selection of regimes? | ad hoc | Fig. 4b, S6 |
| P-9 | Are traces compared over equal pulse windows or to a common, saturated conductance end point? | ad hoc | Figs. 5, S6 |
| P-10 | Is the voltage actually across the active region known (series resistance, current, heating)? | ad hoc | Figs. 2-4 |
| P-11 | Does the fitted model reproduce the conductance values as well as the normalized shape? | ad hoc | Fig. 5, Table S1 |
| P-12 | Does the network simulation isolate the variable it attributes the accuracy to? | ad hoc | Fig. 7, S10 |

Benchmark for P-8 and P-10: M. Lanza et al., "Recommended methods to study resistive switching devices", Adv. Electron. Mater. 5, 1800143 (2019), doi:10.1002/aelm.201800143 [C-007] (abstract opened in this run; the abstract covers recommended characterization practice in general, so the specific questions are this review's judgement). P-9, P-11 and P-12 are matters of logic.

No core card was dropped.

## Part B: Reference triage

Record checks were made with an identifier lookup for the references below that have a priority of medium or high (Crossref/DOI; no DOIs are printed in the paper).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 7 Quiñonez et al. 2026 | basis of the simulation method; source of the 97 %/87 % reference values | pp. 19-21 | matches | none found | high |
| 17 Leal Martir et al. 2026 | earlier Ag-nanoparticle study; contrast; field enhancement | pp. 3-4, 7, 20 | matches | none found | high |
| 34 Ferreyra et al. 2020 | theoretical basis for complementary switching and vacancy reservoir | pp. 5, 8, 20 | matches | none found | high |
| 9 Covi et al. 2015 | support for "dynamics essentially fixed"; Joule heating | pp. 3, 24 | matches | none found | medium |
| 8 Zhu et al. 2024 [C-006] | support for "dynamics essentially fixed" | p. 3 | matches | none found | medium |
| 24 Ning et al. 2021 [C-005] | prior Ag-nanoparticle TaOx synapses | p. 3 | matches (Crossref) | none found | medium |
| 36 Leal Martir et al. 2022 | table-with-legs loops | p. 8 | matches (Crossref) | none found | medium |
| 10, 11, 12 | programming changes rate, not form | p. 3 | matches | none found | medium |
| 37, 41, 42, 44, 45 | mechanism and comparison | pp. 18, 20, 23 | matches | none found | low |

Background, low priority, record not checked (no identifier printed): 1-6, 13-16, 18-23, 25-33, 35, 38-40, 43, and SI references [1]-[7].

**Incomplete or placeholder citations:** none found. The SI has its own numbering, so SI "[8]" (Covi) is main-text [9].

**Uncited relevant work:** no specific source to name.
