# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: SCXRD/TEM, magnetometry, XAS/XMCD, magnetoresistance, Hall analysis (AHE scaling, THE subtraction), DFT, quantum-limit estimate. Ad hoc items are written for the last five.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived values carry uncertainties, carried through? | C-UNCERTAINTY | Tables II-IV, fits |
| P-3 | Are field alignment and transport calibration described? | C-UNCERTAINTY | p.11 |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | Hall, MR |
| P-5 | Are ordinary alternatives tested for each headline interpretation? | C-CONTROLS | AHE, THE, LPMR |
| P-6 | Are processing steps (symmetrisation, subtraction, fit windows) described? | C-PROCESSING | Figs. 5-8 |
| P-7 | Do features survive other processing choices? | C-PROCESSING | Fig. 7 |
| P-8 | Is each headline claim supported in proportion? | C-EVIDENCE | abstract |
| P-9 | Do conclusions match results? | C-EVIDENCE | conclusion |
| P-10 | Is each quantity the same everywhere, including between figures? | C-CONSISTENCY | Figs. 5, 6; text |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | Table IV, RRR |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 6-8 |
| P-13 | How many crystals underlie each result? | C-STATISTICS | methods |
| P-14 | Is the AHE scaled with magnetisation variation accounted for, and phonon skew justified? | ad hoc (Tian et al., C-002) | Eq. 5 |
| P-15 | Does the THE baseline handle multiband ordinary Hall and field-dependent ρxx? | ad hoc (unverified judgement) | Eq. 6 |
| P-16 | Is the quantum-limit condition shown with a pocket density, phase factor and temperature scale? | ad hoc (Niu et al., C-001) | Eqs. 8-10 |
| P-17 | Is classical linear or large MR (disorder, multiband) addressed? | ad hoc (Parish and Littlewood, C-009) | Discussion |
| P-18 | Are meV-scale DFT statements backed by SOC, convergence and E_F accuracy? | ad hoc (unverified judgement) | Appendix B |
| P-19 | Are XMCD sum-rule inputs (n_h, ⟨Tz⟩, surface state) stated? | ad hoc (Chen et al., C-012) | Eqs. 1-2 |

No core card was dropped. "Protection against expectation" in C-CONTROLS does not apply to this kind of measurement.

## Part B: Reference triage

Record check: the 56 references with a DOI link were checked in one run of verify_citations.py: 55 match; [58] is reported as a first-author mismatch that is a diacritics difference (Petříček). No correction or retraction was reported. Refs [51], [52], [57], [59], [60], [61] have no DOI link and were not checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [11] Niu, CrAs 2017 | theoretical basis, Hc formula, γ and comparison values | p.10 | matches | high |
| [32] Abrikosov 2000 | theoretical basis (with [33]) | pp.9-10 | matches | high |
| [34] Shiomi 2012 | THE in FAN, SCR artefact | pp.2, 7 | matches | high |
| [35] Yamazaki 2014 | tilted helix, SCR chirality | p.7 | matches | high |
| [62] Jiang 2021 | FAN structure for DFT | p.11 | matches | high |
| [12] Campbell, FeP | FeP mechanism | p.2 | matches | medium |
| [8] Niu, CrP | compensation; α comparison | pp.2, 6 | matches | medium |
| [23] Cheng 2015 | growth method | p.11 | matches | medium |
| [53] Parish and Littlewood | classical LMR model | p.9 | matches | medium |
| [47] Chowdhury 2025 | AHE scaling form | p.7 | matches | medium |

All other references are background or method citations, low priority.

Placeholder citations: none.

Relevant work not cited:

- Takase and Kasuya, High Field Magnetoresistance in MnP, J. Phys. Soc. Jpn. 49, 489 (1980), doi:10.1143/JPSJ.49.489 (C-006): prior high-field MR of MnP with quantum oscillations.
- Takase and Kasuya, J. Phys. Soc. Jpn. 48, 430 (1980), doi:10.1143/JPSJ.48.430 (C-013): prior T² resistivity of MnP across its phases.
- Tian, Ye and Jin, Phys. Rev. Lett. 103, 087206 (2009), arXiv:0903.5360 (C-002): the AHE scaling that separates phonon and impurity terms.
