# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Item "protection against expectation" (C-CONTROLS 2) is kept for plume counting.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | Figs. 2, 4C, 6A |
| P-2 | Is analysis code available or fully described? | C-AVAILABILITY | LSA, H, τ |
| P-3 | Are the same conditions and values used everywhere? | C-CONSISTENCY | Figs. 2, S2; SI 2.3; Methods |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Fig. 2 curves, Eq. (11) |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 4, 6 |
| P-6 | Do separate panels show different data? | C-CONSISTENCY | Figs. 2, 6 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | plumes, funnels, dye |
| P-8 | Were counts or measurements protected from expectation? | C-CONTROLS | plume counts, H |
| P-9 | Are ordinary alternatives tested? | C-CONTROLS | plumes, funnel core, dye |
| P-10 | Is evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-11 | Is there a second kind of evidence? | C-EVIDENCE | funnels, front depth |
| P-12 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. V |
| P-13 | Does any value exceed an established limit? | C-EVIDENCE | n_b and O2 flux |
| P-14 | Is every processing step described? | C-PROCESSING | image enhancement, unmixing, plume count |
| P-15 | Are unprocessed data shown? | C-PROCESSING | Fig. 6A |
| P-16 | Do features survive processing choices? | C-PROCESSING | dye unmixing |
| P-17 | Are sample sizes and units of replication stated? | C-STATISTICS | Figs. 2, 4C |
| P-18 | Are effect sizes given with uncertainty? | C-STATISTICS | λ, H |
| P-19 | Are analysis choices disclosed? | C-STATISTICS | fits, anchors |
| P-20 | Is the scatter what the method should give? | C-STATISTICS | Figs. 2, 4C |
| P-21 | Are uncertainties stated? | C-UNCERTAINTY | λ, H, n_b |
| P-22 | Are they carried into derived values? | C-UNCERTAINTY | H scaling |
| P-23 | Is each instrument calibrated? | C-UNCERTAINTY | H length scale, n_b |

Techniques used: Hele-Shaw dark-field imaging, linear stability analysis and simulation, hemocytometry, resazurin light-sheet imaging. Ad hoc items were written for the last three.

| Item | Question | Source | Benchmark |
|---|---|---|---|
| P-24 | Do the LSA inputs (S, Pe_cell, Lz) follow from each chamber's stated dimensions and one density normalisation? | ad hoc | Internal: Eqs. (5), (6), SI (S8) (logic) |
| P-25 | Is the redox indicator's response to oxygen, sulfide and cell metabolism calibrated? | ad hoc | Wagner et al. 2019 (C-005) |
| P-26 | Is n_b consistent with the bulk density and the oxygen flux it must consume? | ad hoc | Diffusion-limited uptake q ≤ 4πDRc (unverified textbook judgement) |

## Part B: Reference triage

Record checks were run with verify_citations.py on 23 identified references; all match. One notice: ref. [29] has a published correction (doi:10.1073/pnas.1603194113); no claim leans on [29].

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [26] Thar & Fenchel 2001 | c* value, steering | p. 2, 12 | matches | none | high |
| [27] Fenchel 1994 | c* value | p. 2, 12 | matches | none | high |
| [28] Petroff et al. 2015 | basis of gravitaxis | p. 2, 12 | matches | none | high |
| [30] Schaible et al. 2026 | strain, fastest bacterium, 3D imaging | p. 2, 11 | not checked (no identifier in list) | — | medium |
| [31–33] Metcalfe & Pedley; Kuznetsov; Chertock | novelty: known plumes are cell-rich | p. 4 | 31, 33 match; 32 not checked | none | medium |
| [36] Dunstan et al. 2018 | analogy to evaporation plumes | p. 11 | matches | none | medium |
| [45] Jørgensen & Revsbech 1983 | discussion numbers | p. 13 | matches | none | medium |
| [50] Johnson et al. 2026 | imaging setup, chamber | p. 11 | not checked (no identifier in list; found as arXiv:2608.16145) | none | medium |

Background, low priority (records match where identified): [1]–[7], [11], [13], [15], [18], [21], [25], [29], [48], [49]. Not checked (no identifier supplied): [8]–[10], [12], [14], [16], [17], [19], [20], [22]–[24], [34], [35], [37]–[44], [46], [47].

Placeholder citations: none found.

Relevant work not cited: none that this review can name from an opened source.
