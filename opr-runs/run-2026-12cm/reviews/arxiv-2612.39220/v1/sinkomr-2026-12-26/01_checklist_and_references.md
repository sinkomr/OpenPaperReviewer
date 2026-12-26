# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: picosecond ultrasonics (remote generation), time-resolved polarimetry, transfer-matrix modelling.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 16 |
| P-2 | Do quantities carry uncertainties and are they propagated? | C-UNCERTAINTY | Figs. 2-4, S9 |
| P-3 | Is the polarimetry calibration, including signs, described and consistent? | C-UNCERTAINTY | S4 |
| P-4 | Is there a control where the picosecond feature should be absent? | C-CONTROLS | S6-S8 |
| P-5 | Are ordinary alternatives for the feature tested by measurement? | C-CONTROLS | Discussion |
| P-6 | Is each processing step stated (filtering, integration windows)? | C-PROCESSING | Figs. 3, 4, S4, S9 |
| P-7 | Is the evidence in proportion to each claim? | C-EVIDENCE | abstract, conclusion |
| P-8 | Are values consistent across text, figures and SI? | C-CONSISTENCY | whole paper |
| P-9 | Are panels presented as separate measurements different data? | C-CONSISTENCY | Figs. 2, S11 |
| P-10 | Are repeats and independent spots stated? | C-STATISTICS | Figs. 2c,d, 3 |
| P-11 | Is the strain waveform at the detector measured or independently validated? Benchmark: Thomsen et al. 1986 [C-010] | ad hoc | Fig. 1a |
| P-12 | Is the detected bandwidth consistent with the stated frequency range? Benchmark: Yoon et al. 2024 [C-007] | ad hoc | title, S9 |
| P-13 | Are fitted model parameters constrained by independent data and is the fit unique? Benchmark: unverified judgement | ad hoc | Fig. 4 |
| P-14 | Are independently measured optical constants respected by the model? Benchmark: Table S1 of the paper | ad hoc | Fig. 4e,f |
| P-15 | Are acoustic velocities taken for the correct crystal direction? Benchmark: Theuss et al. 2022 [C-001] | ad hoc | Methods |

No core card was dropped.

## Part B: Reference triage

Record checks run with `verify_citations.py` on the 63 entries with a DOI.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 62 | source of s_Mn3Sn (key number) | Methods | matches; registry lists a "correction" notice carrying the record's own DOI | high |
| 63 | source of s_Mn3Sn and density | Methods | matches | medium |
| 58 | sole support for the magnetic phase | p. 4, 13 | matches | high |
| 53 | only literature optical data | p. 9 | not found: DOI printed as 10.1063/5.022544; the work is at 10.1063/5.0225441 | medium |
| 49 | magnetic-ordering reading of oscillations, mechanism (iii) | p. 7, 9 | matches | medium |
| 57 | prior picosecond features (comparison) | p. 11 | matches | medium |
| 23 | THz acoustics up to ~3 THz | p. 2, 10 | matches | medium |
| 46 | method: MgO soliton propagation | p. 4, 15 | matches | medium |
| 38 | basis of detection theory | p. 2, 10 | matches | medium |
| 50 | second-order magneto-optics | p. 7 | matches | low |
| 48 | conventional response shape | p. 6 | matches | medium |
| 11 | 1% strain | p. 2 | matches | low |

Other references (1-10, 12-16, 18-22, 24-29, 31-37, 39-45, 47, 52, 54-56, 59, 66, 67): background, low; records match. Ref. 22 has a published erratum (doi:10.1038/nphoton.2012.326). Refs. 17, 30, 51 were not found only because the line-broken DOI was truncated when the list was extracted (not checked further). Refs. 60, 61, 64, 65 have no DOI: not checked.

Incomplete or erroneous citations: the Methods section reads "Refs. 58, 67, and 67"; ref. 53's DOI is wrong; the manuscript also has a stray "n the present work" (p. 2).

Uncited work a reader would expect: none named.
