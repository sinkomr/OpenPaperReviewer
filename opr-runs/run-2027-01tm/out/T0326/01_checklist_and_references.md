# Checklist and reference triage

## Part A: Checklist

Ad hoc items were written for two techniques: point-contact Andreev reflection spectroscopy (P-1 to P-6, P-13) and field-dependent superconducting measurements (P-7 to P-9, P-12). Benchmarks: Daghero and Gonnelli [C-008], Sheet et al. [C-012], Raychaudhuri et al. [C-010].

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are spectra shown with enough range and resolution to see the claimed features, free of dips? | ad hoc [C-012] | Figs. 1-4 |
| P-2 | Is the transport regime established from contact size and mean free path? | ad hoc [C-008] | p. 4-6 |
| P-3 | Are sample identity, structure, Tc and face stated? | C-EVIDENCE, C-CONSISTENCY | p. 2, 4 |
| P-4 | Are fit parameters unique, with uncertainties and correlations? | ad hoc [C-008] | Figs. 1, 3, 4 |
| P-5 | Do derived values recompute from the inputs? | C-CONSISTENCY | Δ, Tc |
| P-6 | Is gap symmetry tested by fitting alternatives or varying direction? | ad hoc [C-008, C-010] | p. 4, 9 |
| P-7 | Is the field effect reproduced in several contacts? | C-STATISTICS, C-CONTROLS | Fig. 2 |
| P-8 | Are magnet remanence, field calibration and thermal history controlled? | ad hoc, unverified judgement | Figs. 2, 4e |
| P-9 | Are results compared with bulk Tc, Hc2, Hc1 and other gap studies? | C-EVIDENCE | p. 2, 11 |
| P-10 | Do values agree across text, figures and captions? | C-CONSISTENCY | all |
| P-11 | For each headline interpretation, are ordinary alternatives tested by measurement? | C-CONTROLS, C-EVIDENCE | p. 9-12 |
| P-12 | Are model equations and physical arguments consistent with standard theory? | ad hoc [C-008] | pp. 7-11 |
| P-13 | Is a multi-component model compared with a simpler one with a partial-area or background fraction? | ad hoc [C-008] | Figs. 3, 4 |
| P-14 | Are data, code and supplement available? | C-AVAILABILITY | p. 12 |
| P-15 | Are processing steps (normalization, symmetrization, smoothing) described? | C-PROCESSING | all spectra |
| P-16 | Does each quantity carry an uncertainty with its method, and is calibration described? | C-UNCERTAINTY | Δ, Hen, HPC |
| P-17 | Does the scatter match the measurement noise? | C-STATISTICS | spectra |

Dropped from the core cards: randomisation and blinding (C-CONTROLS 2), effect sizes against significance thresholds (C-STATISTICS 2), separate-sample panels beyond the field sweeps (covered by P-7).

## Part B: Reference triage

All 34 records were looked up with verify_citations.py: all match. The only notices found are two corrections on [7] (background).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [8] Yadav et al. | nodal bulk premise; structure | pp. 2 | matches | high |
| [9] Yang et al. | theoretical basis: surface nodeless, bulk nodal | pp. 2, 6 | matches | high |
| [10] Chapai et al. | nodal bulk premise | p. 2 | matches | high |
| [11] Vashist et al. | nodal bulk premise | p. 2 | matches | high |
| [12] Das et al. | prior PCAR on PdTe | p. 2 | matches | medium |
| [20] Daghero, Gonnelli | PCAR method; transmission | pp. 2, 5, 7 | matches | medium |
| [22] Mehta et al. | surface and bulk access; proximity | pp. 2, 11 | matches | medium |
| [24] Sheet et al. | transport regime | p. 4 | matches | medium |
| [33] Wilcox et al. | nonlinear Meissner, entry field | p. 10 | matches | high |
| [34] Ramakrishnan et al. | broadening from anisotropy | pp. 10-11 | matches | medium |

Background, low priority, all records match: [1]-[7], [13]-[19], [21], [23], [25]-[32]. Notices: corrections on [7] (doi:10.1038/s41467-017-02594-x, doi:10.1038/s41467-018-02945-2).

- Incomplete or placeholder citations: none.
- Relevant work not cited: the ultralow-temperature thermal-conductivity study reporting nodeless multigap superconductivity in PdTe [C-006], which bears directly on the nodal-bulk premise and is itself cited by [11]. A point-contact study reporting two nodeless gaps in PdTe [C-007] appeared at about the same time as this preprint; it is context, not an omission.
