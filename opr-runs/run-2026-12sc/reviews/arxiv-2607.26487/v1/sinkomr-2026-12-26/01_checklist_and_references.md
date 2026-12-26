# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: non-local differential resistance with gate-defined spin filtering; mesoscopic statistics (histograms, fits); random-matrix modelling; tight-binding transport simulation. Ad hoc items are written for the first three and for the simulation.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available and do they reproduce the figures? | C-AVAILABILITY | p. 7 |
| P-2 | Do extracted quantities carry uncertainties? | C-UNCERTAINTY | Fig. 3a inset, scales, simulation |
| P-3 | Is there a control in which same-spin holes should be absent? | C-CONTROLS | Fig. 1, 2, 4 |
| P-4 | Are ordinary alternatives (filter leakage, offsets, noise) tested by measurement? | C-CONTROLS | pp. 2–5 |
| P-5 | Are smoothing, offsets, rescaling and fit windows disclosed? | C-PROCESSING | Figs. 1, 3, 4, S6 |
| P-6 | Do conclusions match the results in scope? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do text, captions, figures and supplement agree? | C-CONSISTENCY | whole paper |
| P-8 | Is the number of independent samples (vortex configurations, field points) stated? | C-STATISTICS | Figs. 2–4 |
| P-9 | Are the Rd-to-probability conversions consistent with the Landauer–Büttiker model for the actual contact layout? | ad hoc, benchmark [13] (C-012) | Eq. (1), S1–S6 |
| P-10 | Is the histogram shape compared with alternative shapes and earlier reports on the same system? | ad hoc, benchmark [11] (C-001) | Figs. 2e, 3a |
| P-11 | Does the no-go argument for lossless ν = 1 state its conditions (zero energy, coherence, single channel), and are they met? | ad hoc, benchmark [27] (C-004) | pp. 5–6, S11 |
| P-12 | Do simulation parameters in text, code and stored data agree? | ad hoc, unverified judgement (ordinary reproducibility practice) | S0.8 |

No core card was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` on all entries with an identifier: 40 match; [43] and [44] are Zenodo DOIs that the script's registries do not cover ("not found" by the script); both were opened through the Zenodo API, so they exist and match. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [11] Zhao et al. 2023 | prior method, symmetric histograms, loss | pp. 2–4 | matches | high |
| [41] Kurilovich & Glazman 2023 | spin-flip coupling of the two CAES | p. 5 | matches | high |
| [27] Béri 2009 | basis of the lossless no-go | pp. 1, 5 | matches | high |
| [28] van Ostaay et al. 2011 | basis of the no-go | pp. 1, 5 | matches | high |
| [26] Fisher 1994 | basis of the no-go | p. 1 | matches | medium |
| [21] Bondarev et al. 2025 | both spin CAES at ν = 1 | pp. 5, 7 | matches | high |
| [16] Kurilovich et al. 2023 | disorder, smearing of electron/hole population | pp. 3, 4 | matches | medium |
| [39] Wei et al. 2018 | magnon threshold, local ν = 2 | p. 6 | matches | medium |
| [8] Gül et al. 2022 | background; reports ν = 1 data | p. 1 | matches | medium |
| [13] Zhao et al. 2024 | Rd conversion | pp. 3, 14 | matches | medium |
| [14] Manesco et al. 2022 | simulation geometry | pp. 3, 5 | matches | medium |
| [43] Zenodo, simulation | data and code | p. 7 | exists (Zenodo API) | high |
| [44] Zenodo, experiment | data | p. 7 | exists (Zenodo API) | high |

Background, low priority, records checked: [1]–[7], [9], [10], [12], [15], [17]–[20], [22]–[25], [30]–[37], [40], [42]. None mismatched.

- Incomplete or placeholder citations: the entries [43] and [44] print no identifier in the text (the DOIs are hyperlinks in the PDF).
- Relevant uncited work: none named. Two items that matter are already in the reference list but not discussed for it: [41] for an exponential conductance distribution under loss, and [8] for Andreev conversion at ν = 1.
