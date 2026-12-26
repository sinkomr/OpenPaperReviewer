# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: row-switching settling-time measurement, time-domain crosstalk measurement, SSA modulation curves. Ad hoc items were written for all three.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available or the analysis repeatable? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties and a stated calibration? | C-UNCERTAINTY | Figs. 1–5 |
| P-3 | Is there a control in which the effect is absent, and is the comparison like for like? | C-CONTROLS | Figs. 2, 4 |
| P-4 | Is every processing step (settling criterion, amplitude extraction, interpolation) described? | C-PROCESSING | Figs. 1, 2, 4 |
| P-5 | Do conclusions match results in strength and scope? | C-EVIDENCE | Abstract, Sec. 3 |
| P-6 | Are samples, values and figure-to-text statements consistent and recomputable? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of independent units stated and the unit of comparison clear? | C-STATISTICS | Figs. 2, 4 |
| P-8 | Is t_sett defined by a stated error tolerance, identical for both systems, with the same electronics and wiring? | ad hoc (Doriese et al. 2016, doi:10.1007/s10909-015-1373-z) | Sec. 2.1 |
| P-9 | Is crosstalk compared with the benchmark at the same row time, by the same definition and method? | ad hoc (BICEP3, doi:10.3847/1538-4357/ac4886) | Sec. 2.2 |
| P-10 | Are inductive and settling-time crosstalk separated? | ad hoc (BICEP3; Durkin et al. 2024, doi:10.1007/s10909-024-03076-3) | Sec. 2.2 |
| P-11 | Is a claim of readout bandwidth or noise improvement backed by a bandwidth or noise measurement? | ad hoc (Doriese et al. 2016) | Sec. 2.1, 2.3 |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 4 (BICEP3, Ade et al. 2022) | sole source of the crosstalk benchmark; deepest 95 GHz maps | §1, §2.2 | matches | none seen | high |
| 3 (BK18, Ade et al. 2021) | source of r limit | §1 | matches | none seen | medium |
| 9 (Durkin 2023) | basis of mux21 | §1 | matches | none seen | medium |
| 10 (Durkin 2025) | support for RF rejection of differential paths | §2 | matches (no DOI printed; 10.1109/TASC.2025.3534173) | none seen | high (bears on the "first" claim) |
| 11 (Dawson 2019) | basis of hierarchical addressing | §2 | matches (10.1109/TASC.2019.2903394) | none seen | medium |
| 5 (Hui 2018) | BICEP Array design | §1 | matches | none seen | medium |
| 6, 7, 8 | TES and TDM proven by several experiments | §1 | match | none seen | low (checked in Phase 4) |

Background, low priority: refs 1, 2, 12 (records match; ref 12 is the MCE description, not opened).

Incomplete or placeholder citations: none. The statement that readout systematics are rising above the map noise floor (§1) carries no citation.

Relevant work not cited:
- M. Durkin et al., "Physical Neighbor Crosstalk in Time Division Multiplexed SQUID Arrays for TES Readout", J. Low Temp. Phys. (2024), doi:10.1007/s10909-024-03076-3: crosstalk mechanisms in the same family of multiplexers.
- M. Tristram et al., "Improved limits on the tensor-to-scalar ratio using BICEP and Planck", arXiv:2112.07961: a tighter limit on r than the one called world-leading.
