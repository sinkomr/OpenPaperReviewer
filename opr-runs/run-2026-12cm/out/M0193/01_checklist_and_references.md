# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: Hahn-echo and CPMG coherence measurements on optically read spin ensembles; all-optical T1; AFM thickness; gCCE simulation. Ad hoc items were written for the pulsed spin measurements, the flake-thickness comparison and the gCCE simulation.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and simulation inputs available, and is the cited supplementary material supplied? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted values carry uncertainties that agree with the data and are carried into derived values? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Is there a control or comparison that separates thickness from other flake-to-flake differences? | C-CONTROLS | Fig. 3 |
| P-4 | Are fit functions, exponents, normalization and selection stated? | C-PROCESSING | Figs. 3, 4 |
| P-5 | Is the evidence in proportion to each headline claim, including the regime (sequence, field) it was shown in? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree across text, figures and the authors' cited data? | C-CONSISTENCY | pp. 2–5 |
| P-7 | How many flakes, spots and crystals were measured, and what is the flake-to-flake spread? | C-STATISTICS | Figs. 3, 4 |
| P-8 | Is T2 defined with a stated decay law, and is the lifetime (T1) contribution considered? Benchmark: Bar-Gill et al., arXiv:1211.7094 (T2 saturation relative to T1 under decoupling). | ad hoc | Figs. 3, 4; Eq. (1) |
| P-9 | Under CPMG, is the finite π-pulse duration accounted for in the time axis? Benchmark: unverified judgement. | ad hoc | Fig. 4 |
| P-10 | Is the nuclear-bath rate used in the subtraction appropriate to the isotope composition and field, and is the result's sensitivity to it shown? Benchmark: Tárkányi and Ivády, arXiv:2505.03292. | ad hoc | p. 4 |
| P-11 | Is flake thickness established well enough for the comparison, for every flake? Benchmark: Durand et al., arXiv:2304.12071. | ad hoc | pp. 2–3 |
| P-12 | Is the simulation specified (bath size, averaging, convergence, defect positions in the slab)? Benchmark: Tárkányi and Ivády, arXiv:2505.03292. | ad hoc | Fig. 3d |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 46 of the 47 entries (identifiers from the PDF's links). 45 match; [13] differs in year only (record 2025, cited 2026 volume); no notices were reported. [47] was not checked. [19] is the same article as [11].

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] Durand 2023 | T1 reduction in few-layer flakes; optical robustness | pp. 1, 5 | matches | high |
| [37] Lacaze 2026 | irradiation method; defect origin of faster decoherence; same crystals' dose series | pp. 2, 4 | matches | high |
| [28] Tárkányi, Ivády | Γ2,n value; boron-layer argument; high-field prediction | pp. 2–5 | matches | high |
| [25] Haykal 2022 | electron-spin decoherence channel | pp. 2, 4 | matches | medium |
| [29] Lee et al. | high-field prediction | pp. 1, 5 | matches | low |
| [45] Florez, Suárez Morell | monolayer limit | p. 4 | matches | medium |
| [26] Gong 2023, [27] Rizzato 2023 | prior bulk coherence; differential detection | pp. 1, 3 | match | medium |
| [31] Clua-Provost 2023 | linewidth, isotope | pp. 2 | matches | medium |
| [34] Romach 2015 | surface noise in diamond | pp. 1–2 | matches | medium |
| [40] Dean 2010 | hBN surface quality | p. 3 | matches | low |

Background, low priority: [1]–[17], [19]–[24], [30], [32], [33], [35], [36], [38], [39], [41]–[44], [46], [47]; [13] year differs as above.

Incomplete citations: none. Uncited work the reader would expect: none identified.
