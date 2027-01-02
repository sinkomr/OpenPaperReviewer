# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: optical-trap position tracking with finite-difference velocity; conditional sub-sampling of an equilibrium record; hydrodynamic (Basset) Langevin theory. Ad hoc items were written for all three. No core card was dropped (C-CONTROLS item 2, blinding, is kept and answered as a matter of disclosure).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available, with an identifier? | C-AVAILABILITY 1 | Data availability |
| P-2 | Is the analysis code available or fully described? | C-AVAILABILITY 2 | Sec. III, App. D |
| P-3 | Does each reported quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | Figs 3-5, fit values |
| P-4 | Are calibration uncertainties carried into the theory curves? | C-UNCERTAINTY 2 | Figs 3-5 |
| P-5 | Is the calibration described? | C-UNCERTAINTY 3 | Sec. III, [41] |
| P-6 | Is there a case in which the effect should be absent, shown absent? | C-CONTROLS 1 | Fig. 3 |
| P-7 | Were analysis choices protected from expectation? | C-CONTROLS 2 | Sec. III |
| P-8 | Are ordinary alternatives tested? | C-CONTROLS 3 | Figs 3-5 |
| P-9 | Is every processing step described? | C-PROCESSING 1 | Sec. III |
| P-10 | Are unprocessed data available? | C-PROCESSING 2 | [70] |
| P-11 | Do features survive other processing choices? | C-PROCESSING 3 | selection window, stencil |
| P-12 | Is the evidence proportionate to each claim? | C-EVIDENCE 1 | all |
| P-13 | Is there a second independent line of evidence? | C-EVIDENCE 2 | Sec. III |
| P-14 | Does each conclusion match a result? | C-EVIDENCE 3 | Abstract, Sec. IV |
| P-15 | Does any value exceed an established limit? | C-EVIDENCE 4 | Figs 3-5 |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-17 | Can quoted numbers and formulas be recomputed? | C-CONSISTENCY 2 | equations |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs 2-7 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs 3-5 |
| P-20 | Is the number of independent units stated? | C-STATISTICS 1 | Sec. III |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Figs 3-5 |
| P-22 | Are selection and exclusion rules disclosed? | C-STATISTICS 3 | Sec. III |
| P-23 | Does the scatter fit the error bars? | C-STATISTICS 4 | Figs 3-5 |
| P-24 | Is the finite-difference stencil stated and its effect on conditioning at short lags accounted for? | ad hoc (velocity estimation); benchmark [41] | Figs 3-5 |
| P-25 | Is detector noise in the velocity estimate accounted for in the conditional theory? | ad hoc (tracking); benchmark [41] | Sec. III |
| P-26 | Are errors on time-correlated sub-samples estimated so that correlation is respected? | ad hoc (sub-sampling); benchmark [41] (effective-sample treatment) | Figs 3-5 |
| P-27 | Does the trapped hydrodynamic theory used match the established solution? | ad hoc (theory); benchmark Huang et al. preprint, arXiv:1003.1980, which reports fitting Clercx-Schram theory to trapped-particle data (formulas not printed there) | Sec. III, App. C |

## Part B: Reference triage

Records were checked with verify_citations.py on 2026-12-26 for references with identifiers; DOIs were taken from the reviewer's knowledge or Crossref where the paper prints none.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [41] Boynewicz et al. (2026) | data, calibration, basis of method, source of Eq. 25 | Secs II-IV | matches arXiv:2508.05031 by authors; title there reads "Super-ballistic Brownian Motion", not "dynamics"; no identifier printed | none found | high |
| [42] Muruga et al. | theoretical motivation, comparison | Secs I, II, IV | matches | none found | high |
| [71] Clercx and Schram | theoretical basis of App. C | App. C | matches | none found | high |
| [6] Kubo | FDT basis | Sec. II | matches | none found | medium |
| [56] London | thermal-velocity function | Sec. II | matches (10.1063/1.433965) | none found | medium |
| [43], [44] Leighton and Lynn | information framing | Secs I, II | matches | none found | medium |
| [68] Flyvbjerg and Petersen | error bars | Figs 4-5 | matches | none found | medium |
| [62] Boynewicz et al. | kernel form, sub-sampling | Secs III, IV | matches | none found | low |
| [70] Dryad data | data | Data availability | DOI resolves at doi.org (302); no registry record returned by the script and the Dryad host is blocked here | not checked | medium |

Background, low priority: [1]-[5], [7]-[40], [45]-[55], [57]-[61], [63]-[67], [69]. Records of [29], [33], [45], [47], [57], [61], [67] were checked and match; the others were not checked.

Incomplete citations: [41] has no identifier. No placeholder citations found. "The validity of the theory has been well tested experimentally" (p. 5) carries no citation; arXiv:1003.1980 (Huang et al.) is an example of such a test.
