# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply). Ad hoc items written for NMR nutation, NMR line-shape analysis and T1 relaxation.

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data and analysis detail available? | p.8 |
| P-2 | C-UNCERTAINTY | Are uncertainties and calibrations stated, including RF field and fit parameters? | Figs. 2-4 |
| P-3 | C-CONTROLS | Is there a measurement where the effect should be absent, and are alternatives tested? | Fig. 3 |
| P-4 | C-PROCESSING | Are exclusions, fits and profile choices described and robust? | pp.7-8 |
| P-5 | C-EVIDENCE | Is evidence proportionate to tier-3 claims; independent lines? | Abstract, p.6 |
| P-6 | C-CONSISTENCY | Do text, figures, methods and SI agree? | all |
| P-7 | C-STATISTICS | Are sample number and scatter adequate? | Figs. 2-4 |
| P-8 | ad hoc (nutation; C-011) | Is the nutation frequency shift separated from off-resonance and RF-circuit effects by a reference nucleus or calibrated H1? | Fig. 3 |
| P-9 | ad hoc (nutation; unverified judgement) | Are tp, H1 and the implied quadrupole frequency given and consistent with the line width? | p.8 |
| P-10 | ad hoc (field-induced multipoles; C-007, C-005) | Is an applied-field-induced quadrupole excluded, e.g. by field dependence or zero-field probes? | p.6 |
| P-11 | ad hoc (line shape; C-001) | Is a fit to a powder pattern with K and EFG tensors used to separate magnetic anisotropy from quadrupole effects? | Fig. 2 |
| P-12 | ad hoc (T1; unverified judgement) | Is a stretched exponential separated from the intrinsic multi-exponential recovery of I = 7/2? | Fig. 4 |

## Part B: Reference triage

Record check by DOI lookup (verify_citations.py) for the entries below with an identifier; the full list is in the paper.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] Cong 2023 | comparison, method basis, prior BLPS | pp.1-5 | matches | none found | high |
| [46] Fukushima and Roeder | basis of nutation method | pp.4, 8 | mismatch (year: cited 1981, record 2018 reissue) | none found | high (book, not opened) |
| [47] Freude and Haase | basis of nutation method | pp.4, 8 | matches | none found | high (not opened) |
| [24] Okamoto 2025 | theoretical and experimental context | pp.2, 5, 6 | matches | none found | high |
| [28] Voleti 2023 | theory basis for octupolar support | pp.5, 6 | matches | none found | high |
| [26] Rayyan 2023 | basis of T2g admixture | pp.2, 6 | matches | none found | high |
| [33] Kozlowski 2025 | theory list | p.2 | matches | none found | medium |
| [17] Thompson 2014 | susceptibility, muSR, neutrons | pp.2-6 | matches | none found | medium |
| [23] Maharaj 2020 | cubic structure | pp.2, 5, 6 | matches | none found | medium |
| [25] Shibata 2026, [30] Pourovskii 2021, [31] Churchill 2022, [12] Chen and Balents 2011 | theory and context | p.2 | matches | none found | medium |
| [40] Celiberti 2024 | polaron comparison | pp.4, 5, 15 | matches | none found | medium |
| [16] Yamamura 2006, [48] Johnston 2006 | literature values, method | pp.2, 5 | matches | none found | low |

Background (record not checked, low priority): [1]-[11], [13]-[15], [18]-[20], [22], [27], [29], [32], [34]-[39], [41]-[45], [49]-[55].

Incomplete citations: [35] "Submitted to npj Quantum Mater" has no identifier; "(see Methods)" on p.4 points to an analysis that Methods does not contain.

Relevant work not cited: Patri et al. (arXiv:1901.00012), on the field-linear coupling of strain to ferro-octupolar order [C-007]; a reader would expect it where the paper argues what an octupolar order parameter can generate.
