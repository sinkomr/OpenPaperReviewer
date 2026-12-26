# Phase 1: checklist and reference triage

## Part A: Checklist
Techniques the paper uses: series-nanowire PNR detection; time-over-threshold (dual-edge) readout; arrival-time jitter with edge and CFD discrimination; mixture-model photon-number assignment. Ad hoc items (P-20 to P-27) are written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available and their location stated? | C-AVAILABILITY | all |
| P-2 | Is the analysis reproducible from the description or code? | C-AVAILABILITY | Sec. III |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | jitter, delays, boundaries, μ |
| P-4 | Are uncertainties propagated? | C-UNCERTAINTY | μ, posterior |
| P-5 | Is instrument calibration or system response described? | C-UNCERTAINTY | jitter |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | PNR assignment |
| P-7 | Are alternatives to headline interpretations tested? | C-CONTROLS | CFD advantage, jitter trend |
| P-8 | Is every processing step described? | C-PROCESSING | fits, offsets |
| P-9 | Do features survive other processing choices? | C-PROCESSING | boundaries, leakage |
| P-10 | Is evidence in proportion to each claim? | C-EVIDENCE | abstract |
| P-11 | Do conclusions match results? | C-EVIDENCE | Sec. IV |
| P-12 | Do values agree everywhere they appear? | C-CONSISTENCY | text, figures |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | μ, ratios |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 6, 7 |
| P-15 | Is the number of events per result stated? | C-STATISTICS | Figs. 3–6 |
| P-16 | Are conclusions based on effect sizes with uncertainty? | C-STATISTICS | jitter trend |
| P-17 | Are analysis choices disclosed? | C-STATISTICS | thresholds, fits |
| P-18 | Is the scatter consistent with the noise? | C-STATISTICS | Figs. 4, 7 |
| P-19 | Are any values beyond established limits? | C-EVIDENCE | jitter |
| P-20 | Is click number (fired pixels) kept distinct from incident photon number? Benchmark: Tiedau et al. [C-001]. | ad hoc | assignment |
| P-21 | Is assignment error reported per class, and validated against something independent of the fitted model, such as click statistics at several intensities? Benchmarks: [C-003], [C-005]. | ad hoc | Figs. 4, 5 |
| P-22 | Is the trigger level for jitter measurements scanned or justified? Benchmark: Mueller et al. [C-007]. | ad hoc | Fig. 6 |
| P-23 | Are CFD and edge timing compared on the same analogue chain? Judgement, related benchmark [C-007]. | ad hoc | Fig. 6 |
| P-24 | Is count-rate time walk quantified? Benchmark: [C-007]. | ad hoc | 8 MHz data |
| P-25 | Is the dual-edge readout placed against earlier dual-edge work? Benchmarks: [C-001], [C-002], [C-003]. | ad hoc | novelty |
| P-26 | Is the jitter-fit model justified against the data? Benchmark: [C-012], [C-005]. | ad hoc | EMG fits |
| P-27 | Is latency or real-time operation measured where claimed? Judgement (unverified). | ad hoc | abstract |

No core card dropped.

## Part B: Reference triage
Records were checked by identifier with `verify_citations.py`, using the DOIs hyperlinked in the PDF.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] Tiedau 2020 | source of time-above-threshold idea | p. 2 | matches | none found | high |
| [18] Schapeler 2024 | comparison: probabilistic PNR; μ_det method | pp. 2, 3, 4 | matches | none found | high |
| [17] Los 2024 | "two trigger levels on the rising edge" | p. 2 | matches | none found | high |
| [14] Hao 2024 | jitter by post-processing | pp. 1, 7 | matches | none found | medium |
| [16] Mueller 2023 | time walk; threshold dependence | pp. 1, 2, 4, 5 | matches | none found | high |
| [15] Sidorova 2025 | jitter depends on μ, threshold | pp. 1, 5 | matches | none found | medium |
| [23] Schapeler 2026 | EMG model | p. 4 | year of the journal version differs from the arXiv year only | none found | medium |
| [20] Sidorova 2017 | EMG model | pp. 3, 4 | matches | none found | medium |
| [24] Flaschmann 2023 | jitter falls with slew rate | p. 6 | matches | none found | medium |
| [13] Cahall 2017 | statistical PNR | p. 1 | matches | none found | medium |
| [11] Jahanmirinejad 2012 | SND concept, decay constant | pp. 1, 2 | matches | none found | medium |

Background, low priority: [1], [2], [4]–[10], [12], [21], [22], [25], [26] (records match). [3] does not match its hyperlinked DOI (10.1109/ICNC.2015.7378022 is "Optical quantum computing", first author Dongyang Wang, 2015; the list gives J. L. O'Brien, 2016) [C-014]. [7] is printed without a journal name (DOI resolves to Nano Letters).

Incomplete citations: [7] as above.

Relevant work not cited: Sauer et al., arXiv:2310.12472 [C-003], which classifies single-shot events from rising- and falling-edge time tags of an SNSPD.
