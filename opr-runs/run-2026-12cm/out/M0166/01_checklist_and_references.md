# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply; no card was dropped. There are no user concerns. Techniques that carry the headline: (i) Raman 2D-band line-shape analysis for stacking order in few-layer graphene; (ii) CNN regression trained on noise-augmented spectra. Ad hoc items were written for both.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 17 |
| P-2 | Do reported quantities carry uncertainties and a stated way of obtaining them? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Are uncertainties of the reference measurement carried into the comparisons? | C-UNCERTAINTY | p. 13 |
| P-4 | Is the spectrometer calibration described? | C-UNCERTAINTY | p. 5 |
| P-5 | Is there a null or control (featureless predictor, known-stacking sample)? | C-CONTROLS | Figs. 3, 4 |
| P-6 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS | p. 15 |
| P-7 | Is every processing step described and are results robust to its parameters? | C-PROCESSING | p. 6 |
| P-8 | Is unprocessed data shown for headline results? | C-PROCESSING | Fig. 3 |
| P-9 | Is the evidence proportionate, and are conclusions no stronger than results? | C-EVIDENCE | abstract, p. 17 |
| P-10 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-11 | Can quoted percentages and ratios be recomputed? | C-CONSISTENCY | p. 10–13 |
| P-12 | Do figures show what the text says, and are panels distinct data? | C-CONSISTENCY | Figs. 2–5 |
| P-13 | Is the unit of replication stated and are exclusions reported? | C-STATISTICS | p. 7–8 |
| P-14 | Are representative examples chosen by a stated rule? | C-STATISTICS | Figs. 3, 4 |
| P-15 | Is the stacking descriptor validated against an independent determination of ABA/ABC, with a threshold and a classification error? | ad hoc (Raman stacking). Benchmark: Lui et al. 2011, which assigns line shapes against infrared conductivity [C-001] | p. 3, 6 |
| P-16 | Are training and test data independent, with preprocessing statistics taken from training data only? | ad hoc (ML). Benchmark: Kapoor and Narayanan, leakage taxonomy [C-010] | p. 7–8 |
| P-17 | Is the learned model compared with simple non-learned baselines (spatial averaging, constant predictor, tuned smoothing)? | ad hoc (ML). Unverified judgement | p. 8 |
| P-18 | Is the performance on simulated noise confirmed on measured noise? | ad hoc (ML). Unverified judgement | Figs. 2–4 |

## Part B: Reference triage

Records of all 29 references were checked with `verify_citations.py` (DOIs and arXiv identifiers taken from the arXiv source's `main.bbl`): 27 match; [28] and [29] were flagged, on the first-author string ("Wang, Y. Y." against "Yu Wang") and the year (2014 printed, 2013 first posting), both formatting differences. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [25] Márity et al. | sole support for skewness as a stacking descriptor | p. 3 | matches | none reported | high |
| [14] Lui et al. | 2D line shape distinguishes stacking | p. 3 | matches | none reported | high |
| [19] Cong et al. | 2D line shape; FWHM used to identify stacking | p. 3 | matches | none reported | medium |
| [24] Neumann et al. | 2D width varies with strain | p. 3 | matches | none reported | medium |
| [17] Chen et al. 2019 | isolation does not guarantee preservation | p. 3 | matches | none reported | medium |
| [15], [16] | strain and shear alter stacking | p. 3 | matches | none reported | medium |
| [22] Solís-Fernández and Ago | prior ML on Raman of graphene | p. 3 | matches | none reported | medium |
| [28] Wang and Burke | PDMS background | p. 11 | matches (author format) | none reported | medium |

Background, low priority: [1]–[13], [18], [20], [21], [23], [26], [27], [29].

**Incomplete citations:** none found.

**Uncited work:** none named.
