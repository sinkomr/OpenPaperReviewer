# Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth, XRD/RHEED, SQUID magnetometry, time-resolved reflectivity, membrane release and rippling. Ad hoc items are written for SQUID, TR-R and rippling.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available, with where and in what form? | C-AVAILABILITY 1 | all |
| P-2 | Is the analysis described well enough to redo (fit, derivative)? | C-AVAILABILITY 2 | Figs. 2, 3 |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY 1–2 | Figs. 2, 3; lattice constants |
| P-4 | Is each instrument's calibration described? | C-UNCERTAINTY 3 | XRD, SQUID, TR-R |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS 1 | TR-R, rippling |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | SDW, rippling |
| P-7 | Is every processing step described and robust? | C-PROCESSING 1–3 | derivative, background, fit |
| P-8 | Is evidence in proportion for tier-3 claims, with independent lines? | C-EVIDENCE 1–2 | SDW, control, platform |
| P-9 | Do conclusions match specific results? | C-EVIDENCE 3 | abstract, Sec. III |
| P-10 | Are any values beyond what the material allows, without comment? | C-EVIDENCE 4 | Fig. 3 |
| P-11 | Are samples and values consistent everywhere? | C-CONSISTENCY 1–2 | all |
| P-12 | Do figures show what the text says, with units and comparable scales? | C-CONSISTENCY 3–4 | Fig. 2 |
| P-13 | Sample count, replication, scatter | C-STATISTICS 1, 4 | all |
| P-14 | Are substrate, holder and contaminant contributions and magnet remanent field controlled in thin-film SQUID data? | ad hoc (benchmark C-012) | Figs. 2, 3 |
| P-15 | Is a density-wave bottleneck shown by a dense temperature dependence near the transition, with a model such as Rothwarf–Taylor? | ad hoc (benchmark C-005) | Fig. 2(a) |
| P-16 | Is pump-induced heating small or corrected, with stated fluence dependence? | ad hoc (benchmark C-005, which used about 1 μJ/cm²) | TR-R |
| P-17 | Is the reflectivity transient separated from the substrate response? | ad hoc (unverified judgement) | TR-R |
| P-18 | Is the imposed ripple strain characterized? | ad hoc (benchmark C-008) | Fig. 2(c) |

Core items on randomization/blinding (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2–3) were dropped as not applicable to these measurements.

## Part B: Reference triage

Record checks by `verify_citations.py` (DOI lookup). No notices were reported.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| [1] Cooley 2020 | basis for the bulk magnetic sequence, bulk lattice constants | Secs. I, II | matches | high |
| [2] Fecher 2025 | support for competing-state landscape | Sec. I | matches | medium |
| [3] Srivastava 2020 | skyrmions in P3m1 | Sec. I | matches | medium |
| [4] Du 2021 | membranes allow strain | Sec. I | lookup rate-limited (HTTP 429) in Phase 1; matched in Phase 7 (C-013; funding-only author correction) | low |
| [5] Du 2023 | same | Sec. I | matches | low |
| [6] LaDuca 2024 | growth method | Secs. I, II, V | matches | medium |
| [7] Ibarra 2022 | prior film: canted state, anomaly | Secs. I, II | matches | high |
| [8] Kiraly 2015 | graphene/Ge substrate | Sec. II | matches | low |
| [9] Chia 2006 | bottleneck at density-wave gap | Sec. II | matches | high |
| [10] Meng 2024 | same | Sec. II | matches | medium |
| [11] Pogrebna 2014 | same | Sec. II | matches | medium |

No placeholder citations. Uncited work: none required beyond what is listed; the Mn5Ge3 literature (C-011) is brought in by this review for an unexplained feature.
