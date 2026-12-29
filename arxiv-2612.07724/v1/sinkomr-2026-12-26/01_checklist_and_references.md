# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques at the headline: linear coupling quench in a coherently coupled BEC, phase-contrast imaging with defect counting, and 1D GP simulation. Ad hoc items written for all three.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis code available or fully described? | C-AVAILABILITY | whole paper |
| P-2 | Do fitted exponents and densities carry uncertainties that include fit window and counting choices? | C-UNCERTAINTY | Fig. 4, p.3 |
| P-3 | Are magnetization, Ωc and δeff calibrated, with uncertainty carried through? | C-UNCERTAINTY | pp.3, 6-7 |
| P-4 | Are there controls separating quench-induced domains from bias, imaging noise or coarsening? | C-CONTROLS | Fig. 4 |
| P-5 | Are processing steps (threshold, integration, k-window, post-selection) described and robust? | C-PROCESSING | pp.3, 7 |
| P-6 | Are conclusions no stronger than the results shown? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are values within physical limits (abs Z ≤ 1)? | C-EVIDENCE | Figs 2, 3 |
| P-8 | Do text, figures and captions agree and recompute? | C-CONSISTENCY | whole paper |
| P-9 | Are sample sizes, exclusions and replication unit stated? | C-STATISTICS | Fig. 4, p.7 |
| P-10 | Is the KZ exponent stable against fit range over at least a decade, with finite-size and fast-quench ends excluded by a stated rule? Benchmark: C-001 | ad hoc (KZ scaling) | Fig. 4 |
| P-11 | Is the Z2 bias δeff small enough not to affect symmetry breaking? Benchmark: C-003 | ad hoc (coherent mixture) | p.7 |
| P-12 | Are defects counted after their number has stopped changing, or is the time dependence reported? Benchmark: C-001 | ad hoc (defect counting) | p.3 |
| P-13 | Does the GP model reproduce the density values, and is its dimensionality justified? Benchmark: C-001 | ad hoc (GP) | Fig. 4, p.7 |

No core card was dropped.

## Part B: Reference triage

All 41 references were checked by DOI or arXiv record with `verify_citations.py`: 40 match; [4] differs in year (cited 2020, record 2021). No notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [26] Cominotti 2023 | system, scattering lengths, QPT, preparation | pp.1, 5, 7 | matches | high |
| [30] Sabbatini 2012 | theory of KZ in this system | pp.3, 4 | matches | high |
| [32] Kou & Li 2023 | crossover timescale and saturation | pp.3, 4 | matches | high |
| [33] Zeng 2023 | fast-quench saturation | p.3 | matches | medium |
| [38] Farolfi 2021 | Ωc calibration method | p.7 | matches | medium |
| [22] De 2014 | prior domain formation and coarsening | p.1 | matches | medium |
| [21], [27], [28], [29], [31] | theory and background | pp.1-4 | match | low |

Other references, background, low priority: [1]-[3], [5]-[20], [23]-[25], [34]-[37], [39]-[41] match; [4] year differs (2020 cited, 2021 record).

Incomplete or placeholder citations: none found.

Relevant work not cited: L. W. Clark, L. Feng, C. Chin, Science 354, 606 (2016) (C-007), a measurement of Kibble-Zurek space and time scaling across an effectively ferromagnetic quantum transition; M. Anquez et al., Phys. Rev. Lett. 116, 155301 (2016) (C-008), KZ scaling across a quantum transition in a spin-1 condensate.
