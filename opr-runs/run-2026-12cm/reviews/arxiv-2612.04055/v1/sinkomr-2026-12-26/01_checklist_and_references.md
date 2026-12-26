# Phase 1: checklist and reference triage

Techniques: g-matrix (g-tensor) reconstruction by vector-magnet rotation; longitudinal spin-electric susceptibility from gate-pulse frequency shifts; Ramsey and Hahn-echo coherence measurements. Ad hoc items written for all three.

## A. Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available, and where? | C-AVAILABILITY | Data Availability |
| P-2 | Is the analysis code available or described well enough to rewrite? | C-AVAILABILITY | Methods, Supp. |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Figs. 2-6 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | gamma, xi, Q |
| P-5 | Are field and instrument calibrations described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where coherence enhancement should be absent, and is it absent for the stated reason? | C-CONTROLS | Fig. 5e,f |
| P-7 | Are ordinary alternatives for each interpretation tested? | C-CONTROLS | Figs. 5, 6 |
| P-8 | Is each processing step described (fits, envelopes, windows)? | C-PROCESSING | Figs. 4-6 |
| P-9 | Do the headline numbers survive other reasonable windows or fit choices? | C-PROCESSING | Fig. 6 |
| P-10 | Is each conclusion tied to a result, at the same strength? | C-EVIDENCE | Abstract, Conclusions |
| P-11 | Is there independent evidence for each headline interpretation? | C-EVIDENCE | Figs. 4-6 |
| P-12 | Are values beyond previous bests acknowledged and checked? | C-EVIDENCE | T2H, gamma |
| P-13 | Same value and condition everywhere? | C-CONSISTENCY | all |
| P-14 | Can quoted numbers be recomputed from the paper's inputs? | C-CONSISTENCY | Supp. matrices |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 4, 5 |
| P-16 | Are number of independent units and generality stated? | C-STATISTICS | one double dot |
| P-17 | Are selections (best window, regions, representative traces) disclosed? | C-STATISTICS | Fig. 6, Fig. 5 |
| P-18 | Is the g-matrix fit built on enough orientations, with residuals shown? (Benchmark, unverified judgement: C-010, C-011) | ad hoc | Fig. 2, Supp. Fig. 2 |
| P-19 | Is the LSES measured per gate with slopes and uncertainties, and are sweet spots located as zeros of the total electrical susceptibility? (Benchmark: Mauro et al., PRB 109, 155406) | ad hoc | Fig. 4, Eq. (1) |
| P-20 | Is the coherence-limiting noise identified by its dependence on field magnitude and angle? (Benchmark: Hendrickx et al., Nat. Mater. 23, 920) | ad hoc | Figs. 5, 6 |
| P-21 | Are Ramsey/echo definitions (fit function, exponent, total time, averaging time) reported? (Benchmark: Hendrickx et al., Nat. Mater. 23, 920) | ad hoc | Fig. 6, Methods |

No core-card items dropped other than the image-duplication question (C-CONSISTENCY 4), for which no repeated panels were seen; blinding/randomisation (C-CONTROLS 2) does not apply to this device measurement.

## B. Reference triage

Record lookups were run with verify_citations.py on all references with a DOI or arXiv identifier: all match; no retraction or correction was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 8 Hendrickx 2024 | sweet spot precedent; 1/B echo; comparison | pp. 2-3, 7-9 | matches | high |
| 10 Piot 2022 | 1/B echo precedent; Si sweet spot | pp. 2, 7, 9 | matches | medium |
| 12 Mauro 2024 | theoretical basis of ring topology, xi | pp. 2, 6-7, 11 | matches | high |
| 24 Stehouwer 2023 | material disorder basis | pp. 2-3, 11 | matches | medium |
| 25 Stehouwer 2025 | projected T2H; low charge noise | pp. 2, 11 | matches | high |
| 18 Seidler 2025 | comparison: g-tensor pairs on Si | pp. 3, 5 | matches | medium |
| 30 Tosato 2026 | device architecture | p. 3 | matches | medium |
| 26, 36 | comparison for "most coherent" | p. 9 | match | medium |
| 17 Wang 2024 | g-factor variability; not in gamma_max table | p. 2 | matches | medium |
| 34 Yoneda 2018 | 1/f noise background | p. 9 | matches | low |

Background, low priority (record matches): 1-7, 9, 11, 13-16, 19-23, 27-29, 31-33, 35, 41-43. Vendor pages 37-40: not checked.

Citation defects: refs. [22] and [35] are the same arXiv work (2608.16716) listed twice.

Uncited work: none that a verdict depends on; completeness of the "all previously reported" pair comparison was not searched exhaustively.
