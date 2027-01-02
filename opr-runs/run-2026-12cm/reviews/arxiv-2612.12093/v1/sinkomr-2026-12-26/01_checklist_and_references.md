# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Dropped: C-CONTROLS item 2 is kept only as a disclosure question; C-CONSISTENCY item 4 applies to Figs. 1, 2 and 4.

Techniques: CVD growth and transfer; AuCl3 doping; microwave irradiation; SEM/TEM; Raman; UV-Vis; four-point probe; bending. Ad hoc items are written for Raman, sheet resistance and doping.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available, and is the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Does each value carry an uncertainty with its origin stated? | C-UNCERTAINTY | Figs. 3-5, Table 1 |
| P-3 | Are uncertainties carried into the figure of merit? | C-UNCERTAINTY | Table 1 |
| P-4 | Are instruments' calibrations described? | C-UNCERTAINTY | Methods |
| P-5 | Are there controls where the effect should be absent (microwave without AuCl3; stack without Au)? | C-CONTROLS | Figs. 3, 5 |
| P-6 | Are ordinary alternatives to each interpretation tested by measurement? | C-CONTROLS | Figs. 3, 4 |
| P-7 | Are processing steps (peak extraction, map interpolation) described? | C-PROCESSING | Figs. 2, 4, 5(c) |
| P-8 | Does the evidence match the size of each claim, and is there a second line of evidence? | C-EVIDENCE | headline claims |
| P-9 | Are values the same wherever they appear? | C-CONSISTENCY | all |
| P-10 | Do derived numbers recompute? | C-CONSISTENCY | Table 1, Eq. (1) |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-12 | Is the number of independent specimens stated? | C-STATISTICS | Figs. 3, 4, 5 |
| P-13 | Are effects judged by size against scatter, and is representative data selection disclosed? | C-STATISTICS | Figs. 1, 3, 4 |
| P-14 | Is the defect level from I(D)/I(G) interpreted with the excitation wavelength and on the specimens whose transport is discussed? (benchmark: Cançado et al., Nano Lett. 11, 3190 (2011), arXiv:1105.0175) | ad hoc, Raman | Fig. 4 |
| P-15 | Are G-band shifts separated into doping and strain (2D position, linewidth)? (benchmark: Das et al., Nat. Nanotechnol. 3, 210 (2008), arXiv:0709.1174) | ad hoc, Raman | Fig. 4 |
| P-16 | Are four-probe geometry and correction factors stated? (benchmark: Miccoli et al., J. Phys.: Condens. Matter 27, 223201 (2015)) | ad hoc, sheet resistance | Figs. 3, 5 |
| P-17 | Is Au deposition from AuCl3 alone checked for, given that it is reported to occur spontaneously? (benchmark: Shi et al., ACS Nano 4, 2689 (2010)) | ad hoc, doping | Fig. 1(c) |

## Part B: Reference triage

Record check by `verify_citations.py` or a Crossref bibliographic query (volume and first page). No retraction or correction notice was returned for any record checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [16] Kim 2013 APL | previous method, benchmark 45 ohm/sq at 90.2 % | intro, Table 1 | matches (doi:10.1063/1.4809599) | high |
| [13] Kim 2010 Nanotechnology | prior AuCl3 doping; wrinkles, aging; Table 1 | intro, results | matches | high |
| [14] Güneş 2010 ACS Nano | benchmark 41 | Table 1 | matches | high |
| [7] Bae 2010 | benchmark 116 | Table 1 | matches | medium |
| [34] De 2009 | figure of merit; benchmark 171 | Eq. (2), Table 1 | matches | medium |
| [35] De 2010 | value 35 | p. 10 | matches | medium |
| [32] Chen 2011, [33] Soule 1958 | k and G for Eq. (1) | p. 9 | matches | medium |
| [20] Lin 2011 | prior microwave decoration | intro | matches | medium |
| [27] Yu 2009 | work function 4.57 eV | p. 7 | matches | medium |
| [28] Eastman 1970 | Au work function | p. 7 | matches | low |
| [25] Zhou 2010 | layer-dependent Au morphology | p. 5 | matches | low |
| [26] Malard, [29] Liu | Raman assignments | p. 7 | matches | low |

Background, low priority, records found matching where checked: [2]-[6], [9]-[12], [14], [15], [17]-[19], [21], [22], [24], [30]. Not checked (lookup rate-limited): [1], [8], [23], [31].

- No placeholder citations found.
- Not cited but relevant: Shi et al., ACS Nano 4, 2689 (2010), doi:10.1021/nn1005478, which reports Au particles forming on CVD graphene on immersion in AuCl3, with no irradiation. It bears on Fig. 1(c) and on what the irradiation adds.
