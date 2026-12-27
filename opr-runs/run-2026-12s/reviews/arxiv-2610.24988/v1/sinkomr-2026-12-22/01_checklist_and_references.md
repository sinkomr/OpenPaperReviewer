# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: TDTR, PL quantification of NV, SIMS, Callaway modelling. Ad hoc items were written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 23 |
| P-2 | Do headline quantities carry stated uncertainties, propagated to derived ones? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is there a control for each attribution (sample differing only in colour centres)? | C-CONTROLS | Sec. Results |
| P-4 | Is every processing step described (PL baseline, TDTR fit, model fit)? | C-PROCESSING | Figs. 2-3 |
| P-5 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | Abstract |
| P-6 | Do text, figures and equations agree, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-7 | Are the number of samples and positions stated? | C-STATISTICS | all |
| P-8 | TDTR: are sensitivity, input parameters and error budget for high-κ diamond given? Benchmark: Jiang, Qian, Yang tutorial (arXiv full text, sensitivity and uncertainty sections) [C-013] | ad hoc | Fig. 3 |
| P-9 | PL: are excitation conditions, charge-state balance and a calibration standard given before a concentration ratio is quoted? Benchmark: Jarmola et al. used a known-concentration standard [C-006] | ad hoc | Fig. 2 |
| P-10 | SIMS: are standards, detection limits and 13C/12CH separation stated? (unverified judgement) | ad hoc | Fig. 2e |
| P-11 | Callaway: are fitted parameters, fit ranges and the baseline fit to reference samples shown? (unverified judgement) | ad hoc | p. 12 |
| P-12 | Defect models: is the vacancy scattering strength checked against independent data? Benchmark: irradiation study with calculated vacancy yield [C-003] | ad hoc | p. 14-18 |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs located in this run; no mismatch and no notice was found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [2] Inyushkin 2023 | prior experiment on N-related defects; Eq. 3 | p. 4, 13 | matches | high |
| [20] Katcho 2014 | theoretical basis of Models III, IV | p. 4, 14, 15 | matches | high |
| [22] Huang 2026 | B-doped SiC; Fig. 4b | p. 4, 20 | matches | medium |
| [21] Katre 2017 | theory motivation | p. 4 | matches | medium |
| [29] Jarmola 2015 | basis of PL linearity | p. 7 | matches | high |
| [30] Mrózek 2021 | PL linearity; cited for TDTR | p. 7, 10 | matches | medium |
| [12] Inyushkin 2021 | β_N, vacancy scattering | p. 13, 14 | matches | medium |
| [9] Wei 1993 | isotope data | p. 3, Fig. 4a | matches | medium |
| [44] Kaminskii 2016 | isotope data | Fig. 4a | matches | low |
| [5] Chen 2020, [3] Kang 2018, [50] Li 2026 | comparison values | p. 3, Fig. 4c | match | low |
| [40] Berman 1975 | γ = 1.1 | p. 13 | matches | low |
| [32] Jiang 2018 | TDTR penetration depth | p. 10 | matches | low |

Background, record not checked (no identifier printed): 1, 4, 6-8, 10, 11, 13-19, 23-28, 31, 33-39, 41-43, 45-49.

Incomplete citations: ref. 31 gives no venue; ref. 41 gives only title and year.

Relevant work not cited: Burgemeister and Ammerlaan, Phys. Rev. B 21, 2499 (1980), measured thermal resistance of electron-irradiated diamond, converted to a value per vacancy through a calculated vacancy yield, which bears directly on Models I-IV [C-003].
