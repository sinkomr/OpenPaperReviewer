# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: collisional spin-exchange rate modelling; time-of-flight thermometry; Bayesian estimation with adaptive design. Ad hoc items cover all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available? | C-AVAILABILITY 1 | all |
| P-2 | Is the analysis code or full recipe available? | C-AVAILABILITY 2 | Sec. II |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | Figs. 5-8 |
| P-4 | Are uncertainties propagated (TOF, N_b, rates)? | C-UNCERTAINTY 2 | Fig. 5 |
| P-5 | Are calibrations and error recipes described? | C-UNCERTAINTY 3 | Figs. 2, 9 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | protocols |
| P-7 | Randomisation or blinding? | C-CONTROLS 2 | run order |
| P-8 | Are alternatives tested by measurement? | C-CONTROLS 3 | bias |
| P-9 | Are processing steps described and fits reported? | C-PROCESSING 1 | Figs. 2, 5 |
| P-10 | Are unprocessed data available, and choices tested? | C-PROCESSING 2, 3 | counts |
| P-11 | Is evidence in proportion, with independent lines? | C-EVIDENCE 1, 2 | headline |
| P-12 | Do conclusions match results? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-13 | Same samples and values everywhere? | C-CONSISTENCY 1 | datasets |
| P-14 | Any value at or beyond a limit (prior edge)? | C-EVIDENCE 4 | Fig. 5 |
| P-15 | Is prior sensitivity shown? | ad hoc (Bayesian), benchmark C-002 | Sec. II B |
| P-16 | Is posterior calibration checked against repeated runs, not only the model? | ad hoc (Bayesian), benchmark C-007 | Figs. 7, 8 |
| P-17 | Do derived numbers recompute, and figures match text? | C-CONSISTENCY 2, 3 | all |
| P-18 | Are independent units and dataset rules stated? | C-STATISTICS 1, 3 | Figs. 5-8 |
| P-19 | Does the scatter fit the noise model? | C-STATISTICS 4 | Eq. 7 |
| P-20 | Is the adaptive or destructive cost accounted for? | ad hoc (Bayesian), benchmark C-005 | Sec. V F |
| P-21 | Does TOF analysis treat the initial cloud size? | ad hoc (TOF), benchmark C-006 | Eq. 36 |
| P-22 | Do density, sizes and N_b agree with each other? | ad hoc (rate model), benchmark C-006 | Sec. II A |
| P-23 | Is model-data agreement quantified? | C-STATISTICS 2 | Fig. 2 |
| P-24 | Is the baseline protocol a fair comparator? | ad hoc (design), benchmark C-005 | Sec. II C |
| P-25 | Are speed-up factors given with uncertainty? | C-STATISTICS 2 | Figs. 6, 7 |
| P-26 | Are all inclusion and exclusion choices disclosed? | C-STATISTICS 3 | Figs. 6-8 |

No core card was dropped. Separate-measurement check (C-CONSISTENCY 4) is covered by P-13: no repeated panels were seen.

## Part B: Reference triage
Records of linked DOIs were looked up with verify_citations.py. Titles were compared only for [2], [3], [38], [39], [41], [44], [46], [47], [48], [52], [56], [64]; for [47] the DOI in the PDF (10.1103/rq95-zq9r) resolves to Overton et al. No notices were returned.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [2] Bouton 2020 | method, same system | Intro, Sec. II, III | matches | high |
| [38] Rubio 2021 | theoretical basis (error, estimator, gain) | Sec. II B | matches | high |
| [48] Schmidt 2019 | collision physics | Intro, Eq. 1 | matches | high |
| [41] Mehboudi 2022 | adaptive bounds | Sec. III D | matches | medium |
| [46] Glatthard 2022 | prior adaptive experiment | Sec. I | matches | medium |
| [3] Nettersheim 2023 | probe sensitivity | Sec. II | matches | medium |
| [52] Alves 2022, [56] Gill 1995, [64] Schmidt 2018 | estimator, bound, TOF | Secs. II, III, V | matches | medium |

Background (low), DOI resolves where one is linked, titles not compared, books and [36], [53] not checked: [1], [4]-[37], [39], [40], [42]-[45], [47], [49]-[51], [53]-[55], [57]-[63].

Placeholder citations: none seen.
Relevant work not cited: Kleijn and van der Vaart, Bernstein-von Mises under misspecification [C-007], because the BvM and ECRB checks are used as validation.
