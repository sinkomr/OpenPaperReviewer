# Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the code, or an analysis description precise enough to repeat, available? | C-AVAILABILITY 2 | SVD, fits, BSE comparison |
| P-3 | Does each quantity carry an uncertainty whose origin is given? | C-UNCERTAINTY 1 | Figs 2d, 3d, 4 |
| P-4 | Are model and calibration uncertainties carried into derived values? | C-UNCERTAINTY 2 | carrier density, cutoff energies |
| P-5 | Is the photon-energy axis calibrated and described? | C-UNCERTAINTY 3 | Figs 2, 3, S2, S3 |
| P-6 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS 1 | oscillation, electron thermalization |
| P-7 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | transfer, flat bands, displacive mechanism |
| P-8 | Is every processing step described? | C-PROCESSING 1 | FFT, SVD, theory scaling |
| P-9 | Is unprocessed data shown beside processed data? | C-PROCESSING 2 | Fig. 4 |
| P-10 | Do the features survive other processing choices? | C-PROCESSING 3 | 3.6 THz peak |
| P-11 | Do independent lines of evidence support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE 3 | title, abstract, p. 11 |
| P-13 | Are values beyond usual limits acknowledged? | C-EVIDENCE 4 | carrier density |
| P-14 | Do values agree wherever they appear? | C-CONSISTENCY 1 | cutoffs, VB character |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | period, density, gap |
| P-16 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs 1c, 2d, 4a, S2 |
| P-17 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs 2–4 |
| P-18 | Are sample number and unit of replication given? | C-STATISTICS 1 | all measurements |
| P-19 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Figs 2d, 3d, 4a |
| P-20 | Are all core levels that absorb in the probe window identified? Benchmark: WS2, where 4f and 5p edges are assigned separately [C-007] | ad hoc | Re O2 edge |
| P-21 | Are carrier loss and carrier cooling told apart, for example by integrated signal? Benchmark: [C-007] | ad hoc | hole and electron thermalization |
| P-22 | Is the phonon frequency fitted with uncertainty and compared with a Raman or fluence-dependent value? Benchmark: [C-008] | ad hoc | oscillation |
| P-23 | Is the phonon phase quantified before a displacive mechanism is assigned? Benchmark: [C-008], [C-010] | ad hoc | displacive claim |
| P-24 | Does the state-filling model conserve carriers? Benchmark: unverified judgement | ad hoc | BSE comparison |

Techniques used: transient XUV reflection spectroscopy (P-20, P-21), coherent-phonon analysis (P-22, P-23), core-level BSE modelling (P-24), SVD, DFT, crystal growth (no ad hoc items). Dropped: C-CONTROLS 2 (blinding), C-STATISTICS 2 and 3 (no significance tests), C-EVIDENCE 1 (no tier-3 claim).

## Part B: Reference triage

Records were looked up in Crossref on 2026-12-22.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 5 (= S6) Zhong 2018 | benchmark for the gap; source of the density estimate | pp. 2, 4, 16 | matches | none found | high |
| 6 Kim 2020 | background here; reports Auger loss in this material | p. 2 | matches | none found | high (bears on hole claims) |
| 9 Telford 2020 | background here; reports XPS and cell | pp. 2, 11 | matches | none found | medium |
| 17 Tulyagankhodjaev 2023 | background; "enhanced thermal transport" | pp. 2–4 | matches | none found | medium |
| 18 Lee 2019 | sole support for the mode assignment | pp. 2, 4, 10 | matches | none found | high |
| 24 Shih 2024 | CBM and VBM positions | pp. 2, 4 | matches (doi:10.1063/5.0205066) | none found | high |
| 33 (= S14) Klein 2023 | basis of the excited-state BSE method | pp. 6, 8, 18 | matches | none found | medium |
| 37 Zeiger 1992, 38 Stevens 2002 | theoretical basis of the displacive claim | p. 10 | identifiers match | none found | medium |
| 39 Adelman 2025 | support for "hole-mediated" | p. 10 | identifier matches | none found | high |
| 40 Li 2020 | in the list, never cited in the text; measures the VB width | none | matches | none found | high (bears on flat bands) |

Background, low priority: 1, 2, 4, 7, 8, 10–12, 15, 20, 21, 23, 25, 27–32, 34, 35 and S1–S3, S5, S8–S14 have matching records (refs 4 and 11 appear online under 2025 and in a 2026 volume, which is not an error). Refs 9, 13, 19, 24, 29, 36, S4, S7, S11 and S12 also match. Ref. 19 (Xing 2022, background) carries a correction notice in its Crossref record; no claim leans on it. Refs 3, 14, 16, 22, 26 and 41 were not checked, because the registry limited the lookups. No other notice was seen.

**Incomplete citations.** Refs 40 and 41 are in the list with no callout in the text. Ref. 35 is cited for band gap renormalization by screening; ref. 36, cited for a Se 3d splitting, is a study of iridium compounds.

**Relevant work not discussed.** Ref. 40 (Li et al. 2020) measured the temperature-dependent valence bandwidth by photoemission, which bears directly on the claim that the valence bands are the dispersive ones [C-001]. Chang et al. 2021 treats overlapping 4f and 5p edges of a 5d metal in the same kind of experiment [C-007].
