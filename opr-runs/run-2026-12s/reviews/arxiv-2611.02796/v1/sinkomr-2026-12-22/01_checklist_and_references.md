# Checklist and reference triage

## A. Checklist
| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and the analysis described or available? | C-AVAILABILITY | whole paper, p. 15 |
| P-2 | Do quoted quantities carry uncertainties? | C-UNCERTAINTY | strain, Ni valence, J, thickness |
| P-3 | Are calibrations described (reference electrode, iR, XAS energy)? | C-UNCERTAINTY | Figs. 3-5 |
| P-4 | Is there a control that isolates A-site disorder? | C-CONTROLS | title, Figs. 4, 5 |
| P-5 | Are ordinary alternatives tested (area, conductivity, thickness, composition)? | C-CONTROLS | Fig. 4 |
| P-6 | Are processing steps stated (LCF, XAS normalisation, XRD fits, iR)? | C-PROCESSING | Figs. 2, 3, 5 |
| P-7 | Does evidence match the strength of each conclusion? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do samples and values agree everywhere? | C-CONSISTENCY | thickness, strain, shifts |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | strain |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, S6-S9 |
| P-11 | How many independent films per result? | C-STATISTICS | all measurements |
| P-12 | OER (ad hoc): is activity compared with matched protocol, roughness/active area, iR and reference calibration stated? Benchmark C-013, C-014 (reference calibration: unverified judgement) | ad hoc | Fig. 4 |
| P-13 | OER stability (ad hoc): is the response tracked together with surface area or dissolved species? Benchmark C-013 for surface area; dissolution is unverified judgement | ad hoc | Fig. 5 |
| P-14 | DFT+U on 4f (ad hoc): does the conclusion survive realistic U, and is it tied to the measured spectrum? Benchmark: the paper's SI note on U (not independently verified) | ad hoc (unverified judgement) | Fig. 3, S6-S9 |
| P-15 | RP faults (ad hoc): is a fault density measured over a stated area? Benchmark: unverified judgement | ad hoc (unverified judgement) | Fig. 1 |

Techniques listed: XRD/DSM, AFM, STEM/EDS, XAS, XPS, transport, DFT+U, electrochemistry. Ad hoc items written for electrochemistry, DFT+U and STEM fault analysis. No core card dropped. Data-duplication check (C-CONSISTENCY 4): no repeated panels seen.

## B. Reference triage
Record checks: all 51 main-text references looked up in Crossref and run through `verify_citations.py` (50 matched in the final pass, one lookup failed there but had matched in an earlier pass). Only notice found: a correction on [34] (doi:10.1038/s41563-020-0761-1); [34] is one of three supports for a textbook XAS trend and is not load-bearing. SI references were not checked.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 18 | bulk lattice parameters; prior synthesis | pp. 3-4 | matches | high |
| 13 | prior A-site substitution result | p. 2 | matches | high |
| 8, 23, 24, 25, 38 | literature activity data in Fig. 4b | p. 10, Fig. 4 | matches | high |
| 39 (= 20) | numerical OER comparison | p. 10 | matches; 20 and 39 are one work | high |
| 25, 27 | tensile strain promotes RP faults | pp. 3, 5 | matches | medium |
| 21 | prior (5A)NiO3 films | p. 3 | matches | medium |
| 28, 33, 34 | reference spectra; O K trend | pp. 5, 7 | matches; 34 has a correction | medium |
| 26, 35 | 4f states and catalysis | pp. 4, 8 | matches | medium |

Background, low priority (records match): 1-7, 9-12, 14-17, 19, 22, 29-32, 36, 37, 40-51.

Incomplete citations: none in the text. Duplicate entry: refs. 20 and 39.

Uncited work a reader would expect: none asserted.
