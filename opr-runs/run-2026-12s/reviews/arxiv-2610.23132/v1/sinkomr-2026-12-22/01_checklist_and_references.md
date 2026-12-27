# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply):

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY | p. 10 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | pp. 2–3, Figs. 2–3 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Hc, width, Keff |
| P-4 | Are uncertainties and assumptions propagated to derived values? | C-UNCERTAINTY | Keff, α_eff |
| P-5 | Are instruments and fluence calibrated? | C-UNCERTAINTY | laser, MFM, VSM |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 1–4 |
| P-7 | Were choices protected against expectation? | C-CONTROLS | representative points, images |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism |
| P-9 | Are processing steps described? | C-PROCESSING | MOKE maps, domain size |
| P-10 | Are unprocessed data shown? | C-PROCESSING | Figs. 2, 3 |
| P-11 | Do results survive processing choices? | C-PROCESSING | tangent fits, binning |
| P-12 | Is evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-13 | Is there more than one line of evidence? | C-EVIDENCE | PMA, hardening |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-15 | Are values within established limits? | C-EVIDENCE | Js, Keff, α |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | Hc, lift, panels |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | Keff, α_eff |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, 4 |
| P-19 | Are separate panels separate data? | C-CONSISTENCY | Figs. 1–3 |
| P-20 | Are sample size and unit of replication stated? | C-STATISTICS | all |
| P-21 | Effect sizes with uncertainties? | C-STATISTICS | all |
| P-22 | Is the choice of representative data disclosed? | C-STATISTICS | Fig. 3b point, MFM frames |
| P-23 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 1f, 2b, 4 |
| P-24 | Data-selection and stopping rules disclosed? | C-STATISTICS | all |

No user items. Ad hoc items, written for helicity-dependent laser manipulation, laser annealing, and hard-axis magnetometry:

| Id | Question | Benchmark |
|---|---|---|
| P-25 | Is a linear-polarization (or heating-only) control made for the helicity effect? | Quessab et al. 2018, C-001 |
| P-26 | Is irradiation-induced interface change (mixing) examined structurally or otherwise excluded? | Schuppler et al. 2006, C-002 |
| P-27 | Is a dose or fluence series shown for claims of graded control? | Riddiford et al. preprint, C-003 |
| P-28 | Are anisotropy and coercivity compared on the same exposed material? | unverified judgement |

## Part B: Reference triage

Record checks were made against Crossref (title search and identifier lookup). Lookups refused by rate limit in this phase were repeated in Phase 7, and the rows below include the results.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [7] Quessab 2018 | support for "collective character of reversal preserved" | p. 9 | matches | medium |
| [20] Riddiford 2025 | background; 2D gradients by laser annealing | pp. 1–2 | matches (DOI 10.1038/s41467-025-65921-7) | medium |
| [22] Kisielewski 2014 | prior laser modification; cited for the film | pp. 1, 2 | matches | medium |
| [23] Talapatra 2016 | contrast result (50 % softening); cited again for mechanism | pp. 2, 9 | matches (DOI 10.1016/j.jmmm.2016.02.051) | high |
| [24] Novakovic-Marinkovic 2020 | prior helicity-driven pattern change | p. 2 | matches | medium |
| [25]–[27] Soldatov et al. | basis of MOKE method | pp. 2–3 | [26], [27] match; [25] matches | medium |
| [28] Hubert & Schäfer | theoretical basis of domain width | p. 5 | book | medium |
| [30] Skomski | σw, Kronmüller coefficient | pp. 5, 9 | book | medium |
| [31] Medapalli 2017 | sole support for "preserves interfacial integrity" | p. 9 | matches | high |

Background, low priority: [1]–[6], [8]–[19], [21], [29]. Phase 7 lookups: [1], [2], [8], [21] match. [16] does not match: its volume and page (Appl. Phys. Lett. 76, 236) belong to "Chemical order induced by ion irradiation in FePt (001) films" by the same authors (C-010). [19] does not match: the titled paper is Science Advances 7, eabf3096 (2021), not Nature Communications 12, 5780 (C-011).

Placeholder citations: "[?]" on p. 1 (laser pulses) and p. 3 (helicity-dependent domain-wall motion). Reference URLs printed as bare "https://doi.org" or "https://aps.org" in [1], [3], [21], [27].

Relevant work not cited: Schuppler et al., Appl. Phys. Lett. 88, 012506 (2006), which reports that single-pulse irradiation mixes Co/Pt multilayer interfaces and lowers PMA and coercivity (C-002); a reader would expect it because the present paper reports the opposite sign in a Co/Pt multilayer.
