# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped: protection against expectation (no allocation or blinding applies to single-junction STM imaging); analysis code (no model fitting is reported). Techniques with ad hoc items: low-temperature STM/STS of superconductivity, of in-gap bound states and of Kondo features.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available in a repository? | C-AVAILABILITY | Data Availability |
| P-2 | Do gap values and energies carry uncertainties and an extraction rule? | C-UNCERTAINTY | p. 3-6 |
| P-3 | Is there a control in which the effect should be absent (isolated T island, bare graphene)? | C-CONTROLS | Figs. 2, 3 |
| P-4 | Is each alternative to the headline interpretations tested by a measurement? | C-CONTROLS | pp. 5-6 |
| P-5 | Are processing steps (normalisation, offsets, smoothing, modulation) described? | C-PROCESSING | Figs. 2-4 |
| P-6 | Do abstract and conclusion match what the results show? | C-EVIDENCE | abstract, p. 7 |
| P-7 | Is there more than one independent line of evidence per headline claim? | C-EVIDENCE | all |
| P-8 | Do text, captions and figures give the same values? | C-CONSISTENCY | all |
| P-9 | Does any value lie far from established values without comment? | C-EVIDENCE | gap, p. 3 |
| P-10 | Is the number of junctions and spectra stated? | C-STATISTICS | all |
| P-11 | Is the tip characterised (material, normal or superconducting, calibration on a reference)? | ad hoc; benchmark Ugeda et al. [15], C-002 | STS |
| P-12 | Is the gap compared with a BCS or broadened model and the energy resolution? | ad hoc; benchmark Wan et al. [23], C-001 | gaps |
| P-13 | Is superconducting origin shown by temperature or field dependence? | ad hoc; benchmark Wan et al. [23], C-001 | Figs. 2f, 3f |
| P-14 | Are YSR states distinguished by field, temperature, transmissivity or spatial mapping? | ad hoc; benchmark Li et al. [33], C-008 | Fig. 3f |
| P-15 | Is a Kondo assignment supported by linewidth, temperature or field behaviour? | ad hoc; benchmark Wan et al. [32], C-006 | Fig. 4d |

## Part B: Reference triage

Record check by `verify_citations.py` (Crossref/arXiv). Identifiers not printed in the paper were supplied by the reviewer and corrected by a Crossref search where the first guess failed.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [23] Wan 2022 | support for the H gap and parent-phase observations | p. 4 | matches | none found | high |
| [15] Ugeda 2016 | Tc, CDW gap | pp. 2-4 | matches | none found | high |
| [16] Xi 2016 | Tc ~3 K | p. 2 | matches | none found | medium |
| [28] Huang 2025 | basis of the screening argument | p. 5 | matches | none found | high |
| [17] Zhang 2024 | local moments, Kondo | pp. 2, 4, 6 | matches | none found | high |
| [18] Liu 2021 | charge-transfer insulator, Kondo | pp. 2, 6 | matches | none found | high |
| [32] Wan 2023 | Kondo "consistent with previous results" | p. 6 | matches | none found | high |
| [31] Balatsky 2006 | YSR theory | p. 6 | matches | none found | high |
| [33] Li 2024 | YSR formula, YSR in vdW stacks | pp. 6-7 | mismatch: paper gives Nat. Commun. 5, 10121; record is volume 15 | none found | high |
| [29] Chen 2025 | tip-pulse method | p. 5 | matches | none found | medium |
| [22] Chen 2023 | parent-phase observations | p. 4 | matches | none found | medium |

Background, low priority (records match): 1-14, 19 (carries a published correction, doi:10.1038/s41467-021-23418-z; only background parent-phase support leans on it), 21, 24-27, 30, 34-41. [20] is the Supplemental Material note.

- Incomplete citations: none found.
- Relevant work not cited: Pico et al., arXiv:2403.03302 (calculations of charge transfer and interlayer coupling in 1T/1H-NbSe2) bears directly on the coupling argument (C-013).
