# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: standing-wave (Bragg/Kapitza-Dirac-type) light-pulse interferometry; joint phase extraction from simultaneous fringes; quadratic Zeeman force calibration; site-resolved absorption detection; optical guiding. Ad hoc items written for the first four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | p. 12 |
| P-2 | Is every headline quantity given with an uncertainty and its origin? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Are calibration and its uncertainty carried into derived values? | C-UNCERTAINTY | Fig. 3 |
| P-4 | Is there a comparison in which the effect should be absent? | C-CONTROLS | all |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 3, 5 |
| P-6 | Is every processing step described and robust to its parameters? | C-PROCESSING | Methods |
| P-7 | Is the evidence in proportion to each claim? | C-EVIDENCE | abstract, discussion |
| P-8 | Do values and samples agree across sections and recompute? | C-CONSISTENCY | all |
| P-9 | Are shot numbers, record selection and stopping rules stated? | C-STATISTICS | Figs. 3–5 |
| P-10 | Does the scatter fit the stated noise? | C-STATISTICS | Figs. 2b, 4b, 5b |
| P-11 | Is a three-interferometer joint fit compared with established three-cloud common-phase fitting and its bias tests? | ad hoc; benchmark Rosi et al., PRL 114, 013001 (2015) [C-001] | Eq. (1) |
| P-12 | Is the phase estimator's dependence on common-phase coverage and noise model examined? | ad hoc; benchmark Stockton et al., PRA 76, 033613 (2007), abstract [C-006] and Rosi et al. [C-001] | Methods |
| P-13 | Are momentum outputs of different sites spatially separated at detection? | ad hoc; unverified judgement | Fig. 4a |
| P-14 | Is the quadratic Zeeman slope consistent with an independent order-of-magnitude estimate? | ad hoc; unverified judgement (own calculation) | Fig. 3c |
| P-15 | Are light shifts and forces from the guiding potential characterised? | ad hoc; benchmark Panda et al. (arXiv:2210.07289) [C-007] | Fig. 5 |

No core card was dropped. Within C-CONSISTENCY, the duplicated-panel question was checked by eye for Figs. 2a, 4a, 5a; no repeated panel was seen.

## Part B: Reference triage

Record check: all entries with a DOI (and ref. 43 through its DOI) were looked up with `verify_citations.py`; 41 match. Refs. 6, 40 and 45 were looked up in Phase 7 and also match (44 in all). Ref. 39 has no DOI and was not checked. Notices: ref. 4 carries a published correction (doi:10.1038/s42254-021-00396-1) and ref. 38 one (doi:10.1038/s41586-022-05582-4); both are background here.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| 19 Rosi 2015 | comparison; precedent for three-site curvature | Intro p. 2 | matches | high |
| 20 Stolzenberg 2025 | comparison; prior multi-BEC array | p. 2 | matches | high |
| 21 Petrucciani 2026 | comparison | p. 2 | matches | medium |
| 26 McDonald 2013 | precedent for optical guiding | p. 2 | matches | high |
| 27 Wang 2005 | basis of pulse sequence | p. 2 | matches | medium |
| 7 Foster 2002 | ellipse fitting | p. 3 | matches | medium |
| 29 Ridley 2024 | ellipse-fit bias | p. 3 | matches | medium |
| 30 Stockton 2007 | basis of likelihood method | p. 4 | matches | medium |
| 39 Steck | α and atomic data | pp. 10–11 | not checked | medium |
| 34, 35 Panda 2024 | position-dependent guide phases | p. 9 | matches | medium |

Background, low priority: 1–6, 8–18, 22–25, 28, 31–33, 36–38, 40–45. Their records match where checked.

Incomplete or placeholder citations: none found. Uncited work: none is named as required.
