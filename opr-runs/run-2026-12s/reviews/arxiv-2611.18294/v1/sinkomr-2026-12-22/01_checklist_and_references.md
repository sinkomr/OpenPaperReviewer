# Checklist and reference triage

Techniques: second-harmonic lock-in transport (ad hoc items written), scaling analysis (ad hoc), resistivity, XRD (orientation only).

## Part A: Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat (dimensions, amplitude convention)? | C-AVAILABILITY / C-PROCESSING | SI Note 2 |
| P-3 | Do headline quantities carry uncertainties, propagated? | C-UNCERTAINTY | ratios, responsivity |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 2-3 |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS | artefacts |
| P-6 | Does more than one independent line support each headline claim? | C-EVIDENCE | NLHE |
| P-7 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Are values beyond established benchmarks accounted for? | C-EVIDENCE | responsivity |
| P-9 | Same value for a quantity everywhere? | C-CONSISTENCY | figures, table |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | chi, fits, ratios |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-12 | Do separate measurements show separate data? | C-CONSISTENCY | S3, S4 |
| P-13 | Number of independent samples and thermal cycles stated? | C-STATISTICS | all |
| P-14 | Is the harmonic voltage checked for phase and for sign under current/probe reversal? | ad hoc; benchmark Ma 2019, Kang 2019 [C-011, C-012] | Figs. 2-3 |
| P-15 | Is thermoelectric (Joule-heating) 2-omega voltage excluded? | ad hoc; benchmark Seebeck data for EuTe4 [C-007] with S dT estimate | Figs. 2-3 |
| P-16 | Are contact resistance and nonlinearity characterised separately from the sample? | ad hoc; unverified judgement | SI Note 6 |
| P-17 | Does the scaling form match the scattering sources and stay at fixed carrier population? | ad hoc; benchmark Du 2019 [C-001] | Fig. 4(b) |
| P-18 | Is the fit constrained by points across the range, not by one? | ad hoc; unverified judgement | Fig. S6 |

Dropped core items: protection against expectation (blinding/randomisation), not applicable to a single-device transport study.

## Part B: Reference triage

Numbers are the main-text reference numbers. Records of the high-priority entries were confirmed by opening the work (record lookup is logged in Phase 7).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [12] Du 2019 | theoretical basis of scaling | p. 1, 4 | matches | high |
| [35] Wu 2019 (= SI [1]) | space group P21cn | SI Note 1 | matches | high |
| [36] Liu 2024 | room-temperature polar CDW (SHG) | p. 1 | matches | high |
| [37] Lv 2022 | gap, CDW above 400 K | p. 2, 4 | matches | high |
| [30] Min 2023 (BaMnSb2) | comparison | Table S1 | matches | high |
| [23] Lee 2026 (CdGeAs2) | comparison | Table S1 | matches | high |
| [41] Zhang 2023 | resistivity hysteresis | p. 2 | matches | medium |
| [42] Dong 2026 | theory of domain redistribution | p. 3 | matches | medium |
| [10], [11] Ma 2019, Kang 2019 | NLHE benchmarks | p. 1, 4 | matches | medium |
| [26] Wu 2025 | cited under "1T-TaS2" | p. 1 | title says 6R-TaS2 | medium |
| [16] Kumar 2021 | TaIrTe4 comparison | p. 4 | not opened | medium |
| [39], [40] | XRD on stacking | p. 3 | not opened | medium |

Other references ([1]-[9], [13]-[15], [17]-[22], [24]-[25], [27]-[29], [31]-[34], [38], [43]-[63]): background or comparison-table entries, low priority, records not checked.

Placeholder citations: none seen. Cosmetic: [15] (MoTe2) is in the list cited for "Ta(Nb)IrTe4 and Bi2Se3".

Relevant work not cited: thermoelectric measurements on EuTe4 showing a Seebeck coefficient above 500 uV/K with thermal hysteresis (Takahashi et al., arXiv:2508.16017) [C-007]; a reader would expect it where thermal artefacts are dismissed.
