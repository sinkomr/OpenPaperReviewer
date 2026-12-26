# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: powder and single-crystal XRD; magnetization (critical fields, volume fraction); resistivity; specific heat; derived GL and Fermi-surface parameters. Ad hoc items were written for each. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to redo? | C-AVAILABILITY | data statement, pp. 3–8 |
| P-2 | Do measured and derived values carry uncertainties and calibration? | C-UNCERTAINTY | Table I |
| P-3 | Are comparisons and ordinary alternatives (impurity phases, filaments, disorder) tested? | C-CONTROLS | SC claims |
| P-4 | Are fits, extrapolations and subtractions described, with ranges? | C-PROCESSING | Figs. 3–4 |
| P-5 | Is the evidence proportionate, with conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, tables, figures and samples agree, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-7 | How many crystals per composition, and how were examples chosen? | C-STATISTICS | all measurements |
| P-8 | XRD: are refinement statistics, occupancies and phase fractions given for every composition? (benchmark: Arushi et al. 2021, Table I of the Pb2Pd study; C-001) | ad hoc | Fig. 2 |
| P-9 | Magnetization: are volume fraction and HC1 corrected for demagnetization using sample shape? (benchmark: Prozorov and Kogan 2018; C-009) | ad hoc | Figs. 3c, 4a |
| P-10 | HC2: is HC2(0) measured near T = 0 or justified by the model, with a stated criterion? (benchmark: Kačmarčík et al. 2016, measured to low T with WHH fits; C-002) | ad hoc | Fig. 4b |
| P-11 | Specific heat: does the temperature range allow gap symmetry to be discriminated, with alternatives fitted? (benchmark: Kačmarčík et al. 2016; C-002) | ad hoc | Fig. 4c |
| P-12 | Derived parameters: do λ, ξ, n, m*, le and TF satisfy the equations quoted, in consistent units? (benchmark: Mayoh et al. 2017, Eqs. 14–24; C-007) | ad hoc | Eqs. 6–17, Table I |

## Part B: Reference triage

Record check by identifier lookup (`verify_citations.py`); no correction or retraction notice was reported for any record looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [29] Arushi et al. 2021 | source of the x = 0 column and type-I baseline | pp. 2, 6, 7; Table I | matches | high |
| [38] Kačmarčík et al. 2016 | source of the x = 2 column and comparisons | pp. 4, 5; Table I | matches | high |
| [42] Biswas et al. 2016 | source of x = 2 TF | Table I | matches | medium |
| [41] Wang and Tang 2019 | prior Pb2–xBixPd work | introduction | matches | high (bears on novelty and on "contrasts with previous reports") |
| [28] Hobou et al. 2009 | support for the "previous reports" contrast | p. 8 | matches | medium |
| [4] Sato and Ando 2017 | support for the same sentence; SOC background | pp. 1, 8 | matches | medium |
| [34] Chamorro et al. 2021 | topological proposal for Pb2Pd | p. 1 | matches | low |
| [55] Mayoh et al. 2017 | basis of Eqs. 13–16 | p. 7 | matches | medium |
| [25] Wu et al. 2018 | support for the contrast sentence | pp. 1, 8 | no identifier given; title found under doi:10.1016/j.jallcom.2018.03.328 | medium |

Background, low priority: [10], [36], [39], [49], [53], [54], [57] match; [13] not checked (the identifier tried was the reviewer's guess and had no record, which says nothing about the paper's citation); all other references have no identifier printed and were not checked.

Incomplete or placeholder citations: none found.

Relevant work not cited: none identified. The closest prior study, [41], is cited, but its results are not compared with this paper's.
