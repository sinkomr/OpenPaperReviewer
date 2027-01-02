# Phase 1: checklist and reference triage

## A. Checklist

Techniques: bright-field time-lapse outline analysis; cell-area growth measurement; focal-series 3D reconstruction; growth-elasticity (FvK) stability analysis; critical-exponent fitting. Ad hoc items were written for the last three. All seven core cards apply.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p.5 |
| P-2 | Do derived quantities carry complete, propagated uncertainties? | C-UNCERTAINTY | p.2–4 |
| P-3 | Is there a control in which buckling or mismatch should be absent; are pipette, oil and flagella excluded? | C-CONTROLS | SM I A |
| P-4 | Are thresholding, fitting windows and onset fitting described and robust? | C-PROCESSING | SM I B, C |
| P-5 | Does each conclusion match a result, with independent lines of evidence? | C-EVIDENCE | abstract, discussion |
| P-6 | Do quoted values agree with the figures, and can they be recomputed? | C-CONSISTENCY | all |
| P-7 | Sample size, unit of replication, selection and exclusion of colonies | C-STATISTICS | SM I |
| P-8 | Is the growth-strain reference state the same in model and data, and is the result insensitive to it? | ad hoc (growth-elasticity); benchmark: Rodriguez et al. 1994, doi:10.1016/0021-9290(94)90021-3 (growth defined relative to a stress-free reference); benchmark not opened, so this is unverified judgement | p.2 |
| P-9 | How sensitive are thresholds to the assumed λ, ν and geometry? | ad hoc (stability analysis); own recomputation, unverified judgement | p.3 |
| P-10 | Is the exponent fitted in the near-onset window where the asymptotic law applies, with the onset location's covariance? | ad hoc (critical-exponent fitting); unverified judgement | p.2 |
| P-11 | Are focal-depth heights corrected for refractive-index mismatch? | ad hoc (3D reconstruction); benchmark: Hell et al. 1993, doi:10.1111/j.1365-2818.1993.tb03315.x | SM I D |

## B. Reference triage

Record check: `verify_citations.py` on 25 references with DOIs; 24 match.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [6] Dervaux & Ben Amar 2008 | theoretical basis | p.1, 3, SM II A | matches | none | high |
| [29] Zenodo dataset | data for all results | p.5 | not found | — | high |
| [21] Harper 1912 | prior observation; quotation | p.2, 4 | matches | none | medium |
| [25] Memet et al. 2018 | support for effective-thickness idea | p.4 | matches | none | medium |
| [27] Kubo et al. 2009 | comparison (Chlamydomonas) | p.4 | matches | none | medium |
| [28] Ueki & Nishii 2009 | comparison (Volvox) | p.4 | matches | none | medium |
| [17] Höhn et al. 2015 | background on separating growth and rearrangement | p.1 | matches | none | low |
| [20] De Maleprade et al. 2020 | background (Gonium) | p.1 | matches | none | low |
| [26] Cohen et al. 2026 | future theory | p.4 | matches | none | low |

Background, low priority: [1]–[5], [7]–[16], [18], [19], [22]–[24]. [1], [2], [24] have no DOI and were not checked. [23] is the paper's own supplement, with a placeholder URL (10.1103/XXX). [10] Mora & Boudaoud carries a correction notice (doi:10.1140/epje/s10189-025-00524-0); no claim leans on it.

Incomplete citations: [23] placeholder URL.

Relevant work not cited: Pezzulla et al., "Morphing of geometric composites via residual swelling", Soft Matter 11, 5812 (2015), doi:10.1039/C5SM00863H: a disk bonded to an annulus, with the annulus swelling, bends into a saddle; a reader would expect it next to the two-region model.
