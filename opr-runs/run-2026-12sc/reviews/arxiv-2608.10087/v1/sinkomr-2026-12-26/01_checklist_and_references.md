# Checklist and reference triage

## Part A: Checklist
Techniques: electric-field TLS spectroscopy by single-delay relaxation mapping; sweep-rate kinetics of a bistable fluctuator. Ad hoc items written for both.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is the per-point noise compatible with the features claimed? | C-STATISTICS | Figs. 1-4 |
| P-2 | Do quoted numbers follow from the paper's own inputs? | C-CONSISTENCY | Eq. (1), Fig. 4 |
| P-3 | Are classification and processing steps described? | C-PROCESSING | Fig. 4 |
| P-4 | Is there a control in which hysteresis is absent? | C-CONTROLS | Figs. 2, 4 |
| P-5 | Is defect identity between traces justified? | C-EVIDENCE | Figs. 2e, 3 |
| P-6 | Are sample size and selection of examples stated? | C-STATISTICS | Figs. 2-4 |
| P-7 | Are ordinary alternatives (lag, drift, gate offset) excluded? | C-CONTROLS | Figs. 1-4 |
| P-8 | Is the voltage assignment calibrated? | C-UNCERTAINTY | p. 2 |
| P-9 | Is relaxation tested directly at fixed bias? | ad hoc; benchmark C-004 (step response) | timescale |
| P-10 | Is time resolution adequate for the switching claimed? | ad hoc; benchmark C-009 | method |
| P-11 | Do uncertainties include model inputs? | C-UNCERTAINTY | tau, Vsym |
| P-12 | Is novelty set against defect-switching literature? | ad hoc; benchmark C-001, C-002 | p. 4 |
| P-13 | Are fit inputs and goodness of fit given? | ad hoc; unverified judgement | Fig. 4 |
| P-14 | Are data and code available? | C-AVAILABILITY | whole paper |

## Part B: Reference triage
Records were checked by identifier lookup (scripts/verify_citations.py).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22] | basis of mechanism | pp. 1-3 | matches | none | high |
| [25] | sole support for a priority statement | pp. 1, 3, 4 | matches | none | high |
| [30] | basis of mechanism; application | pp. 1, 2, 5 | matches | none | high |
| [5] | TLS fluctuation background | pp. 1-2 | lookup flagged the year only because the long entry was truncated; printed year 2018 agrees | none | medium |
| [16], [26] | sole support for the 10-100 ms statement | p. 1 | matches | none | medium |
| [15] | long-lived TLS environment | p. 1 | matches | none | medium |
| [24] | kHz phonon rate; mechanism | p. 1 | matches | none | medium |
| [11] | comparison for time resolution | p. 2 | DOI not found in the registry; an arXiv paper of the same title exists (2506.09576) | none found | medium |

Background, low priority: [1]-[4], [6]-[9], [12]-[14], [17]-[21], [23], [27]-[29], [31]-[42]; records match. [10]: DOI not found in the registry; arXiv:2506.00193 has the same title. [13] and [21] carry published corrections (doi:10.1038/s41586-026-10559-8, doi:10.1038/s41598-020-61788-4); no claim leans on either. [5] is printed without an article number.

Placeholder citations: none. Uncited work: none that is not already covered by a cited work.
