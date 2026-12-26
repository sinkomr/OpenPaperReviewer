# Checklist and reference triage

## Part A: Checklist
Techniques with ad hoc items: notch-resonator circle fitting; two-port inductance extraction; superconducting resonator loss versus temperature; resonators in magnetic field.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, and the analysis detail, available? | C-AVAILABILITY | Data availability |
| P-2 | Do headline quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | Table I, Secs. III–V |
| P-3 | Are calibrations described and do they enter the results? | C-UNCERTAINTY | Sec. II, Apps. C–E |
| P-4 | Is there a control in which the effect should be absent (known inductor, repeat cooldown)? | C-CONTROLS | App. E |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS, C-EVIDENCE | Secs. III–V |
| P-6 | Is each processing step described and robust to choices (affine correction, BQ threshold)? | C-PROCESSING | Apps. B, C; Sec. IV |
| P-7 | Do conclusions match the results in strength? | C-EVIDENCE | Abstract, Sec. VI |
| P-8 | Do values agree across text, table and figures, and recompute? | C-CONSISTENCY | all |
| P-9 | Are the numbers of independent devices stated? | C-STATISTICS | Secs. II–V |
| P-10 | Is scatter consistent with stated noise, and are exclusions stated? | C-STATISTICS | Figs. 3, 4, 8 |
| P-11 | Is Qi extracted with a diameter-corrected complex notch model with uncertainties? (Probst et al. 2015, doi:10.1063/1.4907935; Khalil et al. 2012, doi:10.1063/1.3692073; arXiv versions read in Phase 7) | ad hoc | App. B |
| P-12 | Is the two-port extraction checked against a standard of known value to the claimed precision? (unverified judgement) | ad hoc | Apps. C–E |
| P-13 | Is the geometric-inductance estimate the published one, and its accuracy allowed for? (Mohan et al. 1999, doi:10.1109/4.792620) | ad hoc | App. A |
| P-14 | Is the loss model tested with the gap fixed independently, and residuals examined? (unverified judgement) | ad hoc | Sec. IV |
| P-15 | Is field alignment measured or controlled, and hysteresis checked? (unverified judgement) | ad hoc | Secs. III–V |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 3 Vigneau 2023 | Review: inductance range, readout requirements | Intro, II | matches | none seen | medium |
| 8 Annunziata 2010 | Basis of Eq. 4 | III | matches | none seen | medium |
| 23 Probst 2015 | Basis of circle fit | II, App. B | matches | none seen | low |
| 25 Hong 2013 | Benchmark for Tc, 2Δ0/kBTc | III | matches | none seen | high |
| 26 Lap 2021 | Benchmark for 2Δ0/kBTc | III | matches | none seen | high |
| 37 Medahinne 2025 | Spiral resonators in field | IV | matches (title compared by hand) | none seen | medium |
| 41 Roitman 2024 | Perpendicular residual field dominates loss | V | matches | none seen | medium |
| 43 Mohan 1999 | Source of Eq. A1 | App. A | matches | none seen | high |
| 53 Stan 2004 | Width scaling of trapping field | App. G | matches | none seen | medium |

Background, low priority (records looked up with verify_citations.py): 1, 2, 4, 5, 9–19, 22, 27–31, 33–36, 39, 40, 44, 45, 47, 49–52, 54, 55 match. 6, 20, 21, 24, 32, 42, 48 have no identifier in the run's list: not checked. Ref 7: year differs (paper 2024, record 2025). Ref 38: the DOI linked in the PDF, 10.1016/j.nima.2005.12.101, resolves to "Quasiparticle dynamics and a new, high-resolution readout of STJ photon detectors" (Prober et al.), not the cited title on CPW kinetic-inductance fraction. Ref 46: the record spells the first author "Naishadharn" (record-side typo). No correction or retraction was reported by the lookup.

Incomplete citations: none seen. Uncited work: no specific item is named.
