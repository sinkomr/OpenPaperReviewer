# Checklist and reference triage

## A. Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available in a usable form? | C-AVAILABILITY | Data availability, Supplement |
| P-2 | Do reported quantities carry uncertainties that include model and analysis choices? | C-UNCERTAINTY | Lφ, Lso, p, α, τ |
| P-3 | Is instrument calibration described (field angle, lock-in)? | C-UNCERTAINTY | Methods, Fig. 4 |
| P-4 | Is each headline effect compared with a case where it should be absent? | C-CONTROLS | WL, gate, capping |
| P-5 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | capping, e-e, DP, SOC |
| P-6 | Is each processing step described (symmetrization, referencing, fitting)? | C-PROCESSING | Figs. 3, 5 |
| P-7 | Do fitted results survive reasonable changes of fit window and reference field? | C-PROCESSING | Figs. 3, 5 |
| P-8 | Is the evidence proportional to each claim, with independent lines of support? | C-EVIDENCE | headline claims |
| P-9 | Do conclusions match results in scope and strength? | C-EVIDENCE | Abstract, Sec. IV |
| P-10 | Do samples and values agree across text, figures and equations? | C-CONSISTENCY | all |
| P-11 | Can derived numbers be recomputed from the paper's inputs? | C-CONSISTENCY | τ, D, Lφ(σ), p |
| P-12 | Do figures show what the text says, with defined axes? | C-CONSISTENCY | Figs. 2–5 |
| P-13 | Is the number of devices stated? | C-STATISTICS | all |
| P-14 | Are analysis choices (window, reference, prefactor) disclosed? | C-STATISTICS | Eq. (3) |
| P-15 | Does the fitted WL/SOC model reproduce the sign and shape of the data down to B = 0? (benchmark C-003) | ad hoc: magnetotransport | Figs. 3, 5 |
| P-16 | Is the dephasing law tested in its validity range (σh/e² ≫ 1) and against the right σ dependence? (benchmark C-002, C-012) | ad hoc: dephasing analysis | Eq. (8), Fig. 5(d) |
| P-17 | Is the spin-orbit strength inferred from Lso (or Bso), not from τso alone, with DP tested at fixed α and kF? (benchmark C-003) | ad hoc: spin-orbit analysis | Sec. III, Fig. 5 |
| P-18 | Is the low-temperature Hall slope corrected or checked for electron-electron interaction corrections? (benchmark C-001) | ad hoc: Hall analysis | Fig. 2 |

Ad hoc items were written for: weak-localization fitting, dephasing analysis, spin-orbit analysis, Hall analysis. Techniques used: hMBE growth, XRD, Hall measurement, magnetoconductance with rotation, top gating. No core card was dropped; none of the clinical-style items (blinding, randomization) is relevant within C-CONTROLS.

## B. Reference triage

Record checks used `verify_citations.py` (DOI lookup). Reference 15 (Iordanskii et al., JETP Lett. 60, 206) has no DOI and was not checked.

| Ref | Role | Cited for | Record | Notices | Priority |
|---|---|---|---|---|---|
| 26 | basis of Eq. (8) | AAK expression | matches | none found | high |
| 24 | support for e-e and DP inferences | Sec. III | matches | none found | high |
| 20 | basis of ILP form and DP rate | Eqs. (4), (9) | matches | none found | high (paywalled) |
| 13 | prior WL in SrSnO3 | Intro | matches | none found | high (bears on e-e, Hall) |
| 23 | support for gate-dependent dephasing | Sec. III | matches | none found | medium |
| 19 | dielectric-induced modulation doping | Sec. III | matches | none found | medium |
| 9 | screening and mobility; transport regime | Intro, Sec. III | matches | publisher correction (doi:10.1038/s42005-022-00868-5), notation only | medium |
| 12, 14 | prior WL in SrSnO3 | Intro | matches | none found | medium |
| 6, 7, 8 | source of numbers | Intro | matches | none found | low |
| 18 | surface-roughness scattering | Sec. III | matches | none found | low |

Background, low priority, records matching: 1, 2, 3, 4, 5, 10, 11, 16, 17, 21, 22, 25. No notices other than on ref. 9.

Incomplete citations: none. Relevant uncited work: none named beyond the above (reference 13 already contains the Hall-coefficient analysis that bears on the freeze-out statement).
