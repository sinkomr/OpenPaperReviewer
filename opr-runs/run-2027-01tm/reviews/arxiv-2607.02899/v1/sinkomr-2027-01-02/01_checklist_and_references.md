# Phase 1: Checklist and reference triage

## Part A: Checklist

Ad hoc items were written for FDTR, ARPES and current-biased transport. Benchmarks are listed in the citations table.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, and enough analysis detail to repeat the fits, available? | C-AVAILABILITY | Methods, data statement |
| P-2 | Do headline quantities carry uncertainties, including model inputs, carried into derived values? | C-UNCERTAINTY | Figs. 4, 6; pp. 7, 11 |
| P-3 | Is there a control where each effect should be absent, and does it isolate the claimed cause? | C-CONTROLS | Figs. 4C, 7 |
| P-4 | Is every ordinary alternative (phonons, heating, contacts) tested by measurement? | C-CONTROLS | pp. 12-15 |
| P-5 | Are fitting and processing steps described and robust? | C-PROCESSING | pp. 7, 20 |
| P-6 | Is the evidence proportional to the tier-3 claims, with independent lines? | C-EVIDENCE | Abstract |
| P-7 | Do conclusions match results in strength and scope? | C-EVIDENCE | Abstract, Discussion |
| P-8 | Are values, samples and labels consistent; do numbers recompute; do figures show what is said? | C-CONSISTENCY | all |
| P-9 | Is the number of independent samples and sweeps stated, and does scatter fit the noise? | C-STATISTICS | Figs. 4, 6 |
| P-10 | FDTR: is steady-state laser heating estimated and kept small (rise typically under 10 K)? | ad hoc, Jiang et al. [C-012] | p. 19 |
| P-11 | FDTR: are uncertainties from fixed inputs (heat capacity, film properties, spot size, kappa) propagated into G? | ad hoc, Jiang et al. [C-012] | p. 20 |
| P-12 | ARPES: are the interface states measured on the interface that carries the heat, and fits to dispersions shown? | ad hoc, unverified judgement | p. 7 |
| P-13 | Biased junction: is the voltage drop across the interface separated from bulk and contact drops? | ad hoc, unverified judgement | p. 21 |

No core card was dropped. Image-manipulation sub-items did not apply.

## Part B: Reference triage

Record checks by `verify_citations.py` against DOIs found through Crossref.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 55 | Sole source of samples and composition | pp. 6, 17 | matches | none found | high |
| 47 | Surface-state configuration for x = 13% | p. 8 | matches | none found | high |
| 45 | Five crossings, TSS in Bi-Sb | p. 7 | matches | none found | high |
| 53 | Interface states retain Dirac spectrum | p. 5 | matches | none found | high |
| 65 | Bare-surface parameters hold under Au | p. 11 | matches | none found | high |
| 63 | eDMM basis | p. 9 | matches | none found | high |
| 64 | Model input parameters | p. 11 | matches | none found | medium |
| 38, 39 | Surface conduction of TSS | p. 4 | matches | none found | medium |
| 40, 41 | Enhanced in-plane conduction in thin TI films | p. 4 | matches | none found | medium |
| 14 | Interface conductance and surface states | p. 3 | matches | none found | low |
| 18 | Electron transmission across junctions | p. 3 | matches | none found | medium (prior bias tuning) |
| 46 | Barrier width W = 2.5 nm | p. 13 | matches | none found | medium |
| 69 | Heat capacity of Bi-Sb | p. 20 | not checked (textbook, no DOI) | not checked | medium |
| 70 | Anisotropy of kappa | p. 20 | matches | none found | medium |
| 3 | eDMM | p. 3, 9 | matches | correction: doi:10.1088/1361-648x/abde65 [C-017] (abstract only: typographical errors in a value for Ta; no claim here uses it) | medium |
| 10-13 | FDTR model details | p. 20 | matches | none found | low |
| 51, 52, 57, 66 | Bi-Sb background | various | matches | none found | low |

Background, not checked (no identifier looked up): 1, 2, 4-9, 15-17, 19-37, 42-44, 48-50, 54, 56, 58-62, 67, 68, 71, 72, except that 59 and 61 were checked and match.

Incomplete citations: none found. Ref. 56 is a conference contribution with no title.

Relevant work not cited: C. R. Ast and H. Hochst, Phys. Rev. Lett. 87, 177602 (2001) [C-013], on the surface-state Fermi surface of pure Bi(111), bears on whether the Bi97Sb3 control lacks surface bands.
