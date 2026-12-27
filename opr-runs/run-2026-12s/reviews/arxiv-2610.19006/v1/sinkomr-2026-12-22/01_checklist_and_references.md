# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: cryogenic visible s-SNOM spectroscopy with finite-dipole-model (FDM) inversion; strain modelling from AFM topography and conversion to exciton energy; AFM nano-indentation and pillar draping; photon correlation g(2). Ad hoc items are written for the first, second and fourth.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available, and is that stated? | C-AVAILABILITY 1 | whole paper |
| P-2 | Are the FDM fit and strain solver described or shared well enough to repeat? | C-AVAILABILITY 2 | §4.5, SI 4, 7 |
| P-3 | Do extracted energies and shifts carry uncertainties? | C-UNCERTAINTY 1 | Figs. 2, 3, 5 |
| P-4 | Are fit and model assumptions (tip, ε, layer stack, gauge factor) propagated? | C-UNCERTAINTY 2 | SI 4, 7 |
| P-5 | Is the laser photon energy and height calibration described? | C-UNCERTAINTY 3 | §4.4 |
| P-6 | Is there a control where the shift should be absent, and is it flat there (bare PMMA, unstrained WSe₂, pillar sample off-pillar)? | C-CONTROLS 1 | Figs. S3, S5, 5 |
| P-7 | Were steps taken to stop expectation shaping selection of line cuts and regions? | C-CONTROLS 2 | Figs. 2D, 5G |
| P-8 | Are topographic artefacts, tearing, dielectric environment, doping and disorder tested as alternatives? | C-CONTROLS 3 | pp. 3–5 |
| P-9 | Are fitting, normalisation, exclusion of pixels and plot clipping described? | C-PROCESSING 1 | Figs. 2C, 3D, 5E |
| P-10 | Are raw spectra and fits shown at the positions that carry the headline? | C-PROCESSING 2 | Figs. 2, 3, 5 |
| P-11 | Do the features survive other fit choices and harmonics? | C-PROCESSING 3 | SI 4 |
| P-12 | Is the evidence for the tier-3 SPE-origin statement enough to exclude ordinary explanations? | C-EVIDENCE 1 | p. 6 |
| P-13 | Is there a second independent method for each headline claim? | C-EVIDENCE 2 | Figs. S4, S7 |
| P-14 | Do abstract and conclusion state no more than the results? | C-EVIDENCE 3 | pp. 1, 6 |
| P-15 | Do values exceed physical limits (10–40 % strain) and is that accounted for? | C-EVIDENCE 4 | Fig. S6 |
| P-16 | Same samples and values everywhere (pillar height, shift values)? | C-CONSISTENCY 1 | pp. 4, 5, 7 |
| P-17 | Can quoted numbers be recomputed from the figures and inputs? | C-CONSISTENCY 2 | pp. 4–6 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 5, S4, S6 |
| P-19 | Are separately presented measurements separate data? | C-CONSISTENCY 4 | Figs. 5, S9, S11 |
| P-20 | How many independent devices, indents, pillars and emitters underlie each result? | C-STATISTICS 1 | whole paper |
| P-21 | Are effect sizes compared with scatter? | C-STATISTICS 2 | pp. 4–5 |
| P-22 | Is the choice of representative indent, pillar and emitter disclosed? | C-STATISTICS 3 | Figs. 2D, 3, 5B, S10, S11 |
| P-23 | Is the scatter in keeping with the stated precision? | C-STATISTICS 4 | Figs. 2C, 3D, 5G |
| P-24 | Is there far-field-background and topography-artefact rejection evidence where the sample has steep slopes (approach curves, harmonic comparison, off-resonance images)? | ad hoc (benchmark: Ocelic et al. 2006, doi:10.1063/1.2348781; unverified judgement unless opened) | Figs. S1, S3 |
| P-25 | Is the achieved spatial resolution measured on these data (edge profile), with pixel size stated? | ad hoc (benchmark: Roche et al. 2025, arXiv:2503.12690) | pp. 2–3 |
| P-26 | Is the gauge factor applied to the same strain measure it was defined for (per % biaxial strain versus trace ε_xx+ε_yy)? | ad hoc (benchmark: Frisenda et al. 2017, arXiv:1703.02831) | SI 7, Figs. 5G, S6 |
| P-27 | Is a resonance that disappears distinguished from one that left the scanned window? | ad hoc (benchmark: this paper's own 35 meV window) | p. 4 |
| P-28 | Is g(2) quoted with fit, uncertainty and background treatment? | ad hoc (unverified judgement) | Figs. S10, S11 |

No core card was dropped.

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` on 2026-12-22.

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 15 Abramov 2023 | source of −2 to 4 % strain; basis of strain model | pp. 2, 4, 6, 25 | matches | none | high |
| 16 Frisenda 2017 | source of the −63 meV/% coefficient | pp. 2, 4, 25 | matches | none | high |
| 34 Stage 2026 | support for tearing | pp. 4, 26 | matches (arXiv) | none | high |
| 36 Li 2015 | comparison for pillar model (MoS₂) | p. 5 | matches | correction doi:10.1038/ncomms9080 | high |
| 37 Dash 2026 | support for SPE-at-tears discussion | p. 6 | matches (arXiv) | none | high |
| 22 Roche 2025 | sensitivity below 1 meV | p. 2 | matches | none | medium |
| 17 Henríquez-Guerra 2023 | gauge factor range | pp. 2, 4 | matches | none | medium |
| 19 Yanev 2024 | pillar wrinkling/asymmetry | pp. 2, 5 | matches | none | medium |
| 35 Lamrani Alaoui 2026 | buckling/wrinkles | p. 5 | matches | none | medium |
| 23 Rosenberger 2019 | indentation method | pp. 2, 6 | matches | none | medium |
| 33 Bertolazzi 2011 | breaking strain (MoS₂) | pp. 4, 25 | matches | none | medium |
| 18 Darlington 2020, 21 Kim 2024 | prior strain-shift observations | p. 2 | matches | none | low |

Background, low priority: refs 1–14, 20, 24–32, 38–41. All records with an identifier match. Ref 29 carries a correction (doi:10.1002/adma.202205636). Ref 40 has no identifier (not checked). Refs 30 and 39 print DOIs with a publisher URL suffix appended ("/327139", "/596305") that does not resolve as a DOI; the bare DOIs match.

Incomplete or placeholder citations in the text: none found. Uncited relevant work: none named.
