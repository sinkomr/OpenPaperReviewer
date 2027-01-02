# Checklist and reference triage

## A. Checklist

Techniques: (i) electro-optic harmonic (lock-in) birefringence analysis; (ii) field-response modelling of a ferroelectric nematic cell; (iii) SmZA layer-geometry preparation. Ad hoc items were written for all three. Core cards dropped items: protection against expectation (C-CONTROLS 2, physics bench measurement), sample-size statistics thresholds (C-STATISTICS 2, no tests), separate-measurement duplication (nothing repeated).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (lock-in signal to φ) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | p. 5-6 |
| P-3 | Do reported quantities carry uncertainties, and is the optical calibration described? | C-UNCERTAINTY | Figs. 2-5, 7 |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | 5CB, DIO N |
| P-5 | Are ordinary alternatives (dc offset, ions, screening, pretilt, flexoelectricity) tested by measurement? | C-CONTROLS | p. 6, 13 |
| P-6 | Does the evidence match each claim, and do two independent lines support the headline claims? | C-EVIDENCE | abstract, discussion |
| P-7 | Are any values beyond established limits (small-angle assumption, relaxation times)? | C-EVIDENCE | Eq. 6 |
| P-8 | Are conditions and values the same everywhere, and do quoted ratios recompute? | C-CONSISTENCY | p. 6-13 |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | all |
| P-10 | Is the number of cells and repeats stated? | C-STATISTICS | methods |
| P-11 | Is the field inside the NF layer established, given charging of the alignment layers (benchmark: Adaka et al., Ref. [16])? | ad hoc, (ii) | p. 4 |
| P-12 | Are amplitude and phase spectra consistent with a single linear response? (unverified judgement: linear-response theory) | ad hoc, (i) | Fig. 4 |
| P-13 | Does the optical model predict the harmonic at which each torque appears? (benchmark: the paper's Eq. 8; logic) | ad hoc, (i) | p. 5, 11 |
| P-14 | Is the SmZA layer geometry determined independently of the thermal protocol (benchmark: Gleeson et al., Ref. [17])? | ad hoc, (iii) | p. 11-12 |

## B. Reference triage

Record check: the references with DOIs listed below were looked up with `verify_citations.py`; all matched and none carried a notice.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [7] | NF switching time τ = γ/PE; verification range | intro | matches | medium |
| [9] | SmZA thermal-history rule; layer spacing | p. 10-11 | matches | high |
| [10] | SmZA structure; thermal-history rule | p. 10-11 | matches | high |
| [15] | polar torque P×E | p. 4 | matches | low |
| [16] | Δε < 10^3; polar-nematic torque balance | p. 3-4 | matches | high |
| [17] | DIO synthesis; thermal-history rule | p. 4, 11 | matches | high |
| [27] | dc change unmeasurably small | p. 9 | matches | medium |
| [28] | SmZA polarisation about 50% below NF | p. 13 | matches | medium |
| [20] | 5CB K11, Δε | p. 6 | matches | low |
| [30] | weak linear response in SmCPA | p. 13 | matches | low |

Background, low priority, records matching: [2], [3], [4], [5], [6], [8], [11], [12], [13], [19], [22], [23], [24], [25], [26]. Not checked (no DOI or arXiv identifier): [1], [14], [18], [21], [29]. [21] is a web technical guide used with [20] for 5CB constants.

Incomplete or placeholder citations: none seen. [14] is in the list; no in-text citation of it was found.

Uncited work: none named.
