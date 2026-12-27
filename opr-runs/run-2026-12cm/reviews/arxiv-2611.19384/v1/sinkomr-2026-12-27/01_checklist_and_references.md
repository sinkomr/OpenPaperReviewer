# Checklist and reference triage

## Part A: Checklist

Techniques: series-capacitor EL characterization, pressure-dependent capacitance, camera imaging and image analysis, spatial-resolution testing, finite-element simulation, porous-composite fabrication. Ad hoc items are written for resolution testing, image analysis and FEM.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY 1, 2 | p. 17 |
| P-2 | Are uncertainties given and carried into derived values? | C-UNCERTAINTY 1, 2 | all figures |
| P-3 | Are capacitance, camera and load calibrated or described? | C-UNCERTAINTY 3 | §2.3, §4 |
| P-4 | Is there a control without the claimed ingredient (non-porous layer)? | C-CONTROLS 1 | title, §2.3–2.5 |
| P-5 | Are alternative explanations tested? | C-CONTROLS 3 | §2.3, §2.4 |
| P-6 | Is each processing step (CV, segmentation, "height" maps) described? | C-PROCESSING 1–3 | Figs. 3, 4 |
| P-7 | Do conclusions match results in strength? | C-EVIDENCE 3 | abstract, §3 |
| P-8 | Does any value exceed a physical limit? | C-EVIDENCE 4 | strain, CV |
| P-9 | Are samples and values consistent everywhere? | C-CONSISTENCY 1, 2 | Figs. 2, 4 |
| P-10 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, 4 |
| P-11 | Are sample numbers and replicates stated? | C-STATISTICS 1 | all |
| P-12 | Is resolution measured as a separable spacing or a transfer function, not as detection of one narrow feature? | ad hoc (benchmark: unverified judgement) | Fig. 4 |
| P-13 | Is image uniformity computed from unsaturated, dark-corrected frames with a stated region? | ad hoc (benchmark: unverified judgement) | Fig. 3I |
| P-14 | Are compared simulation maps on one colour scale and load set, and is validation independent of the fitted inputs? | ad hoc (benchmark: unverified judgement) | Figs. 2H, 3A, B |

Dropped: blinding and randomization (C-CONTROLS 2), no subjective allocation; significance thresholds (C-STATISTICS 2) not used; separate-data check (C-CONSISTENCY 4) applied by eye, no duplicate found; C-STATISTICS 3, 4 folded into P-11.

## Part B: Reference triage

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| [11] Lee et al. 2020 | sole support for limits of mechanoluminescence; example of microstructure strategy | §1 | matches (DOI looked up) | high |
| [12] Wu et al. 2026 | challenge statement; example of resistance modulation | §1 | matches (DOI looked up) | high |
| [17] Li et al. 2026 | dense taxel arrays | §1 | matches | low |

All other references ([1]–[10], [13]–[16], [18]–[40]) are background, low priority; none carries a DOI or arXiv identifier in the list, so they are not checked.

Incomplete citations: none found. [11] is used for two different points.

Relevant uncited work: Chen et al., a microlens-array vision-based tactile sensor 5 mm thick (arXiv:2204.08691), which bears on the thickness comparison.
