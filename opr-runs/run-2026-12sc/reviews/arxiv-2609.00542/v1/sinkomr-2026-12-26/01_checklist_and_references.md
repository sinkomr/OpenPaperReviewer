# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Dropped: C-CONTROLS question 2 (blinding, randomization), which does not apply to this kind of measurement.

Techniques: single-crystal and powder XRD; STEM/SAED/EDS; resistance (pellets and DAC); SQUID magnetometry; DFT. Ad hoc items were written for XRD composition, oxygen content, transport/superconductivity search, and DFT.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available and in what form? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | refinement, fits, DFT |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Table 1, EDS, μeff, occupations |
| P-4 | Are calibrations described (pressure, composition)? | C-UNCERTAINTY | Methods |
| P-5 | Is there a comparison where the effect should differ (parent compound, undoped DFT)? | C-CONTROLS | Fig. 1c, Fig. 4 |
| P-6 | Is each ordinary alternative to the headline interpretation tested? | C-CONTROLS | absence of superconductivity |
| P-7 | Is the evidence proportional to each claim, with independent lines? | C-EVIDENCE | abstract, conclusions |
| P-8 | Is every conclusion traceable to a result, at the same strength? | C-EVIDENCE | conclusions |
| P-9 | Are samples, values and names consistent everywhere? | C-CONSISTENCY | whole paper |
| P-10 | Do quoted numbers recompute from their inputs? | C-CONSISTENCY | EDS, c, bond angles, μeff |
| P-11 | Do figures show what the text and captions say? | C-CONSISTENCY | Figs. 1-4 |
| P-12 | Is the number of independent samples and runs stated? | C-STATISTICS | transport, magnetization |
| P-13 | Is the oxygen content measured (titration, TGA, neutron diffraction)? Ni valence depends on it. | ad hoc (unverified judgement) | synthesis, DFT, Fig. 3 |
| P-14 | Is the La/Sr ratio from diffraction independent of the nominal composition? | ad hoc (unverified judgement) | Table 1 |
| P-15 | Is a null superconductivity result bounded (lowest T, pressure medium, magnetization, repeat runs)? | ad hoc (benchmark: Xu et al. measured both resistance and magnetization under pressure, C-003) | Fig. 3d |
| P-16 | Does the DFT include a same-setup reference and state magnetic state and structure at pressure? | ad hoc (unverified judgement) | Fig. 4 |

## Part B: Reference triage

Record checks by identifier lookup; a reference marked "not checked" has no identifier in the list and none was looked up.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [61] | source of the La3Ni2O7 occupation comparison | p.8 | matches (doi:10.1038/s41467-024-46622-z) | none found | high |
| [49] | sole support, with [50], for the Sr solubility limit | p.3 | matches (doi:10.1002/aelm.202400078) | none found | high |
| [31] | support: tetragonal phase without superconductivity | p.3 | matches (arXiv:2501.14202) | none found | medium |
| [32] | same, for La4Ni3O10 | p.3 | DOI not looked up; preprint arXiv:2501.12647 found by title | none found | medium |
| [21] | thin-film Sr doping; oxygen vacancies | p.2, p.5 | matches (doi:10.1038/s41563-025-02327-2) | none found | medium |
| [2] | theoretical basis (bonding dz2 band below EF) | pp.1-3, 7-8 | matches (doi:10.1038/s41586-023-06408-7) | none found | medium |
| [36] | one of two supports for aliovalent doping | p.3 | matches (doi:10.1038/nature11178) | none found | low |
| [50] | x < 0.1 under oxygen annealing | p.3 | matches (doi:10.1016/j.physc.2024.1354504) | none found | medium (no open copy) |
| [38] | J⊥ / filling background | p.3 | matches; author list contains a stray "38," | none found | low |

Background, low priority: [13], [27], [44], [46], [47], [48], [51], [59] match their arXiv records. All others ([1], [3]-[12], [14]-[20], [22]-[26], [28]-[30], [33]-[35], [37], [39]-[43], [45], [52]-[58], [60], [62]-[71]) are background and were not checked. Ref. [38] is printed as "Sakakibara, H., Kitamine, N., Ochi, M. & 38, K." (name garbled).

Incomplete or placeholder citations: none in the text. Figure and data pointers to Extended Data and Supplementary Materials lead to material not supplied.

Relevant work not cited: Luo et al., Phys. Rev. Lett. 131, 126001 (2023), bilayer two-orbital hoppings of La3Ni2O7 under pressure, a direct comparison for the quoted hoppings (C-005). The paper cites [21] but does not compare its own over-doped result with that film phase diagram (C-002).
