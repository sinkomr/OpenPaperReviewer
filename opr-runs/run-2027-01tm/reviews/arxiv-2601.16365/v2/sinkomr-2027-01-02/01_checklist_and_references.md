# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: resonant elastic soft x-ray scattering (REXS), finite-size (Laue) thickness analysis, DFT+U band-topology classification. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | Data statement, Ref. [29] |
| P-2 | Do headline numbers carry uncertainties, propagated? | C-UNCERTAINTY | T_N, 3, 84, 88 layers |
| P-3 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 3 (14 K) |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | FM attribution, oxidation |
| P-5 | Are fits and processing steps described and shown? | C-PROCESSING | Fig. 3, 4 |
| P-6 | Is evidence in proportion, with independent lines? | C-EVIDENCE | Surface WSM/TCI proposal |
| P-7 | Do conclusions match results? | C-EVIDENCE | Abstract, Sec. IV |
| P-8 | Are values and samples consistent throughout? | C-CONSISTENCY | Whole paper |
| P-9 | Can derived numbers be recomputed from the figures? | C-CONSISTENCY | Fig. 4 fringes |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Fig. 2, 3 |
| P-11 | Is the number of samples stated? | C-STATISTICS | one film |
| P-12 | Is the magnetic origin and moment direction tested by polarisation, azimuth or energy dependence? | ad hoc: Fink et al. 2013 (C-015) | Fig. 3 |
| P-13 | Is the fringe period shown to give the layer number, with the depth profile of the order considered? | ad hoc: Fink et al. 2013 (C-015) | Fig. 4 |
| P-14 | Is coherent (Laue) thickness distinguished from physical film thickness? | ad hoc: Miller et al. 2022 (C-016) | 88 layers |
| P-15 | Is the topological class shown by an invariant or symmetry indicator? | ad hoc: Li et al. 2025 (C-004) | Fig. 2 |
| P-16 | Is the classification stable to U and functional, with E_F checked against experiment? | ad hoc: Li et al. 2025 (C-004), Sprague et al. 2024 (C-005) | Sec. IIIA |

Card C-AVAILABILITY's code question is folded into P-1. Nothing else was dropped. The two image-duplication style questions of C-CONSISTENCY (item 4) and scatter of C-STATISTICS (item 4) are covered by P-10 and P-2.

## Part B: Reference triage

Records checked by DOI lookup (scripts/verify_citations.py): [1], [4], [7]-[17], [21], [25], [28], [30]-[33] and [26] match their records. No notice was reported by the lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [11] Weber 2006 | sole support for in-plane moments and spin-flop | I, IIIB | matches | high |
| [13] May 2012 | opposing moment direction | I, IIIB | matches | high |
| [15] Li 2025 | support for in-plane AFM TCI | I, IIIA | matches | high |
| [16] Sprague 2024 | basis of U; FM correlations | I, II, IIIB | matches | high |
| [30] Heinrich 2024 | precedent for mechanism and thickness sum | IIIB | matches | high |
| [31], [32] | protective Eu2O3 layer | IIIB | match | medium |
| [33] Wang 2020 | mixed Eu valence | IIIB | matches | medium |
| [21] Soh 2018 | DFT method, degeneracy | II, IIIA | matches | medium |
| [17] Lee 2025 | growth method | II | matches | medium |
| [28] Honma 2023 | cited at the TCI statement | IIIA | matches | medium |
| [12] Zhang 2008 | criticised prior calculation | I | matches | low |
| [14] Singh 2024 | T_N and prior order | I, IIIB | matches | low |

Background, low priority: [1]-[10], [18]-[20], [22]-[27], [29]. [2], [3], [5], [6], [18]-[20], [22]-[24] were not checked.

Placeholders: [29] has "[URL will be inserted by publisher]" and "Refs. [? ]". [10] concerns EuZn2P2 and [6] EuMg2X2, although the sentence citing [4-10] speaks of interest in the EuX2Y2 family with X = Cd, Zn, In; this is a minor scope mismatch.

Relevant work not cited: none that the review can name with a verified reason. The Eu M5 REXS review (Fink et al. 2013) is cited by the paper as [26].
