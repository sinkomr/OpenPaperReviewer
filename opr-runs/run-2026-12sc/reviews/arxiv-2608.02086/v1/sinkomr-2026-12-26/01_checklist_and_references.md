# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the maps and fits available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (tracker, HMM, Bayesian estimator) described well enough to rewrite, or is code given? | C-AVAILABILITY | p. 2, SM II–IV |
| P-3 | Do reported quantities carry uncertainties, including the per-point Γ1 estimate? | C-UNCERTAINTY | p. 2, maps |
| P-4 | Are analysis-choice uncertainties carried into τsw and D? | C-UNCERTAINTY | SM II, III |
| P-5 | Are α, β and the estimator prior calibrated and stated? | C-UNCERTAINTY | p. 2, Ref. [46] |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | SM IV |
| P-7 | Are alternatives (frequency drift of the qubit, discrete jumps versus diffusion, readout artefacts) tested? | C-CONTROLS | III |
| P-8 | Is each processing step stated with its parameters? | C-PROCESSING | SM II, III |
| P-9 | Do the processed data match the raw maps, and survive other choices? | C-PROCESSING | SM II, III |
| P-10 | Is the evidence proportional to the "previously inaccessible regime" and "3×10²" claims? | C-EVIDENCE | Abstract, IV |
| P-11 | Do abstract and discussion follow from specific results? | C-EVIDENCE | IV |
| P-12 | Are values and time steps the same in text, captions, figures and SM? | C-CONSISTENCY | all |
| P-13 | Can derived numbers (ratios, factors, rates) be recomputed? | C-CONSISTENCY | III, SM |
| P-14 | How many defects, qubits and runs stand behind each statement, and how were the shown ones chosen? | C-STATISTICS | III |
| P-15 | Is the scatter what 30-probe estimates should give? | C-STATISTICS | Figs. 2, 3 |
| P-16 | Ad hoc (adaptive T1 estimation): is the wait-time rule τ = c/Γ̂1 justified for the chosen c, with the resulting precision? Benchmark: Ref. [27] (C-005). | ad hoc | p. 2 |
| P-17 | Ad hoc (telegraph analysis): does the decoded state occupancy agree with the raw map? Benchmark: unverified judgement. | ad hoc | SM II |
| P-18 | Ad hoc (spectral diffusion): are jumps between discrete levels separated from continuous diffusion before quoting D? Benchmark: the two regimes of Klimov et al. (C-001). | ad hoc | SM III |
| P-19 | Ad hoc (cross-study diffusivity): are the compared values the same quantity at comparable lags? Benchmark: C-001, C-002. | ad hoc | III.A |
| P-20 | Ad hoc (randomized benchmarking): is the relaxation-limited error formula right and are the two traces compared in absolute terms? Benchmark: O'Malley et al. (C-006). | ad hoc | III.B |

Ad hoc items were written for adaptive T1 estimation, telegraph analysis, spectral diffusion and randomized benchmarking. No core card was dropped.

## Part B: Reference triage

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [27] | basis of the method; >100× speed; millisecond switching | p. 1, 2, 4 | matches arXiv:2506.09576 (year 2025 there; cited as PRX 2026, published record not checked) | none found | high |
| [28] Klimov 2018 | comparison for diffusivity; tens-of-minutes sampling | p. 1, 4, 5 | matches | none found | high |
| [17] Weeden 2026 | comparison for diffusivity | p. 4, 5 | registry has no record for the cited DOI; arXiv:2506.00193 has the same title | none found | high |
| [9] Schlör 2019 | tens-of-minutes sampling intervals | p. 4 | matches | none found | high |
| [30] Carroll 2022 | tens-of-minutes sampling intervals | p. 4 | matches | none found | medium |
| [49] O'Malley 2015 | relaxation-limited error formula | p. 4, SM IV | matches | none found | medium |

Background, low priority. Records that match: [1], [8], [10], [11], [13], [14], [15], [22], [26], [29], [31], [34], [48], [51]. The remaining entries were not checked.

Incomplete citations: none seen. Uncited relevant work: none that the findings here depend on.
