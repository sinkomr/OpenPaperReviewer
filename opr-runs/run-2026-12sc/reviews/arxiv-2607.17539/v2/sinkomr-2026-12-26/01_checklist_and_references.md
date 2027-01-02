# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: all seven. Dropped: C-CONTROLS 2 (randomization and blinding; not applicable to a materials growth series). There are no user concerns.

Ad hoc items are written for ARPES, DCMI/SQUID superfluid stiffness, thin-film XRD and resistive transport.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and does the record resolve? | C-AVAILABILITY | p. 21 |
| P-2 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Figs. 2-4, p. 11 |
| P-3 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | Fig. 4a |
| P-4 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS 3 | pp. 9-12 |
| P-5 | Is every processing step (map contrast, DCMI inversion) described? | C-PROCESSING | Figs. 2-4 |
| P-6 | Is the evidence proportionate, and are conclusions no stronger than results? | C-EVIDENCE | abstract, p. 12 |
| P-7 | Are sample lists, values and scopes consistent between text and figures? | C-CONSISTENCY 1-3 | all |
| P-8 | Do separately presented panels show different data (or is reuse stated)? | C-CONSISTENCY 4 | Figs. 3c, 4d |
| P-9 | Is the number of independent samples per condition stated? | C-STATISTICS 1 | Figs. 3, 4 |
| P-10 | Are analysis choices and omissions disclosed, and does scatter fit the measurement? | C-STATISTICS 3-4 | Fig. 3c,d |
| P-11 | ARPES: are composition series compared at matched temperature, given that IV-VI gaps and topology depend on T? (benchmark C-007) | ad hoc | Fig. 2 |
| P-12 | ARPES: is a claimed Dirac surface state resolved as a dispersion, distinct from bulk bands (e.g. photon-energy or T-resolved data)? (benchmark C-006) | ad hoc | Fig. 2k,l |
| P-13 | Stiffness: is an effective-thickness estimate made against a reference with the same technique, temperature and a known spread of local stiffness? (benchmark C-001) | ad hoc | p. 11 |
| P-14 | XRD: is strain inferred from measured lattice constants against bulk, with all reflections indexed? (benchmark C-005 for bulk values) | ad hoc | Fig. 1e,h |
| P-15 | Mechanism: is cation interdiffusion into FeTe at sub-percent level excluded? (benchmark C-003) | ad hoc | p. 11 |

## Part B: Reference triage

Record checks used `verify_citations.py` with identifiers found by title search (the paper gives none). A mismatch or "not found" caused by a wrongly guessed identifier was re-run with the searched one.

| Ref | Role; where cited | Record | Notices | Priority |
|---|---|---|---|---|
| 38 (Yan, stoichiometric FeTe) | theoretical basis of the mechanism; thickness reference; pp. 3, 10-12 | matches | none | high |
| 55 (Li, SQUID FeTe) | source for the thickness estimate; pp. 10, 17 | matches | none | high |
| 15 (Xu), 16 (Tanaka) | critical composition and Dirac-cone benchmark; p. 7 | match | 15 carries a correction (doi:10.1038/ncomms12505) | medium |
| 11 (Hsieh) | theoretical basis of TCI and mirror protection; pp. 4, 19 | matches | correction (doi:10.1038/ncomms2844) | medium |
| 37 (Sato, FeTe/CdTe) | prior substrate superconductivity; p. 3 | matches | none | medium |
| 30 (Yan, CrTe2/FeTe) | similar thickness behaviour, inhomogeneity; pp. 10, 12 | matches | none | medium |
| 14 (Dziawa) | TCI in the IV-VI family; p. 4 area | matches | none | medium |
| 44 (Nam) | DCMI apparatus and inversion; pp. 8, 14 | matches | none | medium (no open copy found) |

Background, low priority, records match: 1-10, 12, 13, 17-29, 31-37 as not listed above, 39 (not checked: index rate-limited), 40-43, 45-54, 56-63. References 2-9, 18-20, 40, 41, 43, 45, 46, 48-53, 57, 58, 61-63 were matched by title search only (journal, volume, pages and year agree).

Phase 7 note: the identifiers this run had recorded for refs. 26, 31 and 35 were wrong (they pointed to another record or to none). The correct ones are doi:10.1038/s41467-023-42902-2, doi:10.1021/acs.nanolett.6c01763 and doi:10.1021/acs.nanolett.9b05167. The paper's reference text agrees with these records on title, volume and pages as searched.

Incomplete or placeholder citations: none found.

Relevant work not cited: H. T. Yi et al., "Universal superconductivity in FeTe and all-iron-based ferromagnetic superconductor heterostructures", arXiv:2502.01838 (C-003). It reports superconductivity near 12 K in FeTe films with sub-percent Pb, Bi, Mn or Cr doping and no neighbouring layer, which is a competing explanation for superconductivity under a Pb/Sn telluride.
