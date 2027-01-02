# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: first-principles point-defect thermodynamics (ad hoc P-19 to P-21), hybrid-functional topology classification (P-22, P-23), flux growth and resistivity transport (P-24 to P-26).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis/computation described well enough to repeat? | C-AVAILABILITY | Methods, SI |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | Figs. 3, 4 |
| P-4 | Are uncertainties carried into phase assignments? | C-UNCERTAINTY | Fig. 3b,d |
| P-5 | Is there a control in which the effect should be absent? | C-CONTROLS | Fig. 4 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Fig. 4 |
| P-7 | Is each processing step (normalization, guide line) described? | C-PROCESSING | Fig. 4c,d |
| P-8 | Are unnormalized data shown? | C-PROCESSING | Fig. 4c |
| P-9 | Is the evidence in proportion to each headline claim? | C-EVIDENCE | abstract, p. 6-7 |
| P-10 | Is there more than one independent line of evidence? | C-EVIDENCE | headline claims |
| P-11 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-12 | Are samples and values the same everywhere? | C-CONSISTENCY | p. 6, Fig. 4 |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | Fig. 3d, 4d |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-15 | Do separate measurements show separate data? | C-CONSISTENCY | Fig. 4c |
| P-16 | Is the number of samples per condition stated? | C-STATISTICS | Fig. 4d |
| P-17 | Does the scatter fit the trend claimed? | C-STATISTICS | Fig. 4d |
| P-18 | Are analysis choices (which samples shown) disclosed? | C-STATISTICS | Fig. 4 |
| P-19 | Are chemical-potential limits set by the stability of ZrTe5 against competing phases? | ad hoc (C-001) | Figs. 2d, 4a |
| P-20 | Is the Fermi level obtained from charge neutrality with concentrations? | ad hoc (C-001) | abstract, p. 3-5 |
| P-21 | Are supercell-size and charged-cell corrections tested? | ad hoc (C-001) | Fig. 3 |
| P-22 | Are Z2 invariants (or parities) shown for each WTI/STI assignment? | ad hoc (C-002) | Fig. 3b-d |
| P-23 | Is the assignment robust to functional and lattice constants? | ad hoc (unverified judgement) | Fig. 3b |
| P-24 | Do Hall or thermopower data give carrier sign and density? | ad hoc (C-004) | Fig. 4 |
| P-25 | Is composition or defect density measured? | ad hoc (C-003) | Fig. 4 |
| P-26 | Are source purity and growth profile held fixed across the series? | ad hoc (C-005) | Fig. 4 |

No core item dropped. No user concerns.

## Part B: Reference triage

Record check by DOI lookup (scripts/verify_citations.py). The paper prints no titles or DOIs; identifiers were found by journal, volume and page.

| Ref | Role and where cited | Record | Notices | Priority |
|---|---|---|---|---|
| [32] Zhang 2021 | sole support for external-strain route (p. 7); hole-doped WTI (p. 2); flux samples hole-doped (p. 6) | matches | none reported | high |
| [33] Galeski 2021 | electron-doped WTI (p. 2); flux samples hole-doped (p. 6) | matches | none reported | high |
| [34], [35], [36] | electron-doped WTI (p. 2); gap smaller than theory (p. 5) | [34], [35] match; [36] not found at AIP Adv. 8, 055015; the nearest record (8, 125110) has a partly different author list and is not confirmed to be the same work (C-024) | none reported | medium |
| [37]-[39] | electron-doped STI (p. 2) | match; [39] is the same work as [29] | none reported | medium |
| [40]-[43] | hole-doped STI/WTI (p. 2); gap (p. 5) | match | none reported | medium |
| [44] Shahi 2018 | CVT vs flux (p. 2) | matches | none reported | high |
| [45] Cheng 2020 | CVT vs flux (p. 2) | record is a study of AlN thermal conductivity | none reported | high |
| [46] Jo 2024 | defect compression, HfTe5 (p. 5) | matches | none reported | medium |
| [47] Salzmann 2020 | CVT vs flux (p. 2) | matches | none reported | high |
| [48], [49] | CVT vs flux (p. 2); gap (p. 5) | match | none reported | medium |
| [50] Mutch 2019 | strain-driven transition (p. 5) | matches; same work as [26] | none reported | medium |
| [51]-[53] | flux samples hole-doped (p. 6) | match; [51]=[30], [53]=[27] | none reported | high |
| [54] Miller 2018 | iodine doping (p. 7) | match except the author is printed "Mille" | none reported | medium |
| [55] Xing 2024 | source of the S74 data (Fig. 4) | matches | none reported | high |

Background, low priority: [1]-[31] (except those above). Of these, records matched for [1], [5], [7], [8], [17], [24]-[27], [29]-[31]; [2]-[4], [6], [11]-[13], [21]-[23], [28] agreed with a bibliographic search; [9], [10], [14]-[16], [18]-[20] not checked.

- Incomplete or placeholder citations: none. Duplicated entries: [26]/[50], [27]/[53], [29]/[39], [30]/[51].
- Relevant uncited work: Mutch et al., arXiv:2101.02681 (C-005), which reports that source purity was the most important growth parameter for carrier density in flux-grown ZrTe5; a reader would expect it next to a flux-ratio series.
