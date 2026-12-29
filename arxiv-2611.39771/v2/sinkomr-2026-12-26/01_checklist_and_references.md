# Checklist and reference triage

## Part A: Checklist

Techniques: hot-press dilatometry with porosity reconstruction; densification kinetics analysis (stress exponent, Arrhenius); SEM intercept analysis; continuum sintering theory.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or re-derivable? | C-AVAILABILITY | Data availability |
| P-2 | Are uncertainties given and carried into n and Q? | C-UNCERTAINTY | Sec. 4, 5 |
| P-3 | Is temperature measurement calibrated? | C-UNCERTAINTY | Sec. 3.3 |
| P-4 | Are blank runs and controls shown? | C-CONTROLS | Sec. 3.3 |
| P-5 | Are alternatives to each mechanism tested? | C-CONTROLS | Sec. 5 |
| P-6 | Are differentiation and fitting steps described and robust? | C-PROCESSING | Sec. 4.1 |
| P-7 | Do conclusions match results in strength? | C-EVIDENCE | Abstract, Sec. 6 |
| P-8 | Are values within established limits? | C-EVIDENCE | Fig. 14 |
| P-9 | Do samples, values and units agree across the paper? | C-CONSISTENCY | all |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Tables, figures |
| P-11 | How many independent samples per condition? | C-STATISTICS | Sec. 3 |
| P-12 | Are grain sizes based on enough grains, with scatter stated? | ad hoc (intercept method, Mendelson 1969 [C-002]) | Sec. 3.4, 4.2 |
| P-13 | Is grain growth along the densification path separated from porosity dependence? | ad hoc (no verified benchmark: unverified judgement) | Sec. 5 |
| P-14 | Does the stress exponent rest on more than two stress levels? | ad hoc (no verified benchmark: unverified judgement) | Sec. 5.1 |
| P-15 | Is the plasticity model evaluated at the experimental stresses? | ad hoc (logic; the paper's own Eq. C10) | Sec. 5.6 |

Dropped: no core card dropped as a whole. Within C-CONTROLS, randomization and blinding do not apply.

## Part B: Reference triage

Record check by `verify_citations.py` on 2026-12-26 unless stated; no notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [30] Cannon 1980 | number (n 1-2, 3-5) | 5.3 | matches (title compared by hand) | high |
| [31] Heuer 1980 | key number (CRSS 60 MPa) | 5.3, 5.6 | matches | high |
| [16] Boldin 2022 | comparison | 1, 5.3 | matches | high |
| [15] Antou 2015 | comparison, method analogy | 1, 5.3 | matches | medium |
| [32] Chokshi 1990 | support for GBS | 5.3 | matches | high |
| [33] Clarisse 1999 | support for GBS | 5.3 | matches; reference gives no title | high |
| [34] Ruano 2003 | benchmark for mechanisms and Q | 5.3 | matches | high |
| [8] Harmer 1980 | benchmark for n = 1 | 1, 5.3 | matches | medium |
| [12], [13] | cited for an elastic spherical-shell relation | 2 | match | medium |
| [23] Khmyrov 2026 | thermal expansion values | 3.3 | matches | low (small correction) |

Background, low priority (record matches unless named): [1]-[7], [9]-[11], [14], [17], [25]-[29], [36]; [18]-[22], [35] not checked (no identifier); [24] identifier not found in the registry used (e-rara DOI).

- Incomplete citations: [33] lacks a title.
- Relevant work not cited: Castillo-Rodríguez et al., kink-pair analysis of basal and prism slip in sapphire, arXiv:2402.04016 [C-001]; it bears directly on the statement that dislocation glide is not thermally activated.
