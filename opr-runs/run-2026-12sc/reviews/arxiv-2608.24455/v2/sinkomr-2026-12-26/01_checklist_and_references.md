# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: blinding and randomization (C-CONTROLS 2) and image duplication (C-CONSISTENCY 4), which do not apply to a single-device transport measurement; effect-size/threshold item (C-STATISTICS 2), no significance tests are used.

Techniques: (i) NIS zero-bias-resistance thermometry, (ii) SINIS electronic cooling, (iii) Dynes-model fitting of IVs and heat-current calculation. Ad hoc items written for all three; benchmark: Giazotto et al. review (C-001), and for the fitted-broadening item also Julin and Maasilta (C-006).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the headline results available? | C-AVAILABILITY | p. 9 |
| P-2 | Is the analysis (calibration inversion, minimum finding, fits, model) reproducible from the text? | C-AVAILABILITY | pp. 4, 14–15 |
| P-3 | Do δT and T_N carry uncertainties, propagated from the calibration? | C-UNCERTAINTY | Figs. 1b, 2 |
| P-4 | Is the thermometer calibration described well enough to repeat? | C-UNCERTAINTY | p. 4 |
| P-5 | Do values and identifications agree between text, captions, figures and supplement? | C-CONSISTENCY | all |
| P-6 | Do derived numbers follow from their inputs? | C-CONSISTENCY | pp. 4–7 |
| P-7 | Is there a condition in which the effect should be absent (reverse or null control)? | C-CONTROLS | Fig. 2a |
| P-8 | Are instrumental alternatives (calibration artefacts, lead temperature, self-heating) tested? | C-CONTROLS | pp. 4–5 |
| P-9 | Do the conclusions say no more than the results? | C-EVIDENCE | abstract, p. 8 |
| P-10 | Is each headline claim supported by more than one independent line of evidence? | C-EVIDENCE | all |
| P-11 | Are interpolation and fit choices shown not to matter? | C-PROCESSING | Figs. 1b, 2, S3 |
| P-12 | How many devices, sweeps and cooldowns? | C-STATISTICS | p. 4 |
| P-13 | Is the point-to-point scatter consistent with the implied precision? | C-STATISTICS | Fig. 2b |
| P-14 | Is the thermometer reading shown to depend on the island (N) temperature and not on the superconducting leads? | ad hoc (i), C-001 | p. 4 |
| P-15 | Is thermometer excitation self-heating negligible? | ad hoc (i), C-001 | p. 4 |
| P-16 | Is the cooling size consistent with the junction cooling power and subgap leakage? | ad hoc (ii), C-001 | Figs. 2, 3 |
| P-17 | Are series/self-heating and quasiparticle backflow considered? | ad hoc (ii), C-001 | pp. 4, 7 |
| P-18 | Do the fitted parameters reproduce independent observables (cooling and V_Opt together)? | ad hoc (iii), C-001, C-006 | Fig. 3 |

## Part B: Reference triage

Records were checked with `verify_citations.py` (identifiers re-joined where the PDF line-breaks them). All main-text DOIs resolve and match; no correction or retraction was reported. Ref. [13] is listed under "Northrop Grumman Corporation"; the arXiv record's first author is an individual (the document itself names a team as author).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Giazotto | theoretical basis (Eq. 1, S3, S4) | pp. 1, 5 | matches | none | high |
| [9] Hätinen 2024 | device process, Al T_c, 34 % comparison | pp. 2, 4, 5 | matches | none | high |
| [11] Luomahaara | TiW stays normal to 20 mK; process | p. 2 | matches | none | high |
| [7] Julin, Maasilta | support for reading of γ | p. 7 | matches | none | medium |
| [12], [18] | comparison values | p. 4 | matches | none | medium |
| [13] | prior TiW-based cooler | p. 3 | author field differs | none | medium |
| [5], [6], [8] | prior higher-T coolers and thermometers | p. 2 | matches | none | medium |
| [14], [19], [21] | cascade motivation; Eq. 1; Dynes origin | pp. 3, 5, 7 | matches | none | low |

Background, low priority (records match): [1], [2], [4], [10], [15], [16], [17], [20], [22], [23], [24].

Incomplete or placeholder citations: none. Relevant uncited work: none named.
