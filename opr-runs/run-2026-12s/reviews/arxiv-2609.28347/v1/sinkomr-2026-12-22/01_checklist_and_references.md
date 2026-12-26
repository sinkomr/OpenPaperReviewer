# Phase 1: Checklist and reference triage

## A. Checklist

Techniques with ad hoc items: broadband FMR anisotropy analysis; magnetometry anisotropy analysis.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is data available in the stated repository? | C-AVAILABILITY | Ref. [38] |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | fits, VSM analysis |
| P-3 | Does each quantity carry an uncertainty and its origin? | C-UNCERTAINTY | g, K values, fields, α |
| P-4 | Are model-input uncertainties (N, Ms) carried into K? | C-UNCERTAINTY | Ku2 |
| P-5 | Is instrument calibration or sample alignment described? | C-UNCERTAINTY | FMR, VSM |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | two-fold term |
| P-7 | Are ordinary alternatives (shape, strain, artefact) tested? | C-CONTROLS | abstract |
| P-8 | Is every processing step described? | C-PROCESSING | derivative divide, resonance fits |
| P-9 | Do results survive reasonable changes of analysis choices? | C-PROCESSING | manual parameters |
| P-10 | Do conclusions match results, no more strongly? | C-EVIDENCE | abstract, conclusion |
| P-11 | Do independent measurements support each headline? | C-EVIDENCE | FMR and VSM |
| P-12 | Are values and samples consistent everywhere and recomputable? | C-CONSISTENCY | all |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-14 | Are sample number and replication stated? | C-STATISTICS | three crystals |
| P-15 | Does the scatter fit the quoted uncertainty? | C-STATISTICS | α ± 0.002 |
| P-16 | Are demagnetizing factors justified from measured dimensions and a suitable formula? Benchmarks C-006, C-007 | ad hoc | FMR, VSM |
| P-17 | Is Δf defined and fitted with an inhomogeneous offset? Benchmarks C-005, C-008 | ad hoc | SI Fig. 1 |
| P-18 | Are g and anisotropy fields fitted by least squares with correlations reported? Unverified judgement | ad hoc | Figs. 2, 3 |
| P-19 | Is the background removal method applied as published? Benchmark C-009 | ad hoc | Figs. 2, 3 |

Dropped from the core cards: protection against expectation (not relevant to this kind of measurement).

## B. Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 8 | prior anisotropy (c hard, ab easy) | p. 1, 3, 5 | matches (registry) | high |
| 19 | T_C, prior anisotropy | p. 1, 3, 5 | matches | high |
| 20 | T_C, prior anisotropy | p. 1, 3, 5 | matches | high |
| 29, 30 | no Yb magnetic order | p. 1 | matches | high |
| 33 | MgMn6Sn6 FMR; comparison value | p. 1, 5 | matches | high |
| 28 | T_C | p. 1 | matches | medium |
| 32 | structure | p. 1-2 | matches | medium |
| 34 | derivative divide | Fig. 2 | matches | medium |
| 35, 36 | resonance formula | p. 2 | 36 matches; 35 not checked (no identifier) | medium |
| 38 | data | p. 5 | not found in Crossref (a DataCite DOI; doi.org redirects to Zenodo; record not readable here) | medium |

Background, low priority: refs 1-7, 9-18, 21-27, 31. Those with DOIs resolved to matching titles in a registry lookup (refs 1 and 29 on a retry after rate limiting); no retraction notice was returned. Ref. 37 is the supplement itself, printed with a placeholder "[url]".

Incomplete citations: Ref. [37] ("[url]"). Ref. [38] is given without a DOI in the printed text (the link carries it). Ref. [9] prints an author as "N. L".

Uncited work a reader might expect: demagnetizing-factor formulae (C-006 or C-007), since the two-fold result depends on them.
