# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MKID pulse detection and energy calibration (items written); dish-antenna optical coupling (written); profile-likelihood / optimum-interval limits (written); sub-GeV DM rate and overburden modelling (written).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p.25 |
| P-2 | Do headline quantities carry uncertainties and a described calibration, propagated to the limits? | C-UNCERTAINTY | p.6, p.15 |
| P-3 | Is there a control in which the signal is absent, and is the analysis protected against expectation? | C-CONTROLS | p.8 |
| P-4 | Are processing steps described and features robust to them? | C-PROCESSING | p.5, p.14 |
| P-5 | Is evidence proportionate to each headline claim? | C-EVIDENCE | abstract |
| P-6 | Do values agree between text, figures and equations, and recompute? | C-CONSISTENCY | all |
| P-7 | Are sample sizes, exclusion rules and scatter appropriate? | C-STATISTICS | p.8, p.17 |
| P-8 | Is the energy scale calibrated in situ, per channel, down to the analysis threshold? | ad hoc; benchmark [C-001] shows calibration practice for this array | p.6, p.15 |
| P-9 | Is the optical efficiency measured or simulated for the angular illumination used in the search? | ad hoc; benchmark [C-001] (its efficiency definition and geometry) | p.5–6 |
| P-10 | Are sensitivity band and power constraint reported following field conventions? | ad hoc; benchmark [C-014] | p.9, p.18 |
| P-11 | Are excluded cross sections checked against attenuation above the detector for the masses and mediators plotted? | ad hoc; benchmark [C-007] | p.10–11 |

No core card dropped. No user concerns (standard review).

## Part B: Reference triage

Records were checked with `verify_citations.py` (28 records sent; all resolved; mismatches only in year or first-author form, see below). Records with no identifier in the paper were not all checked.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [11] Day et al. 2024 | source of ηo, array design, calibration | p.3, 6, 16 | matches | none found | high |
| [10] QROCODILE | comparison for limits and threshold | p.2, 9, 11 | matches | none found | high |
| [36] XENON1T 2022 | comparison curve | Fig. 4 | matches | none found | high |
| [12] QUALIPHIDE 2023 | previous experiment | p.3 | matches | none found | high (bears on a novelty claim) |
| [43] Emken et al. | overburden limit | p.10, 11 | matches | none found | high |
| [42] Kavanagh | overburden limit | p.10, 11 | matches | none found | high |
| [15] Horns et al. | theoretical basis of rate | p.4 | matches | none found | medium |
| [45] Chang et al. | cited as previous DM limit | Fig. 5 | matches | none found | medium |
| [22]/[26] Dahal et al. | lenslets, FTS data | p.5, 15 | matches (same work listed twice) | none found | medium |
| [47] BREAD | axion projection parameters | p.10 | matches | none found | medium |
| [9] TESSERACT | threshold comparison | p.2 | first author differs from the arXiv record (arXiv 2503.03683 lists Chang first) | none found | medium |
| [20] Anthony-Petersen et al. | previous LEE reach | p.11 | matches | none found | low |
| [28] Baxter et al. conventions | analysis conventions | p.8, 9 | matches | erratum on record (doi:10.1140/epjc/s10052-025-14358-9) | medium |

Background, low priority (record checked where an identifier exists): [1]–[8], [13], [14], [16]–[19], [21], [23]–[25], [27], [29]–[35], [37]–[41], [44], [46], [48]–[66]. [35] carries a correction notice on record; [41] year differs by one from the arXiv record.

Incomplete or duplicate citations: [21] and [25] are one work; [22] and [26] are one work; p.16 gives the film "of thickness" with no number.

Uncited work a reader would expect: An et al., arXiv:2006.13929 [C-004], the calculation behind the plotted solar-dark-photon line (it reaches the reader only through [36]).
