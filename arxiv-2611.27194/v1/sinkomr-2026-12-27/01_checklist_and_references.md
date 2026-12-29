# Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Dropped: blinding/randomization (C-CONTROLS 2), image-manipulation-specific items beyond processing disclosure.

Techniques: temperature-controlled uniaxial tension; digital image correlation (DIC); Landau–de Gennes/neo-classical constitutive modelling; gradient-regularized one-dimensional model. Ad hoc items written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis fully described? | C-AVAILABILITY | whole paper |
| P-2 | Are samples, values and units consistent everywhere? | C-CONSISTENCY | Figs. 1–4 |
| P-3 | Do derived numbers follow from their inputs? | C-CONSISTENCY | Eqs. 4, 7–9 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | 120 °C, PET control |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | recovery, T trends |
| P-7 | Is evidence proportionate and are conclusions no stronger than results? | C-EVIDENCE | abstract, summary |
| P-8 | Is each processing step described? | C-PROCESSING | DIC, equal-area, fits |
| P-9 | Do features survive other processing choices; is raw data shown? | C-PROCESSING | widths, D̂eff |
| P-10 | Is the unit of replication and n stated? | C-STATISTICS | plateaus, widths |
| P-11 | Are uncertainties given and propagated? | C-UNCERTAINTY | D̂, Ŵ, Tc, ε_res |
| P-12 | Are force, temperature and length calibrations described? | C-UNCERTAINTY | tests |
| P-13 | Is the loading rate stated and rate dependence (viscoelasticity) tested? Benchmark: Martin Linares et al. 2020 [C-004]; Wei et al. 2023 [C-005] | ad hoc (tension) | P_L, P_U, ε_res |
| P-14 | Are DIC subset, step and spatial resolution given relative to interface width? Benchmark: iDICs Good Practices Guide [C-010], not opened: unverified judgement | ad hoc (DIC) | Figs. 2, 4a |
| P-15 | Is director reorientation measured where it is invoked as mechanism? Benchmark: Higaki et al. 2013 [C-001] | ad hoc (constitutive) | Appendix A |
| P-16 | Is a fitted gradient coefficient tested on data not used to fit it? (unverified judgement, logic) | ad hoc (gradient model) | Figs. 4a, 4b |

## Part B: Reference triage

Record check run on 2026-12-27 with verify_citations.py; no notices reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [8] Kang et al. 2025 | basis of constitutive model | p.1 (in list 6–10) | matches | high |
| [12] Ohzono et al. 2021 | prior-work statement on necking recovery | p.1 | matches | medium |
| [11] He et al. 2020 | prior report of neck recovery | p.1 | matches | medium |
| [6] Higaki et al. 2013 | prior necking work | p.1 | matches | medium |
| [1] Haward & Thackray 1968 | glassy-polymer permanent deformation | p.1 | matches | medium |
| [2] Audoly & Hutchinson 2016; [14] Yu & Fu 2025 | theoretical basis of gradient model | p.3 | match | medium |
| [4] Giudici & Biggins 2020 | localization theory | p.1 | matches | low |

Background, low priority: [3], [5], [7], [9], [10], [15]–[23]. Records of [3], [9] match; [7] was checked by title against Crossref/OpenAlex (volume 6, article 8 agree); [5], [10] not checked (no identifier in the paper); [15]–[23] are cited only for the supplementary material and were not checked.

Incomplete citations: none in the text.

Relevant work not cited: rate-dependence studies of LCEs stretched off-director [C-004, C-005], which a reader would expect because the paper interprets temperature-dependent hysteresis.
