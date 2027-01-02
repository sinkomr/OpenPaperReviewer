# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: fluorescence and phase-contrast microscopy, profilometry, in situ GISAXS, particle tracking velocimetry (PTV), scaling estimates. Ad hoc items written for GISAXS, PTV, Marangoni flow and myelin growth.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available, or described well enough to repeat? | C-AVAILABILITY | all |
| P-2 | Do quantities carry uncertainties and calibrations? | C-UNCERTAINTY | Figs. 2–7, SI |
| P-3 | Are uncertainties and assumed inputs carried into derived quantities? | C-UNCERTAINTY | Ma, Π, τ |
| P-4 | Is there a control in which the effect is absent, changing one variable? | C-CONTROLS | water, PEG, well, POPC |
| P-5 | Are ordinary alternative explanations tested by measurement? | C-CONTROLS | Marangoni mechanism |
| P-6 | Is every processing step (tracking, binning by direction, peak fit) described? | C-PROCESSING | Figs. 3d, 4i |
| P-7 | Do conclusions match the results in scope and strength? | C-EVIDENCE | abstract, conclusions |
| P-8 | Does more than one independent line support each headline claim? | C-EVIDENCE | headline claims |
| P-9 | Are values consistent across text, figures, tables, methods and SI, and recomputable? | C-CONSISTENCY | all |
| P-10 | Is the number of independent samples stated? | C-STATISTICS | all |
| P-11 | Is the surface-tension slope of each solute measured or taken from a source with the right sign? Benchmark C-001 | ad hoc | Eq. (1), Table S1 |
| P-12 | Are PTV speeds shown to exceed tracer diffusion and drift, with depth stated? Unverified judgement | ad hoc | Fig. 4i |
| P-13 | Is a lamellar assignment supported by peak orders and by separating the direct and reflected-beam channels? Unverified judgement | ad hoc | Fig. 3 |
| P-14 | Is the claimed driving force of myelin growth separated from the hydration gradient? Benchmark C-003 | ad hoc | Figs. 4, 6 |
| P-15 | Is the force compared with a measured tube-extraction force in the same units? Benchmark C-005 | ad hoc | Fig. 5 |

No core card was dropped. Blinding and randomization (part of C-CONTROLS) are not material to these imaging observations.

## Part B: Reference triage

Record lookups were run with verify_citations.py on 19 records with DOIs or arXiv ids; all matched. Notices: ref [11] and ref [12] carry published corrections (10.1038/s41586-021-03444-z and 10.1039/d3sm90023a on the records found); neither correction was opened, and no claim here depends on a corrected value.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [55] Zou & Nagel 2006 | basis of retraction and hydration-stress argument | pp.13 | matches | high |
| [56] Zou 2009 | same | p.13 | matches | medium |
| [54] Lor et al. 2016 | sole support that µPa suffices | p.12 | matches | high |
| [45] Karpitschka et al. 2017 | basis of inward solutal Marangoni flow | p.8, p.9 | matches | high |
| [46] Farhadi & Bazargan 2022 | same | p.8, p.9 | matches | medium |
| [59] Chen et al. 2001 | dehydration raises bending stiffness | p.13 | matches | medium |
| [39] Chabanon et al. 2017 | sucrose buffer use | p.8 | matches | low |
| SI [1] Li & Hong 2024 | ∆c < 0.01 % for sucrose | SI p.8 | matches | high |
| SI [2] Phan 2016 | same | SI p.8 | matches | medium |
| [57] Tayebi et al. 2012 | hydration-gradient stress | p.13 | not checked (DOI found, not run through the lookup) | low |

Background, low priority (not all checked): [1]–[9], [10]–[24], [25]–[38], [40]–[44], [47]–[53], [58], [60]–[66], SI [3]. References without a DOI or arXiv id in the paper were in general not checked.

- Incomplete or placeholder citations: the text of ref [31] carries a typesetting artefact ("¡? format?¿"). SI tables are numbered 1 and 2 but cited as S1 and S2.
- Relevant work not cited where a reader would expect it: Zou & Nagel's drying-drop experiment (C-003), myelin figures grown from a coffee-ring stain of an evaporating drop, bears on the novelty framing (cited by the paper only for hydration stress). Gravity-driven convection in evaporating binary droplets (Li et al. 2019, C-007) is an unconsidered alternative source of radial flow.
