# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards:

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-8 available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | SdH, alpha fit |
| P-3 | Do headline quantities carry stated uncertainties? | C-UNCERTAINTY | mobility, MR, alpha, vF |
| P-4 | Are uncertainties and model assumptions carried into derived values? | C-UNCERTAINTY | n3D, vF, tau |
| P-5 | Is calibration or geometric-factor accuracy described? | C-UNCERTAINTY | rho |
| P-6 | Is each headline interpretation tested against ordinary alternatives by measurement? | C-CONTROLS | MR origin |
| P-7 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | Coulomb scenario |
| P-8 | Is every processing step (background, symmetrisation, fit range) stated? | C-PROCESSING | SdH, alpha |
| P-9 | Do the results survive reasonable changes of processing choices? | C-PROCESSING | alpha fit |
| P-10 | Does the evidence match the strength of each abstract and conclusion statement? | C-EVIDENCE | abstract |
| P-11 | Is more than one independent measurement behind each headline claim? | C-EVIDENCE | all |
| P-12 | Are sample names, values and units the same everywhere? | C-CONSISTENCY | Table I, figures |
| P-13 | Can quoted numbers be recomputed? | C-CONSISTENCY | text |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | all |
| P-15 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 2, 5, 6 |
| P-16 | How many samples carry each trend, and how were they chosen? | C-STATISTICS | Figs. 7, 8 |
| P-17 | Is the scatter consistent with the claimed trend? | C-STATISTICS | Fig. 8 |

Dropped: protection against expectation (randomisation, blinding), not meaningful for this kind of transport study.

Techniques: magnetoresistance/Hall transport; SdH analysis; power-law fitting. Ad hoc items:

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-18 | Are rho_xx and rho_yx symmetrised and antisymmetrised in B, and is this stated? | the authors' group states it in Ref. [26] (C-006) | pp. 4, 17 |
| P-19 | Is the MR theory invoked used within its predicted exponents and field regime? | Klier, Gornyi, Mirlin (C-001) | p. 10 |
| P-20 | Is the Fermi-surface shape used for n3D and kF consistent with all measured frequencies? | Ref. [11] (C-005) | pp. 7, 9, 22 |
| P-21 | Is a two-carrier analysis or test of single-carrier validity given where rho_yx changes sign? | unverified judgement | pp. 5, 9 |

## Part B: Reference triage

Record checks used `verify_citations.py` with DOIs supplied by this review (the reference list prints none). Two first guesses at DOIs were this review's own errors; with the correct DOIs ([4] 10.1063/1.5016866, [26] 10.1038/s41535-021-00418-2) the records match. All checked records match; no notice was returned. [28], [29] and [35] (books and the supplement) were not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [8] Liang 2014 | comparison; source of numbers (Cd3As2) | pp. 3, 9-11 | matches | high |
| [11] Fujioka 2019 | source of band structure, assignment, mobility benchmark | pp. 3-9 | matches | high |
| [26] Yamada 2022 | hole-pocket mass; degeneracies; prior high-field behaviour | pp. 3, 8, 22 | matches | high |
| [31] Song 2015 | theory of B-linear MR | p. 10 | matches | high |
| [32] Abrikosov 1998 | theory of B-linear MR | p. 10 | matches | high |
| [33] Das Sarma 2015 | impurity-type dependence | p. 10 | matches | high |
| [34] Klier 2015 | theoretical basis for the exponent | p. 10 | matches | high |
| [25] Fujioka 2021 | dielectric constant | p. 10 | matches | medium |
| [17] Ok 2021 | comparison (SrNbO3) | p. 11 | matches | medium |
| [18] Carter 2012 | line node and its protection | pp. 3, 8 | matches | medium |
| [30] Quirk 2021 | mobility comparison | p. 9 | matches | medium |

Background, low priority, records match: [1]-[7], [9], [10], [12]-[16], [19]-[24], [27].

Incomplete citations in text: none found. Relevant uncited work: none named; Ref. [26] is cited but its transverse-MR results and density-wave proposal are not discussed (p. 10).
