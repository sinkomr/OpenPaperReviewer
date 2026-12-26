# Phase 1: Checklist and references

## A. Checklist
| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties with stated origin? | C-UNCERTAINTY | p.4–6 |
| P-3 | Are uncertainties (A0, efficiency, MC) propagated into thresholds? | C-UNCERTAINTY | p.5–6 |
| P-4 | Are NTD, heater and state readout calibrations described? | C-UNCERTAINTY | p.10–12 |
| P-5 | Is there a source-off or heater-off control and a false-positive measurement? | C-CONTROLS | p.4–6 |
| P-6 | Is each ordinary alternative for the headline interpretations tested? | C-CONTROLS | p.5–6 |
| P-7 | Are processing steps and cuts described and robust? | C-PROCESSING | p.3–4, p.11–13 |
| P-8 | Is each headline claim in proportion to independent evidence? | C-EVIDENCE | abstract, VI |
| P-9 | Do numbers recompute from the paper's own inputs? | C-CONSISTENCY | p.4–6, p.14 |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Fig. 3, 4, 5 |
| P-11 | Are sample size, live time and event counts stated? | C-STATISTICS | p.3–6 |
| P-12 | Does the scatter fit the quoted errors (goodness of fit)? | C-STATISTICS | Fig. 3 |
| P-13 | Is the detection efficiency measured against an independent reference by rate and, where possible, event-by-event coincidence? (benchmark: Harrington et al., C-002) | ad hoc | p.4 |
| P-14 | Is the accidental or noise-induced rate quantified and subtracted before rates are compared with a predicted spectrum? (benchmark: De Dominicis et al., C-001, which sets selection by expected noise rate) | ad hoc | p.4–5 |
| P-15 | Is energy reconstruction or threshold supported by a response model and event-level energies? (benchmark: Celi et al., C-003) | ad hoc | p.5, VI |

Techniques with ad hoc items: qubit burst detection against an independent detector; rate-spectrum threshold inference. The NTD calorimetry and heater method are covered by core cards. No core card was dropped. C-CONTROLS item on randomisation and blinding does not apply.

## B. References
| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [13] | method basis, comparison, previous efficiency | I, III, IV, S | matches | none | high |
| [24] | muon tagging background; relevant to novelty | I | matches | none | high |
| [63] | support for "cannot disentangle"; comparison | V, VI | matches | none | high |
| [39] | theoretical threshold projections | I | matches | none | high |
| [38] | muon tagging background | I | matches | none | low |
| [66] | qubit thermometry motivation | V | matches | none | low |
| [8] | T1 reduction under radiation | I | matches | correction published (doi:10.1038/s41586-020-2754-2); content not retrieved | low |
| [44] | chip and capping | II, S-D | first author printed "B. Mustafa"; record: Mustafa Bal | none | low |

Other references with a DOI or arXiv identifier were checked with `verify_citations.py` and match apart from year fields absent from the printed reference ([11], [26], [32], [42], [48], [60], [70]); they are background: [1]–[3], [5], [7], [9]–[12], [14]–[23], [25]–[37], [40]–[43], [45], [47]–[58], [60]–[62], [64], [65], [67], [69]–[71], [73], [75]. Not checked (no identifier): [4], [6], [46], [59], [68], [72], [74].

Incomplete citations: [59] "in preparation", cited for the reset implementation.

Relevant uncited work: none named.
