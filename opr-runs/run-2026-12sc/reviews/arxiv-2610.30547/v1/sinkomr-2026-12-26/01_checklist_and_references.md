# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: steady-state thermopower; DFT plus Boltzmann transport; finite-element strain modelling with a circuit average; optical microscopy. Ad hoc items written for the first three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | end matter |
| P-2 | Do measured and calculated quantities carry uncertainties, propagated into the anisotropy? | C-UNCERTAINTY | Fig. 1, 4 |
| P-3 | Is the thermometry calibration described and applied? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control in which the effect should be absent, under matched conditions? | C-CONTROLS | pure crystal |
| P-5 | Are ordinary alternatives (shunting, contacts, geometry, misalignment) tested by measurement? | C-CONTROLS | p. 3, 5 |
| P-6 | Are processing steps (lead subtraction, image binarization) described? | C-PROCESSING | Methods |
| P-7 | Do abstract and summary statements match results in scope? | C-EVIDENCE | abstract, IV |
| P-8 | Is there a second, independent line of evidence for strain? | C-EVIDENCE | discussion |
| P-9 | Do values and descriptions agree across sections, and can numbers be recomputed? | C-CONSISTENCY | throughout |
| P-10 | How many independent samples and mountings? | C-STATISTICS | p. 2 |
| P-11 | Is the ab anisotropy of an isotropic reference used to bound the systematic error over all temperatures? Benchmark: unverified judgement; the Martin et al. review of Seebeck metrology [C-021] (abstract only, high-temperature scope) covers uncertainty management, not this test | ad hoc, thermopower | Fig. 1, 4 |
| P-12 | Is the validity of constant-relaxation-time Boltzmann transport near the van Hove point tested against experiment? Benchmark: [C-009], [C-012] | ad hoc, DFT-Boltzmann | Fig. 2, 6 |
| P-13 | Are inputs to the strain model (mismatch, stress-free temperature, plane condition) justified and varied? Benchmark: unverified judgement | ad hoc, FEM | Fig. 3, 7 |
| P-14 | Are the composite rules valid (thermal conductivity, series/parallel order) and checked on a limit? Benchmark: unverified judgement | ad hoc, FEM | Appendix C, E |

No core card was dropped.

## Part B: Reference triage

Records were checked for all 66 entries with `verify_citations.py`: 61 match, 2 differ in year only ([28] cited 2014, record 2015; [39] a year difference), 2 have no identifier ([56], [60]), 1 linked DOI does not resolve ([31]: the link is 10.1038/s41467-022-32144-5; Crossref gives 10.1038/s41467-022-32177-4 for this title). Notices: a correction is registered on [12] (doi:10.1038/s41567-020-01090-2); no claim leans on [12]. No retraction found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [53], [56] | source of thermal-expansion numbers | p. 4, 6 | matches / not checked (no DOI) | high |
| [16] | strain model and expansion coefficient; c-axis conduction | p. 4, 5 | matches | high |
| [15] | in-plane resistivity; 3-K phase | p. 1, 5 | matches | high |
| [54] | DFT accuracy | p. 4, 5 | matches | medium |
| [51], [55] | behaviour of S near the van Hove point | p. 4, 5 | matches | medium |
| [29], [30] | critical strain | p. 3 | matches | medium |
| [52] | elastic constants, Poisson ratios | p. 3, 6 | matches | medium |
| [46]–[49] | literature S values | Table I | matches | medium |
| [18] | lamella morphology, growth | p. 2 | matches | medium |
| [63] | eutectic thermal conductivity | p. 5 | matches | medium |
| [66] | Ru thermopower | p. 8 | matches | medium |
| [60], [65] | percolation threshold; circuit model | p. 5, 8 | not checked / matches | medium |

All other entries are background, low priority.

- Incomplete or placeholder citations: none found. Local-year and DOI-link slips are listed above.
- Uncited work: none named.
