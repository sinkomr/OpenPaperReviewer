# Checklist and reference triage

## Part A: Checklist

Core cards: all seven. Dropped: C-CONTROLS 2 (randomization/blinding) and code availability beyond the data question. Techniques: anomalous Hall magnetotransport, electrostatic gating, Arrott analysis (ad hoc items); DFT, STEM, PNR (core only; their evidence is mostly in the missing SI).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data available in a repository? | C-AVAILABILITY 1-2 | p. 12 |
| P-2 | Are uncertainties given for TC, densities, fields? | C-UNCERTAINTY | Table 1, Fig. 4 |
| P-3 | Is there a control in which the effect is absent? | C-CONTROLS 1 | Fig. 3, Fig. 4 |
| P-4 | Are ordinary alternatives for headline readings tested? | C-CONTROLS 3 | pp. 8-10 |
| P-5 | Are processing steps stated and shown? | C-PROCESSING | Fig. 3, Fig. 4 |
| P-6 | Is evidence in proportion to the tier-3 claims? | C-EVIDENCE | pp. 9-10 |
| P-7 | Do samples and values agree everywhere? | C-CONSISTENCY 1-3 | whole paper |
| P-8 | Are sample and sweep numbers enough? | C-STATISTICS | Fig. 4f |
| P-9 | Is the AHE resistance separated from ρxx and shunting changes (compare σxy)? | ad hoc; benchmark: parallel-sheet conduction, derived in claim E-03 | Fig. 4 |
| P-10 | Do Arrott isotherms extrapolate through zero intercept at TC, with positive slope? | ad hoc; benchmark [C-014] | Fig. 4e |
| P-11 | Is the gate field computed from dielectric thickness and voltage? | ad hoc; benchmark: E = V/d (elementary) | p. 3 |
| P-12 | Is the CNP confirmed by a Hall sign change? | ad hoc; unverified judgement | Fig. 4b |

## Part B: Reference triage

Record check by `verify_citations.py`: all references with a DOI or arXiv identifier match, except that reference [25] was checked against a wrongly guessed identifier (the paper gives none); Crossref lists it as doi:10.1038/s41535-018-0123-2, article 51, which matches. No retraction or correction notice was reported. The printed URL of [4] points to nmat4788 (the DOI of [3]) and that of [7] to a different Nature Materials page.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [18] Ohno 2000 | comparison for headline novelty | pp. 2-3 | matches | high |
| [26] Chiba 2006 | comparison for headline novelty | p. 3 | matches | high |
| [19] Dietl & Ohno 2014 | Zener-model basis of the argument | pp. 3, 9 | matches | high |
| [33] Liu 2009 | theoretical basis of mechanism | p. 10 | matches | high |
| [27] Islam 2024 | related result on the same system | p. 3 | matches | high |
| [31] Lygo 2023 | basis of the thickness choice | p. 8 | matches | high |
| [17] Mitra 2023 | prior attempt | p. 2 | matches | medium |
| [15] Xiao 2022 | prior attempt | p. 2 | matches | medium |
| [16] Rice 2026 | segregation-free growth | p. 2 | matches | medium |
| [24], [30] Kealhofer | carrier density benchmark | pp. 3, 7 | match | medium |
| [32] Ruotolo 2004 | cited for the Arrott method | p. 9 | matches | medium |
| [36] Tu 2016 | TC ∼ 300 K outlook | p. 11 | matches | low |

Background, low priority (records match): [1]-[14], [20]-[23], [25], [28], [29], [34], [35], [37]-[39].

No placeholder citations in the text; the data link is a placeholder. Relevant uncited work: Arrott 1957 [C-014], the origin of the method for which only a multilayer paper is cited.
