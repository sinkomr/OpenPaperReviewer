# 01 Checklist and reference triage

## Part A: Checklist
Techniques: laser microscopy, SEM, FIB, XRD miscut/curvature, transmission (Borrmann) XRT, TEM diffraction contrast and SAED. Ad hoc items are written for XRT correlation, TEM planar-defect analysis and miscut/step-flow. Dropped core items: C-CONTROLS 2 (blinding/randomization, not meaningful for this imaging study), C-STATISTICS 2 (no significance tests), C-AVAILABILITY 2 (no analysis code).

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data available beyond the figures? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties and their origin? | C-UNCERTAINTY | miscut, angles, lamella, map |
| P-3 | Are uncertainties carried into derived values? | C-UNCERTAINTY | habit plane |
| P-4 | Is calibration/registration described? | C-UNCERTAINTY | XRT overlay, curvature |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | mid-GSD specimens |
| P-6 | Are ordinary alternatives tested? | C-CONTROLS | XRT, mechanism |
| P-7 | Is processing (stitching, map reconstruction) described? | C-PROCESSING | Figs. 6-8, S5 |
| P-8 | Is evidence proportionate and independent? | C-EVIDENCE | headline claims |
| P-9 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion, introduction |
| P-10 | Do values, samples, figures and text agree? | C-CONSISTENCY | whole paper |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | Fig. 9, Bragg angle |
| P-12 | Is the number of samples stated and adequate? | C-STATISTICS | wafer, GSDs, lamellae |
| P-13 | How were shown regions and specimens chosen? | C-STATISTICS | Figs. 2, 5, 6 |
| P-14 | Is the XRT non-correlation quantified against dislocation density and registration error? | ad hoc (benchmark: Yao et al. 2022, Borrmann XRT, C-010) | Fig. 5 |
| P-15 | Is the defect type fixed by g·R with several g and BF/DF fringe symmetry? | ad hoc (benchmark: Williams & Carter textbook, C-012, unverified judgement) | Figs. 7, 8 |
| P-16 | Is the habit plane fixed by trace and width, with thickness measured and alternatives excluded? | ad hoc (C-012, unverified judgement) | Fig. 9 |
| P-17 | Is local miscut measured or computed where GSDs occur? | ad hoc (benchmark: Schewski et al. 2019, miscut and step-flow, C-013) | Sec. III.D |

## Part B: Reference triage
Record lookup (verify_citations.py) was run on the 61 references with a DOI: all resolve and match after retrying rate-limited ones; reference 15, not returned in the batch, was checked in Phase 7 and matches. References 36, 60, 61 have no DOI (not checked). No notice was reported by the lookup.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 34 Lin 2023 | main support for miscut mechanism; source of growth-mode account | Intro, III.A, III.D | matches | high |
| 33 Sdoeung 2026 | contrasted prior work (dislocation clusters) | Intro, III.D | matches | high |
| 32 Goto 2022 | contrasted prior work | Intro | matches | high |
| 43 Oshima 2023 | (-102) growth rate, anisotropy | III.A | matches | medium |
| 44 Sdoeung 2026 | (-102) growth | III.A | matches | medium |
| 46 Oshima 2026 | (-102) etching | III.A | matches | medium |
| 53 Xie 2026 | surface energies | III.A | matches | medium |
| 62 Ogawa 2022 | comparison of ribbon-folded defect | III.C | matches | medium |
| 37, 38 Yao 2022 | XRT method | II, III.B | matches | medium |
| 63-65 | curvature method | III.D | matches | medium |
| 60 Williams & Carter | α-fringe theory | III.C | not checked | medium |

All other references: background, low priority.

- Incomplete citations: none seen.
- Relevant uncited work: Kasu, Otsubo, Sdoeung, Appl. Phys. Express 17 (2024), microgrooves along [010] with (100), (001), (-102) facets on HVPE (001) (C-008); Sdoeung et al., Appl. Phys. Lett. 2022, line-shaped grooves traced to near-surface dislocation networks (C-009).
