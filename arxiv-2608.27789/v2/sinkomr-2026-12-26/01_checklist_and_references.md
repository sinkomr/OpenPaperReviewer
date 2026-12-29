# Phase 1: Checklist and references

## Part A: Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to rewrite? | C-AVAILABILITY | frequency model, throughput projection, fits |
| P-3 | Does each headline quantity carry an explained uncertainty? | C-UNCERTAINTY | abstract, Tables I–III |
| P-4 | Are uncertainties and calibration constants carried into derived values? | C-UNCERTAINTY | f_pred, α_AB |
| P-5 | Are resistance, BDV and frequency calibrations described? | C-UNCERTAINTY | Secs. II, IV, V |
| P-6 | Is there a comparison where the ABAA effect should be absent? | C-CONTROLS | processor, couplers |
| P-7 | Were selection and expectation controlled? | C-CONTROLS | screening, best-per-edge |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | offset attribution, detuning–fidelity |
| P-9 | Are fits and processing described and robust? | C-PROCESSING | log fits, exponential fits |
| P-10 | Is the evidence proportionate and do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Is there more than one line of evidence for headline claims? | C-EVIDENCE | processor targeting |
| P-12 | Are samples and values consistent everywhere? | C-CONSISTENCY | whole paper |
| P-13 | Do recomputed numbers and figures agree with the text? | C-CONSISTENCY | Tables, Figs. 4, S1 |
| P-14 | Is the number of independent units stated? | C-STATISTICS | wafers, chiplets, edges |
| P-15 | Are effect sizes and tests reported with matching wording? | C-STATISTICS | Sec. V gates |
| P-16 | Is the frequency prediction validated on cryogenic data independent of its calibration? | ad hoc (ref. [20], Zhang et al. 2022) | App. A |
| P-17 | Is post-tuning aging characterized up to the time of cooldown? | ad hoc (ref. [28], Wang et al. 2024) | Secs. II, V |
| P-18 | Are interleaved-RB fidelities given with uncertainties and the method's bounds in mind? | ad hoc (Magesan et al. 2012, doi:10.1103/PhysRevLett.109.080505) | Fig. 4(e) |

Techniques: room-temperature resistance tuning (ABAA), resistance-to-frequency prediction, interleaved randomized benchmarking. Ad hoc items written for the last two and for aging. The scatter/duplicate-panel part of the statistics and consistency cards was applied within P-13; blinding (in P-7) does not strictly apply.

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [28] | basis of method; comparison values (7.7, 18.4 MHz) | Secs. I, II, V, App. | matches (arXiv:2407.06425) | none found | high |
| [27] | basis of method; coherence | I, II, V | matches | none found | medium |
| [32] | support for "microscopic mechanisms" | I | matches record; topic unrelated | none found | medium |
| [36] | BDV–RA correlation; oxidation dependence | IV | matches | none found | medium |
| [37] | BDV–RA correlation | IV | matches | none found | medium |
| [13] | coupler tolerance; CZ design | I, V, App. D | matches (arXiv:2604.05048) | none found | medium |
| [33] | fast and slow relaxation stages | II | matches | none found | low |
| [20] | prediction method; comparison | I, App. | matches | none found | medium |
| [19] | comparison | I, App. | matches | none found | low |

Other references, background, low priority. Records matched for [1], [15], [25], [26], [38], [39], [41]. Not checked (no identifier given): [2], [29], [31], [34]. Not checked (background only): [3]–[12], [14], [16]–[18], [21]–[24], [30], [35], [40].

Incomplete citations: none seen. "To be published separately" (42-wafer α_AB study, App. A) has no reference.

Uncited work: none named.
