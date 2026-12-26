# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: pulsed switching measurement (ad hoc), pulse-rate (VCO) measurement (ad hoc), spectral weak-signal detection (ad hoc), switching mixer (ad hoc), 0D electrothermal simulation (no ad hoc item; covered by core cards).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data available in a repository? | C-AVAILABILITY 1 | all |
| P-2 | Is analysis and model code available? | C-AVAILABILITY 2 | Fig. 2c, 3 |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY 1 | gain, K, INL, noise |
| P-4 | Are uncertainties propagated? | C-UNCERTAINTY 2 | 0.12 nA |
| P-5 | Are signal amplitudes and instruments calibrated? | C-UNCERTAINTY 3 | Fig. 3c |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Figs. 2-4 |
| P-7 | Are alternative explanations tested? | C-CONTROLS 3 | oscillation, mixing |
| P-8 | Are processing steps (FFT, normalisation) described? | C-PROCESSING 1 | Figs. 3c, 4c |
| P-9 | Do features survive processing choices? | C-PROCESSING 3 | Fig. 3c |
| P-10 | Is evidence in proportion, and conclusions matched to results? | C-EVIDENCE 1-3 | abstract, conclusion |
| P-11 | Are values within established limits? | C-EVIDENCE 4 | energy estimate, noise |
| P-12 | Do values agree and recompute? | C-CONSISTENCY 1-2 | noise, mixing, gain |
| P-13 | Do figures show what the text says, with labels? | C-CONSISTENCY 3 | Figs. 2-4 |
| P-14 | Are separate measurements separate data? | C-CONSISTENCY 4 | Figs. 2-4 |
| P-15 | Number of devices and repeats stated? | C-STATISTICS 1 | all |
| P-16 | Selection of shown traces disclosed; scatter plausible? | C-STATISTICS 3-4 | Figs. 2-4 |
| P-17 | Is a relaxation oscillation shown in time or frequency domain, not only as a count rate? | ad hoc; benchmark C-001 (Toomey et al. show RF voltage traces and FFT) | VCO |
| P-18 | Are mixer drive frequencies stated and chosen so that products differ from drive harmonics and feedthrough? | ad hoc; benchmark C-001 (products at distinct frequencies of 320 and 504 MHz) | Fig. 4 |
| P-19 | Is a sensitivity figure given with bandwidth or integration time, noise referred to a stated input, compared with readout needs? | ad hoc; benchmark C-004 | Fig. 3c |
| P-20 | Is pulsed switching timing referenced to calibrated cable delays? | ad hoc; benchmark C-002 (states that delay depends on cables) | Fig. 2b |

No core card was dropped.

## Part B: Reference triage
| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Baghdadi 2020 | basis of thermal model; shunt-induced oscillation | pp. 2, 4, 6 | matches | none found by script | high |
| [44] Wang 2025 | source of 274 aJ; logic/memory compatibility | p. 6 | matches | none found | high |
| [49] Curry 2019 | spin-qubit signals weak and slow | p. 6 | matches | none found | high |
| [27] F. Wang 2025 | one of three supports for relaxed fabrication | p. 2 | matches | none found | medium |
| [17] Giazotto 2008 | one of four supports for JJ process sensitivity | p. 1 | matches | none found | medium |
| [33] Esmaeil Zadeh 2021 | recovery time limits switching rate | p. 5 | matches | none found | medium |

Other references, background, low priority: [1]-[9], [11]-[16], [18]-[21], [23], [25], [26], [28]-[32], [34]-[40], [42], [43], [47], [48] match on first author and year by `verify_citations.py`. [45] was flagged "mismatch (year)" only because the text extraction split the entry across a page; its year was not compared by hand beyond the printed "(2019)", which is the record's year. [41] lookup timed out in the script, but its arXiv page (2602.15948) was opened and title and authors agree. [5] matches the DOI 10.1103/RevModPhys.79.1217. [22], [24], [46] not checked ([24] not found by search).

Incomplete citations: "Berggren et. Al. (2020) [10]" names a different first author from [10] (Baghdadi et al.). No "[ref]" placeholders.

Uncited relevant work: E. Toomey, Q.-Y. Zhao, A. N. McCaughan, K. K. Berggren, Phys. Rev. Applied 9, 064021 (2018): relaxation oscillations in a resistively shunted nanowire, with frequency pulling and mixing (C-001).
