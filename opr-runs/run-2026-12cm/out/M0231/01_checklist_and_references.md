# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques with ad hoc items: physical-reservoir benchmarking (memory, NARMA2, classification), time-resolved PL fitting, surrogate modelling.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties and replication? | C-UNCERTAINTY, C-STATISTICS | Figs. 2F, 4, 5 |
| P-3 | Is there a control where the sample's history effect is absent, for every benchmark? | C-CONTROLS | Figs. 2F, 4, 5 |
| P-4 | Are exclusions and selections (trimming, best-of-grid) disclosed wherever the result is quoted? | C-STATISTICS, C-PROCESSING | Fig. 4, abstract |
| P-5 | Do text, captions, figures and methods agree? | C-CONSISTENCY | whole paper |
| P-6 | Are conclusions no stronger than the results? | C-EVIDENCE | abstract, conclusions |
| P-7 | Is each processing step stated? | C-PROCESSING | §4 |
| P-8 | Is each reservoir benchmark compared with the same linear readout acting on the input (with matched lags / feature count) without the physical system? | ad hoc; benchmark: Nishioka et al., Sci. Adv. 8, eade1156 (2022) report NARMA2 against other reservoirs; baseline logic itself is unverified judgement | Figs. 4, 5 |
| P-9 | Is a comparison of temporal range made on the same operational definition (task performance range vs. detectable dynamics)? | ad hoc; benchmark: Nishioka et al., ACS Nano 19, 36896 (2025) define operating range by task performance | abstract, §1 |
| P-10 | Are TRPL lifetimes fitted with fit uncertainties, parameter correlations and stated excitation conditions? | ad hoc; unverified judgement | Fig. 6 |

Dropped core items: randomisation/blinding (not applicable); duplicate-image check found nothing.

## Part B: Reference triage
| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 24 Nishioka 2025 ACS Nano | comparison for range claim | §1 | matches | none seen | high |
| 10 Huang 2025 InfoMat | comparison for range claim | §1 | matches | none seen | high |
| 12 Nishioka 2022 Sci. Adv. | NARMA2 benchmark | §2.4 | matches | none seen | high |
| 13 Shibata 2023 Sci. Rep. | NARMA2 benchmark | §2.4 | matches | none seen | medium |
| 44 Kan 2022 Adv. Sci. | NARMA2 benchmark | §2.4 | matches | none seen | medium |
| 18 Marunchenko 2024 ACS Energy Lett. | basis: history-dependent PL | §1, §2 | matches | none seen | medium |
| 21 Kumar 2025 ACS Energy Lett. | prior memlumor classification | §1 | matches | none seen | medium |
| 23 Kollenz 2026 Adv. Mater. | prior perovskite opto-ionic reservoir | §1 | matches | none seen | medium |
| 41 Chen 2016 KDD | method | §2.3 | matches | none seen | low |

Background, low priority, record not checked (no identifier in the list): refs 1-9, 11, 14-17, 19, 20, 22, 25-40, 42, 43, 45. Ref 41 is the only entry with a DOI. The reference list entries have no titles.

No placeholder citations were found. Fig. 3 caption and text cite panels that do not exist (3I).
