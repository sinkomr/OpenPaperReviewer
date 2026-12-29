# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: C-CONTROLS 2 (blinding or randomisation; not meaningful for this device work), C-CONSISTENCY 2 reduced to unit and value recomputation.

Techniques with ad hoc items: superconducting thin-film transport; Hall-bar mobility; cross-sectional STEM/EDX; gate-tunable Josephson junction and SQUID.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis available for each main result? | C-AVAILABILITY | all |
| P-2 | Do values carry uncertainties? | C-UNCERTAINTY | Bc, Tc, µ, p, areas |
| P-3 | Are uncertainties and calibrations (temperature, field offset) given? | C-UNCERTAINTY | RTA temperature, magnet |
| P-4 | Is there a control for each effect? | C-CONTROLS | mobility after anneal, proximity |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | junctions, structure |
| P-6 | Is every processing step described and robust? | C-PROCESSING | Figs. 1, 3 |
| P-7 | Do abstract and conclusions match the results in scope? | C-EVIDENCE | abstract, Sec. V |
| P-8 | Same samples and values everywhere; figures show what text says? | C-CONSISTENCY | all |
| P-9 | How many independent devices? | C-STATISTICS | all |
| P-10 | Is the criterion for Bc and Tc stated (for example R = 0.5 Rn), and R(T) shown? | ad hoc; benchmark Li et al. [27] | Fig. 1 |
| P-11 | Are Bc and Tc measured on the film or wafer that carries the devices? | ad hoc; unverified judgement | Fig. 1 |
| P-12 | Is mobility compared with a reference device on the same wafer without the anneal, and is percolation density given? | ad hoc; benchmark Stehouwer et al. [22] | Fig. 2b |
| P-13 | Is the contact/QW interface imaged at a resolution and in enough places to show contact and well integrity? | ad hoc; benchmark Tosato et al. [4] | Fig. 2d, e |
| P-14 | Are gate voltages, switching-current criterion and field offsets given for junction and SQUID data? | ad hoc; unverified judgement | Fig. 3 |
| P-15 | Is the field resilience of the induced (not only the film) superconductivity measured? | ad hoc; benchmark Lakic et al. [6] | Fig. 3 |

## Part B: Reference triage

Record checks by `verify_citations.py`.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [4] Tosato 2023 | PtSiGe benchmark, fields, process | pp. 1–5 | matches | high |
| [6] Lakic 2025 | ~1 T PtSiGe nanoscale device | p. 2 | matches | high |
| [21] Fabris 2026 (arXiv) | comparison: grAl > 1 T, ~2 K | pp. 1, 5 | matches | high |
| [22] Stehouwer 2023 | growth temperature, mobility benchmark | p. 3 | matches | high |
| [26] Strohbeen 2024 | TaGe comparison | pp. 1, 5 | matches | medium |
| [27] Li 2026 | IrSiGe comparison, novelty | pp. 1, 4, 5 | matches | high |
| [30] Sammak 2019 | 22 nm QW mobility benchmark | p. 3 | matches | high |
| [28] Raub 1984 | Pt has no Tc | p. 2 | matches | medium |
| [29] Gubser 1973 | Ir Tc = 112.5 mK | p. 2 | matches | medium |
| [31] Morgan 1992 | Pt/Ir silicide diffusion direction | p. 4 | matches | medium |
| [32] Rahman 2005 | Pt prevents voids | p. 4 | matches | medium |
| [33] Fominov 2022 | Eq. 1 | p. 5 | matches | medium |
| [35] Zenodo dataset | data availability | p. 6 | found (doi:10.5281/zenodo.21808899; no DOI printed) | high |

Background, low priority: [1]–[3], [5], [7]–[20], [23]–[25], [34]. [11], [12], [14], [15], [17], [18], [25] not checked (no identifier looked up). [1] record year 2020, cited 2021. [16] is printed with no authors (record: Larsen et al.). [24]: the record lookup reports a correction notice (doi:10.1103/pc57-schm); it is cited only as background.

- **Placeholder or incomplete citations:** [16] (no authors); [35] (no DOI).
- **Relevant uncited work:** none named.
