# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: micromagnetic simulation of SOT switching; current-pulse switching imaged by Kerr microscopy. Ad hoc items were written for both. No user concerns (standard review).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 5 |
| P-2 | Are quantities given with uncertainties, calibrations and propagated assumptions? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Is there a control where the effect should be absent, and a positive control? | C-CONTROLS | Fig. 4, Fig. 5 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p. 5 |
| P-5 | Are processing steps (Kerr images) described? | C-PROCESSING | Fig. 5 |
| P-6 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, conclusion |
| P-7 | Does more than one independent line support each headline claim? | C-EVIDENCE | all |
| P-8 | Do any values lie beyond established or physical limits? | C-EVIDENCE | p. 3 |
| P-9 | Are values, samples and figure references consistent throughout? | C-CONSISTENCY | all |
| P-10 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | p. 3 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-12 | Are numbers of devices and repeats stated? | C-STATISTICS | Fig. 5 |
| P-13 | Are the model inputs complete: code, cell size, time step, temperature, pulse edges, torque terms? | ad hoc (micromagnetics) | pp. 1–2; benchmark A |
| P-14 | Are conclusions tested against parameter variation (anisotropy, DMI, damping, size) and discretisation? | ad hoc (micromagnetics) | pp. 1–4; benchmark A |
| P-15 | Are both initial states and both current polarities run, so that determinism can be judged? | ad hoc (SOT switching) | Figs. 2–4; benchmark B |
| P-16 | Is the switching experiment given with current density, pulse width, applied field, and a field-assisted reference switching in the same geometry? | ad hoc (SOT switching) | Fig. 5; benchmark B |
| P-17 | Is a claimed out-of-plane-polarised spin current measured (ST-FMR, harmonic Hall or loop shift)? | ad hoc (SOT switching) | p. 5; benchmark C |

Benchmarks: A, unverified judgement (standard micromagnetic practice; no source opened). B, the mirror-symmetry argument for SOT switching (a logical check, given in Phase 3, C-08). C, Liu et al., preprint of ref. [33] (C-005), which characterises z spins by ST-FMR and harmonic Hall measurements.

No core card was dropped; C-PROCESSING applies only to the Kerr images.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [14] Yang 2019 | prior gradient switching experiment that the conclusion reinterprets; cited for a width gradient | pp. 1, 5 | matches | none seen | high |
| [15] Chen 2019 | same; spin current gradient | pp. 1, 5 | matches | none seen | high |
| [16] Shu 2022 | same; composition gradient | pp. 1, 5 | matches | none seen | high |
| [33] Liu 2024 | sole support for z-spin mechanism (with [34]–[36]) | p. 5 | matches | none seen | high |
| [7] Han 2026 | support for the need of Hx; same heterostructure | p. 1 | DOI found; lookup rate-limited | none seen | medium |
| [17] Cai 2017 | one of several cited for gradient as effective field | p. 1 | matches | none seen | low |
| [3] Zhu 2023 | agreement of simulation with experiment | p. 2 | DOI found; lookup rate-limited | none seen | medium |
| [24] Zhu 2021 | range of SOT efficiency | p. 2 | matches | none seen | low |
| [37], [38] | symmetry argument | p. 5 | matches | none seen | low |

All other references are background, low priority: [1], [4]–[6], [8]–[13], [18]–[23], [25]–[32], [34], [36] match their records. [2] and [35] were located by DOI but the record lookup was rate-limited. "Notices: none seen" means the Crossref search result carried no update notice; no further notice search was made.

Incomplete or placeholder citations: none found. [27] is cited with a DOI and no page.

Relevant uncited work: none named.
