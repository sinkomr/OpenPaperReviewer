# Checklist and reference triage

## Part A: Checklist

Techniques: magnetotransport and Hall analysis (ad hoc items P-23 to P-26), MBE film growth (P-27), DFT (P-28). XRD and STEM got no ad hoc items. The core-card item on protection against expectation (randomization, blinding) was dropped as not applicable.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | two-band fit |
| P-3 | Are the same samples and values used everywhere? | C-CONSISTENCY | Figs. 2-4, S1-S7 |
| P-4 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | RRR, two-band |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. S4, S6, S9 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 3, S2, S3 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | δ = 0 films, substrate |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | MR, resistivity |
| P-9 | Does evidence strength match the tier-3 claims? | C-EVIDENCE | TDS transport |
| P-10 | Is there more than one independent line of evidence? | C-EVIDENCE | TDS |
| P-11 | Do conclusions match results? | C-EVIDENCE | abstract, p. 7 |
| P-12 | Does any value exceed established limits without comment? | C-EVIDENCE | ρ, RRR |
| P-13 | Is each processing step described? | C-PROCESSING | symmetrization, fits |
| P-14 | Is unprocessed data shown? | C-PROCESSING | MR, Hall |
| P-15 | Do results survive other processing choices? | C-PROCESSING | fit window |
| P-16 | Is the number of independent samples stated? | C-STATISTICS | Fig. 2c |
| P-17 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | whole paper |
| P-18 | Are selection choices disclosed? | C-STATISTICS | representative films |
| P-19 | Does the scatter fit the measurement noise? | C-STATISTICS | Figs. 2-4 |
| P-20 | Does each quantity carry an uncertainty? | C-UNCERTAINTY | RRR, n, μ |
| P-21 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | two-band, DFT |
| P-22 | Are calibrations described? | C-UNCERTAINTY | flux, thickness |
| P-23 | Is conduction through the SrTiO3 substrate excluded? Benchmark: C-002 (reduced SrTiO3 under a grown film carries 3D high-mobility current). | ad hoc | all transport |
| P-24 | Are the conducting thickness and geometry used for ρ justified? Benchmark: C-002. | ad hoc | Figs. 2, 4 |
| P-25 | Does the two-band fit reproduce ρ(0), ρxy and MR of an identified film? Benchmark: C-010 (two-band expressions). | ad hoc | Fig. 4b, S7 |
| P-26 | Are disorder or inhomogeneity origins of linear MR tested? Benchmark: C-001, C-005. | ad hoc | p. 6 |
| P-27 | Are film compositions measured rather than nominal? Unverified judgement. | ad hoc | δ, x |
| P-28 | Is interstitial doping modelled with explicit atoms where band positions matter? Unverified judgement. | ad hoc | Figs. 4d, S9 |

## Part B: Reference triage

Record checks were run with `verify_citations.py`. The paper prints no DOIs; DOIs were supplied by the reviewer. Refs. [22], [23] and [66] first failed to resolve because the reviewer's supplied DOIs were wrong; with the correct DOIs all three match. Ref. [5] was reported as a year mismatch (published online 2020, volume year 2021), which is not an error in the paper. No notice was reported for any record checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [9] | TDS above EF in iron superconductors; theoretical basis | p. 6 | matches | high |
| [17] | prior linear MR in BaFe2As2 | pp. 3, 5 | matches | medium |
| [20] | prior MR; 110 K correlation | pp. 3, 6 | matches | high |
| [21] | TSM transport; topological protection, type-II | pp. 3, 7 | matches | high |
| [22], [23] | film growth method | p. 3 | matches | medium |
| [55] | Dirac states in AFM phase | pp. 5, 6 | matches | medium |
| [57] | Parish-Littlewood model, used to exclude it | p. 6 | matches | high |
| [59] | negative LMR under PL-type disorder | p. 6 | matches | high |
| [61] | TDS position, DFT+DMFT | p. 6 | matches | high |
| [66], [67] | positive LMR in type-II semimetals | p. 7 | matches | medium |

Background, low priority, checked: [1]-[8], [10]-[16], [18], [19], [27]-[30], [50], [52]-[54], [56], [58], [60], [62]-[65], [68], [69]. Not checked: [24] (the supplement itself), [25], [26], [31]-[49] (sources of the Fig. 2c comparison points), [51].

Ref. [60] was opened in Phase 7 (C-015).

Incomplete citations: none found. Relevant work not cited: on high-mobility conduction in oxygen-deficient SrTiO3 substrates under grown films, G. Herranz et al., Phys. Rev. Lett. 98, 216803 (2007), read as arXiv:cond-mat/0606182 (C-002). A reader would expect it because every film here is grown on SrTiO3 annealed at about 1200 °C.
