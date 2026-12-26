# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the headline rests on: four-terminal DC and lock-in AC transport on high-resistance samples in a diamond anvil cell; swept I-V hysteresis; relaxation-time extraction; DFT magnetic energetics. Ad hoc items were written for these. XRD is covered by the core cards.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | p12 |
| P-2 | Do tau, loop areas, R and pressures carry uncertainties? | C-UNCERTAINTY | Figs 2-5 |
| P-3 | Are uncertainties and model assumptions carried into tau and the slowing factor? | C-UNCERTAINTY | Fig 5d |
| P-4 | Is there a matched control where the effect should be absent (dummy RC, ambient with the same protocol, another contact permutation)? | C-CONTROLS | p4, SI Note 1 |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS | SI Note 1 |
| P-6 | Are offset subtraction, symmetrization and fitting steps described and robust? | C-PROCESSING | Figs 3, 5 |
| P-7 | Is the evidence proportionate to "intrinsic memory in a single crystal"? | C-EVIDENCE | abstract |
| P-8 | Do conclusions match results? | C-EVIDENCE | Discussion |
| P-9 | Do the same conditions give the same values across figures and text? | C-CONSISTENCY | Figs 2, 5, S2, S5, S6 |
| P-10 | How many independent crystals and loadings? | C-STATISTICS | Methods |
| P-11 | Are contact resistances reported and shown not to set phase shifts, loop opening or negative voltage at high R? | ad hoc; benchmark: unverified judgement | Methods |
| P-12 | Is the zero-current "memory" tested by holding the current and watching the decay? | ad hoc; benchmark: Sun 2020 review of non-zero-crossing loops (C-010) | Fig 3 |
| P-13 | Does the relaxation model used for tau reproduce the measured loop shapes and frequency dependence? | ad hoc; benchmark: unverified judgement (linear-response derivation) | Eqs 1-4 |
| P-14 | Is a thermoelectric or heating origin bounded quantitatively? | ad hoc; benchmark: Grafenhorst 2026 thermopower (C-001) | SI Note 1 |
| P-15 | Are DFT energy differences converged and robust to U? | ad hoc; benchmark: Chen 2024 magnetism of EuCd2P2 (C-004) | Fig 6 |

No core card was dropped.

## Part B: Reference triage

Record check: the 53 references with a DOI or arXiv identifier were run through verify_citations.py. All match except [21] (arXiv record year 2025, cited as 2026; the work is cited as a PRL 2026 article with an arXiv identifier). [12], [13] and [19] have no identifier and were not checked. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] Grafenhorst 2026 | source of the thermopower scale used to exclude thermoelectric origin | SI Note 1 | matches | none found | high |
| [25] Wang 2021 | EuCd2P2 ambient CMR, TN | p2 | matches | none found | medium |
| [29] Sunko 2023 | FM correlations near the resistivity peak | p3 | matches | none found | medium |
| [30] Kopp 2026 | polaron percolation | p3, p5, p7 | matches | none found | medium |
| [26] Usachov 2024 | near-degenerate FM/AFM | p7 | matches | none found | medium |
| [32] Chen 2024 | competing magnetism | p3 | matches | none found | medium |
| [39] Gati 2021 | pressure-induced FM in EuCd2As2 | p6 | matches | none found | medium |
| [36] Sun 2020 | origins of non-zero-crossing loops | p4 | matches | none found | high |
| [37] Valov 2013 | emf-driven non-zero crossing | p4 | matches | none found | high |
| [11] Levy 2002 | manganite memory | p2, p7 | matches | none found | medium |
| [15] Song 2006 | current switching by Joule heating | p5, p7 | matches | none found | medium |
| [38] Yang 2006 | threshold electroresistance | p5, p7 | matches | none found | medium |
| [44] Schmalian 2000 | glassy dynamics without disorder | p8 | matches | none found | medium |
| [1] Dagotto 2001 | theoretical basis of CMR analogy | p7 | matches | none found | medium |

Background, low priority: [2]-[10], [14], [16]-[24], [27], [28], [33]-[35], [40]-[43], [45]-[56]. Records match except as noted above for [21]; [12], [13], [19] not checked.

Incomplete or placeholder citations: none found. [12], [13] and [19] carry no DOI.

Uncited work: none named. A search for other pressure-transport studies of EuCd2P2 found none.
