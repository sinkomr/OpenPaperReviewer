# Checklist and reference triage

## Part A: checklist
Core items (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS):

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data for main results available? | C-AVAILABILITY | p. 11 |
| P-2 | Fit and analysis described well enough to repeat? | C-AVAILABILITY | pp. 7-9 |
| P-3 | Uncertainties on fitted angles and amplitude? | C-UNCERTAINTY | p. 9 |
| P-4 | Rotator angle and temperature calibration described? | C-UNCERTAINTY | p. 3 |
| P-5 | A control where the misalignment effect should change or vanish? | C-CONTROLS | Fig. 2d,e; S4c |
| P-6 | Each alternative for the headline interpretation tested by measurement? | C-CONTROLS | pp. 5, 9 |
| P-7 | Processing steps described; raw data shown with fits? | C-PROCESSING | Fig. 4 |
| P-8 | Features survive reasonable changes of fit choices? | C-PROCESSING | Fig. 4 |
| P-9 | Evidence matched to each conclusion's strength? | C-EVIDENCE | abstract, IV |
| P-10 | More than one independent line of evidence? | C-EVIDENCE | headline |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | all |
| P-12 | Derived numbers recomputable from the inputs shown? | C-CONSISTENCY | Fig. 4, S4 |
| P-13 | Figures show what the text says? | C-CONSISTENCY | all figures |
| P-14 | Separate measurements show separate data? | C-CONSISTENCY | S4b vs 4a (same data, sample 4, consistent with caption) |
| P-15 | Number of samples and mountings stated per result? | C-STATISTICS | all |
| P-16 | Scatter consistent with the stated measurement? | C-STATISTICS | Fig. 4a |

Dropped: protection against expectation (blinding, randomization) and significance-threshold items: not applicable to single-device transport sweeps.

Ad hoc items. Technique: angle-dependent in-plane magnetoresistance on anisotropic 2D superconductors.

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-17 | Is the current direction varied to separate vortex-motion (Lorentz-force) anisotropy from crystal anisotropy? | C-009 | Eq. (2) term |
| P-18 | Is misalignment quantified or removed independently (for example two-axis mapping)? | C-008 | fitted angles |
| P-19 | Is a remount with in-plane rotation used to test whether the pattern follows the sample? | C-001 | Fig. 2d,e |
| P-20 | Are temperature drifts small compared with the oscillation amplitude? | unverified judgement | 25-50 K sweeps |
| P-21 | Are R(theta) and R(phi) taken in the same mounting and cooldown when one is used to model the other? | unverified judgement | Fig. 4, S4 |

## Part B: reference triage
| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [13] Li et al. 2021 | prior work on the same effect in FeSe/STO | intro p. 2; p. 9 | matches | none found by the lookup | high |
| [24] Zhang et al. 2014 | anisotropy of critical fields | p. 2, p. 6 | matches | none found | medium |
| [23], [31] | superconductivity in first UC | p. 4 | matches | none found | medium |
| [11], [12], [15] | how earlier work excluded misalignment | p. 9 | matches | none found | medium |
| [14] Wan et al. 2023 | two-axis alignment procedure | p. 9 | matches | none found | medium |

Background, low priority: [1]-[10], [16]-[22], [25]-[29]. Records match by DOI lookup; the lookup of [3] failed with HTTP 429 in the run of the checking script, and its title, venue, volume and year matched a Crossref bibliographic search. [30] is the supplement itself.

Placeholder citations: none.

Relevant work not cited: Y.-C. Yao et al., identification of intrinsic and extrinsic in-plane twofold symmetry in CsV3Sb5, Phys. Rev. B 112, 144511 (2025) [C-009], which treats misalignment and current-direction (Lorentz-force) contributions together; only its abstract was read.
