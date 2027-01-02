# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and analysis detail sufficient to repeat the numbers? | C-AVAILABILITY | Data statement; S6 |
| P-2 | Does each derived quantity carry an uncertainty covering its model inputs? | C-UNCERTAINTY | Fig. 4b |
| P-3 | Is the calibration (fluence, thickness, temperature) described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control or null, and are alternative origins tested by measurement? | C-CONTROLS | Figs. 2, 4c |
| P-5 | Were background subtraction and fit choices described and robust? | C-PROCESSING | Fig. 2a, 4a |
| P-6 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, summary |
| P-7 | Do values lie within established limits and against prior values? | C-EVIDENCE | Fig. 4b |
| P-8 | Are the same samples and values used everywhere, and do numbers recompute? | C-CONSISTENCY | all |
| P-9 | How many independent samples, and does their scatter fit the quoted uncertainty? | C-STATISTICS | Fig. 2b |
| P-10 | Does the optical detection model include both photoelastic change and interface displacement? | ad hoc (picosecond ultrasonics; optical path basics) | Eq. (4) |
| P-11 | Are the optical constants entering the detection model stated? | ad hoc (picosecond ultrasonics) | Eq. (4) |
| P-12 | Do thermal-expansion and elastic inputs match measurements on the material? | ad hoc (thermoelastic generation) [Ikhlas 2020; Meng 2024] | Eq. (3) |
| P-13 | Is the magnetic phase of the measured films established at their composition? | ad hoc (Mn3Sn films) [Gas 2025] | Fig. 4c |

Techniques: picosecond ultrasonics (P-10, P-11), thermoelastic modelling (P-12), Mn3Sn film magnetism (P-13). The randomization and blinding part of C-CONTROLS and the image-duplication part of C-CONSISTENCY were dropped as not applicable.

## Part B: Reference triage

Record checks for the references with a DOI were made by lookup; see `citations.json`.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Ikhlas 2022 | ~0.1% strain switches AFM order | pp. 3, 8 | matches | none found | high |
| [45] Song 2018 | source of β | p. 7 | matches | none found | high |
| [44] Ikhlas 2020 | source of E, ν, c_p, K | pp. 6–7 | matches | none found | high |
| [54] Duan 2015 | helical transition ≈270 K | p. 10 | matches | none found | high |
| [43] Higo 2018 | film preparation | p. 4 | matches | none found | medium |
| [41] Matsuda 2023 | equilibration; Faraday rotation | pp. 4, 7 | matches | none found | medium |
| [50] Thomsen 1986 | detection theory | p. 9 | matches | none found | medium |
| [51] Wu 2021 | comparison value | p. 10 | matches | none found | high |
| [52] Saito 2003 | comparison value | p. 10 | matches | erratum exists (Phys. Rev. B 69, 239902, 2004) | high |
| [53] Matsuda 2005 | comparison value | p. 10 | matches | none found | high |

Background references (low priority, not checked individually, no identifier given in the paper): [1]–[23], [25]–[40], [42], [46]–[49], [55]–[60].

Incomplete citations: none found. The supplement's [S3] (Shimano 2025) supplies Q values for the viscosity estimate.

Relevant work not cited: Gas et al., APL Materials 13, 041105 (2025) (composition dependence of the low-temperature transition in Mn3Sn films); Meng et al., Nature Communications 15, 6921 (2024) (thermal expansion of Mn3Sn single crystals).
