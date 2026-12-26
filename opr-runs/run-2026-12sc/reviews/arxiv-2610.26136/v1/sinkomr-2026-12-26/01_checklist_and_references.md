# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: differential 3ω (cross-plane thermal conductivity), van der Pauw resistivity, AFM thickness, EDX composition. Ad hoc items are written for differential 3ω and, one, for the resistivity.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p. 4 |
| P-2 | Do samples and values agree everywhere? | C-CONSISTENCY 1 | whole paper |
| P-3 | Can quoted numbers and fits be recomputed? | C-CONSISTENCY 2 | Figs. 2b, 3 |
| P-4 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–3 |
| P-5 | Is there a control or null measurement? | C-CONTROLS 1 | 3ω |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | discussion |
| P-7 | Is evidence in proportion to the claim? | C-EVIDENCE 1, 2 | Fig. 3 |
| P-8 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, p. 4 |
| P-9 | Do values go beyond established behaviour, and is this addressed? | C-EVIDENCE 4 | Figs. 1, 3 |
| P-10 | Is every processing step described and robust? | C-PROCESSING 1, 3 | p. 2–3 |
| P-11 | Is the number of samples stated, and the scatter consistent? | C-STATISTICS 1, 4 | Fig. 3 |
| P-12 | Are uncertainties given and propagated? | C-UNCERTAINTY 1, 2 | Figs. 2b, 3 |
| P-13 | Are calibrations (dR/dT, power, length) described? | C-UNCERTAINTY 3 | 3ω |
| P-14 | Are film and reference responses linear in ln ω and parallel? | ad hoc; Zhao et al., arXiv:1605.08469, Sec. 3.2.1 | Fig. 2b |
| P-15 | Are interface resistances separated from the film's (thickness series or estimate)? | ad hoc; Zhao et al. (contact resistances 10⁻⁸–10⁻⁷ m²K/W) | Eq. 3 |
| P-16 | Are the thermal-penetration-depth limits met over the fitted frequencies? | ad hoc; Zhao et al.; the paper's Eq. 1 | Fig. 2b |
| P-17 | Is the sensitivity of κ to the small film–reference difference assessed? | ad hoc; Zhao et al. | Fig. 3 |
| P-18 | Is κ compared with what amorphous solids show? | ad hoc; Cahill and Pohl, doi:10.1103/PhysRevB.35.4067 | Fig. 3 |
| P-19 | Is the resistivity compared with other reports for the material? | ad hoc; Zraichenko et al., arXiv:2611.28927 | Fig. 1 |

Dropped: C-CONTROLS 2 (blinding and randomization do not apply), C-PROCESSING 2 as a separate item (folded into P-1 and P-10), C-STATISTICS 2 and 3 (no significance testing; data selection folded into P-10), C-CONSISTENCY 4 (no two panels presented as separate measurements of the same quantity).

## Part B: Reference triage

The paper gives no DOIs. Record checks used DOIs looked up by the reviewer (`verify_citations.py`); "matches" means the record agrees on first author and year.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [12] Gantmakher 2011 | theoretical basis of the WL / scattering argument | p. 1, 2, 4 | matches | none found | high |
| [7] Yang et al. 2007 | support: models assume WF | p. 1 | matches | none found | high |
| [8] Skocpol et al. 1974 | support: models assume WF | p. 1 | matches | none found | high |
| [13] Cahill and Pohl 1987 | basis of the 3ω method, Eq. 1 | p. 1 | matches | none found | high |
| [19] Schwiete and Finkel'stein 2014 | basis of Eq. 4 | p. 2 | matches | none found | high |
| [22] Makinson 1938 | argument for high-resistivity alloys | p. 4 | matches | none found | high |
| [21] Debye 1914 | 1/T without a lattice | p. 4 | not checked (book chapter, no identifier) | not checked | high |
| [20] Ziman | 1/T from phonon scattering | p. 4 | not checked (book) | not checked | medium |
| [17] Song et al. 2000 | differential method for conducting films | p. 2 | matches (paper omits volume and pages) | none found | medium |
| [14] Cahill et al. 1994 | thin-film 3ω, Eq. 3 | p. 1, 2 | matches | none found | medium |
| [16] Dames 2013 | differential method | p. 2 | matches (paper prints year 2012 for volume 16) | none found | medium |

Background, low priority: [1], [2], [4], [6], [10], [15] match; [3], [5], [9], [11], [18] not checked (no identifier in the paper). No notice was found on any record that was looked up.

Placeholder or incomplete citations: [17] has no volume or page; [11] has no page. The "supplemental info" cited on pp. 2 and 3 is not available.

Relevant work not cited, which a reader would expect for Fig. 3: the literature on thermal conductivity of amorphous solids above the plateau (Cahill and Pohl 1987 is cited only for the method), and published resistivities of a-Mo1−xSix films (for example arXiv:2611.28927, which is later than this preprint and so is used only as a benchmark).
