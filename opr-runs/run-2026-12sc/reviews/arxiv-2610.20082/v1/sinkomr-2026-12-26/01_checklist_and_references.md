# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: microwave transmission of a superconducting resonator; SONNET electromagnetic simulation; temperature-dependence fit to Mattis-Bardeen theory; LED photon-statistics calibration; phonon-collection modelling. Ad hoc items written for the gap fit, the alpha determination, calibration and phonon efficiency. Benchmarks are cited by citation id.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Is data or a data statement provided? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis described well enough to repeat? | C-AVAILABILITY | pp. 3-5 |
| P-3 | Do reported quantities carry uncertainties with stated origin? | C-UNCERTAINTY | pp. 3-5 |
| P-4 | Are uncertainties carried into derived quantities, including model assumptions? | C-UNCERTAINTY | Δ0, Tc, ratios |
| P-5 | Is the calibration described and shown? | C-UNCERTAINTY | p. 4 |
| P-6 | Is there a control in which the W effect should be absent (Al-only)? | C-CONTROLS | attribution to W |
| P-7 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | pp. 4-5 |
| P-8 | Are processing steps described and raw data shown? | C-PROCESSING | Figs. 2, 3 |
| P-9 | Is evidence in proportion to the claim; conclusions matched to results? | C-EVIDENCE | conclusion |
| P-10 | Are samples and values consistent across the paper? | C-CONSISTENCY | whole paper |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. 6-8 |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-3 |
| P-13 | Is the number of devices stated and scope limited to it? | C-STATISTICS | whole paper |
| P-14 | Does the scatter fit the quoted errors? | C-STATISTICS | Fig. 2 |
| P-15 | Are alpha and Δ0 separated, e.g. by a direct Tc measurement? (ad hoc; C-001) | ad hoc | Fig. 2 |
| P-16 | Are SONNET alpha and Lk checked against a second determination (temperature fit, sheet resistance)? (ad hoc; C-001) | ad hoc | p. 3-4 |
| P-17 | Does the phonon-efficiency model include substrate supports and other sinks? (ad hoc; C-004) | ad hoc | p. 5 |
| P-18 | Is the responsivity compared at matched operating conditions and time constants? (ad hoc; C-001) | ad hoc | pp. 4-5 |

Dropped: blinding and randomisation (C-CONTROLS 2), effect-size thresholds, duplicate-panel test (only one trace and one plot).

## Part B: Reference triage
Record checks used scripts/verify_citations.py.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 8 Cardani APL 2017 | comparison device; all Calder17 values | pp. 2-5 | matches | high |
| 35 Cardani NIMA 2017 | source of 0.5 pH/sq | p. 4 | matches | high |
| 40 Martinez 2019 | basis of η = V_KID/V_Metal | p. 5 | matches | high |
| 28 Catalano 2015 | bilayer proximity, N0 | pp. 2, 5 | matches | medium |
| 3, 7 Anthony-Petersen 2025 | TES threshold ~1 eV (same paper listed twice) | p. 1 | matches (ref 3) | medium |
| 36 Zhao 2018 | pointer for multilayer theory | p. 4 | matches | low |
| 25, 26 | R_W/R_Al ~ 4 | p. 2 | 25 matches, no open copy found; 26 not checked | medium |
| 22 Gao 2008 | BCS fit formalism | p. 4 | matches, no open copy found | medium |
| 39 Kittel | N0 | p. 5 | not checked (book) | medium |
| 41 Gutenberg 1944 | interface transmission | p. 5 | not checked | medium |
| 16, 23 | KID physics, Lk scaling | pp. 1-2 | match | low |
| 10, 15 | multiplexing; Hf KIDs | p. 1 | arXiv records resolve; year field flagged by the script only because the reference text given to it lacked one | low |

Other references (1, 2, 4-6, 9, 11-14, 17-21, 24, 27, 29-34, 37, 38) are background or method pointers, low priority; not checked here (refs 1 and 2 print no DOI I could confirm).

Incomplete citations: none found. Ref. 3 and ref. 7 are the same article.
Relevant work a reader would expect: thin-film Al lumped-element KIDs with alpha of order 0.4 (McCarrick et al., arXiv:1407.7749, C-002), since the paper states typical Al values are ten times lower than 36%.
