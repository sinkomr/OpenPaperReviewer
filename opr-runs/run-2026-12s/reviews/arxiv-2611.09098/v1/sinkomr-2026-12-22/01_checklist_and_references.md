# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: THz emission spectroscopy with thickness and spacer wedges; angle-resolved polarimetry; phenomenological fitting; first-principles calculation. Ad hoc items were written for the first two (P-15 to P-19).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | pp. 5, 9, 11 |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | λ, anisotropies, η |
| P-4 | Are correction uncertainties propagated, and calibrations described? | C-UNCERTAINTY 2, 3 | Fig. 4 |
| P-5 | Is there a control in which each effect should be absent? | C-CONTROLS 1 | Figs. 1-4 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | assignment, IASSE exclusion |
| P-7 | Is every processing step described and robust? | C-PROCESSING 1, 3 | Figs. 2-4 |
| P-8 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 3 |
| P-9 | Do independent lines support each headline claim? | C-EVIDENCE 2 | headlines |
| P-10 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, p. 16 |
| P-11 | One value per quantity across figures and text? | C-CONSISTENCY 1, 2 | Figs. 2-4 |
| P-12 | Do figures show what the text and labels say? | C-CONSISTENCY 3, 4 | Figs. 2-4 |
| P-13 | Is the number of independent samples stated? | C-STATISTICS 1 | whole paper |
| P-14 | Does scatter fit the measurement, and are fits marked? | C-STATISTICS 4 | Figs. 2-4 |
| P-15 | For an IASSE null, is the Néel-vector domain state controlled or characterized? | ad hoc; Liao et al. [10] (C-006) | pp. 13-14 |
| P-16 | For an orbital assignment, are conversion-layer or thickness controls separating it from spin conversion with the opposite sign? | ad hoc; Guan et al. [26] (C-009) | pp. 6-10 |
| P-17 | Are substrate birefringence and anisotropic conductance quantified and applied uniformly? | ad hoc; Jechumtál et al. [31] (C-004) | p. 11 |
| P-18 | Is the isotropic reference used to assign IASSE versus anisotropic ISHE independently fixed? | ad hoc; Jechumtál et al. [31] (C-004) | p. 14 |
| P-19 | Is interfacial conversion excluded by a spacer or other test that reaches every candidate interface? | ad hoc; Yang et al. [37] (C-002) | pp. 7-8 |

Dropped: C-CONTROLS 2 (blinding) and C-STATISTICS 2, 3 (no significance testing), C-EVIDENCE 1 and 4 (no tier-3 claim or record value).

## B. Reference triage

Records were checked with `verify_citations.py`.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [10] Liao | IASSE precedent | p. 2 | matches | high |
| [12] Liu | earlier THz IASSE report | p. 3 | matches | high |
| [19] Z. Q. Wang | basis of anisotropic ISHE, Eq. (4) | pp. 2, 13 | matches | high |
| [20] L. Zhang | OHE/SHE signs and sizes; theory basis of assignment | pp. 2, 4, 6, 15 | matches | high |
| [26] Guan | Fe spin / Ni orbital; diffusion lengths | pp. 4, 5, 10 | matches | high |
| [27] Xu | Ni orbital currents | pp. 3, 7 | matches | medium |
| [30] Plouff | IASSE minor | pp. 3, 12 | matches | high |
| [31] Jechumtál | IASSE minor, anisotropic ISHE | pp. 3, 12 | matches | high |
| [37] Yang | interfacial Rashba-Edelstein at RuO2/YIG | p. 7 | matches (10.1103/rc4k-rf1p) | medium |
| [18] Y. Wang | altermagnetism challenged | p. 2 | matches | medium |
| [29] S. Zhang | EAC mechanism | pp. 3, 5 | matches | medium |
| [9], [13], [28] | background | | matches; each record carries a published correction; no claim here leans on the corrected content as far as the record shows | low |
| [5] | background | p. 2 | record matches but the printed first author "Š. Libor" has given name and surname interchanged | low |

Background, low priority, matching records: [1]-[4], [6]-[8], [11], [14]-[17], [22]-[25], [32]-[36], [38]-[45] ([45] differs only in year because the paper cites a later arXiv version). [21] was found by title search (doi:10.1038/s41598-026-75295-5) with matching volume and article number. No retraction or expression of concern was reported.

Incomplete or placeholder citations: none. Uncited work: C. He et al., arXiv:2508.13720 (C-011) reports single-variant RuO2(101) on r-plane Al2O3, the same substrate and orientation; a reader would expect the domain-variant question to be addressed with it.
