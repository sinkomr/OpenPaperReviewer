# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Card C-CONSISTENCY item 4 (separate data) and C-CONTROLS item 2 (blinding) are included although they have little to act on.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and code available, and where? | C-AVAILABILITY | p.23 |
| P-2 | Are analysis steps described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Does each headline quantity carry an uncertainty and its origin? | C-UNCERTAINTY | Figs. 3, 4 |
| P-4 | Are uncertainties carried into derived values (α, a, n, R_SCC)? | C-UNCERTAINTY | Figs. 1–4 |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS | Fig. 3 |
| P-7 | Were allocation or analysis protected against expectation? | C-CONTROLS | devices |
| P-8 | Are ordinary alternatives (leakage, thermal, trapped charge, resistivity) tested by measurement? | C-CONTROLS | p.10 |
| P-9 | Is every processing step (loop averaging, ΔV extraction, HLN fit) described? | C-PROCESSING | Figs. 2–4 |
| P-10 | Is unprocessed data shown for headline results? | C-PROCESSING | Figs. 3, 4 |
| P-11 | Do results survive reasonable processing choices? | C-PROCESSING | HLN fit |
| P-12 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | abstract |
| P-13 | Is there more than one independent line of evidence per headline claim? | C-EVIDENCE | abstract |
| P-14 | Do abstract and conclusions match results? | C-EVIDENCE | abstract, p.13 |
| P-15 | Are values beyond established limits flagged and explained? | C-EVIDENCE | carrier density, a |
| P-16 | Are samples and values the same everywhere? | C-CONSISTENCY | throughout |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | Figs. 1–4 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-19 | Do separately presented panels show different data? | C-CONSISTENCY | Figs. 3B, S9 |
| P-20 | Number of independent devices per result? | C-STATISTICS | Figs. 3D, 4 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | Fig. 4 |
| P-22 | Are data selection and exclusion disclosed? | C-STATISTICS | Fig. 3D |
| P-23 | Is the scatter consistent with the quoted error bars? | C-STATISTICS | Figs. 3, 4 |

Ad hoc items (techniques: nonlocal magnon spin transport; weak-antilocalization analysis; XRD reciprocal-space mapping).

| Item | Question | Source | Benchmark |
|---|---|---|---|
| P-24 | Are electrically driven (linear, current-odd) and thermal (quadratic) nonlocal signals separated? | ad hoc | Cornelissen et al., doi:10.1038/nphys3465 |
| P-25 | Are conversion materials compared at matched drive and spacing, with resistivity and geometry accounted for? | ad hoc | Mosendz et al., arXiv:1009.5089 (ISHE voltage depends on layer resistance) |
| P-26 | Is the HLN prefactor read consistently, and the theory used only where conductance well exceeds e²/h? | ad hoc | Kim et al., doi:10.1103/PhysRevB.84.073109 (prefactor per channel); the conductance condition is reviewer judgement, unverified |
| P-27 | Do indexed peak positions agree with the stated lattice constants? | ad hoc | Park et al., arXiv:1212.0481 |
| P-28 | Is leakage current through the ferroelectric measured in both polarization states? | ad hoc | reviewer judgement, unverified |

## Part B: Reference triage

Record check by `verify_citations.py` on DOIs; the DOIs were supplied by the reviewer because the paper prints none.

| Ref | Role | Cited | Record | Notice | Priority |
|---|---|---|---|---|---|
| 26 Huang 2024 | comparison data, efficiency, method | pp.8–12 | matches | none found | high |
| 24 He 2011 | typical carrier density | p.7 | matches | none found | high |
| 25 Roy 2013 | typical carrier density | p.7 | matches | none found | medium (no open copy) |
| 28 Kim 2011 | channel counting | p.7 | matches | none found | high |
| 32 Zhang 2010 | surface–bulk interplay | p.9 | matches | erratum 10.1038/nphys1779 | medium |
| 37 Farzaneh 2020 | theoretical spin Hall angle | p.10 | matches | none found | medium |
| 19 Husain 2024 | geometry; thermal-origin argument | pp.3, 10 | matches | none found | medium |
| 22 Meisenheimer 2024 | BFO parameters, comparison | pp.5, 12 | matches | none found | low |
| 39 Husain 2026 | spin-conversion argument | p.10 | matched by author and year to doi:10.1038/s41563-026-02531-8 (the paper prints no title) | author correction 10.1038/s41563-026-02612-8 | medium |
| 14 Noyan 2025 | bulk conduction | pp.9, 10 | matches by journal, volume, page (doi:10.1021/acs.nanolett.4c05557) | none found | low |
| 23 Pandey 2023 | upturn interpretation | p.6 | matches (doi:10.1088/1361-648X/acd50a) | none found | low |

Background, low priority, records matching and no notice found: 1–13, 15–18, 20, 21, 27, 29–31, 33, 34, 36, 38, 40, 41 (17: doi:10.1021/acsnano.5c14307; 36: doi:10.1038/s41467-024-50372-3). Reference 35 duplicates reference 13.

Placeholders or faults: reference 13 and 35 are the same paper; text calls "Bi2FeO3" what is BiFeO3 (p.12); "Fig. 5" does not exist.

Relevant work not cited: Lee et al. (arXiv:1205.4258), in-situ ARPES showing a Dirac cone in 5–10 quintuple-layer Bi2Te3; a reader would expect it where the paper invokes hybridization at 5 nm.
