# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: time-resolved rotational-anisotropy SHG; time-resolved polar MOKE; mid-infrared pump excitation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available, with a repository? | C-AVAILABILITY | p. 20 |
| P-2 | Is the analysis described or coded well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Do headline quantities carry uncertainties with their origin? | C-UNCERTAINTY | Figs. 4, 5 |
| P-4 | Are uncertainties and assumptions carried into derived quantities? | C-UNCERTAINTY | Fig. 5b, ΔE_p |
| P-5 | Are calibrations (field, fluence, frequency) described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 3a, 4a |
| P-7 | Is expectation bias addressed? | C-CONTROLS | Methods |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Results |
| P-9 | Are processing steps and fits described? | C-PROCESSING | Figs. 3-5 |
| P-10 | Are unprocessed data shown or available? | C-PROCESSING | Figs. 3-5 |
| P-11 | Do features survive processing choices? | C-PROCESSING | Fig. 4a FFT |
| P-12 | Is evidence proportionate to tier-3 claims? | C-EVIDENCE | H1-H9 |
| P-13 | Are there independent lines of evidence? | C-EVIDENCE | H1-H9 |
| P-14 | Do conclusions match results? | C-EVIDENCE | Conclusions |
| P-15 | Are values within established limits? | C-EVIDENCE | p. 9 barriers |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 15-16, Fig. 5b |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3-5 |
| P-19 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 3a, 4a (stated same data) |
| P-20 | Are numbers of independent samples stated? | C-STATISTICS | all |
| P-21 | Are effect sizes given with uncertainty? | C-STATISTICS | Figs. 3-5 |
| P-22 | Are analysis choices disclosed? | C-STATISTICS | interpolation, delays |
| P-23 | Is scatter consistent with error bars? | C-STATISTICS | Fig. 5 |
| P-24 | Is the point-group assignment tested against surface/interface SHG and against the unstrained film? | ad hoc; benchmark C-008 | Fig. 2b |
| P-25 | Do the tensor-fit expressions follow from the stated geometry? | ad hoc; C-008 | pp. 16-17 |
| P-26 | Are both Kerr rotation and ellipticity measured before reading ΔM? | ad hoc; C-006, C-007 | Fig. 3a |
| P-27 | Is pump heating estimated against M(T)? | ad hoc; C-012 | p. 7 |
| P-28 | Is the pump-frequency dependence measured at equal fluence and compared with absorption? | ad hoc; C-004 | Fig. 4a |

No core card dropped.

## Part B: Reference triage

Record checks by `verify_citations.py` against DOIs supplied by the review (the paper gives none).

| Ref | Role; where cited | Record | Priority |
|---|---|---|---|
| 37 | source of Fig. 2a; polar nanoregions; growth; main support for H5 | matches (arXiv:2609.21352; the reference gives no year) | high |
| 29 | >5% strain prediction; soft mode | matches | high |
| 11 | strain-coupling precedent, V = gQ²ε | matches | medium |
| 45 | expected fluence dependence (with 46-48) | matches | medium |
| 49 | MOKE analysis basis | matches by title | medium |
| 26 | ~1 meV inter-site dipole energy | matches | high |
| 21, 22 | soft mode, incipient ferroelectricity | match | medium |
| 44 | long-lived states theory | matches (doi 10.1038/s41535-025-00833-9) | medium |
| 30-33 | "inaccessible by conventional approaches" | 30, 31 found by title; 32, 33 not checked | medium |
| 38-40 | MOKE angle agreement | 38-40 not checked | low |

Notices: corrections on refs 4 (doi:10.1038/s41567-021-01447-1) and 14 (doi:10.1038/s41567-020-0977-7), both background. No retraction found on records checked.

Background, low priority: 1-6, 8-10, 12-18, 20, 23-25, 27, 28, 34, 41, 42, 46-48 (records match); 7, 19, 35, 36, 43 not checked (no identifier).

Placeholders: "[link to online content]" for supplementary information (p. 21); empty "Author contributions" (p. 20). Relevant uncited work: none named.
