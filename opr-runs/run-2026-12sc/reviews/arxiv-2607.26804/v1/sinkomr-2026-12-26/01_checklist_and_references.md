# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: VUV ARPES (photon-energy and polarization dependent), DFT bulk bands, semi-infinite-slab surface spectral functions, orbital projection. Ad hoc items are written for ARPES and for the slab calculation. Dropped from the core cards: C-CONTROLS 2 (no sample allocation or blinding applies), C-STATISTICS 2 (no significance tests), C-EVIDENCE 1 and 4 (no tier-3 claim or record value).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the supplementary material supplied? | C-AVAILABILITY | Figs. S1–S6 |
| P-3 | Are energy/momentum values given with uncertainties and calibration (EF, k scale)? | C-UNCERTAINTY | p. 2, 4 |
| P-4 | Is there a comparison where an effect should be absent (other termination, polarization) under otherwise equal conditions? | C-CONTROLS | Figs. 3, 4, 6 |
| P-5 | Are alternatives (matrix elements, kz broadening, bulk resonance) tested by measurement? | C-CONTROLS | pp. 4–8 |
| P-6 | Are processing steps described with parameters and shown to preserve features? | C-PROCESSING | p. 2 |
| P-7 | Do conclusions match results in scope? | C-EVIDENCE | abstract, summary |
| P-8 | Do text, figures and captions agree with each other? | C-CONSISTENCY | whole paper |
| P-9 | How many crystals and cleaves stand behind each termination? | C-STATISTICS | p. 2 |
| P-10 | Is the hν-to-kz conversion given (inner potential)? | ad hoc, ARPES; benchmark C-001 (V0 = 10.5 eV for this material) and C-011 (eq. for k⊥) | Fig. 2, p. 4 |
| P-11 | Are surface states shown to be independent of hν (no kz dispersion) state by state? | ad hoc, ARPES; benchmark C-011 | Figs. 3, 4 |
| P-12 | Are polarization selection rules applied only where a mirror plane, detector plane and final-state parity allow? | ad hoc, ARPES; benchmark C-011 | pp. 6–8 |
| P-13 | Is termination identity established independently of the calculation being tested? | ad hoc, ARPES on cleaved polar crystals; unverified judgement | p. 4 |
| P-14 | Are slab-calculation settings (projection depth, broadening) stated? | ad hoc, surface calculation; unverified judgement | p. 2 |

## Part B: Reference triage

Record checks were run with verify_citations.py on DOIs or arXiv identifiers found for the references (the paper prints none). "matches" includes records where only the transliteration Mæland/Maeland or markup differs.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] Jiang 2020 | prior termination-dependent ARPES; source of prior difficulty and of −0.9 eV | pp. 1, 3, 4 | matches (10.1063/5.0020622) | none | high |
| [34] Tusche 2016 | sole support for intensity suppression at hybridization | p. 4 | matches | none | high |
| [8] O'Leary 2025 | −0.9 eV crossing; no superconductivity on DH | pp. 1, 4 | matches | none | high |
| [17] Vocaturo 2024 | nomenclature, orbital character, spin splitting | pp. 2, 4 | matches | correction dated 2025-04-02 on record 10.1103/PhysRevB.110.054504 [C-015] | high |
| [23] Mathisen 2026 | KL arc mixing with bulk | pp. 2, 4 | matches (arXiv:2607.01947) | none | high |
| [3] Kuibarov 2024 | Tc on arcs, earlier calculations | pp. 1, 2 | matches | none | medium |
| [22] Feng 2019 | Rashba-like splitting | pp. 2, 3 | matches | none | medium |
| [36] Damascelli 2004 | matrix-element formalism | p. 7 | matches | none | medium |
| [7] Kuibarov 2025 | 18 eV near A-plane; experimental conditions | pp. 1, 3 | matches (10.1103/5q36-wgl9) | none | medium |
| [9] Huang 2025 | homogeneous gap on DH | p. 1 | arXiv record matches authors; the title now listed differs from the cited title | none | low |
| [6], [10] | STM background | p. 1 | matches | none | low |
| [5] | bulk Tc 0.6–1.1 K | p. 1 | matches (10.1088/1361-648x/ad3878) | none | low |
| [11] | theory background | p. 1 | matches | erratum, Phys. Rev. B 114, 259903 (2026-11-13), posted after this preprint [C-014] | low |

Background, low priority, record matches unless noted: [1], [2], [4], [12], [13], [14], [16], [18], [19], [20], [21], [24], [25], [26], [27], [28], [29], [30], [31], [32], [33]. [35] is the placeholder for the Supplemental Material.

- Incomplete or placeholder citations: [35] "[URL to be inserted by publisher]".
- Uncited relevant work: none named.
