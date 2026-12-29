# Phase 1: checklist and reference triage

## Part A: Checklist

Core cards (all seven used). Dropped: randomization/blinding (not meaningful for facility commissioning) and image-duplication question (no panels presented as separate measurements of images).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | p.10 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | Figs. 4–6 |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY | Table 1, Figs. 3–6 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | Fig. 3c, variance shares |
| P-5 | Are calibrations described (BPM dispersion, gas detector, XTCAV)? | C-UNCERTAINTY | Methods |
| P-6 | Is there a comparison where the effect is absent? | C-CONTROLS | Fig. 3 lasing off |
| P-7 | Are alternative explanations tested by measurement? | C-CONTROLS | Fig. 6 |
| P-8 | Is every processing step described? | C-PROCESSING | Figs. 3, 5, 6 |
| P-9 | Do results survive other processing choices (cuts, windows)? | C-PROCESSING | Figs. 5, 6 |
| P-10 | Does each headline claim rest on independent evidence? | C-EVIDENCE | abstract |
| P-11 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, summary |
| P-12 | Are values consistent across text, tables and figures? | C-CONSISTENCY | all |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | p.2, 7, 9 |
| P-14 | Is the number of independent records stated and adequate? | C-STATISTICS | Figs. 4–6 |
| P-15 | Are exclusion rules disclosed? | C-STATISTICS | Figs. 5, 6 |
| P-16 | Is the energy-jitter measurement window, sampling and feedback state stated, and like-for-like with the comparisons? | ad hoc (RF stability; benchmark [47] [C-001], band "above 1 Hz") | p.6–7 |
| P-17 | Does the centroid–energy slope agree with the resonance condition λ ∝ 1/γ²? | ad hoc (FEL resonance; benchmark [12] [C-008]) | Fig. 6a |
| P-18 | Are RF amplitude and phase errors compared with the project's requirement? | ad hoc (LLRF; benchmark [47]) | p.6 |
| P-19 | Is the XTCAV reconstruction compared with an independent pulse energy and given a time resolution? | ad hoc (XTCAV; benchmark [35] [C-010], unverified judgement, not opened) | Fig. 3 |
| P-20 | Are gas-monitor pulse energies given with calibration uncertainty and energy range? | ad hoc (gas monitor; benchmark [31] [C-022], unverified judgement, not opened) | Fig. 4 |

Techniques with ad hoc items: CW SRF/LLRF energy stability, FEL resonance/spectrometry, XTCAV, gas-monitor detection.

## Part B: Reference triage

Record check: `scripts/verify_citations.py` on the references with a DOI or arXiv identifier. JACoW papers, technical notes and reports have none.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [7] | comparison (EuXFEL jitter); burst-mode facts | p.2, 6 | matches | author correction, doi:10.1038/s41566-020-0680-3 | high |
| [48] | source of the energy-jitter specification and RF requirement | p.6 | not checked | — | high |
| [49] | comparison (LCLS-NC jitter) | p.6 | not checked | — | high |
| [47] | benchmark for LLRF errors | p.6, 9 | not checked | — | high |
| [30] | first lasing | p.4 | matches | none found | high |
| [23] | cavity performance, multipacting | p.3, 9 | not checked | — | medium |
| [64] | wakefield loss and jitter growth | p.9 | not checked | — | medium |
| [54], [55] | sole support for sub-fs pulses above 10 kHz | p.8 | [54] matches; [55] under review | none found | medium |
| [52] | chemRIXS throughput example | p.8 | matches | none found | medium |
| [61] | Q0 by nitrogen doping | p.9 | matches | none found | medium |
| [59], [17] | dark-current mitigation; injector emittance | p.3, 9 | match | none found | medium |
| [62] | microphonics | p.9 | not checked | — | medium |
| [9] | FLASH pulse rate | p.2 | matches | none found | low |
| [12] | theory basis (not cited for the resonance condition) | p.2 | matches | none found | low |

Background, low priority: [1–6], [8], [10], [11], [13–16], [18–22], [24–29], [31–46], [50], [51], [53], [56–58], [60], [63], [65], [66]. Of those with identifiers, all match except that no identifier is printed for [32] (the one the review tried was wrong, so [32] is not checked). [51] carries a correction (doi:10.1107/S1600577525005715).

Incomplete citations: [55] "under review"; [63] "In Proc. FEL2026" without pages; [16], [40] preprints.

Relevant uncited work: none named.
