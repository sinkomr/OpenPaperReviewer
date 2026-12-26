# 01 Checklist and reference triage

## Part A: Checklist

Techniques: angle-resolved VSM loops, IRM/DCD remanence (Delta m), FORC, analytical curling-nucleation and mean-field models, XRD and SEM (both reused from [24]). Ad hoc items were written for the first four; XRD/SEM are covered by the core cards. No core card was dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Is a data/analysis route available? | C-AVAILABILITY | p. 14 |
| P-2 | Uncertainties stated and carried into derived quantities? | C-UNCERTAINTY | Tables 1-3 |
| P-3 | Calibration (field, moment, geometry) described? | C-UNCERTAINTY | Sec. 2 |
| P-4 | Control in which the claimed mechanism is absent (isolated tubes, other pore density, annealed set)? | C-CONTROLS | Sec. 4 |
| P-5 | Alternatives to each headline interpretation tested by measurement? | C-CONTROLS | Sec. 4.2-4.3 |
| P-6 | Processing steps described and robust (FORC smoothing, extension, normalizations)? | C-PROCESSING | Sec. 2.3-2.4 |
| P-7 | More than one independent line of evidence for each headline claim? | C-EVIDENCE | Sec. 4 |
| P-8 | Conclusions no stronger than results? | C-EVIDENCE | Abstract, Sec. 5 |
| P-9 | Same values and samples everywhere; derived numbers recomputable? | C-CONSISTENCY | Tables 1-3 |
| P-10 | Figures show what the text says? | C-CONSISTENCY | Figs. 1-5 |
| P-11 | Replication and scatter stated? | C-STATISTICS | Sec. 2.3, 3.1 |
| P-12 | Is Delta m read as interaction only where the Wohlfarth relation (non-interacting uniaxial single-domain particles) applies? | ad hoc; benchmark Iglesias et al., arXiv:2110.04139 | Sec. 3.4 |
| P-13 | Is the curling nucleation expression the published one, with alpha(beta) for the actual beta? | ad hoc; benchmark Escrig et al. [6] | Eq. (2) |
| P-14 | Is the mean-field interaction field used with its stated convention and validity? | ad hoc; benchmark Velazquez et al. [31] | Sec. 4.3 |
| P-15 | Are FORC widths measured by a stated procedure from a diagram started at saturation? | ad hoc; benchmark Roberts et al. [26] (abstract only; unverified judgement) | Sec. 3.5 |

## Part B: Reference triage

Record check by identifier lookup (scripts/verify_citations.py): 30 of 34 match (several identifiers were found by a title search); [3], [18], [24], [25] printed without identifier. [25] matched through doi:10.1109/20.42466. No correction or retraction notice was reported for any record looked up.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [6] Escrig 2007 | theoretical basis of Eqs. (1)-(2) | 4.1 | matches | high |
| [24] thesis | source of sigma, XRD, SEM, composition, fits | 2, 4 | not checked (no identifier) | high |
| [31] Velazquez 2020 | basis of Hint and of linear scaling | 4.3 | matches | high |
| [15] Richardson 2015 | composition, Ms, amorphous state, angular behaviour | 1, 2, 3.2, 4.1 | matches | high |
| [10] Olea de la Hoz 2023 | trend used against ideal reversal | 4.1 | matches | high |
| [20], [21] Muench | coercivity comparison, granular structure | 1, 4.2 | matches | high |
| [32] Encinas-Oropesa 2001 | f = 1/3 threshold | 4.3 | matches | medium |
| [14] Velazquez-Galvan 2020 | tube reorientation | 1, 4.3 | matches | medium |
| [13] Kumar 2025, [12] Garcia 2021 | comparisons | 4.4 | matches | medium |
| [11], [16], [17], [19], [22], [25], [29], [30] | single support of a statement | various | match | medium |

Background, low priority: [1]-[5], [7]-[9], [18], [23], [26]-[28], [33], [34].

Incomplete citations: none found. Work not cited: none that the argument requires beyond the benchmark sources above.
