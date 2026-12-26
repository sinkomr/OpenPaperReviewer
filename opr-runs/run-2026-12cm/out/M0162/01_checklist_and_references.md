# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or a reason for not sharing them given? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2 | §2 |
| P-3 | Same samples, numbers and wording in abstract, text, figures, conclusion? | C-CONSISTENCY 1 | whole paper |
| P-4 | Do quoted numbers and equations recompute? | C-CONSISTENCY 2 | Eqs. 1–3, Figs. 2, 3, 5 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–5 |
| P-6 | Do separately labelled panels show different data? | C-CONSISTENCY 4 | Figs. 2–5 |
| P-7 | Is there a comparison in which the effect is absent? | C-CONTROLS 1 | E1, unencapsulated devices |
| P-8 | Randomisation or blinding of assignment and selection? | C-CONTROLS 2 | chips, device selection |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | mobility, hysteresis, VDirac |
| P-10 | Is there more than one kind of measurement per headline claim? | C-EVIDENCE 2 | headline claims |
| P-11 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, §4 |
| P-12 | Are values beyond established limits? | C-EVIDENCE 4 | mobility, VDirac |
| P-13 | Is every processing step stated? | C-PROCESSING 1 | TLM, VDirac, hysteresis |
| P-14 | Are raw data available for headline results? | C-PROCESSING 2 | Figs. 2, 3, 5 |
| P-15 | Do results survive other processing choices? | C-PROCESSING 3 | acceptance cuts, n = 1e12 cm-2 |
| P-16 | Is the independent unit of replication stated? | C-STATISTICS 1 | chips, devices, TLM sets |
| P-17 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | comparisons E1–E3 |
| P-18 | Are exclusions and representative choices disclosed? | C-STATISTICS 3 | acceptance criteria, Figs. 3a, 4 |
| P-19 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 2, 3, 5 |
| P-20 | Do derived quantities carry uncertainty? | C-UNCERTAINTY 1, 2 | mobility |
| P-21 | Are instruments and capacitance calibrations described? | C-UNCERTAINTY 3 | CV, SEM offsets |
| P-22 | Are sweep rate, range, direction and ambient stated for hysteresis? | ad hoc; benchmark Wang et al., ACS Nano 4, 7221 (2010), doi:10.1021/nn101950n | Fig. 3 |
| P-23 | Is the gate capacitance measured for each condition and reported? | ad hoc; benchmark Murros et al., ACS Nano (2026), doi:10.1021/acsnano.6c03282 | mobility |
| P-24 | Is residual carrier density or distance from the Dirac point handled in mobility extraction? | ad hoc; benchmark Gosling et al., Commun. Phys. 4, 30 (2021), doi:10.1038/s42005-021-00518-2 | mobility at 1e12 cm-2 |
| P-25 | Is device yield per process condition reported? | ad hoc; benchmark Murros et al. (2026), as P-23 | acceptance criteria |

C-EVIDENCE 1 (tier-3 claims) is dropped: the paper has none. Techniques: GFET transfer and hysteresis measurement (P-22), gated TLM with CV (P-23, P-24), device-statistics comparison (P-25).

## Part B: Reference triage

All 26 references have DOIs; all 26 records match (verify_citations.py, this run); no notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 25 | Platform and process flow | §2 | matches | high |
| 26 | Basis of the Drude extraction and its limit | §2 | matches | high |
| 21 | Seeding can degrade performance; mechanism; uniformity | §1, §3 | matches | high |
| 23 | Uniformity from seeding | §3 | matches | medium |
| 19, 20 | Nucleation on pristine graphene | §1 | matches | medium |
| 17, 18, 19 | hBN record mobility; ALD compatibility | §1 | matches | medium |
| 15 | Hysteresis reduction by encapsulation | §1 | matches | medium |
| 13, 14, 16 | Doping and hysteresis reduction by ALD passivation | §1 | matches | medium |

Background, low priority: 1–12, 22, 24 (all records match).

Incomplete or placeholder citations: none. Numbering appears off for the hBN sentence (17–19 are an ALD review, a 2D-materials integration review and a seeding review). No uncited work is named as missing.
