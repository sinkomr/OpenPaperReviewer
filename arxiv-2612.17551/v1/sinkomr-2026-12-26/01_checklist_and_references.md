# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: nano-ARPES with in situ alkali dosing and back-gating (ad hoc items written); tight-binding/DFT modelling (ad hoc items written).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available in a repository? | C-AVAILABILITY | p.6 |
| P-2 | Is the analysis (peak extraction, widths, derivative) reproducible from the description? | C-AVAILABILITY | Figs. 2, 3, ED |
| P-3 | Do band positions, widths, gaps and D values carry uncertainties? | C-UNCERTAINTY | all |
| P-4 | Is the D calibration described and its uncertainty carried through? | C-UNCERTAINTY | ED Fig. 5 |
| P-5 | Is there a control where each effect should be absent? | C-CONTROLS | Fig. 2d |
| P-6 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | Figs. 2, 3 |
| P-7 | Are smoothing, symmetrization, FD division, second derivative described and raw data shown? | C-PROCESSING | Figs. 2c,d, 3c, ED 4b |
| P-8 | Is the evidence proportionate, and is there a second line of evidence? | C-EVIDENCE | headline claims |
| P-9 | Do conclusions match results in scope? | C-EVIDENCE | abstract, discussion |
| P-10 | Do samples, values and figures agree throughout? | C-CONSISTENCY | devices, ED 2, ED 6 |
| P-11 | How many devices and repeats support each result? | C-STATISTICS | all |
| P-12 | Are representative spectra and dosing steps selected by a stated rule? | C-STATISTICS | Fig. 2 |
| P-13 | Is a claimed spectral gap or suppression shown at a true k_F, against resolution and temperature, in raw data? | ad hoc (benchmark C-010) | Fig. 2 |
| P-14 | Are photoemission matrix-element and layer-probing-depth effects excluded when intensity distribution is read as band shape? | ad hoc (benchmark: the paper's own Fig. 1c; unverified judgement otherwise) | Fig. 2 |
| P-15 | Does the field model account for screening? | ad hoc (benchmark C-004) | ED 5, Eq. 4 |
| P-16 | Are tight-binding parameters consistent with established rhombohedral-graphene values? | ad hoc (benchmark C-006) | Eq. 2 |
| P-17 | Is comparison of calculation and data independent of the fit used to set U0? | ad hoc (unverified judgement) | Fig. 3 |

No core card was dropped. From C-CONTROLS, randomization and blinding do not apply.

## Part B: Reference triage
Record checks were run with `verify_citations.py` for [2]–[10], [21]–[30]; all 19 listed there matched. No notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [26] H. Zhang et al., arXiv:2605.05199 | sole support for "conventional U-shaped conduction band in previous studies" (comparison) | p.3 | matches | high |
| [4] Han et al. | support for metallic Wigner crystals, temperatures | pp.1, 3 | matches | high |
| [5] Zhou et al. | same | pp.1, 3 | matches | medium |
| [6] Dong et al.; [7] Kim & Wen; [8] Abouelkomsan et al.; [27] Deng et al. | theoretical motivation for W band | pp.1, 3 | matches | medium |
| [9] Zheng et al. (experiment, cited among "recent theories"); [10] Desrochers & Vishwanath; [21] Kalantre et al. | Fermiology motivation | p.1 | matches | low |
| [23] Bao et al.; [24] Zou et al.; [25] Shi et al. | B7G stays gapless (basis of the control) | p.2 | matches | medium |
| [22] Pack et al. | fabrication method | p.2 | matches | low |
| [28] Zhang et al.; [29] Bernevig & Kwan | reference picture for LP Berry curvature | p.4 | matches | low |

Background, low priority: [1]–[3], [11]–[20], [30]–[33] ([1], [11]–[20], [31]–[33] not checked: no identifier given in the paper).

- **Incomplete citations:** none found.
- **Relevant work not cited:** K. Zou et al. is cited [24] for gaplessness of ABA trilayer but not for its finding that the ABC trilayer gap saturates near D ~ 3 V/nm through screening (C-004), which bears on the D calibration. H. Zhong et al., arXiv:2612.40179 (C-009), is a later (24 Dec 2026) study of K-dosed 17-layer rhombohedral graphene; it postdates this paper and no citation could be expected.
