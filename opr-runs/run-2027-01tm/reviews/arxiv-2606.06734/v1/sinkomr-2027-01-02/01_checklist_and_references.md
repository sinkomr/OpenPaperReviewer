# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal XRD and EDS; SQUID magnetometry; Hall and two-band analysis; angle-dependent magnetoresistance. Ad hoc items were written for all four. No core card was dropped.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Do values carry uncertainties, carried into derived quantities, with calibration stated? | C-UNCERTAINTY | Table 1, Figs. 2, 5, 6 |
| P-3 | Is there a control or null where the claimed effect should be absent, and are ordinary alternatives tested? | C-CONTROLS | Figs. 2-6 |
| P-4 | Is each processing step described and robust? | C-PROCESSING | MR, AMR, fits |
| P-5 | Is the evidence in proportion to each claim, with independent lines for headline claims? | C-EVIDENCE | headline claims |
| P-6 | Are samples and values the same everywhere; do numbers recompute; do figures show what the text says? | C-CONSISTENCY | Table 1, Figs. 2, 4, 5, 6 |
| P-7 | Is the number of crystals stated and the scatter plausible? | C-STATISTICS | all data |
| P-8 | Are demagnetization and crystal shape treated before low-field anisotropy is read as magnetocrystalline? Benchmark: A. Aharoni, J. Appl. Phys. 83, 3432 (1998), doi:10.1063/1.367113 | ad hoc | Fig. 2 |
| P-9 | Do saturation moments agree with the expected 4f moments or with an explanation (mass, composition)? Benchmark: Pokharel et al., Phys. Rev. B 104, 235139 (2021), doi:10.1103/PhysRevB.104.235139 | ad hoc | Fig. 2c |
| P-10 | Are multiband fits made simultaneously to ρxx and ρxy and shown; is single-band use justified? Benchmark: Hu et al., Annu. Rev. Mater. Res. 49, 207 (2019), doi:10.1146/annurev-matsci-070218-010023 | ad hoc | Fig. 5 |
| P-11 | Is an anomalous Hall term bounded against the size expected at this conductivity? Benchmark: Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), doi:10.1103/RevModPhys.82.1539 | ad hoc | Fig. 5, p. 9 |
| P-12 | Is the Lorentz-force and Fermi-surface contribution separated from magnetic AMR, with rotation plane and current direction stated? Benchmark: Zhang et al., Phys. Rev. B 99, 035142 (2019), doi:10.1103/PhysRevB.99.035142 | ad hoc | Fig. 6 |
| P-13 | Are refinement statistics and site occupancies reported and consistent? (unverified judgement) | ad hoc | Table 1 |

## Part B: Reference triage

Records of refs. [1]-[63] except [47] (a supplement placeholder) were looked up by DOI with verify_citations.py: all with a DOI match. Notices: corrections on [5], [28] and [40], all background.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [48] Ishikawa 2021 | prior GdV6Sn6 transport, comparison | p. 6, 7 | matches | high |
| [49] Pokharel 2021 | same | p. 6, 7 | matches | high |
| [43] Dhital 2024 | transition temperature, ground state | p. 5, 6 | matches | high |
| [44] Porter 2023 | same | p. 5 | matches | high |
| [42] Huang 2023 (SmV6Sn6) | two-site structure | p. 4, 5 | matches | medium |
| [31] Ma 2021 | distortion in Nd/Sm Mn166 | p. 3, 4 | matches | medium |
| [45] Acharya 2024 | Gd3+ isotropy | p. 6 | matches | medium |
| [52] Manna 2018 | AHE cancellation analogy | p. 9 | matches | medium |
| [50] Karki Chhetri 2025 | spin scattering above TN | p. 7 | matches | medium |
| [51] Hu 2019 | two-band practice | p. 8 | matches | medium |
| [53] Li 2010 | AMR equation | p. 11 | matches | medium |
| [57] Ong 1991 | higher AMR harmonics | p. 12 | matches | medium |
| [59] Zhang 2019 | same | p. 12 | matches | medium |
| [60] Lv 2025 | DOS modulation mechanism | p. 12 | matches | medium |

Background, low priority (records match): [1]-[30], [32]-[41], [46], [54]-[56], [58], [61]-[63].

Placeholder citation: [47] "[URL will be inserted by publisher]".

Relevant work not cited: J. Lee and E. Mun, "Anisotropic magnetic property of single crystals RV6Sn6 (R = Y, Gd - Tm, Lu)", arXiv:2206.02924, the systematic single-crystal study of the series; Y. Deng et al., "Anisotropy of linear magnetoresistance in Kagome metal ZrV6Sn6", arXiv:2511.05023, field-direction-dependent transport in a non-magnetic-R V-based 166 compound.
