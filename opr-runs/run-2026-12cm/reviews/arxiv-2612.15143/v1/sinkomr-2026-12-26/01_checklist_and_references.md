# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: availability, consistency, controls, evidence, processing, statistics, uncertainty. Dropped as not applying: controls item 2 (protection against expectation: a device physics measurement with no subjective scoring).

Techniques used: vertical Pauli spin blockade readout; coherent shuttling; decoupled controlled-Z exchange measurement; randomized benchmarking (RB); EDSR g-tensor reconstruction; occupancy tuning; effective-mass modelling. Ad hoc items written for RB, shuttling, exchange, g-tensor, modelling.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code for the main results in a repository? | availability 1 | Data availability |
| P-2 | Is the analysis described or coded well enough to repeat? | availability 2 | SI, Zenodo |
| P-3 | Are the same samples, conditions and values used everywhere? | consistency 1 | whole paper |
| P-4 | Can quoted derived numbers be recomputed? | consistency 2 | Fig. 3, Table S3, SI 6.3 |
| P-5 | Do figures show what the text says? | consistency 3 | Figs. 1-4 |
| P-6 | Do separate panels show separate data? | consistency 4 | Figs. 2, 3 |
| P-7 | Is there a comparison where the effect should be absent? | controls 1 | shuttling, exchange, neighbours |
| P-8 | Are ordinary alternatives to each headline interpretation tested by a measurement? | controls 3 | gz layer dependence, occupancy rotation |
| P-9 | Is evidence in proportion to tier-3 claims? | evidence 1 | G-01, F-06 |
| P-10 | Is there more than one independent line of evidence per headline claim? | evidence 2 | shuttling, PSB |
| P-11 | Do conclusions match results in scope and strength? | evidence 3 | abstract, conclusion |
| P-12 | Do any values exceed established limits? | evidence 4 | RB fidelities |
| P-13 | Is every processing step described? | processing 1 | RB, PSB threshold, g fits |
| P-14 | Is raw data available for headline results? | processing 2 | Zenodo |
| P-15 | Do features survive processing choices? | processing 3 | thresholds, fits |
| P-16 | Are numbers of independent devices and repeats stated? | statistics 1 | whole paper |
| P-17 | Are effect sizes with uncertainties given? | statistics 2 | layer comparisons |
| P-18 | Are selection choices disclosed? | statistics 3 | operating points |
| P-19 | Does the scatter fit the measurement? | statistics 4 | Figs. 3, S9-S13 |
| P-20 | Does each value carry an uncertainty? | uncertainty 1 | Fig. 3e, Table S9 |
| P-21 | Are uncertainties propagated, including set-point dependence? | uncertainty 2 | g-tensor angles |
| P-22 | Is the field and gate calibration described? | uncertainty 3 | SI 1, SI 6 |
| P-23 | Is the RB gate count per Clifford consistent with the stated primitive set? | ad hoc (RB; Epstein et al., arXiv:1308.2928) | SI 5.4 |
| P-24 | Do the RB runs share one stated operating point across sites? | ad hoc (RB; unverified judgement) | SI 5 |
| P-25 | Is hopping or coherent transfer shown where vertical gates are claimed? | ad hoc (shuttling; Wang et al., arXiv:2402.18382) | SI 2.3, conclusion |
| P-26 | Is independent tuning of one coupling shown with the other held fixed? | ad hoc (exchange; unverified judgement) | Fig. 2n-p |
| P-27 | Is the g-factor occupancy dependence separated from voltage-setting dependence? | ad hoc (g-tensor; Sommer et al., arXiv:2602.09913) | Tables S6, S9 |
| P-28 | Is the model constrained by more data than it has parameters? | ad hoc (modelling; unverified judgement) | SI 7-9 |

## Part B: Reference triage

Record lookups for all 53 main-text references were run with verify_citations.py (Crossref and arXiv). All match the cited records. Notice found: a published correction on [2] (doi:10.1038/s41928-022-00772-4), a background reference; no claim of this paper leans on its content. No retraction or expression of concern was reported for any reference.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [29] Tidjani et al., arXiv:2512.01634 (2025) | heterostructure; prior 3D array | Intro, Methods | matches | high |
| [7] Wang et al., Science 385, 447 (2024) | hopping gate; 45° condition | Sec. II, IV | matches | high |
| [28] Ivlev et al., APL 125, 023501 (2024) | prior vertical dots | Intro, Sec. I | matches | high |
| [27] Tidjani et al., PRApplied 20, 054035 (2023) | prior vertical dot | Intro | matches | high |
| [52] Sommer et al., Nano Lett. 26, 8117 (2026) | occupancy controls g | Sec. IV | matches | high |
| [53] John et al., Nat. Commun. 16, 10560 (2025) | occupancy controls g | Sec. IV | matches | high |
| [26] Tosato et al., AQT 5, 2100167 (2022) | confinement differs with well width | Intro, Sec. I | matches | medium |
| [39], [45] | g-tensor model | Sec. III | matches | medium |
| [20], [46]-[48] | hyperfine sweet spot | Sec. III | matches | medium |
| [31] | virtualization method | Sec. I | matches | medium |
| [32]-[35] | PSB | Sec. I | matches | medium |
| [37], [38] | shuttling protocol | Sec. II | matches | medium |
| [40]-[42] | decoupled CZ | Sec. II | matches | medium |
| [49]-[51] | electrostatic g engineering | Sec. IV | matches | medium |
| [24], [25] | vertical-dot theory | Intro | matches | medium |

Background, low priority (records match): [1]-[6], [8]-[19], [21]-[23], [30], [36], [43], [44].

Incomplete citations: none found (ref [18] has no volume, as an online-first article).

Relevant uncited work: none named. Reference [29] is cited but its inter-well shuttling result is not described (see claim G-01).
