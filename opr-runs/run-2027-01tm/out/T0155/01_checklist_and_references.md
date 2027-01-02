# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: scanning nanoSQUID-on-tip magnetometry with gate modulation (headline); magnetization inversion from fringe fields; four-terminal transport; Hartree band model. Ad hoc items were written for the first two and the transport correlation. No core card was dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available in a repository? | C-AVAILABILITY | p. 11 |
| P-2 | Do headline numbers carry uncertainties, carried through calibration? | C-UNCERTAINTY | Figs. 1, 4 |
| P-3 | Is there a null or control where the effect should be absent? | C-CONTROLS | Figs. 4, 5, S3 |
| P-4 | Are alternatives to headline interpretations tested? | C-CONTROLS | abstract |
| P-5 | Is each processing step described and robust (background, fit regularization)? | C-PROCESSING | pp. 13-14, S2, S3 |
| P-6 | Is the evidence proportionate for tier-3 claims? | C-EVIDENCE | Figs. 2, 4 |
| P-7 | Do conclusions match results? | C-EVIDENCE | abstract, discussion |
| P-8 | Do numbers and sample lists agree everywhere? | C-CONSISTENCY | whole |
| P-9 | How many independent devices and repeats support each result? | C-STATISTICS | Figs. 2-5 |
| P-10 | Does the scatter fit the stated noise? | C-STATISTICS | Fig. 4e,f |
| P-11 | Does the gate modulation (heating, domain reset) leave the measured state as claimed? | ad hoc, benchmark [25] (C-009) | Figs. 2, 4, S4 |
| P-12 | Does the reference state carry a known (ideally zero) moment at the tip? | ad hoc, benchmark [24] (C-018) | Methods |
| P-13 | Is the fringe-to-magnetization inversion constrained enough for quantitative m? | ad hoc, unverified judgement | Fig. E2 |
| P-14 | Are orbital and spin parts separated before an orbital moment is claimed? | ad hoc, benchmark [31] (C-014) | Figs. 2, 4 |
| P-15 | Are transport and magnetometry compared on the same sweeps? | ad hoc, benchmark [39] (C-002) | Fig. 3 |

## Part B: Reference triage

Record checks by `verify_citations.py` on 2027-01-02.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Zhou 2021 half and quarter metals | half-metal/quarter-metal picture | pp. 1, 3 | matches | correction (10.1038/s41586-021-04181-z) | medium |
| [2] Han 2025 | superconductivity, switching | pp. 1, 4 | matches | none found | high |
| [3] Zhang 2011; [4] Patri 2025 | ring of fire | p. 1 | [3] matches; [4] title and arXiv copy confirmed | none found | medium |
| [5] Zhu and Huang | condensation magnetization theory | pp. 1, 2, 7, 8 | matches (arXiv) | none | high |
| [9] Xiao 2010 | magnetization theory | p. 3 | matches; paper prints volume "2010" instead of 82 | none found | low |
| [11] Geier | chiral definition | p. 8 | arXiv copy found | not checked | medium |
| [13] Polshyn; [16] Zhu 2020 | electrical reversal | p. 5 | matches | none found | medium |
| [17] Bocarsly | gate-tuned switching | p. 2 | arXiv copy found | none | medium |
| [22] Kallin; [23] Robbins | chiral superconductivity | pp. 2, 8 | DOI copies found | not checked | low |
| [24] Patterson 2025 | nSOT method | pp. 2, 13 | matches | none found | medium |
| [25] Zhang (arXiv) | Meissner comparison, stiffness bound | p. 6 | matches | none | high |
| [26] Anahory | SQUID fabrication | p. 12 | arXiv copy found | not checked | low |
| [29] Zhou 2021 superconductivity | "switching is ubiquitous" | p. 4 | matches | none found | high (sole support) |
| [30] Das and Huang | sign change of M | p. 4 | arXiv copy found | none | medium |
| [31] Arp 2024 | intrinsic spin-orbit coupling | pp. 7, 13 | matches | correction (10.1038/s41567-024-02689-5) | high |
| [39] Dutta | concurrent imaging | p. 8 | matches (arXiv) | none | high |

Background, low priority, not checked: [6-8, 10, 12, 14, 15, 18-21, 27, 28, 32-38, 40-50].

Incomplete citations: [27], [38] lack a venue or identifier. Uncited work a reader would expect: none that can be named with confidence.
