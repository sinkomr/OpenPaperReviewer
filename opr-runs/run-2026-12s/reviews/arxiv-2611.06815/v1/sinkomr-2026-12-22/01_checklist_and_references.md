# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: temperature-dependent four-terminal transport, ac Hall, Arrhenius analysis, percolation scaling, Vth extraction. Ad hoc items cover the Hall, Arrhenius and scaling analyses.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | S3-S5 |
| P-3 | Does each headline quantity carry an uncertainty, propagated? | C-UNCERTAINTY | nc, Ea, t |
| P-4 | Are Hall and capacitance calibrations described? | C-UNCERTAINTY | Fig. 2, S4 |
| P-5 | Is there a control where percolation should be absent? | C-CONTROLS | all |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | headline interpretations |
| P-7 | Are processing steps and parameter windows described? | C-PROCESSING | S3, S5 |
| P-8 | Do results survive reasonable changes of window, threshold, range? | C-PROCESSING | Ea, t, nc, Vth |
| P-9 | Is the evidence proportionate to "establish" and "direct evidence"? | C-EVIDENCE | title, abstract |
| P-10 | Independent lines of evidence? | C-EVIDENCE | percolation |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | text, SM, Table S1 |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | nc, Cox, t |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 4, S2, S7 |
| P-14 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 4(b), S5(a), S7 |
| P-15 | Number of independent devices stated and all shown? | C-STATISTICS | S6, S7 |
| P-16 | Are analysis choices disclosed, and is scatter consistent with noise? | C-STATISTICS | Fig. 2, S3, S5 |
| P-17 | Percolation fit: threshold and exponent fitted freely near threshold, with uncertainties and no parameter at a bound? | ad hoc (scaling); Das Sarma et al., PRL 94, 136401 [C-001] | Fig. 4(b) |
| P-18 | Is the exponent compared with the correct 2D conductivity value? | ad hoc (scaling); Grassberger [C-002] | p. 5 |
| P-19 | Is the activated law tested over a range with Ea above kT, against alternatives? | ad hoc (Arrhenius); unverified judgement | S3 |
| P-20 | Is Hall density shown near the transition, not only well above it? | ad hoc (Hall); Tracy et al. [C-003] | Fig. 2 |

Dropped: blinding and randomization (C-CONTROLS item 2), not applicable to transport measurements.

## Part B: Reference triage

Record check by identifier lookup (verify_citations.py, 2026-12-22): 31 of 32 matched; the lookup for [14] failed (HTTP 429), although a bibliographic search returned a matching record. No retraction or correction was reported for those matched.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [15] Das Sarma 2005 | theoretical basis; sign of dσ/dT; temperature evolution of fits | pp. 1, 3, S2, S5 | matches | high |
| [33] Stauffer-Aharony | source of t = 4/3 | p. 5 | matches | high |
| [26] Lan 2025 | hBN comparison for Vth shifts | p. 2 | matches | medium |
| [31] Van Troeye 2025 | energy-scale comparison | p. 6, S7 | matches | medium |
| [27] Takagi 2005, [28] Kamiya 2009 | similar two-population phenomenology | p. 3 | matches | medium |
| [16] Tracy 2009 | percolation background | pp. 1, 5 | matches | medium |
| [19] Moon 2019 | prior percolation in monolayer MoS2 | p. 1 | matches | medium |

Background, low priority (record matches unless noted): [1]-[13], [17], [18], [20]-[24], [29], [30], [32]; [14] lookup failed. [25] is the paper's own SM.

Incomplete citations: none found.

Uncited work a reader would expect: Grassberger, cond-mat/9808095, for the 2D conductivity exponent (t = 1.310), since the paper compares t with 4/3.
