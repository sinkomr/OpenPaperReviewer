# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (1) dispersive-qubit calibration of thermal photon number, (2) echoed-conditional-displacement (ECD) interferometry with Fisher-information extraction, (3) variationally trained circuits and classification, (4) computed ideal baselines. Ad hoc items are written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 10 |
| P-2 | Is the analysis (fits, training, baselines) described well enough to redo? | C-AVAILABILITY | App. D, H |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | abstract, Figs. 2–4 |
| P-4 | Is nth uncertainty carried into advantage factors? | C-UNCERTAINTY | Figs. 2–4, 13 |
| P-5 | Are the calibrations of nth, displacement amplitude and beta described? | C-UNCERTAINTY | App. C, H1 |
| P-6 | Is there a control in which the effect is absent (nth = 0 reference, chance level)? | C-CONTROLS | Figs. 2–4 |
| P-7 | Are analysis choices protected against selection (best depth, best phase)? | C-CONTROLS | App. H |
| P-8 | Are alternative explanations of each advantage tested (baseline choice, calibration)? | C-CONTROLS | Secs. III–V |
| P-9 | Is every processing step stated? | C-PROCESSING | App. H |
| P-10 | Are unprocessed data shown for the headline results? | C-PROCESSING | Figs. 11, 13, 14 |
| P-11 | Do features survive other fit or processing choices? | C-PROCESSING | App. H |
| P-12 | Is the evidence proportionate to each headline claim? | C-EVIDENCE | all |
| P-13 | Is more than one independent line of evidence behind each headline claim? | C-EVIDENCE | nth calibration |
| P-14 | Do abstract and conclusions say no more than the results? | C-EVIDENCE | abstract, Sec. VI |
| P-15 | Do plotted values respect established limits, including baseline optima? | C-EVIDENCE | Figs. 2–4 |
| P-16 | Are values and names the same everywhere? | C-CONSISTENCY | whole paper |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | Figs. 2–4, App. D–G |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | whole paper |
| P-19 | Are separate panels separate data? | C-CONSISTENCY | Figs. 11, 13–16 |
| P-20 | Are shot numbers and sample sizes stated? | C-STATISTICS | App. H |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | p. 9 |
| P-22 | Are all comparisons and choices disclosed? | C-STATISTICS | App. H |
| P-23 | Does the scatter match the shot noise? | C-STATISTICS | Figs. 4, 11 |
| P-24 | Do independent nth methods agree within errors where they overlap? | ad hoc (benchmark: [23] characteristic-function method, doi:10.1038/s41567-022-01776-9) | App. C |
| P-25 | Is the ideal heterodyne baseline Bayes-optimal for the stated noise and dataset? | ad hoc (benchmark: Eq. (D6) of the paper; unverified judgement beyond it) | Fig. 4c |
| P-26 | Are intensity-sensing baselines at the known quantum limit? | ad hoc (benchmark: [50], doi:10.1103/PhysRevLett.129.240503) | Secs. IV, App. D, E |
| P-27 | Is ECD behaviour under large occupation checked (phase offset, contrast)? | ad hoc (benchmark: [23]) | App. G4, H1 |
| P-28 | Are optimized-circuit ideal values consistent between text and appendix? | ad hoc (unverified judgement) | Figs. 3c, 12 |

No core card was dropped. There are no user concerns.

## Part B: Reference triage

Record checks by scripts/verify_citations.py, 2026-12-26.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Eickbusch 2022 | basis of ECD gate and characteristic-function calibration | Secs. II, App. B, C, G, H | matches | none reported | high |
| [43] Gilmore 2021 | prior cat-type protocol demonstration at nth ≈ 5 | Sec. III | matches | none reported | medium |
| [33] Grochowski 2026 | other hot-state protocols; decoherence scaling | Secs. I, III | matches | none reported | medium |
| [38] Prabhu 2026 | training method, ECD phases | Secs. II, V, App. G, H | matches | none reported | medium |
| [50] Górecki 2022 | upper bound 2n+1 for intensity sensing | Sec. IV | matches | none reported | high |
| [49] Grochowski and Filip 2025 | same bound, probe optimization | Sec. IV | matches (doi:10.1103/7pyw-tgjd from the arXiv listing, checked in Phase 7) | none seen | medium |
| [75] Kannan 2026 | basis of App. E bounds | App. E | matches | none reported | low (proofs are written out in the paper) |
| [21] Knill and Laflamme 1998 | DQC1 inspiration | Sec. I | matches | none reported | low |
| [25] Yang 2025 | noise-injection technique | Sec. I | matches | none reported | low |

Background, low priority: [30], [40], [45], [65], [68] match their records; no notices reported by the lookup. All other references carry no arXiv identifier in the list and were not checked.

Incomplete citations: none seen. Uncited work: none that the review names.
