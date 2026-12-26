# Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: hot-spot retrapping thermometry (P-24, P-28), electron-phonon versus boundary thermal resistance (P-25), superconducting-wire heat conduction (P-26), thin-film characterisation (P-27).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, and where? | C-AVAILABILITY | data statement |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | pp. 3-5 |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY | SigmaK, Ir, kappa |
| P-4 | Are uncertainties propagated, including model inputs? | C-UNCERTAINTY | SigmaK, l* |
| P-5 | Is calibration (thermometry, current) described? | C-UNCERTAINTY | p. 3 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | p. 3 |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | mechanism |
| P-9 | Is every processing step described? | C-PROCESSING | Figs. 2-5 |
| P-10 | Are unprocessed data shown? | C-PROCESSING | Fig. 2 |
| P-11 | Do results survive other processing or model choices? | C-PROCESSING | n, Ths |
| P-13 | Is there an independent line of evidence? | C-EVIDENCE | SigmaK |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-15 | Is a value beyond established benchmarks accounted for? | C-EVIDENCE | SigmaK |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | Figs. 2, 5 |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-5 |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY | two widths |
| P-20 | Is the number of independent samples stated? | C-STATISTICS | devices, sweeps |
| P-22 | Are analysis choices disclosed? | C-STATISTICS | thresholds, Isw maxima |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS | Figs. 3-5 |
| P-24 | Is the exponent from Ir(Tb) treated as able to identify the bottleneck only with caution? | ad hoc, Ref. 18 [C-001] | p. 3 |
| P-25 | Is electron-phonon resistance estimated with a stated, sourced coupling? | ad hoc, Giazotto et al. [C-004] | p. 5 |
| P-26 | Is contact cooling modelled with kappa(T) of the superconductor? | ad hoc, Bardeen et al. [C-006], unverified judgement | Eqs. (1), (3), (5) |
| P-27 | Are Tc, thickness, R_sq of the measured film shown? | ad hoc, companion paper [C-002] | p. 3 |
| P-28 | Is contact cooling separated by a length series? | ad hoc, Skocpol et al. [C-005], unverified judgement | Fig. 5 |

Dropped core items: P-7 (blinding and randomization; not meaningful for this transport measurement), P-12 (no tier-3 claim), P-21 (no significance thresholds).

## Part B: Reference triage

| Ref | Role | Cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8 | film, process, prior use | pp. 1-2 | matches (arXiv) | none found | high |
| 18 | method, benchmarks (243, 164, NbN values), convention | pp. 2-5 | matches | none found | high |
| 19 | basis of Eq. (1) | p. 2 | matches | none found | low (Eq. (1) re-derived here) |
| 24 | length-series structures and data, kappa | pp. 4-5 | not checked (thesis) | not checked | high |
| 30 | TiN electron-phonon times | p. 5 | matches | none found | high |
| 20 | hot-spot theory | p. 2 | matches | none found | low |
| 22, 23 | mismatch models | p. 4 | matches | none found | low |
| 25 | kappa model | p. 4 | matches | none found | medium |
| 26, 29 | comparison, parameterization | pp. 4-5 | matches | none found | low |

Background, low priority: 1, 4, 16, 27 (records match, no notices); 2, 3, 5-7, 9-15, 17, 21, 28 not checked (15 and 21 support the assumed thickness; see A-03).

- **Incomplete or placeholder citations:** none seen.
- **Relevant work not cited:** a source for the electron-phonon coupling of metal films, which the estimate on p. 5 needs, for example Giazotto et al. [C-004].
