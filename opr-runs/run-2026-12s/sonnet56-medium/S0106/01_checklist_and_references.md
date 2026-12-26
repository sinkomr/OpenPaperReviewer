# Checklist and reference triage

## Part A: Checklist
Techniques: powder XRD quantitative phase analysis (Rietveld as reference); XRD-CT reconstruction (not at issue, no items); supervised regression on synthetic data; variational quantum circuit on hardware.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available in a repository? | C-AVAILABILITY 1 | Data Availability |
| P-2 | Is the code available and does it match the description? | C-AVAILABILITY 2 | Code Availability |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY 1-2 | Figs. 5-9 |
| P-4 | Is the reference method (Rietveld) calibrated and its uncertainty stated? | C-UNCERTAINTY 3 | Sec. 3.1 |
| P-5 | Is there a comparison in which the claimed contribution is absent? | C-CONTROLS 1, 3 | whole paper |
| P-6 | Is analysis blind or fixed in advance? | C-CONTROLS 2 | test sets |
| P-7 | Is every processing step described? | C-PROCESSING 1 | Sec. 2 |
| P-8 | Do results survive processing choices (cropping, binning)? | C-PROCESSING 3 | Sec. 2.7 |
| P-9 | Is evidence proportionate to the claim? | C-EVIDENCE 1-3 | abstract, conclusions |
| P-10 | Does any quoted value lie beyond a mathematical or physical limit? | C-EVIDENCE 4 | Figs. 5, 6 |
| P-11 | Same values everywhere? | C-CONSISTENCY 1-2 | throughout |
| P-12 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 5-9 |
| P-13 | Is the number of independent samples stated? | C-STATISTICS 1 | test sets, devices |
| P-14 | Is the simulated test set independent of training at the level of source patterns? | ad hoc, ML regression (benchmark: the paper's own stated protocol, p.5; unverified judgement) | Sec. 2.2 |
| P-15 | Is a quantum model compared with a classical model given the same inputs? | ad hoc, QML (benchmark: Bowles et al., C-009) | whole paper |
| P-16 | Is the circuit classically simulable at this size? | ad hoc, QML (benchmark: Cerezo et al., C-012) | Sec. 2.1 |
| P-17 | Is the state-preparation cost of amplitude encoding accounted for? | ad hoc, QML (benchmark: Möttönen et al., C-010) | Sec. 2 |
| P-18 | Is Rietveld fit quality shown by more than Rwp, and treated as a reference and not as truth? | ad hoc, Rietveld QPA (benchmark: Toby, C-007) | Sec. 3.1 |

C-STATISTICS 2-4 (thresholds, exclusion rules, scatter) are folded into P-9 and P-11; no significance tests are used.

## Part B: Reference triage
| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [9] | support for hybrid QNN feature extractors | pp.2 | mismatch: cited as Nat. Mach. Intell. 3, 786, doi 10.1038/s42256-021-00367-x (does not resolve); the work is Nat. Comput. Sci. 1, 403, doi 10.1038/s43588-021-00084-1 | high |
| [10], [11] | sole support for the noise-pretraining/fine-tuning strategy | p.2 | match ([11] title differs: "classical knowledge-compilation techniques" as cited, "classical post-processing based on detector tomography" in the record) | high |
| [15] | basis of method; classical comparison | pp.2 | match | high |
| [14] | cited with the first-demonstration sentence | p.2 | match | medium |
| [5], [7], [6], [12], [13] | method background | pp.1-2 | match | low |
| [16] | weight-fraction equation | p.5 | book, not checked | medium |
| [25]-[31] | stated limits of QML | p.12 | match | low |

Background, low priority, records match: [1], [2], [4], [8], [17]-[24]. [3] not checked (book, no identifier). Record lookup found no correction or retraction notice.

Incomplete citations: none. Relevant uncited work: Adams et al., quantum-kernel analysis of XRD patterns on IonQ hardware (arXiv:2601.11775, C-006), which a reader would expect beside the first-application claim; Bowles et al. (C-009) on benchmarking QML against classical models.
