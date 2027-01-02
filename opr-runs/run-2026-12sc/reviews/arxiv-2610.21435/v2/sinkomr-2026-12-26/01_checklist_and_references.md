# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: all seven. Dropped items: randomization and blinding (C-CONTROLS 2) and image manipulation beyond ordinary checks have little bearing on device fabrication; they are kept only where noted.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are values and samples consistent across sections, tables and figures? | C-CONSISTENCY | Secs. III-V, Tables I, A1, A2 |
| P-3 | Can derived numbers be recomputed from the given values? | C-CONSISTENCY | Secs. III-V, App. C, D |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | multi-angle bonding, asymmetric process |
| P-5 | Are ordinary alternatives tested for headline interpretations? | C-CONTROLS | Secs. III, V |
| P-6 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, Sec. VI |
| P-7 | Is the number of independent samples stated and adequate? | C-STATISTICS | all groups |
| P-8 | Are effect sizes and the right test (paired or unpaired) used? | C-STATISTICS | Sec. IV |
| P-9 | Does each quantity carry an uncertainty of stated meaning, carried through? | C-UNCERTAINTY | Secs. III-V |
| P-10 | Is each instrument's calibration described? | C-UNCERTAINTY | SEM, profilometer, resistance, photon number |
| P-11 | Is every processing step described and robust? | C-PROCESSING | spacing fits, circle fit, loss fit |
| P-12 | Is the tilt reconstruction's noise floor established (repeat or known-flat sample)? | ad hoc (tilt metrology; benchmark: Norris 2024, C-002, which fits planes to profilometry and cross-checks by SEM) | Sec. III, App. B |
| P-13 | Are resonator losses compared at matched photon number, down to about one photon, with a model for TLS? | ad hoc (resonator loss; benchmark: McRae 2020, C-009) | Sec. V, Fig. 3 |
| P-14 | Are qubit T1 values compared at matched frequency, or as quality factors? | ad hoc (unverified judgement: Q = 2πfT1 is definitional) | Sec. V |

Techniques with ad hoc items: chip-spacing/tilt metrology, microwave resonator loss, qubit coherence.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on identifiers supplied by the reviewer (the paper's list prints no DOIs).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [8] Wang 2026 | one of two supports for control-chip Q | Sec. V | matches | medium |
| [9] Rosenberg 2017 | comparison for resistance and critical current | App. D, Sec. I | matches | high |
| [11] Kosen 2022 | comparison for tilt and resistance; CPW frequency | Sec. III, IV, App. D | matches | high |
| [12] Norris 2024 | comparison for tilt and Q; CPW frequency | Sec. III, IV, V | matches | high |
| [23] Li 2023 | CPW frequency vs spacing | Sec. IV | matches | medium |
| [33] Bruckmoser 2025/2026 | loss-fit method | Sec. V | matches arXiv record (year differs from journal year) | medium |
| [35] Xu 2016 | SU-8 modulus | App. C | matches | medium |
| [39] Akhtar 2016 | "previously reported values and typical flux-bias currents" | App. D | matches | medium |
| [40] Lucas 2024 | same | App. D | matches | medium |

Background, low priority, no record problem seen where checked: [1]-[7], [10], [13]-[22], [24]-[32], [34], [36]-[38], [41]. [10], [30]-[32] and [25] were checked (match, apart from the arXiv year of [25]); the rest were not checked.

Incomplete citations in text: none seen.

Relevant work not cited: none named beyond what is already in the list. The paper's own [12] reports a spacer-based, single-compression mean tilt of (76 ± 35) µrad, which the paper does not mention.
