# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: availability, uncertainty, controls, processing, evidence, consistency, statistics. Dropped items: blinding and randomization (C-CONTROLS 2) and image manipulation beyond the description of processing do not plainly apply to these measurements.

Ad hoc items were written for single-particle and powder magnetometry, DSC, EBSD grain analysis, XRD line shape, and the thermoelastic energy analysis. Benchmarks marked "unverified judgement" are the reviewer's judgement, not an opened source.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or fully described? | C-AVAILABILITY | whole paper |
| P-2 | Does each headline quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY | Figs. 3, 4, 7-9 |
| P-3 | Are instrument calibrations (thermometry, DSC enthalpy) described? | C-UNCERTAINTY | Sec. 2 |
| P-4 | Is there a comparison that separates particle size from grains per particle? | C-CONTROLS | Secs. 3-4 |
| P-5 | Is each ordinary alternative (thermal lag, chemistry, handling stress, surface) tested? | C-CONTROLS | Secs. 3-4 |
| P-6 | Is every step from raw data to Ms, Mf, As, Af, ΔThyst, zero-field values and fits described? | C-PROCESSING | Sec. 2, p. 14 |
| P-7 | Are conclusions worded no more strongly than the results? | C-EVIDENCE | abstract, Sec. 5 |
| P-8 | Does more than one independent technique support each headline claim? | C-EVIDENCE | Secs. 3-4 |
| P-9 | Do text, figures and supplement give the same values and samples? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers be recomputed from the inputs (Eqs. 1, 3, 4)? | C-CONSISTENCY | pp. 4, 14 |
| P-11 | Is the number of particles behind each statement given, and how they were chosen? | C-STATISTICS | Figs. 6, 8, S3, S5-S7 |
| P-12 | Are single-particle transition widths resolved by the temperature spacing and rate? (unverified judgement) | ad hoc, magnetometry | Figs. 5, 6 |
| P-13 | Are enough single particles measured per size range to separate trend from particle-to-particle scatter? (benchmark: Zhang et al. 2021, 126 particles, C-001) | ad hoc, magnetometry | Fig. 8 |
| P-14 | Is Δs computed as the integral of heat flow divided by rate and temperature? (thermodynamic definition) | ad hoc, DSC | Eq. 1 |
| P-15 | Are grains counted per particle, with a misorientation threshold and a stereological caveat for 2D sections? (unverified judgement) | ad hoc, EBSD | Fig. 2, Table S1 |
| P-16 | Is line broadening quantified (widths, instrumental resolution) before stress is inferred? (unverified judgement) | ad hoc, XRD | Fig. 3 |
| P-17 | Does the energy bookkeeping distinguish one transformation branch from a full cycle? (derivation in claim E-01) | ad hoc, thermodynamics | Eqs. 3-4 |

## Part B: Reference triage

Record checks: verify_citations.py against Crossref, with lookups that were rate-limited repeated on OpenAlex. All 47 DOIs extracted from the list resolve to the cited work (reference 9 and reference 49 only on OpenAlex: reference 9 is not registered with Crossref, and the extracted identifier for 49 had page-footer text attached). No retraction flag was seen. References 1 and 43 have no DOI: not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [32] Zhang et al. 2021 | comparison; support for mechanism and size dependence | pp. 2, 3, 13, 15 | matches | none found | high |
| [27] Ueland & Schuh 2013 | theoretical support for surface-controlled and obstacle-starved behaviour | pp. 2, 15 | matches | none found | high |
| [49] Shamberger & Ohuchi 2009 | basis of Eqs. 3-4 | p. 14 | matches | none found | high |
| [33] Lago et al. 2024 | comparison, undercooling scatter | pp. 2, 13, 15 | matches | none found | high |
| [8] Gottschall et al. 2017 | prior size broadening | p. 2 | matches | none found | medium |
| [29] Zhang et al. 2019 | prior thin-film size effect | p. 2 | matches | none found | medium |
| [25] Chen & Schuh 2011 | prior microwire size effect | p. 2 | matches | none found | medium |
| [48] Ortín & Planes 1989 | theoretical basis of energy balance | p. 13 | matches | none found | medium |
| [30], [16], [18], [46], [47] | supports and method | pp. 2, 4, 10, 13 | matches | none found | medium |

Background, low priority: [2]-[7], [9]-[15], [17], [19]-[24], [26], [28], [31], [34]-[42], [44], [45] (records as above).

Incomplete or placeholder citations: none seen. Uncited relevant work: none asserted.
