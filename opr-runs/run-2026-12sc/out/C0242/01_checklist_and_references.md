# Phase 1: Checklist and reference triage

## A. Checklist

All seven core cards apply. Dropped within them: randomization and blinding (C-CONTROLS 2) and sample-size power calculations (C-STATISTICS 1, beyond stating how many crystals), which do not fit a two-crystal physics measurement.

Techniques: (i) cavity-perturbation loss-tangent measurement, (ii) TLS power and temperature fitting, (iii) XPS and ToF-SIMS. Ad hoc items written for (i) and (ii); (iii) is covered by the core cards.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code obtainable? | C-AVAILABILITY | Declarations |
| P-2 | Does each value carry a traceable uncertainty? | C-UNCERTAINTY | Tables 1-3 |
| P-3 | Is the power and photon-number calibration described and correct? | C-UNCERTAINTY | Eq. 10, Suppl. Table 1 |
| P-4 | Is there an empty-cavity or null measurement? | C-CONTROLS | Methods |
| P-5 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | surface, piezo, log |
| P-6 | Are processing steps described and validated? | C-PROCESSING | circle fit, decompression |
| P-7 | Is evidence in proportion to each headline claim? | C-EVIDENCE | abstract |
| P-8 | Do conclusions match specific results? | C-EVIDENCE | Discussion |
| P-9 | Are values the same everywhere, and recomputable? | C-CONSISTENCY | all |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-11 | Are replication and data selection disclosed? | C-STATISTICS | p. 5 |
| P-12 | Are participation ratios given with cryogenic permittivity and realistic uncertainty, with each field component? Benchmark: C-002, C-003 | ad hoc (i) | Table 3 |
| P-13 | Is surface or bulk location established by varying participation or surface treatment? Benchmark: C-003, C-006 | ad hoc (i) | abstract |
| P-14 | Is the background (walls, seams, holder) bounded by measurement in the loaded geometry? Benchmark: C-003 | ad hoc (i) | p. 11, p. 20 |
| P-15 | Are TLS fits constrained, and do loss and frequency shift give consistent TLS strength? Benchmark: C-004 | ad hoc (ii) | Fig. 3, Suppl. Note 4 |
| P-16 | Is saturable loss reported separately from power-independent loss? Benchmark: C-004 | ad hoc (ii) | Tables 1-2 |

## B. Reference triage

| Ref | Role | Cited at | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] Wang 2022 | sole support for the required-Q claim | pp. 1, 2, 13 | matches (arXiv 2206.15467 opened) | none seen | high |
| [29] Zorzetti 2023 | cavity design; prior LiNbO3 values | pp. 2, 3 | matches (arXiv 2302.12916) | none seen | high |
| [32] Crowley 2023 | TLS model; contrast on saturation | pp. 5, 7, 8 | matches (arXiv 2301.07848) | none seen | high |
| [31] Müller 2019 | theoretical basis (TLS) | pp. 2, 7 | not checked (no identifier given) | - | medium |
| [36] Faoro-Ioffe 2012 | basis of the strong-interaction reading | pp. 7, 13 | matches (arXiv 1201.5299) | none seen | high |
| [28] Wollack 2021 | TLS model; piezo loss | pp. 2, 5 | preprint year 2020 vs journal year 2021; otherwise matches | none seen | medium |
| [26] Yang 2023 | piezo loss in thin film | p. 2 | not checked (full text refused by network) | - | medium |
| [27] Scigliuzzo 2020 | piezo loss | p. 2 | matches (arXiv 1912.09119) | none seen | medium |
| [30] Goryachev 2015 | prior single-photon LiNbO3 | p. 2 | matches (arXiv 1504.07352) | none seen | medium |
| [46] Bafia 2024 | oxygen vacancies and TLS | p. 9 | matches (arXiv 2108.13352) | none seen | medium |
| [51] Bruno 2015 | photon-number formula | p. 12 | matches (arXiv 1502.04082) | none seen | medium |
| [49] Read 2023 | sapphire loss | p. 11 | matches (arXiv 2206.14334) | none seen | high |
| [42] de Leon 2021 | power dependence of fitted QTLS0 | p. 8 | not checked (copy refused by network) | - | medium |
| [47] Skryleva 2016 | excess Li | p. 9 | not checked (no open copy opened) | - | medium |
| [14] Xu 2021 | transducer demonstration | p. 2 | matches (doi 10.1038/s41467-021-24809-y) | none found | medium |

Background, low priority (not checked, no identifier given): [1]-[7], [9]-[13], [15]-[25], [33]-[35], [37]-[41], [43]-[45], [48], [50], [52].

Incomplete or odd citations: [34] (a thesis) is cited in the Fig. 1 caption for a filter statement; [11], [12] print the author as "Tsang & Mankei", which reads as one author's two names.

Relevant work not cited: Gruenke-Freudenstein et al. 2025 (arXiv:2501.08291, C-006), which separates bulk from surface TLS loss in LiNbO3 (acoustic resonators) and reports a bulk TLS limit. A reader would expect it beside a surface-only statement.
