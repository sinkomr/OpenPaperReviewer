# Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: longitudinal magnetotransport (static and pulsed field), multi-parameter conductivity fitting, quantum-oscillation and Hall analysis, and a mean-field CDW model. Ad hoc items are written for the first three and for the chiral-anomaly attribution.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | p. 12 |
| P-2 | Is the analysis described well enough to repeat (windows, fixed parameters, code)? | C-AVAILABILITY, C-PROCESSING | Eq. (1), Figs. 2-4 |
| P-3 | Do fitted quantities carry uncertainties, and are they propagated? | C-UNCERTAINTY | Figs. 2E-F, 3D, 3F |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | Figs. 2, 3 |
| P-5 | Is each ordinary alternative for a headline interpretation tested by measurement? | C-CONTROLS | pp. 5-9 |
| P-6 | Do features survive reasonable changes of fit window and fit form? | C-PROCESSING | Figs. 2-4 |
| P-7 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | Abstract |
| P-8 | Does each conclusion match a result, with the same scope? | C-EVIDENCE | Abstract, Conclusion |
| P-9 | Are samples and values the same everywhere, and do derived numbers recompute? | C-CONSISTENCY | throughout |
| P-10 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-11 | Is the number of samples behind each trend stated? | C-STATISTICS | Figs. 2F, 3F, 4E |
| P-12 | Is current jetting or inhomogeneous current excluded by a voltage-contact test? Benchmark: dos Reis et al. 2016 [C-008]; Ong and Liang 2021 [C-007] | ad hoc (longitudinal magnetotransport) | pp. 5, 8 |
| P-13 | Is the chiral-anomaly coefficient determined independently of the other fit terms? Benchmark: Li et al. 2016 form of the CME conductivity [C-006]; independence of parameters is unverified judgement | ad hoc (fitting) | Eq. (1) |
| P-14 | Does the Fermi surface enclose Weyl nodes of definite charge, with compensating nodes identified? Benchmark: Hirayama et al. 2015 [C-001] | ad hoc (anomaly attribution) | pp. 3, 5 |
| P-15 | Are non-anomaly sources of positive longitudinal magnetoconductance in the quantum limit addressed? Benchmark: Goswami et al. 2015 [C-003]; Li et al. 2023 [C-004] | ad hoc (anomaly attribution) | pp. 6-7 |
| P-16 | Do Hall, SdH and model carrier densities and Fermi levels agree? Benchmark: Te valence-band model in Akiba et al. 2020 [C-002] | ad hoc (quantum oscillations) | pp. 3-5, 10 |

No core card was dropped.

## Part B: Reference triage

Record checks by identifier lookup (`verify_citations.py`). Numbers are the paper's.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10], [21], [22] | theoretical basis, anomaly NLMR | pp. 2, 7 | matches | none | medium |
| [11], [14], [15] | background and comparison; [14] basis of Eq. (1) | pp. 2, 5, 8 | matches | none | medium |
| [18] | basis of the C_W(T) formula | p. 5 | matches | none | high |
| [20] | theoretical basis of quadratic-to-linear crossover | pp. 2, 7 | matches | none | high |
| [27] | main support for anomaly in Te; log-periodic oscillations | pp. 2-5 | matches | none | high |
| [29], [30] | Weyl points in Te | p. 2 | matches | none | medium |
| [32] | impurity band in low-doped Te | pp. 3, 5 | matches | none | medium |
| [33] | Berry phase, Fermi-surface shape, freeze-out | pp. 4, 8 | matches | correction (doi:10.1002/aelm.202300228); not read | medium |
| [36] | source of m* = 0.18 m0 | pp. 3, 7 | matches doi:10.1038/s41467-026-71665-9 (the paper prints article 5168; the registry record was matched on authors, title, year) | none | medium |
| [38] | carrier density from SdH | p. 4 | matches | none | medium |
| [44] | impurity-model prediction | pp. 5-6 | not checked (no DOI) | - | medium |
| [53], [54] | impurity-model predictions used to rule out alternatives | pp. 6, 8 | matches | none | high |
| [59], [60] | magnetic freeze-out | p. 8 | not checked (the identifier tried for [59] resolved to another article, a guess by the review) | - | low |
| [61] | order of the field-induced transition | p. 8 | matches | none | medium |

Background, low priority, record not checked (no identifier supplied in the paper): [1]-[9], [12], [13], [16], [17], [19], [23]-[26], [28], [31], [34], [35], [37], [39]-[43], [45]-[52], [55]-[58].

Incomplete or placeholder citations: none seen. Relevant work not cited: Hirayama et al. 2015 [C-001], which computes the chirality of Weyl nodes in Te and bears directly on the model's assumption of opposite-chirality valleys.
