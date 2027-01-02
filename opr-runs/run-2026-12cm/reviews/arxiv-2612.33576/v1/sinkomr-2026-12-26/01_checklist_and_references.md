# Checklist and reference triage

## A. Checklist

Techniques behind the headline: AP-XPS with peak fitting and attenuation thickness; ALD; J-E measurements on capacitors. Ad hoc items were written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are units of replication and numbers of runs and devices stated? | C-STATISTICS | Figs. 1-5 |
| P-2 | Do headline quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | thickness, fractions, Ea |
| P-3 | Are uncertainties propagated into derived values? | C-UNCERTAINTY | Supp. Notes 2, 5 |
| P-4 | Is each processing step (backgrounds, normalisation, scaling) described? | C-PROCESSING | XPS traces |
| P-5 | Are fits shown with robustness to model choice? | C-PROCESSING | Figs. 2-4 |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS | operando runs |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | oxygen source |
| P-8 | Do quoted numbers recompute from the paper's inputs? | C-CONSISTENCY | Supp. Note 2 |
| P-9 | Do figures, text, tables and methods agree? | C-CONSISTENCY | throughout |
| P-10 | Is self-limitation or saturation shown by dosing until the signal stops changing? | ad hoc (ALD); unverified judgement | Fig. 1, Supp. Figs. 1, 4a |
| P-11 | Is "monolayer" or growth per cycle compared with a stated expected value? | ad hoc (ALD); benchmark C-004 (hydroxyl density) | p. 3-4 |
| P-12 | Are operando runs and depositions repeated? | C-STATISTICS, C-EVIDENCE | all |
| P-13 | Are beam-induced effects controlled, e.g. by moving the sample? | ad hoc (AP-XPS); benchmark C-003 | operando runs |
| P-14 | Is N 1s speciation cross-checked (C 1s, reference doses, known values)? | ad hoc (AP-XPS); benchmark C-001 | Fig. 3 |
| P-15 | Is burial distinguished from surface residence by depth-sensitive data? | ad hoc (XPS); unverified judgement | N 1s |
| P-16 | Are sweep protocol, thickness and device history reported? | ad hoc (J-E); unverified judgement | Fig. 5 |
| P-17 | Are the compared films matched except for the variable studied (thickness, phase, composition, top interface)? | ad hoc (J-E), C-CONTROLS | Fig. 5 |
| P-18 | Are data and code findable? | C-AVAILABILITY | p. 10 |

Dropped from the core cards: protection against expectation beyond P-6/P-7 (no allocation or scoring step), effect-size thresholds (no significance tests), duplicate-image check returned nothing (no repeated traces seen), values beyond established limits (none identified).

## B. Reference triage

| Ref | Role | Cited at | Record check | Priority |
|---|---|---|---|---|
| [35] D'Acunto 2023 | support for ligand retention and monolayer reading | p. 4 | matches | high |
| [20] D'Acunto 2022 | oxidation-generated sites; DMA assignment; scavenging | pp. 3-5 | matches | high |
| [38] Sriwijaya 2026 | DFT basis for Hf/Zr difference | p. 6 | matches (identifier found by search) | high |
| [10] Athle 2022 | trap levels | p. 6 | matches | medium |
| [39] Hur 2020, [40] Sklénard 2023, [41] Capron 2007 | migration barriers | p. 7 | matches | medium |
| [31] Filatova 2018 | scavenging from TiN | p. 3 | matches | medium |
| [27] Jones 2024 | HfO2 binding energy; also used here as benchmark | pp. 6, 9 | matches | medium |
| [28] Timm 2018 | ligand exchange, self-cleaning | p. 3, 5 | matches | medium |
| [15], [16] | ZrO2 seed layers | p. 2 | matches | low |
| [36] Bakradze 2011 | O transport in ZrO2 | p. 4 | matches | low |

Background, low priority: [1]-[9], [11]-[14], [17]-[19], [21]-[26], [29], [30], [32]-[34], [37], [42]. Records were looked up for [3], [8], [21], [23] and [37] (all match); the others were not checked (no identifier in the list). No notice was reported for any record looked up. [21]'s and [22]'s content was not used.

**Incomplete citations:** "Supplementary material ... in the online version DOI" is a placeholder; the code statement has no link.

**Relevant work not cited:** none asserted. D. M. Hausmann et al., Chem. Mater. 14, 4350 (2002), on these precursors in ALD [C-013] would be a natural reference; only its abstract was read and it is not used as a basis for any verdict.
