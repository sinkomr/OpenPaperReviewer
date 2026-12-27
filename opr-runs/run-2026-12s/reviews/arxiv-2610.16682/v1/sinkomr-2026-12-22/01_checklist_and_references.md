# Phase 1: checklist and reference triage

## Checklist

Techniques: polarised REXS (items written), global Landau power-law fit (items written), powder neutron Rietveld refinement (items written), single-crystal neutron diffraction (none).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data and code available? | C-AVAILABILITY | all |
| P-2 | Can the analysis be repeated from the text? | C-AVAILABILITY | p.2-4 |
| P-3 | Same values everywhere in the paper? | C-CONSISTENCY | all |
| P-4 | Do derived numbers follow from the inputs? | C-CONSISTENCY | Figs. 2-4, S2 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-6 | Separate measurements show separate data? | C-CONSISTENCY | Figs. 2, 3, S1 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS | 2q1/2q2, Phase 4 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism, Phase 4 |
| P-9 | Independent lines of evidence per headline claim? | C-EVIDENCE | all |
| P-10 | Conclusions no stronger than results? | C-EVIDENCE | abstract, summary |
| P-11 | Are processing steps described? | C-PROCESSING | intensities |
| P-12 | Robust to analysis choices (fit window)? | C-PROCESSING | global fit |
| P-13 | Are independent units stated? | C-STATISTICS | crystals, runs |
| P-14 | Does scatter about the fit match the error bars? | C-STATISTICS | Figs. 2, 3 |
| P-15 | Are uncertainties given and propagated? | C-UNCERTAINTY | fit parameters, moments, T |
| P-16 | Is the thermometry calibrated or beam heating tested? | C-UNCERTAINTY | REXS |
| P-17 | Are sigma-sigma 2q peaks separated from second-order resonant magnetic scattering (energy or azimuth dependence)? | ad hoc (REXS); benchmark Hill and McMorrow 1996, unverified judgement | A-02 |
| P-18 | Is the fit range consistent with the use of a single exponent? | ad hoc (critical fit); benchmark Pelissetto and Vicari [55], unverified judgement | global fit |
| P-19 | Is a preferred magnetic model separated from simpler ones beyond R-factor noise? | ad hoc (Rietveld); unverified judgement | Fig. 4, S2 |

Dropped: blinding and randomisation parts of C-CONTROLS (do not apply to a diffraction temperature series); values beyond established limits (none found).

## Reference triage

| Ref | Role | Record check | Notices | Priority |
|---|---|---|---|---|
| [28] Yasui 2020 | prior STM charge modulations; mechanism | matches | none found | high |
| [35] Wood 2023 | ground-state model the interpretation rests on | matches | none found | high |
| [42] Paddison 2024 | Phase 4 three-irrep support; INS | matches | none found | high |
| [33] Gries 2025 | Phase 6, thermodynamic temperatures | matches | none found | medium |
| [38] Dong 2025 | resistivity bump, nesting | matches | none found | medium |
| [37] Eremeev 2023 | nesting | matches | none found | low |
| [43] Wood 2025 | no higher-order exchange in INS | matches | none found | low |
| [41] Bouaziz 2022 | no higher-order exchange in DFT | matches | none found | low |
| [30] Butler 2026 | temperature and field dependent CDW | matches | none found | low |
| [47] Hill and McMorrow 1996 | polarisation selection rules | matches | none found | medium |

Background, record checked and matching, no notice found: [22], [29], [31], [34], [55]. Other references ([1]-[21], [23]-[27], [32], [36], [39], [40], [44]-[46], [49]-[54], [56]-[58]): background, low, not checked (no DOI printed).

Record checks used verify_citations.py (Crossref/arXiv) on DOIs found by bibliographic search.

## Placeholders and omissions
- [48]: "[link to Supplemental]" placeholder.
- No uncited work is put forward.

## Citation ids used by the review

| Id | Source | Where read |
|---|---|---|
| C-001 | Yasui 2020 [28] | https://arxiv.org/abs/2011.00785 |
| C-002 | Wood 2023 [35] | https://arxiv.org/abs/2304.14896 |
| C-003 | Paddison 2024 [42] | https://arxiv.org/abs/2406.04524 |
| C-004 | Gries 2025 [33] | https://arxiv.org/abs/2502.13272 |
| C-005 | Dong 2025 [38] | https://arxiv.org/abs/2307.08000 |
| C-006 | Wood 2025 magnon analysis [43] | https://arxiv.org/abs/2501.01201 |
| C-007 | Bouaziz 2022 [41] | https://arxiv.org/abs/2204.01430 |
| C-009 | Hill and McMorrow 1996 [47] | DOI record only, 10.1107/S0108767395012670 |

C-008 is Pelissetto and Vicari 2002 [55], the benchmark of item P-18, confirmed as a record only (10.1016/s0370-1573(02)00219-3).
