# Checklist and reference triage

## Part A: Checklist
Ad hoc items cover spin-polarized STM, Majorana/YSR discrimination and field-sweep hysteresis in a type-II superconductor. Techniques listed: STM/STS, SP-STM, magnetic-field sweeps, ARPES, DFT, lattice BdG model (no ad hoc items for ARPES or the model). Core items C-AVAILABILITY to C-UNCERTAINTY are used; C-CONTROLS 2 (randomization, blinding) is dropped as not applicable to single-impurity spectroscopy.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the main data and analysis available? | C-AVAILABILITY | p. 24 |
| P-2 | Are samples and values consistent across the paper? | C-CONSISTENCY 1-2 | Figs. 2-4 |
| P-3 | Do figures show what the text says? | C-CONSISTENCY 3-4 | Figs. 2-4 |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Fig. 2f, ED 5 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | all |
| P-6 | Is the evidence in proportion to tier-3 claims? | C-EVIDENCE 1-4 | abstract |
| P-7 | Are processing steps described and raw data shown? | C-PROCESSING | Figs. 3c, ED 6 |
| P-8 | Are sample numbers, repeats and selection stated? | C-STATISTICS 1,3 | Figs. 3, 4 |
| P-9 | Does the scatter fit the measurement; are effect sizes uncertain? | C-STATISTICS 2,4 | Figs. 3b, 4 |
| P-10 | Are uncertainties and calibrations given? | C-UNCERTAINTY | all |
| P-11 | Is the tip's spin sensitivity and field response calibrated on a reference surface? Benchmark: Wiesendanger 2009 | ad hoc | ED 4, Figs. 2a, 4a |
| P-12 | Are spin contrasts separated from setpoint and tip-polarization effects? Benchmark: Jeon 2017; Kim and Moodera 2004 | ad hoc | Fig. 2 |
| P-13 | Is a zero-energy YSR state excluded by a discriminating measurement? Benchmark: Jeon 2017; Wang 2021 | ad hoc | Figs. 1b, 2, ED 5 |
| P-14 | Is hysteresis from trapped flux excluded in field sweeps? Benchmark: Lin 2023; Farhang 2023 (both note trapped or pinned vortices) | ad hoc | Figs. 3, 4 |
| P-15 | Is the exchange-bias mechanism tested by varying tip-sample coupling? Benchmark: unverified judgement | ad hoc | Fig. 4 |

## Part B: Reference triage
Records and notices were looked up with verify_citations.py for references with a DOI.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 22 Jiang 2019 | theoretical basis (QAV and MZM) | pp. 2, 5 | matches | none found | high |
| 23 Lin 2023 | QAV confirmation by SQUID | p. 2 | matches | none found | high |
| 34 Jeon 2017 | YSR/MZM diagnostic; comparison bar | p. 2, Fig. 2k | matches | none found | high |
| 36 Wang 2021 | earlier null result | p. 19 | matches | none found | high |
| 40 Thampy 2012 | moment size and direction | pp. 3, 5, 23 | matches | none found | high |
| 42 Kim 2004 | tip polarization limit | p. 4 | matches | none found | high |
| 32 Sun 2016 | comparison | Fig. 2k, ED 6 | matches | none found | medium |
| 35 Jäck 2019 | comparison | Fig. 2k | matches | none found | medium |
| 51 Farhang 2023 | TRSB report | p. 6 | matches | none found | medium |
| 9 Yin 2015 | prior ZBS | pp. 2, 3 | matches | none found | medium |
| 18, 27 | vortex and adatom MZM, occurrence | p. 3 | matches | none found | medium |
| 24 Chen 2020 | QAV by Nernst | p. 2 | matches | none found | medium |
| 49 Zaki 2021 | TRSB report | p. 6 | matches | correction (10.1073/pnas.2102165118), content not read | low |
| 53 Roppongi 2025 | TRSB report | p. 6 | matches | author-name correction | low |

Background, low priority, records matching where checked: 2-7, 14-17, 19, 20, 30, 37, 41, 50, 52. Not checked (no DOI looked up): 1, 8, 10-13, 21, 25, 26, 28, 29, 31, 33, 38, 39, 43-48, 54-61.

Incomplete or placeholder citations: none seen. Uncited work: none that can be named with confidence; ref. 23 is cited, but its field-reversal scale is not discussed.
