# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: microwave mode-splitting transmission spectroscopy with coupled-mode fitting; field calibration; noise/sensitivity analysis; interferometric phase readout; scanning near-field imaging; electromagnetic simulation; stroboscopic (trFCS) time resolution. Ad hoc items are written for sensitivity, calibration, time resolution and scanning imaging.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | B0, A, 58 pT/√Hz, 130 ns, rise/fall, gain |
| P-3 | Is the field calibration described and traceable, and its uncertainty carried into maps? | C-UNCERTAINTY | Fig. 1b, maps |
| P-4 | Are there control measurements in which the effect should be absent? | C-CONTROLS | Fig. 3, Fig. 4 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | magnetic selectivity, fault, timing |
| P-6 | Is every processing step from spectra to map described, and raw data shown? | C-PROCESSING | maps, Fig. 3k, Fig. 4c |
| P-7 | Do abstract, text and conclusion state no more than the results show? | C-EVIDENCE | abstract, conclusion |
| P-8 | Is more than one independent measurement behind each headline? | C-EVIDENCE | maps, timing |
| P-9 | Do values, scales and units agree across figures and text? | C-CONSISTENCY | Figs. 1–4 |
| P-10 | Are numbers recomputable from what is given? | C-CONSISTENCY | splitting, gain |
| P-11 | Are separately presented measurements visibly different data? | C-CONSISTENCY | Figs. 3, 4 |
| P-12 | Is the number of repeats and of devices stated? | C-STATISTICS | amplifier, fault |
| P-13 | Is the sensitivity stated with operating point, bandwidth and readout mode, matched to the mode used for imaging? Benchmark: definition of sensitivity as noise-equivalent field per root bandwidth, Barry et al., arXiv:1903.08176 [C-008]. | ad hoc | Fig. 2c |
| P-14 | Is the calibration shown with data points, residuals and validity range (threshold, maximum, detuning)? Unverified judgement. | ad hoc | Fig. 1b |
| P-15 | Is time resolution measured with a transition faster than the claimed response, with a common time origin? Unverified judgement. | ad hoc | Fig. 3k |
| P-16 | Are spatial resolution, scan step and height effects quantified? Unverified judgement. | ad hoc | Figs. 3, 4 |

Dropped: core items on randomisation and blinding and on significance thresholds do not apply to these instrument measurements.

## Part B: Reference triage

Record checks were made with Crossref (scripts/verify_citations.py, plus bibliographic search where the paper gives no DOI). 49 records match (those first refused by rate limiting were looked up again in Phase 7; [33] is listed online in 2021 and cited by its 2022 volume). [18] differs in year only (cited 2011, record 2009) [C-009]. Notices seen in the search results: a published erratum to [45] (doi:10.1103/PhysRevX.13.029903) [C-010] and a publisher's note to [6] (doi:10.1103/PhysRevLett.99.249901) [C-011]; only their records were seen, so their content is not assessed. No other notice was checked for beyond the Crossref record.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [11] Rao et al. 2023 | theoretical basis of PIM, g relation, threshold | abstract, p.1–2 | matches | high |
| [3] Rao et al. 2025 | basis of trFCS method | abstract, p.2, p.4 | matches | high |
| [49] Xu et al. 2024 | sole citation for the 130-ns response sentence | p.4 | matches | high |
| [9] Bell & Bloom 1961 | sole citation for the gap statement | abstract, p.1 | matches | medium |
| [50] Hu et al. 2024 | rise/fall-time definition | p.6 | matches | medium |
| [42]–[44] | threshold for coherent splitting | p.2 | matches | medium |
| [38] Wang et al. 2024 | co-citation for g ∝ √ relation | p.1 | matches | medium |
| [19], [45]–[48] | loop noise limit, Allan analysis, CPW nodes | p.1–3 | matches | low |

Background, low priority: [1], [2], [4]–[8], [10], [12]–[18], [20]–[37], [39]–[41] ([18] year differs).

Incomplete citations: [5] prints a DOI in place of volume and article number; no placeholder found.

Relevant work not cited: none that I can name with a source opened in this run. ([27] is cited but not compared: it reports 1.1 ns time resolution with a single NV centre [C-012].)
