# Checklist and reference triage

## Part A: Checklist

Techniques: dc subgap (multiple Andreev reflection) spectroscopy; thickness-disorder tunnelling model with order statistics; comparison with circuit-QED harmonic measurements. Ad hoc items are written for the first two.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated? | C-UNCERTAINTY | tau_e, Ne, fit parameters |
| P-3 | Are instruments, offsets and noise floor described? | C-UNCERTAINTY | I2 extraction |
| P-4 | Is there a control in which the effect should be absent (normal-metal electrode, magnetic field, temperature)? | C-CONTROLS | I2 |
| P-5 | Are ordinary alternatives tested (environmental resonances, leakage, noise floor, batch differences)? | C-CONTROLS | interpretation |
| P-6 | Is every step from I-V to tau_e described and robust to the window chosen? | C-PROCESSING | Figs. 2-3 |
| P-7 | Is the evidence in proportion to the mechanism claim; is there an independent line? | C-EVIDENCE | abstract |
| P-8 | Do conclusions match results? | C-EVIDENCE | abstract, p10-12 |
| P-9 | Do values agree across text, figures and tables, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-10 | Is sample size, exclusion and replication stated, and does the scatter fit? | C-STATISTICS | Fig. 3, fits |
| P-11 | Is the current read where theory gives I = tau x (normal step), and does the I-V follow the multiple-Andreev-reflection shape (threshold at Delta)? Benchmark: Cuevas et al., PRB 54, 7366 [C-001] | ad hoc | Fig. 2b |
| P-12 | Is excess subgap current in SIS junctions separated from other mechanisms? Benchmark: Greibe et al., PRL 106, 097001 [C-002] | ad hoc | I2 |
| P-13 | Is the fitted thickness distribution consistent with direct microscopy? Benchmark: Zeng et al. [C-006], Aref et al. [C-005] | ad hoc | Table 1 |
| P-14 | Is the model's predicted sample-to-sample spread compared with the data? Benchmark: unverified judgement (basic sampling statistics) | ad hoc | S5, Fig. S8 |
| P-15 | Is a claimed junction contribution to qubit harmonics compared in size with circuit measurements? Benchmark: Willsch et al. [C-003], Kim et al. [C-004] | ad hoc | p10 |

No core card was dropped. Randomization and blinding (in C-CONTROLS) do not apply to these transport measurements.

## Part B: Reference triage

Record checks by scripts/verify_citations.py on 2026-12-26.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [16] Willsch 2024 | comparison; transparency limit | p2, p10 | matches | publisher correction, doi:10.1038/s41567-024-02491-3 | high |
| [21] Kim 2025 | comparison; sole support for the alternative interpretation | p2, p6, p10 | matches | none | high |
| [27] Cuevas 1996 (with [17], [18], [23]-[26], [28]) | theory of I_n | p4 | matches | none | high |
| [23] Shumeiko 1997 | theory | p4 | matches | none | medium |
| [25] van der Post 1994 | precedent for the tau_e-Gn analysis | p7 | matches | none | medium |
| [43] Aref 2014 | normal thickness distribution | S4 | matches | none | medium |
| [36] Zeng 2015 | oxide thickness microscopy | p11 | matches (title check by hand: agrees) | none | medium |
| [32] Cyster 2021, [35] Zhu 2026 | thickness distribution forms | p11, S4 | matches | none | medium |
| [22] Refael 2004 | non-self-averaging concept | p3 | matches | none | low |
| [29] Räisänen 2025, [30] Simmons 1963 | tunnelling formula | p9 | matches | none | medium |

Background, low priority: [15], [19], [20], [31], [33], [34], [41] records match; [1]-[14], [37]-[40], [42], [44] have no identifier in the list and were not checked (except [15]).

Incomplete or placeholder citations: none found.

Relevant work not cited: Greibe et al., "Are 'pinholes' the cause of excess current in superconducting tunnel junctions?", PRL 106, 097001 (2011) [C-002]: it studies the same subgap current in Al/AlOx/Al junctions and finds it is not explained by high-transparency pinholes.
