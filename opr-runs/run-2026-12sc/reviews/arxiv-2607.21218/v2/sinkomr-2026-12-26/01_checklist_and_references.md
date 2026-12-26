# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: MBE growth, STM topography, STS over volts, STS within the superconducting gap (YSR), DFT spin-spiral calculations, tight-binding Bogoliubov-de Gennes (BdG) modelling. Ad hoc items are written for STM stripe detection, YSR spectroscopy, DFT and the BdG model.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available, in a stated place? | C-AVAILABILITY | p. 5 |
| P-2 | Are code and calculation details enough to repeat the theory? | C-AVAILABILITY | pp. 2–4 |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | lattice constant, band positions, q |
| P-4 | Is the length calibration stated and consistent? | C-UNCERTAINTY | Figs. 1–3 |
| P-5 | Is there a control in which the effect should be absent? | C-CONTROLS | Figs. 2, 3 |
| P-6 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | stripes, YSR, edges |
| P-7 | Does more than one independent measurement support ferromagnetism? | C-EVIDENCE | whole paper |
| P-8 | Is the evidence strong enough for a change of magnetic ground state? | C-EVIDENCE | abstract |
| P-9 | Is each conclusion traceable to a shown result? | C-EVIDENCE | abstract, discussion |
| P-10 | Are processing steps (colour scales, normalization, smoothing) stated? | C-PROCESSING | Figs. 2, 3 |
| P-11 | Do text, captions, figures and numbers agree? | C-CONSISTENCY | whole paper |
| P-12 | Is the number of islands, spectra and edges stated? | C-STATISTICS | whole paper |
| P-13 | How were the shown examples chosen? | C-STATISTICS | Figs. 1–3 |
| P-14 | Were stripes searched for at energies where the substrate-shifted NiI2 bands would show them? | ad hoc; benchmark Amini et al. [13] (C-002) | p. 2 |
| P-15 | Does the measured lattice agree with the image scale? | ad hoc; benchmark Amini et al. [13] (C-002) | Fig. 1b |
| P-16 | Are tip state, temperature and resolution stated for in-gap spectra? | ad hoc; benchmark Heinrich et al. [24] (C-009) | Figs. 2d–e, 3 |
| P-17 | Is an in-gap signature shown to discriminate between magnetic orders? | ad hoc; benchmarks [26] (C-005), [27] (C-006), [28] (C-007) | pp. 3–5 |
| P-18 | Are strain, supercell, U and spin–orbit coupling stated for the DFT? | ad hoc; benchmark Amini et al. [13] on DFT overestimating J3/J1 (C-002) | p. 2 |
| P-19 | Are the model parameters given, and does the model reproduce the measured observable? | ad hoc; unverified judgement | pp. 3–4 |

Dropped: blinding and randomization (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2) do not apply to this kind of study.

## Part B: Reference triage

Record checks by DOI lookup with `verify_citations.py`, 2026-12-26.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [12] Fumega & Lado 2022 | theoretical basis of spin spiral and of the graphite statement | p. 2 | matches | none reported | high |
| [13] Amini et al. 2024 | stripe benchmark, growth, HOPG band onset | pp. 1–5 | matches | none reported | high |
| [15] Miao et al. 2025 | stripes on graphite substrates | pp. 1–2 | matches | none reported | medium |
| [16] H. Wang et al. 2026 | stripes on graphite substrates | pp. 1–2 | matches (checked as arXiv:2604.06959) | none reported | medium |
| [17] Kezilebieke et al. 2020 | YSR-band interpretation | p. 3 | matches | none reported | medium |
| [24] Heinrich et al. 2018 | YSR background | p. 1 | matches | none reported | medium |
| [26] P. Li et al. 2024 | edge enhancement "on CrBr3 and CrCl3" | pp. 1, 5 | matches (10.1021/acs.nanolett.4c01848) | none reported | high |
| [27] Cuperus et al. 2025 | edge enhancement | pp. 1, 5 | matches (PubMed Central record) | none reported | high |
| [28] Cuperus et al. 2025 | edge enhancement | pp. 1, 5 | matches | none reported | high |
| [30] Y. Wang et al. 2024 | lattice constant | p. 1 | matches | none reported | medium |
| [31] Wickramaratne et al. 2020 | NbSe2 ferromagnetic instability, RKKY | p. 2 | matches | none reported | high |

Background, low priority, records match: [1]–[11], [14], [18]–[23], [25], [29], [32], [33], [35]. [34] not checked (no identifier in the list and the DOI tried was not registered). [36] is a software repository, not checked.

Incomplete or placeholder citations: none. [36] gives a repository with no version or commit.

Relevant work not cited:

- T. Jiang et al., arXiv:2608.11944 (C-001), submitted around the date of v2: its Supplementary Fig. S6 reports a 2q charge modulation in 1 ML and 2 ML NiI2 on NbSe2 and concludes that the spin spiral persists. It is a preprint and may post-date the manuscript's writing; a reader needs it because it reports the opposite of the central observation.
- A published version of the paper under review was not found (web search by title).
