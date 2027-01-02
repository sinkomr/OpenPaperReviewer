# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS were all used. Dropped: C-CONTROLS question 2 (randomization and blinding), which does not apply to a single-crystal optics study; C-CONSISTENCY question 4 was applied only to Figs. 2 and 7.

Techniques: comparative SHG susceptibility measurement (items written), four-wave mixing microscopy (items written), reflection THz time-domain spectroscopy with power-dependence fitting (items written), photocurrent-kernel modelling (item written). Raman, AFM and ToF-SIMS are supporting and have no ad hoc items.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived quantities carry uncertainties whose meaning is stated? | C-UNCERTAINTY | Fig. 2d, Eq. B3, Fig. 5b |
| P-3 | Are instruments and references calibrated and described? | C-UNCERTAINTY | Sec. III, App. B, Sec. IV |
| P-4 | Is there a control in which the nonlinear signal should be absent (gold mirror power series, noise floor)? | C-CONTROLS | Sec. IV |
| P-5 | Is each ordinary alternative to each headline interpretation tested? | C-CONTROLS | Secs. III, IV |
| P-6 | Is every processing step described and robust? | C-PROCESSING | Figs. 4, 5, 6 |
| P-7 | Is the evidence proportionate to tier-3 claims, and do conclusions match results? | C-EVIDENCE | abstract, Sec. V |
| P-8 | Do any values exceed established limits? | C-EVIDENCE | Fig. 2d, Fig. 4b |
| P-9 | Do values, labels and samples agree across the paper, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-10 | Are sample numbers, repeats and fit quality stated? | C-STATISTICS | Figs. 2, 3, 5 |
| P-11 | Does the χ(2) conversion follow the cited comparative formula dimensionally and numerically? (benchmark: Malard et al., C-001) | ad hoc, SHG | Eq. B1 |
| P-12 | Is χ(2) consistent with other measurements on the same material? (benchmark: C-002) | ad hoc, SHG | Fig. 2d |
| P-13 | Is a resonance shown as a peak, over a range wide enough to have two flanks, with error bars smaller than the peak? (unverified judgement) | ad hoc, SHG | Fig. 2d |
| P-14 | Does the FWM conversion account for the different interaction lengths in an absorbing sample and a transparent reference? (unverified judgement) | ad hoc, FWM | Eq. B2 |
| P-15 | Is the THz reference mirror placed in the sample plane, and does the sample reflectivity agree with the material's conductivity? (unverified judgement; conductivity from C-007) | ad hoc, THz | Fig. 4 |
| P-16 | Are the dynamic range, noise floor and field strength stated? (unverified judgement) | ad hoc, THz | Figs. 4, 5 |
| P-17 | Can the fitted power orders be told apart over the field range used? (unverified judgement) | ad hoc, THz | Eq. 4, Fig. 5 |
| P-18 | Are the photocurrent mechanisms invoked allowed by symmetry for linearly polarized light? (benchmark: C-005) | ad hoc, modelling | Eqs. 7, 8 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` (identifiers found by the reviewer; the paper's list mostly prints none). No notice was reported for any record looked up.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 13 | Sole outside support for the resonance mechanism | Sec. V | matches | high |
| 46 (= 27) | Prior PdTe2 surface SHG; basis for C3v | Sec. III.A | matches | high |
| 37 | Basis of the susceptibility method | Sec. III.A, App. B | matches | high |
| 40 | Method; reference susceptibilities; χ(3) comparison | Secs. III, App. B | matches | high |
| 60 | Theoretical basis of injection and shift kernels | Sec. IV | matches | high |
| 67, 68, 71 | Numbers in Table I | App. B | matches | medium |
| 72 | Number in Table I | App. B | matches | low |
| 19 | Topological surface states of PdTe2 | Sec. I | matches | medium |
| 18 (= 23) | Background on PdTe2 | Sec. I | matches | medium (used by the review for conductivity) |
| 10, 42, 43, 56, 61, 63 | Background or method | Secs. III, IV | matches | low |
| 73 | χ(3) comparison | App. B | matches | low |
| 14 | Background | Sec. I | matches | low |
| 62 | Background | Sec. IV | mismatch: the printed DOI 10.1038/s41565-025-01993-2 is the record of Ref. 14 (Hu et al., SnTe), not of Gao et al. on Bi2Te3 | low |

All other references (1–9, 11, 12, 15–17, 20–22, 24–26, 28–36, 38, 39, 41, 44, 45, 47–55, 57–59, 64–66, 69, 70, 74–77): background, low priority, not checked.

Incomplete citations: none found. Duplicated entries: 18 and 23 (same work); 27 and 46 (same preprint).

Relevant work the paper does not cite: none named beyond the sources the review brings in (C-005).
