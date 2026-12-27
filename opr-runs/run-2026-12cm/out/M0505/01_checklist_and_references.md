# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: pulsed-field polar MOKE with a fibre Sagnac interferometer (ad hoc items P-9 to P-12); pulsed-field magnetometry (taken from Ref. [14], no items); SQUID magnetometry (no items).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available, and where? | C-AVAILABILITY | whole paper |
| P-2 | Can the analysis be repeated from code or description? | C-AVAILABILITY | p. 2, S2 |
| P-3 | Do figures show what the text says, and do numbers agree across sections? | C-CONSISTENCY | Figs. 1-4, S2-S7 |
| P-4 | How many independent shots and samples support each result? | C-STATISTICS | Figs. 3, S4 |
| P-5 | Do the reported quantities carry uncertainties? | C-UNCERTAINTY | Kerr angles, fields |
| P-6 | Is each processing step described and visible against raw data? | C-PROCESSING | S2 |
| P-7 | Are temperature and field calibrations described? | C-UNCERTAINTY | p. 2 |
| P-8 | Do conclusions go no further than results? | C-EVIDENCE | abstract, p. 5 |
| P-9 | Is there a reference or blank measurement and a stated time resolution excluding transient instrumental response? | ad hoc (fibre Sagnac in pulsed field) [C-001] | p. 2, Fig. 2 |
| P-10 | Are the background slope and zero level fixed per insertion and per shot, and stated? | ad hoc [C-001] | S2, S6 |
| P-11 | Is a change of Kerr angle separated from changes of the optical constants (σxy and σxx, sublattice selectivity)? | ad hoc [C-004] | pp. 3-4 |
| P-12 | Are MOKE and magnetization compared on the same volume, temperature and pulse shape? | ad hoc [C-006] | Fig. 2, Fig. 1d |
| P-13 | Are alternatives tested by varying position, history or sample? | C-CONTROLS | pp. 3-4 |
| P-14 | Is a priority or novelty statement supported? | C-EVIDENCE | abstract |

Core-card items dropped: randomization and blinding, significance thresholds (no statistical tests), image duplication checks beyond P-3.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Chen et al. 2024 | bulk M, transition fields, 1.4 K remanence | pp. 1-5 | matches | none found | high |
| [25] Matsuura et al. 2023 | main outside support for the interface proposal | pp. 2, 4 | matches by title, authors (DOI 10.1038/s43246-023-00399-8, found by search) | none found | high |
| [27] Ikeda et al. 2026 | method and field-range benchmark | p. 2 | matches (found by search as arXiv:2509.07383) | none found | high |
| [38] Xia et al. 2006 | Sagnac properties | p. 2 | matches | none found | medium |
| [47] Ghara et al. 2023 | anisotropy argument | p. 4 | matches | none found | medium |
| [9] Watanabe et al. 2026 | MnTe analogy | p. 4 | matches | none found | medium |

Background, low priority: [1]-[8], [10]-[13], [15]-[24], [26], [28]-[37], [39]-[46], [48]. Records with a DOI or arXiv identifier that were looked up matched. No registry record was retrieved for the identifiers tried for [12] and [39]; these identifiers were supplied by this review, not by the paper's text as extracted, so no mismatch is recorded. A search found [12] under doi:10.1103/nnz3-tq7y. [39] was not confirmed (not checked).

Incomplete or placeholder citations: none seen.

Relevant work not cited: the sublattice-dependence of Kerr response in ferrimagnets [C-004], which a reader would expect beside the claim of response beyond magnetization scaling.
