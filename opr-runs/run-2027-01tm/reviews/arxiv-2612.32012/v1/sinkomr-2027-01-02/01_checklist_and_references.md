# Checklist and reference triage

## Part A: Checklist

Techniques: Hall transport with decomposition (items written), magnetometry (written), scaling analysis of the AHE (written), DFT/Wannier Berry-curvature calculation (written), XRD/EDS/TEM (one item). No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data and code available? | C-AVAILABILITY | p. 20 |
| P-2 | Uncertainties stated and carried through; calibration/geometry given? | C-UNCERTAINTY | Figs. 1-4 |
| P-3 | Controls and alternatives tested for the headline interpretations? | C-CONTROLS | THE, AHE |
| P-4 | Processing described, raw data shown, result robust? | C-PROCESSING | Figs. 2, 3 |
| P-5 | Evidence in proportion; conclusions matched to results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Same values everywhere; recomputable; figures match text? | C-CONSISTENCY | whole paper |
| P-7 | Sample number and replication stated? | C-STATISTICS | transport |
| P-8 | Is rho_xy antisymmetrized, and are M and rho_xy from the same specimen and demagnetizing geometry? | ad hoc, THE [C-010] | Figs. 2, 3 |
| P-9 | Are multi-channel AHE or multicarrier explanations excluded before a THE is assigned? | ad hoc, THE [C-010, C-011] | Figs. 2f, 3d |
| P-10 | Does the AHE scaling hold M fixed or normalize by it, with consistent rho_xx, and is the intrinsic fraction stated? | ad hoc, scaling [C-009, C-007] | Fig. 4d |
| P-11 | Is the Berry-curvature calculation done for the magnetization direction of the measured state, with U and E_F sensitivity? | ad hoc, calculation [C-007] | Fig. 5 |
| P-12 | Is the stated lattice geometry that of the assigned structure type? | ad hoc, structure [C-012] | Fig. 1a |
| P-13 | Is the saturation moment consistent with composition and prior bulk data? | ad hoc, magnetometry [C-001] | Figs. 2a, 3a, 6 |

## Part B: Reference triage

Record checks by scripts/verify_citations.py; the paper gives no identifiers, so DOIs were supplied by the reviewer for the lookups.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 14 | comparison benchmark (Fe5Sn3) | intro, Fig. 4b | matches (title compared by hand) | none reported | high |
| 29 | structure, neutron canting (support for THE model) | intro, p. 17 | matches (Crossref, DOI 10.1016/0022-3697(65)90212-x) | none reported | high |
| 30 | bulk magnetism background | intro | matches | none reported | high (moment) |
| 33 | prior Fe2Ge films | intro | arXiv lookup timed out in script; copy opened | none seen | medium |
| 35 | monolayer Weyl theory | intro | matches | none reported | medium |
| 38 | functional used | methods | matches | none reported | medium |
| 47 | comparison (Fe3Sn), anisotropy | p. 11, Fig. 4 | matches | none reported | medium |
| 48, 49 | cited as kagome materials with RT AHE | p. 11 | matches | none reported | high |
| 50 | Fig. 4b value (YMn6Sn6) | Fig. 4b | matches | none reported | medium |
| 53 | comparison (Fe3Sn) | Fig. 4b | matches | none reported | medium |
| 59, 60 | scaling regimes and method | p. 12-13 | matches | none reported | high (60) |

Other references ([1]-[13], [15]-[28], [31], [32], [34], [36], [37], [39]-[46], [51], [52], [54]-[58], [61]-[69]): background, benchmark or software, low priority; not checked (no identifiers printed).

Incomplete citations: none found. Relevant work not cited: on ambiguity of the topological Hall effect, Kimbell et al. [C-010] and Gerber [C-011].
