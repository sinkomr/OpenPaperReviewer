# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: analog-circuit emulation of memristive units; multiport impedance measurement and circuit-Laplacian reconstruction; numerical circuit and reservoir simulation. Ad hoc items are written for all three. No core item dropped except blinding (C-CONTROLS 2), which does not apply to circuit measurements.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY 1 | p. 31 |
| P-2 | Are code and parameters sufficient to redo the analysis and simulations? | C-AVAILABILITY 2 | Methods |
| P-3 | Are sample names, numbers and values the same everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | Secs. II-V |
| P-5 | Do figures show what the text says, with units and scales? | C-CONSISTENCY 3 | Figs. 2, 4, 5 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 4, 5 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Figs. 3, 5, 6 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | Secs. III-V |
| P-9 | Is evidence in proportion to each claim, with independent lines? | C-EVIDENCE 1, 2 | headline claims |
| P-10 | Do conclusions match results? | C-EVIDENCE 3 | abstract, Sec. VI |
| P-11 | Any value beyond established limits? | C-EVIDENCE 4 | Fig. 6 |
| P-12 | Is every processing step described, raw data shown, and features robust? | C-PROCESSING 1-3 | Fig. 4d,h,l; Fig. 5 |
| P-13 | Is the number of independent units stated? | C-STATISTICS 1 | Secs. II, IV |
| P-14 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Figs. 3, 6 |
| P-15 | Are analysis choices disclosed (parameter selection, representative examples)? | C-STATISTICS 3 | Secs. III, V |
| P-16 | Is scatter consistent with measurement noise? | C-STATISTICS 4 | Figs. 2c, 4, 5 |
| P-17 | Do measured values carry uncertainties and propagation? | C-UNCERTAINTY 1, 2 | Figs. 2c, 4, 5 |
| P-18 | Are instruments and components calibrated or tolerances given? | C-UNCERTAINTY 3 | Methods |
| P-19 | Is a memristive element characterised by switching, retention, repeatability and device-to-device spread? Related reading: Lanza et al. 2019 (C-008, abstract only). | ad hoc | Sec. II A |
| P-20 | Is the circuit Laplacian comparison made with stated component values and a prediction for the same circuit? Benchmark: Lee et al. 2018 (C-007). | ad hoc | Sec. IV |
| P-21 | Is the reservoir compared with baselines that isolate what the dynamics add (memory and nonlinearity)? Benchmark: Du et al. 2017 (C-004). | ad hoc | Sec. V |

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [2] Pershin et al. 2009 | basis of threshold rule, Eq. 2 | Sec. II A | matches | none | high |
| [40] Dowling & Pershin 2022 | basis of Eq. 2 and of signed-feedback ordering | Intro, Sec. II A | matches | none | high |
| [18] Smejkal et al. 2022 | theoretical basis for AFM/AM distinction | Intro | matches | none | high |
| [41] Du et al. 2017 | basis of memristor reservoir computing | Intro | matches | none | medium |
| [48] Rikvold et al. 2016 | Husimi-Temperley interaction | Sec. III | matches | none | medium |
| [36] Lee et al. 2018 | topolectrical circuit Laplacian | Intro | matches | none | medium |
| [39] Onsager 1944 | one of two supports for feedback ordering | Intro | matches | none | low |
| [28] Feng et al. 2022 | background, altermagnet transport | Intro | matches | correction (doi:10.1038/s41928-022-00907-7; C-009: figure brackets and one formula) | low |
| [22] Zhou et al. 2024, [38] Jiang et al. 2026 | background | Intro | matches | none | low |

Background, low priority, not checked (no DOI or arXiv identifier printed): [1], [3]-[17], [19]-[21], [23]-[27], [29]-[35], [37], [42]-[45], [47], [49], [50]. [46] is the unsupplied supplement.

Incomplete or placeholder citations: [46] "Supplementary Materials" has no content or link.

Relevant work not cited: M. Hiraishi et al., "Nonmagnetic ground state in RuO2 revealed by muon spin rotation" (C-006): refs [22] and [28], cited for altermagnetic responses, concern RuO2, whose magnetic order that work disputes.
