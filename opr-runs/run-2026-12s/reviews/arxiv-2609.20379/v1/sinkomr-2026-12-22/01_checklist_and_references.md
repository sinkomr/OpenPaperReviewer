# Checklist and references

Techniques: TDTR (point and mapping; ad hoc items written), TEM/EDS, SEM area analysis, effective-medium fitting (ad hoc item), empirical fitting, FEA. Core cards: all seven apply. Dropped: controls item on blinding/randomization (not meaningful here).

## Checklist
| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or reproducible? | C-AVAILABILITY | whole |
| P-2 | Do κ values carry uncertainties, propagated to derived quantities and models? | C-UNCERTAINTY | Figs 6, 8, 9 |
| P-3 | Is calibration described (spot size, C, transducer)? | C-UNCERTAINTY | Sec. II |
| P-4 | Are there control comparisons and are alternatives tested by measurement? | C-CONTROLS | Sec. III |
| P-5 | Are processing and fitting steps described and robust? | C-PROCESSING | Figs 5, 9, 10, 11 |
| P-6 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, Sec. V |
| P-7 | Do values exceed physical bounds? | C-EVIDENCE | Figs 8b, 9 |
| P-8 | Do text, figures and model agree, and are numbers recomputable? | C-CONSISTENCY | Figs 9-11 |
| P-9 | Are sample number and replication stated? | C-STATISTICS | Sec. II, III |
| P-10 | Is the volumetric heat capacity of the porous dielectric measured or justified, given κ scales as about 1/C for a low-κ layer? | ad hoc, [C-010] | Fig. 5 |
| P-11 | Is the modulation frequency and resulting thermal penetration depth stated? | ad hoc, [C-010] | Sec. II |
| P-12 | Is sensitivity to all input parameters (C, transducer, spot) shown with error propagation? | ad hoc, [C-010] | Fig. 6d |
| P-13 | Is the effective-medium geometry stated and the number of free parameters less than the data? | ad hoc, [C-002] | Fig. 8 |

## References
| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Woon (C-011) | background | Sec. I | matches (DOI 10.1038/s44287-025-00196-0) | none seen | low |
| [2] Nan (C-002) | theoretical basis of EMT | Sec. I | matches | none seen | high |
| [3] Cahill (C-001) | basis of TDTR analysis | Sec. II | matches | none seen | medium |
| [4] Zhan 2022 (C-003) | support for TBR attribution | Sec. III | matches | none seen | high |
| [5] Zhan 2020 (C-004) | support for TBR attribution | Sec. III | matches | none seen | high |
| [6] He, EDTM 2026 (C-005) | support for TBR attribution | Sec. III | matches | none seen | high |
| [7] Wang (C-006) | comparison: wire κ | Sec. III | matches (10.1063/5.0206103) | none seen | medium |
| [8] Huang, IEDM 2025 (C-007) | TBR comparison; novelty table | Fig. 8d, 13 | matches by title search (authors, venue) | none seen | high |
| [9] Vermeersch (C-008) | support for FEA trend | Sec. IV | matches by title search | none seen | medium |

Background, low priority, not checked (no identifier printed): [10] Chou IEDM 2025, [11] Wang IEDM 2024, [12] Mishra VLSI 2024 (used only in Fig. 13).

Incomplete citations: none; the reference entries carry no titles.
Relevant work not cited: Shen et al., arXiv:2508.07740 [C-009], cross-plane BEOL layer measurements with a time-resolved optical method and a simulation concluding that the dielectric limits κ; a reader would expect it as an alternative reading of the low κ.
