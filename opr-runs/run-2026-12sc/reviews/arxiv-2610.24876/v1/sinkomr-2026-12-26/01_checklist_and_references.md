# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: cryogenic vacuum-break experiment with surface thermometry; condensing compressible CFD (RANS k-epsilon with user-defined wall condensation); empirical power-law fitting of simulated times; shock identification from simulated fields. Ad hoc items were written for the CFD and its validation, and for the thermometry. Concerns from a user: none.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, in a stated place? | C-AVAILABILITY | p. 11 |
| P-2 | Is code or analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | Figs. 1-5 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | scaling fit |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY | thermometry, mass flow |
| P-6 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS | staircase, cryopumping, Mach disk |
| P-7 | Are ordinary alternatives for headline interpretations tested? | C-CONTROLS | staircase, Mach disk, arrival inversion |
| P-8 | Is each processing step stated? | C-PROCESSING | x_f, t_trav, x_MD |
| P-9 | Do features survive changes of processing choices? | C-PROCESSING | threshold 0.001 kg/s, 4.7 K |
| P-10 | Is the evidence in proportion to each claim, and do conclusions match results? | C-EVIDENCE | abstract, discussion |
| P-11 | Do values agree wherever they appear, and with the figures? | C-CONSISTENCY | all |
| P-12 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | fit, masses |
| P-13 | Do legends and labels identify each series? | C-CONSISTENCY | Figs. 2, 4, 5 |
| P-14 | Is the number of experimental runs stated? | C-STATISTICS | Figs. 1, 2 |
| P-15 | Are fitting and selection choices disclosed? | C-STATISTICS | h = 1.3, fit of t_trav |
| P-16 | Is calibration of model parameters kept separate from validation? | ad hoc [C-009] | pp. 3-4 |
| P-17 | Does the validation cover the regime of the prediction? | ad hoc [C-009] | p. 4 to p. 7 |
| P-18 | Are grid and time-step errors shown for the quantities the claims use? | ad hoc [C-009] | Methods, Fig. S4 |
| P-19 | Is mass conserved between inflow, gas inventory and deposit? | ad hoc (unverified judgement: conservation law, no external benchmark) | Figs. 3c, 4a |
| P-20 | Is the thermometer arrival criterion's sensitivity and response stated? | ad hoc (unverified judgement) | Figs. 1, 2 |

Core-card items dropped: randomization and blinding (C-CONTROLS 2), significance thresholds (C-STATISTICS 2), repeated panels (C-CONSISTENCY 4; no panel is presented as an independent measurement of another).

## Part B: Reference triage

The reference list gives no DOIs. Records were looked up by identifier where one could be found.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 2 (Aune, TESLA cavities) | source of geometry | p. 4, Fig. 3 | matches | none found | high |
| 17 (Garceau, part III) | apparatus, h-model basis, He I/He II | pp. 3, 10 | matches | erratum doi:10.1016/j.ijheatmasstransfer.2022.122878 | high |
| 24 (Garceau, part I) | He I/He II, apparatus | p. 3 | matches | none found | high |
| 25 (Garceau, mass flow rate) | apparatus, operating range | p. 3 | matches | none found | high |
| 32 (Garceau, design) | apparatus, inlet mass flow | pp. 3, 11 | matches | none found | high |
| 26 (Bao, freeze range) | 1D model | pp. 1, 3 | matches | none found | medium |
| 16 (Bao, part II) | thermal model, frost equations | pp. 3, 10 | matches | none found | medium |
| 12, 19 (Dalesandro) | prior cavity-string experiments | pp. 1-2 | matches | none found | medium |
| 33, 34 (Franquet; Muraoka) | Mach disk background | p. 6 | matches | none found | low |
| 35 (Gounko) | confined Mach disks | p. 6 | matches | none found | medium |
| 36 (della Ventura) | elastic wave speed in Nb | p. 7 | matches | none found | low |

Background, low priority: 1, 3-11, 13-15, 18, 20-23, 27-31, 37-45 (and 46). Records matching: 4, 6, 11, 14, 21, 22, 30, 37, 39. Ref. 4 carries a published correction (doi:10.1038/s41566-020-0680-3); no claim rests on the corrected content. The rest were not checked (no identifier found in this run); a failed lookup with a guessed identifier is not evidence against a record.

Placeholder or missing citations in the text: none seen.

Relevant work not cited: Y. Qi and W. Guo, "Advances in understanding vacuum break dynamics in liquid helium-cooled tubes for accelerator beamline applications", arXiv:2411.15668 (2024) [C-007]. It reports the same kind of tube-with-cavity run (He I, 100 kPa), the arrival of the downstream sensor before the side-wall sensor, and a planned 2D model; it cites an earlier conference paper on the experiment (Garceau, Bao, Guo, 2022, Springer ICEC proceedings; not opened here).
