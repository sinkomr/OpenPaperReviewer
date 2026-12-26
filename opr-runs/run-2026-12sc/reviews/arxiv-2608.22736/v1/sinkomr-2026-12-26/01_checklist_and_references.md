# Phase 1: Checklist and reference triage

Techniques behind the headline: low-temperature STM/STS with a superconducting tip (YSR and inelastic spin excitations), on-surface synthesis with bond-resolved imaging, BLBQ diagonalisation, and a two-site spin/superconductor model. Ad hoc items were written for STS of sub-gap states (P-4, P-5), spin excitations (P-7) and synthesis imaging (P-3).

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and the film characterized? | C-AVAILABILITY | whole paper |
| P-2 | Are calibration and uncertainty given for gaps and energies? | C-UNCERTAINTY | Figs. 1d, 3; S2 |
| P-3 | Are chain length and integrity identified by bond-resolved imaging, as done for these chains before (benchmark C-001)? | ad hoc | Figs. 2, S3-S14 |
| P-4 | Is sub-gap weight shown to be YSR by a same-object perturbation (tip approach, edge removal) (tip tuning as in C-004)? | ad hoc | Figs. 3b, S15, S16 |
| P-5 | Are overlapping peaks decomposed with a stated model, fit and uncertainty, accounting for the tip density of states? | ad hoc | S2 |
| P-6 | How many independent chains and ends stand behind each length and average? | C-STATISTICS, C-CONTROLS | Figs. 3d, S3-S16 |
| P-7 | Is each spin-excitation assignment (energy, sign, multiplicity) tested beyond energy position (benchmark C-001)? | ad hoc | Fig. 3; S4 |
| P-8 | Do plotted values, text values and model inputs agree, and can derived numbers be recomputed? | C-CONSISTENCY | Figs. 3d, 3e; S2 |
| P-9 | Is the detection limit stated where an absence is claimed? | C-EVIDENCE | Figs. 3b, 3d |
| P-10 | Is "decoupled from the superconductor" tested by a measurement? | C-EVIDENCE, C-CONTROLS | Fig. 4 |
| P-11 | Are the processing steps (alignment, normalization, gap scaling) described? | C-PROCESSING | Figs. 3b, 4 |

No core card was dropped. There are no user concerns.

## Part B: Reference triage

Record checks were made with `verify_citations.py` against DOI or arXiv records found through Crossref.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [13] Mishra 2021 | theory and synthesis basis; comparison | pp. 2-5, S4 | matches | publisher correction (doi:10.1038/s41586-021-04150-6) | high |
| [10] Huang 2026 | basis of two-impurity model | pp. 2, 3, 7, 10 | matches | none found | high |
| [46] von Oppen 2021 | basis of single-site model | p. 7 | matches | none found | high |
| [47] Trivini 2023 | method (tip tuning), model | p. 7, S5 | matches | none found | high |
| [49] Zhao 2024 | method (dehydrogenation) | p. 7 | matches | none found | medium |
| [52] Machens 2013 | sole support for a functional form | p. 9 | matches | none found | medium |
| [43] Aligia 2025 | support for topological origin | p. 5 | matches | none found | medium |
| [32] Liu 2023 | support for a statement of prior difficulty | p. 3 | matches | none found | medium |
| [34] Delgado 2013 | theory background | pp. 3, 5 | matches | none found | medium |

Background, low priority (records match where an identifier was found): [1]-[9], [11], [12], [14]-[27], [29], [31], [33], [35], [37]-[42], [44], [45], [50], [51], [53], [54]. [28] differs only in the form of the author name (record: "Yu Luh"). [30] (Rusinov, JETP 29, 1101) and [36] (PhD thesis) have no identifier and were not checked. [48] is a footnote, not a reference.

Incomplete or placeholder citations: none in the main text. The main text cites a "Section S6" that does not exist. The supplement's refs. [3] and [6] are the same work.

Relevant work not cited: H. Schmid et al., Quantum Yu-Shiba-Rusinov dimers, is cited in the supplement (its ref. [29]) but not in the main text; no further omission is named.
