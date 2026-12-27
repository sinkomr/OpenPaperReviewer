# Phase 1: Checklist and references

## Part A: Checklist
Techniques: (i) high-field specific heat of single crystals (field sweeps at fixed T, angle dependence); (ii) lattice-background subtraction and two-level Schottky fitting; (iii) B/T scaling analysis. Ad hoc items written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | all |
| P-2 | Do B*, A, g carry uncertainties, propagated? Is the calorimeter calibration in field and angle described? | C-UNCERTAINTY | Figs. 1-4 |
| P-3 | Is there a control for the field dependence (addenda, non-magnetic reference, second crystal)? | C-CONTROLS | Figs. 1,5 |
| P-4 | Are subtraction, normalization, peak finding and fit windows described? | C-PROCESSING | Figs. 1b, 3, 4 |
| P-5 | Are the conclusions no stronger than the results; do independent lines support each headline? | C-EVIDENCE | abstract, p.7 |
| P-6 | Are values and samples consistent across text, captions and figures? | C-CONSISTENCY | all |
| P-7 | Number of crystals stated; scatter in keeping with noise? | C-STATISTICS | all |
| P-8 | Is crystal quality (TN, stacking faults) shown? (benchmark: Widmann et al., arXiv:1811.11639) | ad hoc | samples |
| P-9 | Is the in-plane field direction stated, given the reported in-plane angular dependence of the low-energy gap (Tanaka et al., arXiv:2007.06757)? | ad hoc | θ = 90° data |
| P-10 | Is the lattice term fixed independently or shown insensitive to the choice (Widmann et al.)? | ad hoc | Figs. 1b, 4, 5 |
| P-11 | Is scaling shown as an overlay of the subtracted magnetic term over all T, with any amplitude accounted for? (unverified judgement) | ad hoc | Fig. 3 |
| P-12 | Is the result compared with other high-field calorimetry (Imamura et al., arXiv:2608.18530)? | ad hoc | discussion |

No core card was dropped.

## Part B: Reference triage
Records looked up with verify_citations.py or by search (identifiers found during this review).

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 1 Widmann | phonon background (number source), entropy | p.3-6 | matches | none found | high |
| 2 Tanaka | comparison T* | p.2-3 | matches | none found | high |
| 3 Imamura 2024 | comparison T* | p.3 | matches | none found | medium |
| 8 Modic | prior B/T scaling | p.1 | matches | none found | medium |
| 9 Li | DMRG comparison | p.6 | matches | none found | high |
| 11 Imamura 2026 | regime boundary | p.1, p.3 | matches | none found | high |
| 20, 31 Kaib; Janssen-Vojta | perturbative window | p.6 | 20: lookup failed (HTTP 429), journal match seen by search; 31: not checked | none seen | high |
| 24, 25 Sato; Inácio | scaling, departure near AFM | p.1, p.6-7 | matches | none found | high |
| 29 Gordon | c-axis QSL | p.6 | matches | none found | medium |
| 32-35, 38 | B/T scaling elsewhere | p.7 | not checked by identifier | - | medium |
| 13 Shragai | thermal Hall questioned | p.1 | exists (Nature 652, 1166; doi 10.1038/s41586-026-10420-y by search) | none seen | low |

Background, low priority, not checked (no DOI printed in the text extraction): 4-7, 10, 12, 14-19, 21-23, 26-28, 30, 36, 37, 39.

- Incomplete or placeholder citations: none seen.
- Relevant work not cited: none identified that was opened in this run. Ref. [11] is cited, but its opposing result on the field evolution of the gap is not discussed.
