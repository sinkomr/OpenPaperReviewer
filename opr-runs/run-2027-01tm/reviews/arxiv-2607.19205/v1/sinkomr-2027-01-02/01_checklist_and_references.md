# Checklist and references

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind G_Q available in a repository? | C-AVAILABILITY | p. 14 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | p. 6 |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY | Figs. 2–4 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | noise panels |
| P-7 | Is there a control where the effect should differ? | C-CONTROLS | QH states |
| P-8 | Were ordinary alternatives tested by measurement (blockade with extra cooling)? | C-CONTROLS | pp. 6, 9 |
| P-9 | Is evidence proportionate to each claim? | C-EVIDENCE | headline claims |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusion |
| P-11 | Does any value lie beyond an established limit? | C-EVIDENCE | apparent G above 2 abs(t) at high T_M |
| P-12 | Is each processing step, including fit range, stated? | C-PROCESSING | p. 6 |
| P-13 | Do results survive reasonable changes of fit choices? | C-PROCESSING | Figs. 2, 3 |
| P-14 | Is the number of devices and repeats stated? | C-STATISTICS | p. 4 |
| P-15 | Does the scatter fit the quoted uncertainties? | C-STATISTICS | Figs. 2–4 |
| P-16 | Are uncertainties stated with how they were obtained? | C-UNCERTAINTY | Fig. 4 |
| P-17 | Are calibration uncertainties carried into G_Q? | C-UNCERTAINTY | Supp. Figs. 4, 9 |
| P-18 | Is the noise thermometer calibrated on the measured plateaus? | C-UNCERTAINTY | Supp. Figs. 4, 5, 9 |
| P-19 | Is electron-phonon heat loss bounded, by a power-law term or a stated low-power range? Benchmarks: Jezouin et al., arXiv:1502.07856; Srivastav et al., doi:10.1126/sciadv.aaw5798 | ad hoc | Figs. 2, 3 |
| P-20 | Is blockade compared with the charging-energy crossover formula? Benchmark: Sivre et al., doi:10.1038/nphys4280 | ad hoc | Supp. Note 3 |
| P-21 | Is the charging energy known independently, or fitted? Benchmark: Sivre et al. | ad hoc | Supp. Note 3 |
| P-22 | Is equal current partition at the reservoir shown? Benchmark: Jezouin et al. | ad hoc | Fig. 1c |
| P-23 | Is (t, s) assigned from trajectories over a field range? No benchmark source opened: unverified judgement | ad hoc | Fig. 1b |

Techniques: Johnson-noise thermal conductance (P-19 to P-22), Hofstadter-state identification by transport (P-23). No core card was dropped.

## Part B: Reference triage

Record check by identifier lookup (`verify_citations.py`). The paper gives no DOIs except the arXiv number of [39]; DOIs were supplied by the reviewer.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 39 Zhang et al., arXiv:2601.05694 | the one prior moiré thermal measurement; source of the "reduced by one channel" statement | p. 2 | matches | none found | high |
| 40 Sivre et al. | theoretical basis of the blockade argument | pp. 2, 6, 9 | matches | none found | high |
| 31 Srivastav et al., Sci. Adv. | basis of the method ("we follow our earlier works") | pp. 2, 6, 14 | matches | none found | high |
| 28 Jezouin et al. | basis of the floating-reservoir method | p. 4 | matches | none found | medium |
| 32, 33 Srivastav et al. | method | pp. 4, 6 | matches | none found | medium |
| 35 Roy et al. | method ("we follow") | p. 6 | matches | none found | low |

Background, low priority (records match): 1–27, 29, 30, 34, 36–38. Notices: [30] has a correction (doi:10.1038/s41586-018-0404-8) and [37] has a correction (doi:10.1038/s41567-025-02977-8); no claim leans on either.

Incomplete or placeholder citations: none found. Supplementary reference list repeats main references.

Relevant uncited work: none named.
