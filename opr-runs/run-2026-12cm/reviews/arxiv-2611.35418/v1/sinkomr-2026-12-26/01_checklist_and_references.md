# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques headlining the paper: AC impedance, potentiostatic polarisation (tLi+), diffraction, DSC, 7Li NMR/PFG, DFT/NEB, MD. Ad hoc items written for polarisation, PFG-NMR, NEB and diffraction.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, carried through? | C-UNCERTAINTY | Fig. 3 |
| P-3 | Are instrument calibrations described? | C-UNCERTAINTY | SI 1 |
| P-4 | Is there a control where the effect should be absent (undoped quench)? | C-CONTROLS | Fig. 3c |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. 2.3 |
| P-6 | Is processing described (arc fits, line-shape fits)? | C-PROCESSING | Sec. 2.3, 2.4 |
| P-7 | Is evidence proportionate to tier-3 claims, with independent methods? | C-EVIDENCE | B-10, B-12 |
| P-8 | Do abstract, text, figures and conclusions agree; can numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-9 | Are replicates and the unit of replication stated? | C-STATISTICS | all measurements |
| P-10 | Is the polarisation amplitude stated and small, and is bulk resistance resolvable against interfacial resistance? | ad hoc: C-005 (opened); original method paper C-004 (not opened) | SI 1.2, S8 |
| P-11 | Are PFG diffusion values given with temperature, attenuation curves and errors? | ad hoc: C-008 (not opened, unverified judgement) | SI 1.3 |
| P-12 | Are NEB barriers compared under one protocol with convergence shown? | ad hoc: C-009 (not opened, unverified judgement) | Sec. 2.5, 2.8 |
| P-13 | Are refinement statistics and a CIF given for a new structure? | ad hoc: standard crystallographic reporting (unverified judgement) | Sec. 2.1 |

No core card was dropped.

## Part B: Reference triage
Record check run with verify_citations.py on every listed DOI and arXiv id: all match, except [2] where the script flags the first author only because of the diacritic (Piglowska / Pigłowska), and [13], [26] which are numbered through the list extraction and were checked separately ([13] matches). No retraction or correction notice reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [7] Paul 2025, Mater. Horiz. | earlier study of the same crystal; LT barrier; anion conduction; GB engineering | pp. 2, 7, 9, 12 | matches | high |
| [8] Paul 2026, ACS Mater. Lett. | grain-boundary picture | pp. 7, 9, 12 | matches | high |
| [5] Paul 2025/26, Adv. Energy Mater. | SN:LiPF6 comparison; Li-Li distance argument | pp. 8, 9 | matches | medium |
| [10] Leube 2022 | superionic transition example | p. 2 | matches | medium |
| [12] Matsuo 2007 | LiBH4 benchmark | pp. 2, 8 | matches | medium |
| [18] Züttel 2007 | LiBH4 enthalpy | p. 7 | matches | low |
| [19] Prakash 2022 | distance-barrier argument | p. 8 | matches | low |

Background, low priority, records match: [1], [2], [3], [4], [6], [9], [11], [13], [14], [15], [16], [17], [20], [21], [22], [23], [24], [25], [26], SI Bruce-Vincent 1993 review and Stejskal-Tanner 1965.

Incomplete citations: none found. Work not cited: the original Bruce-Vincent method paper (Evans, Vincent, Bruce, Polymer 28, 2324, 1987; record confirmed, not opened); the SI cites a 1993 article instead.
