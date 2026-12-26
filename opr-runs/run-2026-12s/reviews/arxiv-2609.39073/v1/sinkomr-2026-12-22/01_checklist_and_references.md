# Checklist and reference triage

## Part A: Checklist

Techniques: IMPLS, IMVS, steady-state PL/PLQY, J-V, kinetic and equivalent-circuit fitting. Ad hoc items are written for IMPLS/IMVS analysis, ss-PL lifetime estimation and kinetic fitting. No core card was dropped.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | Table 1, lifetimes |
| P-3 | Is calibration of intensity and frequency response described? | C-UNCERTAINTY | methods |
| P-4 | Is there a comparison in which the effect should be absent? | C-CONTROLS | OAI vs control |
| P-5 | Are alternative explanations tested by measurement? | C-CONTROLS | device model, cabling |
| P-6 | Are processing and fit ranges described and robust? | C-PROCESSING | fits |
| P-7 | Do conclusions match results, with independent support? | C-EVIDENCE | abstract, conclusion |
| P-8 | Are samples, values and figures consistent; can numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-9 | Are sample numbers and replication stated? | C-STATISTICS | devices, films |
| P-10 | Do fitted characteristic frequencies lie inside the measured range? | ad hoc (identifiability; unverified judgement) | Fig. 3 |
| P-11 | Is the circuit interpretation tested by its own cross-prediction, IMVS against IMPLS? | ad hoc; benchmark Ravishankar et al. [C-001] | Fig. 4 |
| P-12 | Are parameter degeneracies profiled and reported? | ad hoc (unverified judgement) | S9 |
| P-13 | Is the ss-PL lifetime's sensitivity to ni (bandgap, density of states) given? | ad hoc (unverified judgement) | S4 |

## Part B: Reference triage

Record check: the 54 main-text references were looked up with scripts/verify_citations.py; all 54 records match (seven needed a second attempt). No notice was reported for any of them. The SI reference list repeats main-text works plus a few others, which were not looked up.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 25 | theoretical basis of device analysis | p.5-6, S14 | matches | high |
| 28 | basis of eqs. (1)-(2) | p.2 | matches | high |
| 18 | support for prior-work statement | p.1 | matches | high |
| 8 | injection dependence, bilayer modelling | p.1, p.3 | matches | medium |
| 43 | Coulomb bottleneck, extraction velocity | p.5, S11 | matches | medium |
| 50 | range of transfer rates | p.4 | matches | medium |
| 40, 51 | range of transfer rates | p.4 | matches | medium |
| 21 | single-frequency prior work | p.1 | matches | medium |
| 53 | QFLS vs Voc | p.6 | matches | medium |
| 9, 24 | capacitive masking of lifetimes | p.1, p.6 | matches | medium |

Background, low priority, records match: 1-7, 10-17, 19, 20, 22, 23, 26, 27, 29-39, 41, 42, 44-49, 52, 54.

Incomplete citations: none found. Relevant uncited work: none identified with a specific source.
