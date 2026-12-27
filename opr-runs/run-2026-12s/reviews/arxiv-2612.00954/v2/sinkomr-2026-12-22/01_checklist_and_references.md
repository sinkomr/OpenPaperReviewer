# Phase 1: Checklist and reference triage

Techniques: lock-in second-harmonic magnetotransport on gated Hall bars (items P-15, P-16), temperature scaling analysis (P-17), mobility and Dingle analysis (P-18), symmetry/model calculation (P-19).

## Part A: Checklist
| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is code or enough detail given to redo analysis and model? | C-AVAILABILITY | Figs. 3, 4 |
| P-3 | Do quantities carry uncertainties? | C-UNCERTAINTY | p, µ, τ, fits |
| P-4 | Are uncertainties propagated and calibrations stated? | C-UNCERTAINTY | Figs. 1-3 |
| P-5 | Is there a measurement where the effect should be absent? | C-CONTROLS | S3, S4 |
| P-6 | Is every ordinary alternative tested by measurement? | C-CONTROLS | mechanism |
| P-7 | Are processing steps described and raw data shown? | C-PROCESSING | parity, scaling, digitized ratios |
| P-8 | Do tier-3 claims have stronger evidence and independent lines? | C-EVIDENCE | mechanism, model, 8/3 |
| P-9 | Do conclusions match results in scope? | C-EVIDENCE | abstract, IV |
| P-10 | Do values lie beyond established limits? | C-EVIDENCE | σxx |
| P-11 | Are samples and values the same everywhere? | C-CONSISTENCY | Figs. 1, 2, 3, S8 |
| P-12 | Do derived numbers recompute? | C-CONSISTENCY | α, τ, d, ratio |
| P-13 | Do figures show what the text says; do separate panels show separate data? | C-CONSISTENCY | all figures |
| P-14 | Are device numbers, exclusions and selection stated? | C-STATISTICS | all |
| P-15 | Is capacitive self-gating of the 2D gas by the channel potential excluded (ground position, balanced drive, ungated device)? | ad hoc, C-001, C-007 | S3, S4 |
| P-16 | Is the drive current known for every trace, so that V/I^2 is defined? | ad hoc, C-001 | Fig. 1 |
| P-17 | Is the scaling variable the conductivity of a zero-field-type disorder-scaling law, with all terms fitted? | ad hoc, C-002 | Fig. 3 |
| P-18 | Is the mobility exponent consistent with the data and with remote-impurity theory? | ad hoc, C-008 | S2 |
| P-19 | Are model parameters and predictions specified well enough to compare with data? | ad hoc (unverified judgement) | Fig. 4, S6 |

No core card dropped. The statistics card's sample-size items apply only to device number.

## Part B: Reference triage
| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [62] Du et al. 2019 | basis of scaling law (with [63,64]) | III A | matches (doi:10.1038/s41467-019-10941-3) | high |
| [46] Iwakiri et al. 2023 | prior work on nonreciprocity in gated 2DEG | I | matches (doi:10.1103/PhysRevResearch.5.L032046) | high |
| [44] Nakazawa et al. 2026 | prediction of nonlinear SdH phase | I | matches (arXiv:2601.13510) | medium |
| [54] Das Sarma, Hwang 2013 | mobility-density exponent | II A | matches (doi:10.1103/PhysRevB.88.035439) | medium |
| [58] Huang et al. 2019 | fraction gaps and interactions | II B | matches (doi:10.1103/PhysRevLett.123.206602) | medium |
| [18] Abadillo-Uriel et al. 2023 | origin of λ term | III B, S8 | matches (doi:10.1103/PhysRevLett.131.097002) | medium |
| [65] Miserev, Sushkov 2017 | origin of λ term | III B, S8 | matches (doi:10.1103/PhysRevB.95.085431) | medium |
| [2], [63], [53] | scaling / plateaus, background | III A, II A | match | low |

Other references ([1], [3]-[17], [19]-[43], [45], [47]-[52], [55]-[57], [59]-[61], [64]) are background, low priority, not checked. Supplement references on Seebeck, Nernst and heating values were not opened.

- Placeholder citation: ref. [52] reads "[URL will be inserted by publisher]".
- Uncited relevant work: Xu et al. on second-harmonic signals produced by gate-voltage oscillation (C-007).
