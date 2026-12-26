# Checklist and reference triage

## A. Checklist

Techniques: multiharmonic lock-in reconstruction, laser-scanning-microscope calibration and thermometry, periodic-heating (thermal-wave) analysis. Ad hoc items are written for all three. Core cards C-AVAILABILITY, C-CONSISTENCY, C-CONTROLS, C-EVIDENCE, C-PROCESSING, C-STATISTICS, C-UNCERTAINTY apply. Dropped: expectation-bias protection (controls 2) and significance testing (statistics 2, 3), which do not fit an instrument paper.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Is the reconstruction tested against a known signal, with a residual? | C-CONTROLS | Fig. 4 |
| P-2 | Are periodicity, drift and synchronization between lock-ins checked? | C-CONTROLS | Case study |
| P-3 | Is every processing step (transform convention, offsets, normalization) described? | C-PROCESSING | Eq. 5, Figs. 5, 6 |
| P-4 | Is the real time resolution (excitation edge, bandwidth, noise) measured? | ad hoc; benchmark [C-001] on harmonics and noise | Figs. 4-6 |
| P-5 | Are acquisition settings and time stated? | C-PROCESSING | Case study |
| P-6 | Do quoted values carry realistic uncertainties? | C-UNCERTAINTY | Figs. 2, 6 |
| P-7 | Is the detector response linear in the frequency shift and weighted by current squared? | ad hoc; benchmark [C-003] | Case study |
| P-8 | Is the spatial calibration shown? | C-UNCERTAINTY | Fig. 2 |
| P-9 | Is the thermometer calibrated over the range used, and linearity in power tested? | C-UNCERTAINTY | Fig. 3 |
| P-10 | Is the sample characterized and the same throughout? | C-CONSISTENCY | Case study |
| P-11 | Is the dependence of the heated region on frequency or spot size tested? | ad hoc; benchmark [C-007] | Discussion |
| P-12 | Is the model compared quantitatively, with independent parameters? | C-EVIDENCE | Fig. 5 |
| P-13 | Is the fitted quantity the one the thermal-wave formula predicts, with a check on known material? | ad hoc; benchmark [C-004] on thermal waves | Discussion, Annex |
| P-14 | Do conclusions stay within what was shown? | C-EVIDENCE | Abstract, Conclusion |
| P-15 | Are data and code available? | C-AVAILABILITY | whole paper |

## B. Reference triage

Records were looked up by DOI or arXiv id where one could be found (the paper prints none but one arXiv id).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 28 | basis of the method | Introduction | matches, no notice seen | high |
| 33 | sample, model approach | Case study | matches | high |
| 34 | ground-plane current factor | Case study | matches | medium |
| 35 | substrate κ in model | Case study | matches | medium |
| 36 | thermal waves do not propagate | Discussion | matches | medium |
| 30 | harmonic reconstruction precedent | Introduction | matches | low |
| 15 | superconductor LSM review (used here as benchmark) | Introduction | matches | low |
| 32 | textbook conduction solutions | pp. 4, 7, 10 | not checked (book) | medium |
| 31 | Gaussian spot limit | Apparatus | matches | low |

Background, low priority: 1-14, 16-27, 29. Records looked up for 20, 23-27, 29 match; the others are marked not checked. (The lookup of 10 used a DOI guessed by the reviewer that pointed elsewhere, so 10 is also not checked.)

- Incomplete or placeholder citations: none found. Ref. [3] and [5] style is normal.
- Uncited work: none that a finding depends on.
