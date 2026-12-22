# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. No concerns were given. No core item was dropped; C-CONTROLS item 2 (protection against expectation) is kept as a disclosure question.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data, or at least the raw ERDA and NDP spectra, available? | C-AVAILABILITY | Figs. 2, 3; NDP value |
| P-2 | Is the analysis (spectrum to depth profile, integration, 9.3%) described well enough to repeat? | C-AVAILABILITY | pp. 4, 5 |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | 9.3%, 2.06e15, ERDA profiles |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | p. 5 |
| P-5 | Are calibrations described for each quantitative measurement? | C-UNCERTAINTY | NDP, ERDA |
| P-6 | Is there a control in which the effect should be absent (immobile elements, unbiased repeat, sample without electrolyte)? | C-CONTROLS | Fig. 3 |
| P-7 | Were randomisation, blinding or a fixed analysis used, or said not to be? | C-CONTROLS | Fig. 3 |
| P-8 | Is every ordinary alternative (instrumental change, beam damage, roughness, depth-scale change, faradaic charging) tested by a measurement? | C-CONTROLS | interpretation, pp. 6 to 8 |
| P-9 | Is each processing step from spectrum to profile described? | C-PROCESSING | Figs. 2, 3 |
| P-10 | Are unprocessed spectra shown for the headline result? | C-PROCESSING | Fig. 3 |
| P-11 | Do the features survive reasonable changes of integration limits and depth calibration? | C-PROCESSING | 9.3%, conservation |
| P-12 | Is the evidence strong enough for the tier-3 claims? | C-EVIDENCE | H1, H7, H9 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | H1 to H5 |
| P-14 | Does each conclusion correspond to a result, no more strongly stated? | C-EVIDENCE | abstract, p. 8 |
| P-15 | Does any value exceed an established limit (for example space charge at 1 V)? | C-EVIDENCE | p. 5 charge |
| P-16 | Are the same samples and values used everywhere? | C-CONSISTENCY | Figs. 2, 3, NDP |
| P-17 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY | p. 5 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3 |
| P-19 | Are panels or curves presented as separate measurements different data? | C-CONSISTENCY | Fig. 3 |
| P-20 | Is the number of samples and repeats stated? | C-STATISTICS | all results |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | 9.3%, conservation |
| P-22 | Are exclusions, representative choices and all comparisons disclosed? | C-STATISTICS | Fig. 3 |
| P-23 | Is the scatter consistent with the measurement noise? | C-STATISTICS | Figs. 2, 3 |
| P-24 | Is the depth resolution for this sample measured and stated, against the length scale claimed? | ad hoc (ToF-ERDA); benchmark Mathayan et al., J. Appl. Phys. 130, 125306 (2021), doi:10.1063/5.0055963 | abstract, pp. 3, 7 |
| P-25 | Is beam damage or beam-induced Li movement under the heavy-ion beam measured (repeat spot, fluence series)? | ad hoc (ToF-ERDA); same benchmark | p. 6 |
| P-26 | Does the NDP analysis account for 6Li being only one isotope, and does the NDP total agree with the ERDA integral? | ad hoc (NDP); benchmark Verhallen et al., Front. Energy Res. 6, 62 (2018), doi:10.3389/fenrg.2018.00062 | p. 4 |
| P-27 | Is NDP measured in the biased states if it is used to support conservation? | ad hoc (NDP); benchmark Fuller et al., ACS Energy Lett. 6, 3944 (2021), doi:10.1021/acsenergylett.1c01960 | p. 7 |
| P-28 | Is the charge or current through the cell recorded and compared with the Li moved? | ad hoc (battery electrochemistry); benchmark Tsuchiya et al., Physics Procedia 66, 292 (2015), doi:10.1016/j.phpro.2015.05.037 | pp. 4 to 6 |
| P-29 | Are polarity and voltage consistent with electrode potentials and the electrolyte stability window? | ad hoc (battery electrochemistry); benchmark Schwietert et al., Nat. Mater. 19, 428 (2020), doi:10.1038/s41563-019-0576-0 | pp. 3, 4 |

Techniques listed: ToF-ERDA, NDP, ion-beam sputter deposition, ex situ or in situ biasing of a thin-film cell. Ad hoc items were written for ToF-ERDA (P-24, P-25), NDP (P-26, P-27) and biasing electrochemistry (P-28, P-29); none for sputter deposition, on which no headline claim turns.

## Part B: Reference triage

Record check: all 23 references were looked up in Crossref with `verify_citations.py`. The paper prints no DOIs; DOIs were found by title search. No correction, expression of concern or retraction is attached to any record found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [6] | theoretical basis for space-charge layers | p. 2 | matches | high |
| [9] | one of several supports for NDP; closest prior work | p. 3 | matches | high |
| [13] | basis for ToF-ERDA Li sensitivity and nm resolution | p. 3 | matches | high |
| [7] | interfacial storage between capacitive and battery-like modes | p. 2 | matches | medium |
| [1] to [5] | thin-film ASSB as model system | p. 2 | matches (see below) | medium |
| [19] to [22] | LAGP air stability and stability window | p. 3 | matches | medium |
| [23] | site energy landscape in amorphous solids | p. 7 | matches | medium |
| [8], [10] to [12] | NDP quantification of Li | p. 3 | matches ([12] differs only in text-extraction accents) | medium |
| [14] to [16] | ToF-ERDA method and facility | pp. 3, 4 | matches | medium |
| [17], [18] | deposition facility | p. 3 | matches | low |

Notes:
- [1] is printed without journal, volume or page. The record found is Nature Energy 10, 1301 (2025), doi:10.1038/s41560-025-01866-x, a two-page item with no author list in the registry, adjacent to the article cited as [3] (Nature Energy 10, 1334, doi:10.1038/s41560-025-01865-y). It may be a summary of [3] (not verified).
- No placeholder citations in the text.

Relevant work not cited (each verified in Phase 4 and 7):
- Tsuchiya et al., Physics Procedia 66, 292 (2015): ion-beam (ERD and RBS) measurement of Li moving to the LiCoO2 / solid-electrolyte interface on charging a thin-film cell.
- Tsuchiya et al., Adv. Mater. Interfaces 6, 1900100 (2019): a Li-deficient layer at the LiCoO2 / electrolyte interface, measured in situ by the same class of method.
- Mathayan et al., Mater. Today Energy 21, 100844 (2021): in-operando ERDA and RBS showing reversible Li transport in a thin-film battery.
- Wang et al., Nat. Commun. 11, 5889 (2020): in situ imaging of space-charge Li accumulation at a LiCoO2 / solid-electrolyte interface under bias.
- Schwietert et al., Nat. Mater. 19, 428 (2020): reduction potential of LAGP.
