# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-CONSISTENCY, C-CONTROLS, C-EVIDENCE, C-PROCESSING, C-STATISTICS, C-UNCERTAINTY. Dropped within them: randomization and blinding (C-CONTROLS 2), not applicable to transport on single devices.

Techniques: ac-heater harmonic thermoelectric transport with two heaters (items written); symmetry analysis of rank-3 tensors (item written); scaling analysis against conductivity (items written); finite-element thermometry (item written).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Is each headline quantity the same in every figure and text, and recomputable? | C-CONSISTENCY | Figs. 1-3 |
| P-3 | Do text, panel labels and units match the figures? | C-CONSISTENCY | p. 3, SI |
| P-4 | Is there a null where the effect must be absent, and is it null? | C-CONTROLS | SI VII |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS | SI VI, VIII, IX |
| P-6 | Does more than one independent line support each headline claim? | C-EVIDENCE | whole paper |
| P-7 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, III |
| P-8 | Are processing steps (normalization, symmetrization, fitting windows) described and robust? | C-PROCESSING | SI VI |
| P-9 | Are raw and processed data shown for headline results? | C-PROCESSING | Figs. S6, S7 |
| P-10 | Number of devices and sweeps per result? | C-STATISTICS | Table S1 |
| P-11 | Uncertainties stated and propagated (gradient, normalization)? | C-UNCERTAINTY | Fig. 3, SI XII |
| P-12 | Is the reversal of the gradient by the second heater verified on the 2ω signal, with flake heating matched as well as the gradient? | ad hoc; benchmark: two-heater nonlinear thermoelectric detection, Arisawa et al. [C-007] | SI VI |
| P-13 | Is the response independent of excitation frequency at 2ω and 4ω? | ad hoc; benchmark: C-007 (lock-in harmonic method) | SI IX |
| P-14 | Are the selection rules and the Berry-dipole tensor form derived correctly? | ad hoc; benchmark: Sodemann and Fu [C-009] | SI I |
| P-15 | Does the scaling law include every contribution the theory allows, with conductivity from the same sample? | ad hoc; benchmark: Varshney and Agarwal [C-005] | Fig. 3, SI XI |
| P-16 | Is the simulated gradient validated in the sample, with the flake and contacts included? | ad hoc; unverified judgement (no external benchmark) | SI XII |

## Part B: Reference triage

Numbering: main-text list; "SI-n" for the supplement's own list. Record checks used scripts/verify_citations.py; no notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 8 (Ma 2019) | mechanism precedent, symmetry | pp. 1, 5 | matches | medium |
| 10 (Kumar 2021) | motivation, RT nonlinear Hall in TaIrTe4 | pp. 4, 5 | matches | medium |
| 20 (Arisawa 2024) | prior art, method comparison | pp. 2, 3 | matches | high |
| 21 (Hirata 2025) | magnitude benchmark | pp. 2, 5 | matches | high |
| 29 = SI-25 (Varshney 2026) | theoretical basis of the mechanism claim | p. 5, SI XI | matches (DOI 10.1103/973q-b957, found through Crossref) | high |
| 34 (Liu 2025) | prior art (graphene NLN) | p. 2, SI XI | matches | high |
| 35 (MacNeill 2017) | thin-flake symmetry | p. 3 | matches | medium |
| SI-9 (Mutch, arXiv:2207.13687) | source of TaIrTe4 conductivity and Seebeck comparison | SI IV, XI | matches (year of preprint 2022) | high |
| 28 (Sodemann and Fu 2015) | Berry-dipole theory | p. 2, SI I | matches | medium |
| 22, 30 | background or one of several supports | pp. 2, 5 | matches | low |

Background, low priority, not checked (no identifier given in the paper): main refs 1-7, 9, 11-19, 23-27, 31-33, 36; SI refs 7-8, 10-19, 22-23, 26-30.

Incomplete or placeholder citations: none found. Supplement ref. 9 is cited as an arXiv preprint.

Uncited relevant work: none that I can name with a source opened in this run.
