# Phase 1: Checklist and reference triage

## A. Checklist
Techniques given ad hoc items: low-temperature two-point transport; ferromagnet/superconductor hybrid stray-field analysis; finite-element magnetostatics.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis (minimum fit, switching current) repeatable? | C-AVAILABILITY | Figs. 4, S4 |
| P-3 | Do quantities carry uncertainties, propagated into M? | C-UNCERTAINTY | Figs. 3, 4, S4 |
| P-4 | Is the magnet field calibrated (remanence)? | C-UNCERTAINTY | Figs. 1, 2, 4 |
| P-5 | Is there a control with non-magnetic contacts? | C-CONTROLS | hysteresis |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | interpretation |
| P-7 | Are processing steps described? | C-PROCESSING | Figs. 1, 4 |
| P-8 | Is evidence matched to conclusions? | C-EVIDENCE | abstract, conclusion |
| P-9 | Does more than one technique support headline claims? | C-EVIDENCE | magnetization |
| P-10 | Do values beyond established limits get discussed? | C-EVIDENCE | M vs bulk Ni |
| P-11 | Are values, samples and labels consistent? | C-CONSISTENCY | all |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | M, ratios, IcRn |
| P-13 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, S2 |
| P-14 | Is the number of devices and repeats stated? | C-STATISTICS | n = 3 |
| P-15 | Are contact composition and resistance characterized, as in the cited membrane device work? Benchmark: [C-003] (in-situ Ti/Al, contact resistance measured) | ad hoc | contacts |
| P-16 | Is intrinsic magnetic hysteresis of LAO-STO and magnet remanence excluded? Benchmark: [C-005], [C-006] | ad hoc | hysteresis |
| P-17 | Is the inferred magnetization compared with the known nickel moment? Benchmark: [C-001], [C-002] | ad hoc | Figs. 3, 4 |
| P-18 | Does the simulation geometry represent thin films, with stated dimensions and a check? (unverified judgement; own magnetostatics) | ad hoc | S5 |
| P-19 | Are reverse sweeps shown wherever hysteresis is asserted? (logic) | ad hoc | Fig. 5 |

No core card was dropped.

## B. Reference triage
Record checks: DOIs or arXiv ids for the references below were looked up with `verify_citations.py` (identifiers supplied by the reviewer, not printed in the paper except [31]).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 31 | membranes superconduct; critical field ~100 mT; inhomogeneity | pp. 2, 3 | matches | high |
| 34 | fabrication method | p. 2 | matches | high |
| 39, 40 | nickel saturation magnetization | p. 3 | match (40: DOI 10.1007/s10948-024-06722-9) | high |
| 36–38 | domain walls suppress superconductivity | pp. 3, 5 | match (36: DOI 10.1063/1.5087925) | medium |
| 43–45 | spin diffusion length "in LAO-STO" | p. 7 | match (45: DOI 10.1021/acs.nanolett.1c01607) | medium |
| 41, 42 | in-plane critical field larger | p. 5 | match | low |

Background, record matches: 4–15, 17, 19, 20, 22–25, 27, 28, 32, 33. Notice: [14] carries an erratum (doi:10.1038/nature04773) [C-013]; no claim of this review leans on it. Not checked: 1–3, 8 record only, 16, 18, 21, 26, 29, 30. [35] is a placeholder with no work behind it.

Placeholder: [35]. Relevant work not cited: reports of intrinsic magnetic hysteresis coexisting with superconductivity in LAO-STO [C-005], [C-006], the main competing source of sweep-direction dependence.
