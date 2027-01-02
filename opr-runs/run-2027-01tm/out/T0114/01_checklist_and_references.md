# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: C-CONTROLS 2 (no allocation or blinding applies to a band-structure measurement), C-STATISTICS 2 (no significance thresholds).

Techniques: laser ARPES (ad hoc items written), surface-Green's-function DFT (one item), flux growth (none: not a headline).

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data deposited and identified? | C-AVAILABILITY 1 | p. 9 |
| P-2 | Is the analysis described enough to repeat, and code available? | C-AVAILABILITY 2, C-PROCESSING 1 | p. 9, Fig. 4 |
| P-3 | Do headline quantities carry uncertainties and an energy-zero calibration? | C-UNCERTAINTY 1-3 | Fig. 4, p. 9 |
| P-4 | Is there a comparison where the flat band should be absent, and is it absent? | C-CONTROLS 1 | Fig. 5 |
| P-5 | Is each ordinary alternative for the flat feature tested by measurement? | C-CONTROLS 3 | Figs. 4, 5 |
| P-6 | Do processed results survive other choices, and are raw data shown? | C-PROCESSING 2-3 | Fig. 4a,e,f |
| P-7 | Is the evidence proportionate, and from more than one technique? | C-EVIDENCE 1-2 | whole |
| P-8 | Does each conclusion match a specific result? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-9 | Do text, captions and figures agree, with separate data in separate panels? | C-CONSISTENCY 1-4 | Figs. 2-5 |
| P-10 | Is any value beyond an established limit (for example resolution)? | C-EVIDENCE 4 | p. 9 |
| P-11 | Is the number of independent cleaves or samples stated, and how examples were chosen? | C-STATISTICS 1, 3, 4 | p. 9 |
| P-12 | Is flatness shown along both in-plane directions, with its bandwidth and momentum range set against the zone? | ad hoc; benchmark Kang et al., CoSn [C-002] | Fig. 4 |
| P-13 | Is surface versus bulk origin tested, e.g. by photon-energy (kz) dependence? | ad hoc; benchmark Jiang et al. [C-001] | Fig. 4 |
| P-14 | Is the energy resolution demonstrated on a reference Fermi edge, and is the near-E_F peak separated from the cutoff? | ad hoc; unverified judgement | Fig. 4e,f |
| P-15 | Is theory compared with data at the same momenta? | ad hoc; unverified judgement | Figs. 3, 4 |

## Part B: Reference triage

The record check used scripts/verify_citations.py on all references with a DOI or arXiv identifier: every identifier resolved with agreeing first author, year and (where comparable) title; no notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [33] Mar 1992 | source of lattice constants used in DFT | p. 2, 9 | matches | high |
| [51] Jiang 2014 | instrument description | p. 9 | matches | high |
| [30] Shipunov 2021 | lattice constants, prior work | p. 2 | matches | high |
| [28] Zhang 2024, [29] Liu 2016 | prior DFT and Weyl points | p. 2 | matches | high |
| [31] Behnami 2025 | superconductivity statement, Weyl identity | p. 2 | matches | medium |
| [8]-[11] | support for kagome and Lieb observations | p. 1 | matches | medium |
| [22] Xu 2020 | support for rarity in nonmagnetic Weyl semimetals | p. 1 | matches | medium |
| [23], [24], [34] | TaIrTe4 predictions | p. 2 | matches | low |
| [27] Xing 2019 | 1.54 K value | p. 2 | matches | low |

Background, low priority, records matching or not checkable: [1]-[7], [12]-[21], [25], [26], [32], [35]-[50] ([37] is a web page, not checked).

Incomplete or placeholder citations: none. Formatting errors in the list: "Co3So2S2" in [22] (the record reads Co3Sn2S2), "CSTI3BI5" in [11].

Relevant work not cited:
- Sales et al., Phys. Rev. Materials 5, 044202 (2021) [C-003]: tuning of kagome flat bands toward E_F by doping, which bears on the abstract's "only twisted layered materials".

A related preprint posted after this paper (not a missing citation): Yu et al., arXiv:2610.27096 [C-006], a surface flat band in the sister compound NbIrTe4.
