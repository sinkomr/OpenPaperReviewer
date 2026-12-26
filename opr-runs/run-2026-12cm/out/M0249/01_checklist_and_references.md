# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Techniques given ad hoc items: single-crystal device transport; periodic DFT band structure; molecular dimer (transfer-integral) calculations. Electron microscopy/microED is covered by core items.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and crystal structure available? | C-AVAILABILITY 1 | p. 5 |
| P-2 | Is the analysis (conductivity conversion, activation fit, DFT) described well enough to repeat? | C-AVAILABILITY 2 | pp. 2–5 |
| P-3 | Do headline numbers carry uncertainties, including geometry? | C-UNCERTAINTY 1–2 | Fig. 4 |
| P-4 | Is calibration / dimension measurement described? | C-UNCERTAINTY 3 | Fig. 4 |
| P-5 | Is there a comparison in which the claimed design effect is absent (matched HHTP framework)? | C-CONTROLS 1, 3 | Figs. 1, 4 |
| P-6 | Were blinding or preset selection used? | C-CONTROLS 2 | Fig. 4c |
| P-7 | Are processing steps described and raw data shown? | C-PROCESSING 1–3 | Figs. 2, 4 |
| P-8 | Is evidence proportional to the tier-3 claims, with independent lines? | C-EVIDENCE 1–2 | abstract |
| P-9 | Do conclusions match results; values beyond prior limits acknowledged? | C-EVIDENCE 3–4 | pp. 1, 5 |
| P-10 | Are samples and values consistent across sections, figures and text? | C-CONSISTENCY 1–3 | all |
| P-11 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 2, 4 |
| P-12 | Are sample numbers, spread and selection stated? | C-STATISTICS 1–4 | Fig. 4c |
| P-13 | Are channel length and cross-section of each crystal measured by SEM or AFM and reported with the resistance? Benchmark: single-crystal practice in Day et al. 2019, C-004. | ad hoc (transport) | Fig. 4 |
| P-14 | Is the current direction relative to the crystal axes established by diffraction on the device or crystal habit? Benchmark: C-004. | ad hoc (transport) | Fig. 4a |
| P-15 | Is a metallic temperature dependence reproduced in several devices and on warming and cooling? Benchmark: C-002 compares three devices. | ad hoc (transport) | Fig. 4b |
| P-16 | Is metallicity robust to the functional (hybrid or +U), with magnetic order stated? Benchmark: C-001 used HSE06. | ad hoc (DFT) | Fig. 3 |
| P-17 | Are the dimer geometries taken from comparable crystal packings? (unverified judgement) | ad hoc (dimer) | Fig. 1a |

## Part B: Reference triage

Records checked with `verify_citations.py` on DOIs obtained from Crossref bibliographic search (the paper prints no DOIs). 35 match; ref. 35's lookup returned a 2024 preprint record rather than the cited 2025 Physical Review Research article (published record not checked). Notices: ref. 34 carries a published correction (doi:10.1039/d2cs90005j).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 28 (Sporrer 2023) | one of several supports for "typically below 1 S/cm"; turns out to be prior work on the same framework | p. 2 | matches | high |
| 22 (Xie 2020) | background for through-space transport and design | p. 2 | matches | high |
| 23 (Dou 2020/21) | support for conductivity range | p. 2 | matches | medium |
| 27 (Yang 2024) | support for conductivity range | p. 2 | matches | medium |
| 29 (Vijayan 2024) | 2D-material out-of-plane values | p. 2 | matches | medium |
| 30 (Faisal 2026) | same | p. 2 | matches | medium |
| 31 (Takegami 2026) | same | p. 2 | matches | medium |
| 24 (Meng 2022) | conductivity range | p. 2 | matches | low |
| 25, 26 | conductivity range | p. 2 | matches | low |
| 32, 33 | π-extension in organic semiconductors (background) | p. 2 | matches | low |
| 34, 35, 36 | background, spin interpretation | pp. 2, 4 | 34 correction notice; 35 see above | low |

Background, low priority (records match): 1–21.

**Incomplete or placeholder citations:** none. The Fig. 4d comparison values carry no reference in the main text.

**Relevant work not cited:** Pan et al. 2024 (Cu3BHT single crystals, about 10^3 S/cm out-of-plane at 300 K; C-002), relevant to the "highest reported" claim; Huang et al. 2015 (Cu-BHT films, up to 1,580 S/cm; C-008); Day et al. 2019 (Ni3(HITP)2 rods, 150 S/cm, the value plotted as next highest in Fig. 4d; C-004).
