# Phase 1: Checklist and reference triage

## Part A: Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and located? | C-AVAILABILITY 1 | p23 |
| P-2 | Is the analysis code available or fully described? | C-AVAILABILITY 2 | p14, p31 |
| P-3 | Does each mapped quantity carry an uncertainty? | C-UNCERTAINTY 1 | Figs. 2, 3; Table 2 |
| P-4 | Is uncertainty carried into the ranking? | C-UNCERTAINTY 2 | Table 2 |
| P-5 | Are calibrations described (TGS spacing, EDS, probe, thickness)? | C-UNCERTAINTY 3 | p10–12 |
| P-6 | Is there a control in which the SAW drop should be absent? | C-CONTROLS 1 | p14 |
| P-7 | Were ordering, blinding or a pre-set ranking rule used? | C-CONTROLS 2 | Table 2 |
| P-8 | Are alternatives (heating, noise, microstructure) tested by measurement? | C-CONTROLS 3 | p14, p19 |
| P-9 | Is every processing step described? | C-PROCESSING 1 | p14, p31 |
| P-10 | Are raw data available for the headline results? | C-PROCESSING 2 | p10 |
| P-11 | Do the results survive reasonable changes of processing and weighting? | C-PROCESSING 3 | Table 2, p31 |
| P-12 | Is there more than one independent line of evidence for each headline? | C-EVIDENCE 2 | radiation response |
| P-13 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | p21, p23 |
| P-14 | Are values within established limits? | C-EVIDENCE 4 | transport values |
| P-15 | Are samples, counts and values the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Table 2 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 3, S1 |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 2, 3 |
| P-19 | Is the number of independent measurements per result stated? | C-STATISTICS 1 | Fig. 3 |
| P-20 | Are effect sizes compared with their uncertainty? | C-STATISTICS 2 | Table 2 |
| P-21 | Are exclusions and analysis choices disclosed? | C-STATISTICS 3 | spots 63, 64 |
| P-22 | Does the spatial scatter fit the stated measurement? | C-STATISTICS 4 | Fig. 3 |
| P-23 | TGS: is SAW and diffusivity repeatability shown at least once on the same alloy family? | ad hoc; benchmark: Botica-Artalejo et al. 2026 (ref [23]) | p14 |
| P-24 | In situ irradiation: is the temperature rise measured or bounded? | ad hoc; benchmark: ref [23] | p11 |
| P-25 | In situ irradiation: are dose (dpa) and damage profile against probe depth reported? | ad hoc; benchmark: ASTM E521 (ref [33], not opened: unverified judgement) | p11 |
| P-26 | Four-point probe on films: is thickness measured at the mapped positions? | ad hoc; unverified judgement | p16 |
| P-27 | Activation rating: are spectrum, fluence, nuclide limits and inventory code given? | ad hoc; benchmark: Fetter et al. 1990 (ref [40], not opened: unverified judgement) | p16 |
| P-28 | Combinatorial films: are phases and grain size measured where claims depend on them? | ad hoc; unverified judgement | p13, p19 |

Core items dropped: C-EVIDENCE 1 (no tier-3 claim). Techniques: PVD, EDS, in situ TGS with ion irradiation, four-point probe, activation rating, CALPHAD. Ad hoc items written for TGS, irradiation, four-point probe, activation and combinatorial films.

## Part B: Reference triage

Record checks were made with scripts/verify_citations.py (DOI and arXiv registries).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 24 | Sole support for SAW drop ↔ swelling; alloy selection | p7, p14 | matches | none found | high |
| 23 | Method (CICS), speed-up factor | p7 | matches | none found | high |
| 22 | I3TGS method; 1,000,000x | p7, p14 | matches | none found | medium |
| 40 | WDR limits: basis of first filter | p16 | matches | none found | high |
| 34 | Laves phase / Cr2Ta | p13 | matches | none found | medium |
| 33 | Displacement energies | p11 | not checked (standard, no DOI) | — | medium |
| 32 | SRIM procedure | p11 | matches | erratum doi:10.1016/j.nimb.2019.08.015 | medium |
| 36 | LLW/HLW classification | p16 | matches | none found | medium |
| 46 | Cascade size about 5 nm | p19 | matches | none found | medium |
| 44, 45 | RF versus DC conductivity | p18 | 44 matches; 45 no identifier | — | low |

The deep-dive on [40] could not be done: the hosts that carry the text are blocked by this session's network settings.

Background, low priority: [1]–[21], [25]–[31], [35], [37]–[39], [41]–[43], [47]–[50]. Records: [27] differs only by an encoding fault in the first author's name in the registry record; [29] (Zenodo DOI) had no record in the registry queried, and zenodo.org could not be reached; [1], [21], [30], [35], [37] have no identifier to check; [8], [9] match on a second run.

Incomplete citations: none found. Uncited work: none named.
