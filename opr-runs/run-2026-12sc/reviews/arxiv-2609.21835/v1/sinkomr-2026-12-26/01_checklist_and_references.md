# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (items that do not apply were dropped: randomization/blinding, and effect-size significance testing).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given and carried into derived values? | C-UNCERTAINTY | Ra, δ, θ, η, β |
| P-3 | Is instrument calibration described? | C-UNCERTAINTY | AFM |
| P-4 | Is there a comparison surface or control? | C-CONTROLS | topography and model |
| P-5 | Are alternative explanations tested? | C-CONTROLS | field limitation |
| P-6 | Is each processing step described and robust? | C-PROCESSING | slope map, peak/trough planes |
| P-7 | Is evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-8 | Are conclusions matched to results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do values agree across text and figures and recompute? | C-CONSISTENCY | Fig. 1, 3–5, 8, 12 |
| P-10 | How many independent samples and scans, and how chosen? | C-STATISTICS | topography |

Ad hoc items (techniques: AFM topography; London conformal-map vortex model; Maxwell–London finite-element field calculation; impurity-diffusion model).

| Item | Question | Source and benchmark |
|---|---|---|
| P-11 | Are the image-vortex model's conditions (large κ, ξ ≪ δ ≪ λ) met? | ad hoc; Kubo (C-001) |
| P-12 | Is comparison with bulk EP defects made with the same geometry model and statistic? | ad hoc; Hryhorenko et al. (C-002) |
| P-13 | Is the numerical field solution converged and reproducible? | ad hoc; unverified judgement |
| P-14 | Is AFM tip convolution and pixel size considered for slopes and grooves? | ad hoc; unverified judgement |
| P-15 | Are clean-Nb length scales taken from a measurement? | ad hoc; McFadden et al. (C-003) |

## Part B: Reference triage

Record check by `verify_citations.py` where a DOI or arXiv id was available.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| [23] Kubo 2015 | theoretical basis of the η model | III.C | matches (arXiv:1412.4873, journal reference PTEP 2015, 063G01) | high |
| [7] Hryhorenko et al. 2026 | method basis; bulk EP benchmark η | I, III.C, IV | matches (arXiv:2509.25423, SUST 39, 025014) | high |
| [18] Venturini Delsolaro & Miyazaki 2018 | number: 120 mT | I | matches on JACoW page | high |
| [21] McFadden et al. 2026 | λ, ξ | III.A | matches (arXiv:2511.02913) | medium |
| [47] Wang et al. 2024 | possible link to vortex nucleation | IV | matches; publisher correction registered 2024-11-21 (doi:10.1103/physrevapplied.22.054010); its content was not read | medium |
| [38] Lechner et al. 2024 | screening redistribution; O dose | III.F | matches | medium |
| [39] Pathirana & Gurevich 2023 | 3–9 % η_sh gain | III.F, IV | matches | medium |
| [40] Wallace, TTC 2026 talk | same | III.F | not checked (presentation) | low |
| [42] Herrero et al. 2026 | validity of generalized London | III.F | matches | medium |
| [36] Bauer et al. 2006 | argument against β model | III.F | not checked | low |

Other references, background, low priority: [1]–[6], [8]–[17], [19], [20], [22], [24]–[35], [37], [41], [43]–[46]. Records with identifiers checked ([6], [9], [10], [12], [22], [26], [33], [41], [46]) match; the rest were not checked.

Incomplete citations: none found as placeholders; [40] is an unarchived presentation.

Relevant work not cited: Kubo, arXiv:2606.10420 (C-009), a microscopic clean-limit superheating field for Nb near κ ≈ 0.7, relevant to applying large-κ London estimates to clean Nb.
