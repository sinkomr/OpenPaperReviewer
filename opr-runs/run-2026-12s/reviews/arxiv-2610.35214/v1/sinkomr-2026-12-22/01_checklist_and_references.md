# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: Raman thermometry, PL thermometry (peak energy, linewidth), micro-heater calibration, curve fitting. Ad hoc items written for Raman thermometry, heater calibration and PL fitting.

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and supplementary material available? | C-AVAILABILITY | p. 10 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | methods |
| P-3 | Are uncertainties stated on headline quantities? | C-UNCERTAINTY | slopes, K uncertainties |
| P-4 | Are calibration and model uncertainties carried into temperatures? | C-UNCERTAINTY | pp. 7, 9 |
| P-5 | Are the temperature and wavenumber calibrations described? | C-UNCERTAINTY | methods |
| P-6 | Is there a control for effects of chip, sample or laser? | C-CONTROLS | Fig. 2c |
| P-7 | Are alternatives to the headline interpretations measured? | C-CONTROLS | p. 5 |
| P-8 | Are processing steps and fit windows described? | C-PROCESSING | SI S4 |
| P-9 | Do results survive changes of fit range or model? | C-PROCESSING | Eqs. 1, 2 |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusion |
| P-11 | Are there independent lines of evidence? | C-EVIDENCE | 5–1273 K claim |
| P-12 | Are samples and values consistent everywhere? | C-CONSISTENCY | whole paper |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 3–9 |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3 |
| P-15 | Are sample numbers and replication stated? | C-STATISTICS | whole paper |
| P-16 | Does the scatter fit the stated uncertainty? | C-STATISTICS | Figs. 2c, 3 |
| P-17 | Is laser self-heating excluded at the powers used (power series or a power stated and shown low enough)? Benchmark: Huang et al. state their power was chosen to avoid heating [C-002]. | ad hoc | p. 2 |
| P-18 | Is the heater temperature checked by an in-situ method independent of the current calibration? Benchmark: ref. [7] reports a blackbody cross-check [C-001]. | ad hoc | p. 2 |
| P-19 | Is the thermometer validated on data not used to calibrate it, or after a thermal cycle? (unverified judgement) | ad hoc | pp. 7–9 |
| P-20 | Is the fitted line shape adequate for an asymmetric high-temperature PL peak? (unverified judgement) | ad hoc | Fig. 3a |

Dropped: blinding and randomization (C-CONTROLS 2), image duplication beyond a visual check, significance-threshold items (C-STATISTICS 2, 3 apply only as data selection).

## Part B: Reference triage
Record checks were run with `verify_citations.py` (Crossref/arXiv).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [7] | temperature calibration; anti-Stokes slope; prior value comparison | pp. 2, 3, 7 | matches (arXiv 2512.16579, 2025; paper cites the 2026 journal version, not checked) | none seen | high |
| [12] | prior slope, window, spread of coefficients, thermal expansion | pp. 2, 3, 5, 8, 9 | matches | none seen | high |
| [14] | photodoping and its suppression by encapsulation | pp. 2, 4, 9 | matches | none seen | high |
| [13] | prior window, MoS2 | pp. 2, 9 | matches | none seen | medium |
| [30] | sensitivity comparison | p. 9 | matches (arXiv 2512.02754) | none seen | medium |
| [19] | dissociation mechanism | pp. 3, 9 | not checked (NASA report; NTRS blocked) | not checked | medium |
| [21] | hBN negative thermal expansion | p. 5 | matches | none seen | medium |
| [10] | prior window, suspended MoS2 | pp. 2, 9 | matches | none seen | medium |
| [26], [27] | Pässler model | p. 7 | matches (Crossref search) | none seen | medium |

Background, low priority: [1]–[6], [8], [9], [11], [15]–[18], [20], [22]–[25], [28], [29]. All records match (title not comparable for [15], [20], [23], [24] by script; no mismatch other than preprint year).

Incomplete or placeholder citations: none found. Uncited work that should be cited: none named.
