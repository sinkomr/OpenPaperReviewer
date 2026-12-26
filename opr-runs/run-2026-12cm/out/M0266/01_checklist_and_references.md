# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: expectation protection via randomization or blinding (C-CONTROLS 2), not meaningful for these scans.

Ad hoc items were written for: continuous-wave X-band LFMA/FMR, field-sweep-rate kinetics, critical-exponent analysis.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-4 available? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis (B_min extraction, fit) described well enough to repeat? | C-AVAILABILITY | III |
| P-3 | Do headline numbers carry uncertainties with a stated origin? | C-UNCERTAINTY | B_min, β, τ, ΔB, α |
| P-4 | Are uncertainties and model assumptions carried into derived values? | C-UNCERTAINTY | τ, α |
| P-5 | Are field and instrument calibrated near zero field? | C-UNCERTAINTY | II |
| P-6 | Is there a control where the effect should be absent (empty rod, unoxidized Bi, standard sample)? | C-CONTROLS | all |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS | headline interpretations |
| P-8 | Are all processing steps described and raw data shown? | C-PROCESSING | Figs. 1-4 |
| P-9 | Does evidence match tier-3 claims, with more than one technique? | C-EVIDENCE | depinning, 2D universality, α, RTFM |
| P-10 | Are any values beyond established ranges? | C-EVIDENCE | α, ΔB, zν |
| P-11 | Are values consistent across text, captions and figures? | C-CONSISTENCY | rates, B_min, τ |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. (1)-(6) |
| P-13 | Do figures have axes, units and legends, and show what the text says? | C-CONSISTENCY | Figs. 1-3 |
| P-14 | Is the number of crystals and repeats stated? | C-STATISTICS | all |
| P-15 | Does the scatter fit the measurement? | C-STATISTICS | Fig. 4 |
| P-16 | Is a broad line analysed with both rotating components of the microwave field and the metallic line shape? Benchmark: Johnston, arXiv:1808.05436 [C-008] | ad hoc (CW EPR/FMR) | IV.C |
| P-17 | Is the field-dependent loss of the metallic substrate excluded? Benchmark: large room-temperature magnetoresistance of Bi [C-009] | ad hoc (CW EPR/FMR) | III, IV.C |
| P-18 | Is magnet lag or remanence excluded by a standard sample measured against rate and direction? Unverified judgement (no benchmark source opened) | ad hoc (sweep kinetics) | II, III |
| P-19 | Is the theoretical exponent traced to a named universality class with its published z and ν? Benchmark: [C-001], [C-002] | ad hoc (critical scaling) | IV.A |

## Part B: Reference triage

Record checks ran with verify_citations.py and Crossref searches; DOIs are not printed in the paper, so they were looked up by title.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [4] Karube 2016; Tsai 2018 | theoretical basis for Rashba at Bi/Bi2O3 | I, IV.B | matches | none seen | high |
| [5] Morozov 2024 | sole support for room-temperature ferromagnetism in Bi-Bi2O3 | I, IV, V | matches | none seen | high |
| [8] Rakhimov 2000 | LFMA background | I | matches (doi:10.1063/1.125883) | none seen | medium |
| [9] Montiel 2005 | LFMA background | I | mismatch: title as cited differs from "Correlations between low-field microwave absorption and magnetoimpedance in Co-based amorphous ribbons" (doi:10.1063/1.1861959) | none seen | medium |
| [10] "Gafurov, Kurkin, Orlinskii" 2014 | LFMA background | I | not found: Appl. Magn. Reson. 45, 1189 is a different article (doi:10.1007/s00723-014-0572-0) | none | medium |
| [12] Hohenberg-Halperin | basis of β = 3/4 | III, IV.A | matches | none seen | high |
| [13] Bray | basis of β = 3/4 | III, IV.A | matches | none seen | high |
| [14] Zurek; Polkovnikov | basis of β = 3/4 | III, IV.A | matches | none seen | high |
| [15] Coey 2005 | exchange mechanism | IV.B, IV.C | matches | none seen | high |

Background, low priority (records match): [1], [2], [3], [6], [7]; [11] Milan (matches, doi:10.1021/ed4001409), used for the synthesis route.

- **Incomplete or placeholder citations:** none.
- **Relevant work not cited:** Le Doussal, Wiese and Chauve, Phys. Rev. B 66, 174201 (2002) [C-001], which tabulates the 2D depinning exponents the paper's argument needs; Johnston [C-008] on line-shape analysis of broad resonances in metals.
