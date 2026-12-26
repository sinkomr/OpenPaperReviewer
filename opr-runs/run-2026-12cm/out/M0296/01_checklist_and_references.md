# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind headline results available? | C-AVAILABILITY | data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | §4 |
| P-3 | Do headline quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | §2.1, 2.5–2.7 |
| P-4 | Are VNA, horn, curvature and FMR calibrations described? | C-UNCERTAINTY | §4 |
| P-5 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | RF |
| P-6 | Were randomization or blinding used in device selection and analysis? | C-CONTROLS | 52 devices |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS | kt², Q, gain |
| P-8 | Are processing and fitting steps described? | C-PROCESSING | FMR, MBVD, MOKE |
| P-9 | Is unprocessed data shown for headline results? | C-PROCESSING | S-parameters |
| P-10 | Do results survive reasonable changes of fit model or range? | C-PROCESSING | MBVD, linewidth |
| P-11 | Is evidence for tier-3 claims strong enough? | C-EVIDENCE | kt², gain, kt²Q |
| P-12 | Are there independent lines of evidence? | C-EVIDENCE | headline claims |
| P-13 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, §3 |
| P-14 | Does any value exceed an established limit? | C-EVIDENCE | kt², C0, gain |
| P-15 | Are values the same everywhere? | C-CONSISTENCY | text, figures, SI |
| P-16 | Do derived numbers recompute? | C-CONSISTENCY | S4, ratios |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 4, 5 |
| P-18 | Do separate measurements show separate data? | C-CONSISTENCY | all panels |
| P-19 | Is the unit of replication stated (wafer, device)? | C-STATISTICS | ensembles |
| P-20 | Are effect sizes given with spread, tests named? | C-STATISTICS | §2.6 |
| P-21 | Are exclusions and choices of representative data disclosed? | C-STATISTICS | 52 of the fabricated devices |
| P-22 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 6–8 |

Techniques with ad hoc items: FBAR equivalent-circuit extraction, ME antenna gain measurement, broadband FMR, MOKE with strained films.

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-23 | Is the fitted static capacitance consistent with electrode area, thickness and permittivity, and are parasitics de-embedded? | unverified judgement (parallel-plate relation) | MBVD |
| P-24 | Is a non-magnetic resonator of the same design measured in the same set-up? | Nan et al. 2017, doi:10.1038/s41467-017-00343-8 | gain |
| P-25 | Is the gain checked against the Chu bound for the radiating structure? | Nan et al. 2017, Methods | gain |
| P-26 | Is the measurement in the far field? | unverified judgement | §4.5 |
| P-27 | Is the FMR or anisotropy of the released, stressed film measured or calculated? | unverified judgement | §2.3, 2.4 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 11 (Nan 2017) | NEB stack design, comparison values, baseline antenna | §1, 2.1, 2.2, 2.7 | matches | none found | high |
| 8 (Luo 2024) | gain comparison, gain method | §2.7, 4.5 | matches | none found | high |
| 9 (Liang 2023) | kt²·Q and gain comparison, kt² definition | §2.7, 4.6 | matches | none found | high |
| 45 (Ma 2024) | gain comparison | §2.7 | matches | none found | medium |
| 19 (Thormählen 2024) | EB improves coupling | §1, 2.4 | matches | none found | medium |
| 26 (Liu 2011) | only prior FeGaB exchange bias | §2.1 | matches | none found | medium |
| 24 (McCord 2004) | dynamic anisotropy, damping | §1, 2.1 | matches | none found | medium |
| 13 (Lou 2007) | FeGaB alloy | §1 | matches | none found | medium |
| 44 (Kaitila 2007) | 14 % stack-design bound | §2.6 | matches | none found | medium |
| 7 (Luo 2024 review) | five orders of miniaturization | §1 | matches | none found | low |
| 35 | FeNi/FeMn comparison | §2.1 | mismatch: DOI of the cited volume and page lists a different first author (Mao, not Xu) | none found | low |
| 38 | MOKE method | §4.3 | mismatch: J. Phys. D 48, 333001 is by J. McCord, not Baumann, Schwieger, Wolff | none found | low |

Background, low priority, records matching by identifier: 1–6, 10, 12, 14–18, 20–22, 25, 27–34, 36, 37, 39, 40, 42, 43. Not checked: 41 (no identifier); 23 (no identifier confirmed; the one looked up was for another paper). The identifier first tried for 5 was wrong; a title search gives doi:10.3390/mi14071472, which matches.

Incomplete or placeholder citations: none. The values "6% to 7% coupling of AlN resonators" (§2.6) and λs = 70 ppm (§4.4) have no citation at that place.

Relevant work not cited: none that can be named from a source opened here.
