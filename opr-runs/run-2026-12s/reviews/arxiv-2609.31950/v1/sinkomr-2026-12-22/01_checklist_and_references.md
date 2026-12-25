# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques with ad hoc items: CW-ODMR vector magnetometry with nanodiamonds; stray-field modelling of a perpendicularly magnetized strip; MOKE hysteresis (no ad hoc item).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | SI, data statement |
| P-2 | Are field values, jumps, distances and Hc given with uncertainties and calibration? | C-UNCERTAINTY | pp. 6-8 |
| P-3 | Are there controls: off-strip ND, both sweep directions, repeats? | C-CONTROLS | Figs. 2-3 |
| P-4 | Is processing (fitting, masked data, calibration of H) described and shown? | C-PROCESSING | pp. 4-6, Fig. 3 |
| P-5 | Is the evidence in proportion to the wording ("quantitatively", "establish")? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do text, captions, equations and figures agree? | C-CONSISTENCY | whole |
| P-7 | How many NDs, devices and sweeps support each response? | C-STATISTICS | Figs. 2-3 |
| P-8 | Is a fitted |B| shown against data, with residuals, and is it unique for the number of resonances in the window? Benchmark: Ho et al. 2026 (ref 25), global Hamiltonian-plus-lineshape fit with constraints. | ad hoc | pp. 4-6 |
| P-9 | Does the stray-field model match the standard thin-film edge formulae? Benchmark: Hingant et al. 2015 (ref 27), Eq. (4) of its supplement. | ad hoc | Eq. (2), Fig. 4c |
| P-10 | Is Ms t measured or taken from a comparable film, and is its effect on inferred distance shown? Benchmark: Hingant 2015; Tetienne et al. 2015 (ref 5). | ad hoc | p. 8 |
| P-11 | Is each sensor's position measured independently of the signal being explained? Benchmark: Rable et al. 2023 (ref 17), AFM-verified pick-and-place. | ad hoc | Fig. 2a, p. 8 |

All seven core cards apply; none dropped.

## Part B: Reference triage
Record checks by scripts/verify_citations.py (Crossref lookups of DOIs found in this run by title search). No notice was reported for any record looked up.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 27 | basis of Eq. (2) | p. 7 | matches | high |
| 25 | basis of fit method | p. 4 | matches | high |
| 17 | only cited prior ND field-driven work | pp. 3, 9 | matches | high |
| 26 | comparison for spatial variation | pp. 7, 9 | matches | high |
| 5 | Bloch/Neel example; CoFeB studied by NV | pp. 2, 3 | matches | medium |
| 40, 41 | cited as ND studies of spin waves | p. 9 | matches | medium |
| 11 | NV-WFM reversal imaging | pp. 2, 9 | matches | medium |
| 6 | prior NV study of CoFeB | pp. 2, 3 | matches (title compared by hand) | medium |
| 18, 20, 23, 37 | background or method support | pp. 3, 4, 9 | matches | low |
| 16 | prior NV study | pp. 2, 3 | lookup failed (HTTP 429); title search returned the DOI | low |

Background, not checked (no identifier in the paper): 1-4, 7-10, 12-15, 19, 21, 22, 24, 28-36, 38, 39, 42.

Incomplete or placeholder citations: none. OOMMF, used for the simulations, has no reference-list entry.
Relevant uncited work: none named.
