# Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results deposited with an identifier? | C-AVAILABILITY | p. 5 |
| P-2 | Are analysis steps and code described well enough to repeat? | C-AVAILABILITY | methods |
| P-3 | Are the same samples and values used everywhere? | C-CONSISTENCY | all |
| P-4 | Can quoted ratios and derived numbers be recomputed? | C-CONSISTENCY | pp. 2–5 |
| P-5 | Do figures show what the text says, with readable units and legends? | C-CONSISTENCY | Figs. 1–7, S1–S5 |
| P-6 | Is there a control where the claimed effect should be absent? | C-CONTROLS | σyx, local distortion |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS | headline σyx |
| P-8 | Is the evidence for tier-3 claims strong enough? | C-EVIDENCE | claims E |
| P-9 | Do independent measurements support each headline claim? | C-EVIDENCE | headline claims |
| P-10 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, conclusion |
| P-11 | Are values beyond previous best values acknowledged and checked? | C-EVIDENCE | σzx, n, ρH |
| P-12 | Is every processing step (subtraction, antisymmetrization, fits) described? | C-PROCESSING | Figs. 2, 4, 7 |
| P-13 | Is unprocessed data shown for headline results? | C-PROCESSING | Figs. 2, S2 |
| P-14 | Do features survive other processing choices? | C-PROCESSING | mPDF, ρAF |
| P-15 | Is the number of independent samples stated? | C-STATISTICS | transport |
| P-16 | Are effect sizes given with uncertainties? | C-STATISTICS, C-UNCERTAINTY | σ values, angles |
| P-17 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY | σ, n, canting |
| P-18 | Are instruments and alignment calibrated and described? | C-UNCERTAINTY | Hall, WDS, lattice |
| P-19 | Is Hall-voltage mixing from crystal/contact/field misalignment quantified by geometry (tilt angle, coercivity scaling with angle)? | ad hoc (Hall transport); benchmark: tensor transformation of the Hall pseudovector (unverified judgement) | Figs. 2, S2 |
| P-20 | Is the Hall signal field-antisymmetrized and checked with swapped current/voltage leads (Onsager reciprocity)? | ad hoc (Hall transport); benchmark: unverified judgement | methods |
| P-21 | Is a local-structure model compared with the average-structure model on the same data with fit statistics? | ad hoc (PDF/RMC); benchmark: unverified judgement | Figs. 4, S5 |
| P-22 | Are mPDF parameters varied jointly and the null (coplanar, long-range) model shown? | ad hoc (mPDF); benchmark: unverified judgement | Figs. 4d, 7 |
| P-23 | Does the DFT cell correspond to the experimental local structure, and is magnitude compared with experiment? | ad hoc (DFT AHC); benchmark: unverified judgement | Figs. 3, 4f |

No user concerns. Core items not applicable and dropped: protection against expectation (randomization, blinding). Techniques listed: Hall transport, magnetometry, x-ray and neutron diffraction, neutron/x-ray total scattering (PDF, RMC, mPDF), DFT/Wannier AHC. Ad hoc items were written for Hall transport, PDF/RMC, mPDF and DFT.

## Part B: Reference triage

Record check: the 47 references carrying a DOI in the PDF links were looked up with `verify_citations.py`: all 47 match (first author and year), none with a correction or retraction reported. [36] is the Supplemental Material (placeholder URL).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [12] Ikhlas 2017 | comparison for σzx; B-type breathing; B-type composition | pp. 2, 3 | matches | high |
| [18] Li 2017 | comparison for σzx and ρH | p. 3 | matches | high |
| [20] Nakatsuji 2015 | B-type values; σzx comparison | pp. 2, 3 | matches | high |
| [23] Kuroda 2017 | comparison for σzx | p. 3 | matches | high |
| [27] Liu & Balents 2017 | cited as a measurement | p. 2 | matches | medium |
| [28] Zhang 2017 | symmetry basis; DFT | pp. 2, 3 | matches | high |
| [31] Park 2018 | B-type breathing; stoichiometry sensitivity | pp. 2, 5 | matches | high |
| [34] Chen 2024 | prior low-temperature structure | p. 7 | matches | medium |
| [37] Li 2023 | H-linear σyx; zero ρAF_xy; Fig. 2e | pp. 3, 4 | matches | high |
| [38] Yano 2024 | Fig. 2e | p. 3 | matches | medium |
| [26] Keen & Goodwin 2015 | background on correlated disorder | p. 1 | matches | low |

Background, low priority, records match: [1]–[11], [13]–[17], [19], [21], [22], [24]–[26], [29], [30], [32], [33], [35], [39]–[48]. Ad hoc method references ([39]–[44], [47], [48]) are tool citations.

Incomplete citations: [36] "[URL will be inserted by publisher]"; data repository "[URL place holder]".

Relevant work not cited:
- N. H. Sung, F. Ronning, J. D. Thompson, E. D. Bauer, Appl. Phys. Lett. 112, 132406 (2018), arXiv:1804.00116: anomalous Hall effect of Sn-flux Mn3Sn crystals vanishes below 275 K. A reader would expect it because it is the same growth route and the same observation.
- X. Wang et al., arXiv:2306.04312 (2023): multi-k noncoplanar incommensurate order with 2kL+kT harmonics in near-stoichiometric Mn3Sn.
